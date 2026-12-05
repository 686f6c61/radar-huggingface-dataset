# Xylolabs/Spark-X2.6-4B-Tenstorrent-Tensix

## Resumen

Spark-X2.6-4B-Tenstorrent-Tensix es una versión cuantizada del modelo de lenguaje Spark-X2.6-4B (XHToken/Spark-X2.6-4B), publicada por Xylolabs y optimizada específicamente para su ejecución sobre aceleradores NPU de Tenstorrent (arquitecturas Wormhole y Blackhole, núcleos Tensix). El modelo base pertenece a la familia SparkLLM y está orientado a tareas de agente en dispositivo (on-device agents), según indica la cita del propio autor.

La contribución de esta publicación no es un nuevo modelo entrenado, sino un conjunto de pesos reempaquetados en formatos de coma flotante por bloques (block floating point) propios del hardware Tensix: bfloat8_b y bfloat4_b, aplicados a las capas de atención y MLP, manteniendo el resto en bf16. Cada formato se distribuye en su propia carpeta dentro del repositorio, con scripts de empaquetado y verificación incluidos.

Es relevante porque demuestra un flujo de despliegue de LLMs en hardware alternativo a GPU, con métricas de degradación medidas (divergencia KL frente a BF16) y comparadas contra una referencia de cuantización estándar de llama.cpp (Q4_K_M). El repositorio ocupa 16,4 GB e incluye tanto los pesos como las utilidades de conversión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (según modelo base; detalles no disponibles en la información proporcionada) |
| Parametros totales | 4B (según nombre del modelo base); el nombre de la cita menciona "4B&1.7B", interpretación no confirmada |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bfloat4_b (BFP4), bfloat8_b (BFP8), bf16, Q4_K_M (referencia llama.cpp) |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (con metadatos JSON de cuantización: quant4.json, model.safetensors.index.json) |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only de 4B parámetros según la nomenclatura del repositorio. La model card menciona detalles estructurales indirectos: 36 matrices fusionadas `q_k_v_proj`, capas de atención deslizante (sliding attention) combinadas con capas de atención completa cada cuatro capas, y aplicación de rotación parcial (partial rotary) en las capas de atención completa. Estos indicios apuntan a una arquitectura con atención híbrida local/global, pero no se especifican en la información disponible el número de capas, dimensión oculta, cabezas de atención ni la longitud de contexto nativa.

No se proporcionan datos sobre el corpus de entrenamiento, número de tokens, composición del dataset ni si hubo fases de RLHF o DPO. La model card solo cita el título del trabajo del equipo SparkLLM ("Advancing the Frontier of On-Device Agents for Real-World Tasks"), que sugiere un enfoque en capacidades de agente, pero sin cifras verificables.

La innovación técnica de esta publicación concreta es el pipeline de cuantización block-floating-point para Tensix: las matrices de atención y MLP se convierten a bfloat4_b o bfloat8_b, y las 36 matrices `q_k_v_proj` requieren una permutación reversible de las filas q y k para adaptarse al orden de memoria del dispositivo (pares rotatorios adyacentes en capas deslizantes, con layout partial-rotary aplicado primero en cada cuarta capa de atención completa). El código de permutación está en `bfp4/spark_layout.py`.

## Capacidades

- Generación de texto conversacional con plantilla de chat (chat template) soportada por el tokenizador.
- Razonamiento y respuesta a preguntas en inglés y chino, según los idiomas declarados.
- Capacidades de agente en dispositivo, inferidas del título del trabajo del modelo base (no verificadas con benchmarks en esta ficha).
- Ejecución sobre NPU Tenstorrent Tensix mediante ttnn (Wormhole, Blackhole), con layout TILE y memoria DRAM.
- Compatibilidad con transformers mediante `trust_remote_code=True` (código `configuration_spark.py` y `modeling_spark.py` del modelo base).
- Soporte de tool calling, function calling, visión, audio o modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Despliegue en hardware Tenstorrent: el caso principal es ejecutar un LLM de 4B en NPUs Wormhole o Blackhole sin GPU, usando las carpetas bfp8 (4,685 GB empaquetados) o bfp4 (2,798 GB) para ajustar el uso de memoria DRAM del dispositivo.
- Prototipado de agentes en dispositivo: el modelo base está orientado a tareas de agente; con 4B parámetros y cuantización BFP8 (KL media de 0,00091 frente a BF16) se puede usar para pipelines de razonamiento multi-paso en entornos con restricciones de consumo energético.
- Evaluación de cuantización block-floating-point: los scripts `pack_tensix.py` y `verify_grid.py` permiten reproducir el empaquetado y verificar el round-trip de los pesos, útil para investigadores que comparen BFP4/BFP8 contra Q4_K_M.
- Generación de texto en inglés y chino: atención al cliente o asistentes bilingües en despliegues edge, aprovechando la licencia Apache 2.0 para uso comercial.
- Integración en pipelines de transformers: el snippet de la model card permite cargar la carpeta bfp8 con `AutoModelForCausalLM` y `device_map="auto"` para pruebas rápidas en CPU/GPU antes de portar a Tensix.
- Investigación en formatos de cuantización: la tabla de KL media sobre 16.288 posiciones (WikiText-2 test y Wikipedia en coreano) sirve como referencia para estudiar la degradación de BFP4 frente a BFP8 y Q4_K_M.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card solo aporta métricas de fidelidad de cuantización:

