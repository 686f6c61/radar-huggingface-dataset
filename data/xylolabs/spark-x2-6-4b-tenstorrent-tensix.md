# Xylolabs/Spark-X2.6-4B-Tenstorrent-Tensix

## Resumen

Spark-X2.6-4B-Tenstorrent-Tensix es una versión cuantizada del modelo Spark-X2.6-4B, desarrollado por el equipo SparkLLM (publicado en Hugging Face bajo la cuenta XHToken) y adaptado por Xylolabs para su ejecución sobre aceleradores Tenstorrent Tensix (arquitecturas Wormhole y Blackhole). El modelo base es un transformer de 4.000 millones de parámetros (con una variante descrita en la cita como "4B&1.7B") orientado a tareas de agente en dispositivo, es decir, razonamiento multi-paso y uso de herramientas en entornos con recursos limitados.

La aportación de esta ficha concreta no es el modelo en sí, sino el trabajo de cuantización en formato de coma flotante por bloques (block floating point) propio de Tenstorrent: `bfloat8_b` y `bfloat4_b`, aplicados a las matrices de las capas MLP y de atención, manteniendo el resto de pesos en bf16. Se distribuyen dos carpetas independientes, `bfp8/` (4,685 GB empaquetados, KL media de 0,00091 frente a BF16) y `bfp4/` (2,798 GB, KL media de 0,06221), lo que permite elegir entre fidelidad y huella de memoria.

