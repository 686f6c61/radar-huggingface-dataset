# Xylolabs/Phi-4-mini-instruct-Tensix-BFP4-MLP

## Resumen

Phi-4-mini-instruct-Tensix-BFP4-MLP es una cuantización del modelo microsoft/Phi-4-mini-instruct realizada por Xylolabs para su ejecución sobre aceleradores Tenstorrent Tensix mediante la pila de software tt-metal y TTNN. El modelo base es un transformer denso de 4.450.618.368 parámetros (aproximadamente 3.800 millones efectivos según la nomenclatura comercial de Microsoft, aunque el recuento real de safetensors es de 4,45 mil millones), orientado a generación de texto e instrucciones en inglés. Esta variante no modifica la arquitectura: reemplaza los pesos de las capas MLP por bloques en formato block-floating-point bfloat4_b y los de atención por bfloat8_b, manteniendo el resto en bf16.

La relevancia de esta ficha radica en que es un artefacto de despliegue específico para hardware, no un modelo nuevo. Su interés práctico está en la reducción de huella (3,444 GB empaquetado frente a los aproximadamente 8-9 GB de un checkpoint bf16 equivalente) y en la posibilidad de ejecutar el modelo en tarjetas Tenstorrent con soporte nativo de tiles y BFP. La licencia MIT del modelo base se conserva, lo que facilita su uso comercial, aunque las herramientas de empaquetado y el adaptador de generación tienen licencia Apache 2.0.

El modelo conserva la ventana de contexto de Phi-4-mini (128.000 tokens según la documentación de Microsoft, aunque la model card de esta variante solo documenta explícitamente el comportamiento a partir de 4.096 tokens mediante un adaptador de reconstrucción de prefijo). Está pensado para entornos de inferencia en borde o servidores con NPU Tenstorrent, no para GPU convencionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso decoder-only (Phi-4-mini), pesos MLP en block-floating-point bfloat4_b y atención en bfloat8_b, resto en bf16 |
| Parametros totales | 4.450.618.368 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 128.000 tokens en el modelo base; la model card solo documenta explícitamente el adaptador de prefijo a partir de 4.096 tokens |
| Tipos de cuantizacion | BFP4 (bfloat4_b) en MLP, BFP8 (bfloat8_b) en atención, bf16 en el resto; dos carpetas: `bfp4/` (grid) y `bfp4-packed/` (tiles Tensix) |
| Idiomas soportados | en (inglés) según la model card; el modelo base declara multilingüe limitado |
| Licencia | MIT (pesos); adaptador y herramientas Apache 2.0 |
| Formato de pesos | safetensors (con índice `model.safetensors.index.json`), más `quant4.json` con el mapa de formatos por capa |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Phi-4-mini-instruct de Microsoft: un transformer decoder-only denso con atención multi-cabeza estándar, entrenado originalmente con datos sintéticos y filtrados de alta calidad, seguido de ajuste por instrucciones y preferencias (RLHF/DPO según la documentación de Microsoft). Xylolabs no reentrena el modelo: aplica una cuantización post-entrenamiento con su herramienta tensix-bfp-gptq v0.1.0, que convierte las matrices MLP a bfloat4_b y las de atención a bfloat8_b, dejando el resto en bf16.

La innovación técnica de esta variante es el empaquetado en tiles Tensix (`bfp4-packed/`), que almacena los mismos valores que la carpeta `bfp4/` pero en el formato de bytes de tile que espera TTNN, con verificación tensor a tensor (idénticos salvo el signo del cero). Además, se incluye un adaptador `phi3_longrope_generation.install_prefix_rebuild` que reconstruye el prefijo de caché cuando la generación cruza los 4.096 tokens, necesario para generación larga con caché. La model card reporta una divergencia media KL de 0,0502733368136 frente a BF16 sobre 16.312 posiciones en una referencia inglés/coreano de 16 secuencias.

## Capacidades

- Generación de texto e instrucciones en inglés con formato de chat (apply_chat_template).
- Razonamiento de varios pasos y matemáticas básicas, heredado de Phi-4-mini.
- Generación de código y explicación de fragmentos, con calidad limitada por el tamaño del modelo.
- Soporte de tool calling y function calling según el modelo base (no verificado específicamente en esta cuantización).
- Capacidades multilingües limitadas: la model card solo declara inglés.
- Ejecución en hardware Tenstorrent Tensix mediante TTNN (tiles, bfloat4_b, bfloat8_b).
- Generación con caché larga gracias al adaptador de reconstrucción de prefijo a partir de 4.096 tokens.