| Formato | Tamano empaquetado (GB) | KL media a BF16 |
|---|---|---|
| bfp4 (bfloat4_b en MLP y atención) | 2,798 | 0,06221 |
| bfp8 (bfloat8_b en MLP y atención) | 4,685 | 0,00091 |
| BF16 (modelo base) | 8,22 | 0 |
| Q4_K_M (llama.cpp) | 2,600 | 0,06088 |

La KL se calcula sobre 16.288 posiciones de texto en inglés y coreano (WikiText-2 test y Wikipedia en coreano), en formato plano y con plantilla de chat, con un límite de KL media de 1,5 veces la referencia Q4_K_M. BFP4 queda ligeramente por encima de Q4_K_M (0,06221 frente a 0,06088), mientras que BFP8 reduce la divergencia en más de un orden de magnitud.

## Requisitos de hardware

- VRAM/tamaño en dispositivo: bfp4 ocupa 2,798 GB empaquetados; bfp8, 4,685 GB; BF16, 8,22 GB. Deben caber en la DRAM del NPU Tensix junto con las activaciones.
- Hardware objetivo: NPUs Tenstorrent Wormhole y Blackhole (núcleos Tensix), mediante ttnn y tt-metal.
- GPU consumer: no es el objetivo del repositorio; la carga vía transformers con `device_map="auto"` permite probar en GPU/CPU, pero sin las ventajas del formato BFP.
- Opciones de despliegue: ttnn (nativo Tensix), transformers 4.57.1 (con `trust_remote_code=True`), llama.cpp solo como referencia de cuantización Q4_K_M (no se distribuye en este repo).
- Notas de compatibilidad: en transformers 5.x (p. ej. 5.22.1) el código del modelo base requiere dos cambios: `_tied_weights_keys` como mapa `{"lm_head.weight": "model.embedding.weight"}` y llamar a `create_causal_mask` y `create_sliding_window_causal_mask` con `inputs_embeds` en lugar de `input_embeds`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Spark-X2.6-4B-Tenstorrent-Tensix (este) | 4B | no disponible | BFP4, BFP8, BF16, Q4_K_M (ref.) | Apache 2.0 | NPU Tenstorrent Tensix |
| XHToken/Spark-X2.6-4B (base) | 4B | no disponible | BF16 | Apache 2.0 | GPU/CPU genérico |
| Versión Q4_K_M de llama.cpp (referencia) | 4B | no disponible | Q4_K_M | Apache 2.0 (heredada) | CPU/GPU genérico |

No se dispone de datos de benchmarks que permitan comparar calidad de tareas frente a modelos de 4B de otros autores (p. ej. Qwen, Llama, Gemma); la comparación disponible se limita a fidelidad de cuantización (KL media) entre formatos del mismo modelo.

## Limitaciones y advertencias

- Solo se distribuyen pesos cuantizados para Tensix; no hay versión GGUF ni ONNX en este repositorio, lo que limita su uso fuera de hardware Tenstorrent.
- El código del modelo base requiere `trust_remote_code=True`; la model card recomienda leer `configuration_spark.py` y `modeling_spark.py` antes de ejecutarlos, por riesgo de ejecución de código arbitrario.
- Idiomas declarados únicamente en y zh; el rendimiento en castellano no está garantizado ni documentado.
- La evaluación de cuantización se hizo sobre texto en inglés y coreano, aunque el modelo declara solo en y zh; la cobertura de evaluación es parcial.
- BFP4 presenta una KL media superior a Q4_K_M (0,06221 frente a 0,06088), por lo que puede degradar más la calidad en tareas sensibles.
- No hay benchmarks de tareas publicados en la información disponible; no se puede afirmar el rendimiento en razonamiento, código o matemáticas.
- Riesgo de alucinación y sesgos: no documentados en la model card; aplican los del modelo base, no evaluados aquí.
- La licencia Apache 2.0 permite uso comercial, pero el aviso NOTICE lista los cambios respecto al modelo base; conviene revisarlo antes de redistribuir.
- El repositorio mezcla pesos y scripts; el tamaño total (16,4 GB) incluye todas las carpetas, por lo que conviene descargar solo el formato necesario con `--include`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Spark-X2.6-4B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/XHToken/Spark-X2.6-4B
- Repositorio de código tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Script de layout reversible: https://huggingface.co/Xylolabs/Spark-X2.6-4B-Tenstorrent-Tensix/blob/main/bfp4/spark_layout.py
- Documentación de Tenstorrent: https://docs.tenstorrent.com
- Licencia: https://huggingface.co/Xylolabs/Spark-X2.6-4B-Tenstorrent-Tensix/blob/main/LICENSE