Es relevante ahora porque amplía el ecosistema de modelos desplegables en hardware alternativo a GPU (NPUs de Tenstorrent), con licencia Apache 2.0 y pesos en safetensors acompañados de scripts de empaquetado y verificación. El modelo base declara soporte de inglés y chino, aunque la evaluación de la cuantización se realizó sobre texto en inglés y coreano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (detalles no disponibles en la informacion proporcionada) |
| Parametros totales | 4B (modelo base Spark-X2.6-4B; la cita menciona "4B&1.7B") |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bfloat8_b y bfloat4_b (block floating point de Tenstorrent) en MLP y atención; resto en bf16 |
| Idiomas soportados | en, zh (evaluacion de cuantizacion en ingles y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (empaquetado para ttnn/Tensix) |

## Arquitectura y entrenamiento

El modelo base es un transformer causal para generación de texto. La model card describe detalles estructurales concretos: 36 matrices fusionadas `q_k_v_proj`, capas de atención deslizante (sliding window) combinadas con capas de atención completa cada cuatro capas, y una disposición de rotación parcial (partial rotary) aplicada primero en las capas de atención completa. Las filas de q y k se permutan al orden del dispositivo antes del empaquetado, con una permutación reversible documentada en `bfp4/spark_layout.py`.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. La innovación técnica destacable de esta ficha es el pipeline de cuantización: Xylolabs aplica block floating point (formatos nativos de tt-metal/ttnn) mediante un proceso tipo GPTQ, con scripts `pack_tensix.py` y `verify_grid.py` que permiten empaquetar matrices y verificar la reconstrucción (round-trip) contra los valores originales. La evaluación de fidelidad se mide como divergencia KL sobre 16.288 posiciones de texto inglés y coreano (WikiText-2 test y Wikipedia en coreano), en texto plano y con plantilla de chat, con un límite de KL media de 1,5 veces la referencia Q4_K_M.

## Capacidades

- Generación de texto en inglés y chino.
- Razonamiento multi-paso y orientación a tareas de agente en dispositivo (según la descripción del modelo base).
- Plantilla de chat integrada (`apply_chat_template`).
- Ejecución en NPUs Tenstorrent Tensix (Wormhole, Blackhole) mediante ttnn y tt-metal.
- Compatibilidad con transformers 4.57.1 (y 5.x con dos ajustes documentados).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponible en la información proporcionada.
- Modo de razonamiento explícito (thinking): no disponible en la información proporcionada.

## Casos de uso

- Despliegue en hardware Tenstorrent: el modelo está empaquetado específicamente para NPUs Wormhole y Blackhole, lo que permite servir generación de texto en infraestructura no-GPU con los formatos nativos de tt-metal.
- Evaluación de cuantización en producción: los scripts `pack_tensix.py` y `verify_grid.py` permiten validar la reconstrucción de pesos antes de desplegar, útil en pipelines de CI para hardware acelerado.
- Inferencia con presupuesto de memoria ajustado: la carpeta `bfp4/` ocupa 2,798 GB empaquetados, adecuada para entornos con DRAM limitada en el dispositivo, aceptando una KL media de 0,06221.
- Inferencia de mayor fidelidad: la carpeta `bfp8/` (4,685 GB, KL 0,00091) es la opción para aplicaciones donde la degradación respecto a bf16 debe ser mínima.
- Asistentes conversacionales en inglés y chino: el modelo base declara ambos idiomas y soporta plantilla de chat multi-turno.
- Prototipado de agentes en dispositivo: el modelo base está orientado a tareas de agente del mundo real con recursos limitados, lo que encaja con despliegues en el borde.
- Investigación en formatos block floating point: sirve como caso de estudio reproducible de cuantización bfp4/bfp8 con métricas KL publicadas.

## Benchmarks y rendimiento

| Metrica | bfp4 | bfp8 |
|---|---|---|
| Tamano empaquetado (GB) | 2,798 | 4,685 |
| KL media a BF16 | 0,06221 | 0,00091 |
| Cobertura de la evaluacion | 16.288 posiciones (WikiText-2 test, Wikipedia coreano), texto plano y plantilla de chat | idem |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible. La comparación completa con rivales se remite a `BENCHMARKS.md` del repositorio.

## Requisitos de hardware

- Hardware objetivo: NPUs Tenstorrent Tensix (Wormhole, Blackhole); no está pensado para GPU convencional, aunque los pesos pueden cargarse en transformers con `device_map="auto"`.
- Huella de pesos: 2,798 GB (bfp4) y 4,685 GB (bfp8) empaquetados; el repo completo ocupa 16,4 GB.
- VRAM estimada para inferencia en GPU: no disponible en la información proporcionada.
- GPU recomendadas: no disponible; el destino es Tensix.
- Despliegue: ttnn / tt-metal (empaquetado con `pack_tensix.py`), transformers 4.57.1 con `trust_remote_code=True`; soporte de vLLM, llama.cpp, Ollama o TGI: no disponible.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Spark-X2.6-4B-Tenstorrent-Tensix (bfp4/bfp8) | 4B | no disponible | bfloat4_b / bfloat8_b + bf16 | Apache 2.0 | Tenstorrent Tensix |
| Spark-X2.6-4B (base) | 4B | no disponible | bf16 | Apache 2.0 | GPU/CPU |
| Alternativas de 4B en formato GGUF Q4_K_M | ~4B | no disponible | Q4_K_M | variable | CPU/GPU |

La model card usa Q4_K_M como referencia de KL para fijar el umbral de aceptación, pero no se detallan modelos comparables adicionales en la información proporcionada.

## Limitaciones y advertencias

- La cuantización introduce degradación: KL media de 0,06221 en bfp4 frente a 0,00091 en bfp8; bfp4 puede afectar a tareas sensibles a la precisión.
- La evaluación de fidelidad se hizo sobre inglés y coreano, no sobre chino, pese a que el modelo declara soporte de zh.
- El modelo base está orientado a dispositivo y es de tamaño reducido (4B); el riesgo de alucinación en tareas de conocimiento factual es inherente a esa escala, aunque no se cuantifica en la información disponible.
- Requiere `trust_remote_code=True` y cargar código remoto (`configuration_spark.py`, `modeling_spark.py`); la model card recomienda revisar ambos ficheros antes de ejecutarlos.
- En transformers 5.x el código necesita dos modificaciones (`_tied_weights_keys` como mapa y `create_causal_mask` con `inputs_embeds`); sin ellas puede fallar.
- La permutación de filas q/k en las 36 matrices `q_k_v_proj` es específica del dispositivo; usar los pesos sin el pipeline de empaquetado o con otro layout puede producir resultados incorrectos.
- Licencia Apache 2.0 permite uso comercial, pero las modificaciones deben reflejarse según el fichero `NOTICE`.
- No hay datos publicados de benchmarks de tareas ni de latencia/throughput, lo que dificulta estimar el rendimiento en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Spark-X2.6-4B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/XHToken/Spark-X2.6-4B
- Repositorio de la herramienta de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- Script de layout reversible: https://huggingface.co/Xylolabs/Spark-X2.6-4B-Tenstorrent-Tensix/blob/main/bfp4/spark_layout.py
- Comparativa completa: BENCHMARKS.md en el repositorio del modelo