## Casos de uso

- Inferencia en servidores con NPU Tenstorrent: desplegar el modelo en tarjetas Tensix aprovechando el formato de tiles nativo, reduciendo el consumo de DRAM frente a un checkpoint bf16.
- Asistentes conversacionales en inglés: conversaciones multi-turno con contexto moderado, usando el adaptador de prefijo para diálogos que superan los 4.096 tokens.
- Generación de código en pipelines locales: integración en flujos de CI/CD o editores con requisitos de baja huella de memoria, aceptando la pérdida de precisión de BFP4 en MLP.
- Clasificación y extracción de información: tareas de etiquetado, resumen y extracción de entidades en inglés sobre documentos de longitud media.
- Prototipado de agentes con tool calling: el modelo base soporta function calling, útil para agentes ligeros en entornos con NPU.
- Evaluación de cuantización BFP: uso como referencia para comparar la calidad de bfloat4_b frente a bf16 en tareas de generación, gracias a la métrica KL publicada.
- Despliegue en borde con restricciones de memoria: la carpeta `bfp4/` de 3,444 GB permite ejecutar el modelo en dispositivos con DRAM limitada compatible con TTNN.

## Benchmarks y rendimiento

La model card solo publica la divergencia KL frente a BF16. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

| Metrica | Valor |
|---|---|
| Divergencia KL media vs BF16 (16.312 posiciones, referencia inglés/coreano) | 0,0502733368136 |
| Tamano empaquetado `bfp4/` | 3,444 GB |
| Tamano empaquetado `bfp4-packed/` | 4,689 GB |

## Requisitos de hardware

- VRAM/DRAM: la carpeta `bfp4/` ocupa 3,444 GB empaquetada y `bfp4-packed/` 4,689 GB; el repo completo son 13,6 GB. La inferencia en GPU requiere al menos ~8 GB de VRAM para bf16 del modelo base, y menos con la cuantización.
- GPU recomendadas: no hay datos específicos para esta variante; el modelo base funciona en RTX 4090, A100 y H100. La variante está pensada para NPU Tenstorrent Tensix.
- Consumer GPU: sí, el modelo base cabe en GPUs de 8-12 GB en cuantizaciones de 4 bits; esta variante requiere TTNN para aprovechar su formato.
- Despliegue: Transformers 5.23.0 con el adaptador `install_prefix_rebuild`; TTNN/tt-metal para Tensix; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Phi-4-mini-instruct-Tensix-BFP4-MLP | 4,45 B | 128.000 (base) | MIT | Hugging Face | Cuantizado para Tensix, solo inglés |
| microsoft/Phi-4-mini-instruct | ~3,8 B efectivos | 128.000 | MIT | Hugging Face | Modelo base bf16, multilingüe limitado |
| Qwen2.5-3B-Instruct | 3,09 B | 32.768 | Apache 2.0 | Hugging Face | Alternativa densa multilingüe |
| Llama-3.2-3B-Instruct | 3,21 B | 128.000 | Llama 3.2 Community | Hugging Face | Requiere aceptar licencia |

## Limitaciones y advertencias

- La cuantización BFP4 en MLP introduce una divergencia KL media de 0,050 frente a BF16, lo que puede degradar tareas sensibles a precisión.
- El adaptador de prefijo solo se activa al cruzar 4.096 tokens; sin él, la generación larga con caché puede producir resultados incorrectos.
- Idioma: la model card solo declara inglés; el rendimiento en castellano no está garantizado.
- Riesgo de alucinación inherente al modelo base de 3-4 B, especialmente en tareas de conocimiento factual.
- Sesgos heredados de los datos de entrenamiento de Phi-4-mini, no evaluados en esta variante.
- Requiere Transformers 5.23.0 y TTNN para el formato de tiles; no es compatible con pilas de inferencia convencionales sin conversión.
- Licencia MIT en pesos, pero el adaptador y las herramientas son Apache 2.0; revisar `NOTICE` para cambios documentados.
- No hay benchmarks estándar publicados para esta cuantización; la evaluación se limita a la métrica KL.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Phi-4-mini-instruct-Tensix-BFP4-MLP
- Modelo base: https://huggingface.co/microsoft/Phi-4-mini-instruct
- Repositorio de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq/tree/v0.1.0
- Tensix runner: https://github.com/XylolabsInc/tensix-runner/tree/1cd8d64fb829993e939e63bf24aa222678e4f3c6
- Documentación Tenstorrent: https://docs.tenstorrent.com
- Benchmarks completos: BENCHMARKS.md en el repositorio del modelo
