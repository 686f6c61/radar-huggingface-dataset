# Vxtzq/Crowd-v1.6

## Resumen

Crowd-v1.6 es un modelo de lenguaje de aproximadamente 1.000 millones de parametros desarrollado por Vxtzq en el marco del proyecto comunitario CrowdGPT. Se trata de la tercera arquitectura publicada por esta iniciativa de entrenamiento distribuido, en la que distintos participantes aportan capacidad de computo para entrenar de forma colectiva un unico modelo compartido. El modelo se distribuye con pesos parcialmente entrenados: no es una release convencional de inferencia, sino una definicion de arquitectura y un formato de pesos pensados para que los clientes de CrowdGPT los descarguen y continuen el entrenamiento.

La arquitectura es un transformer decoder-only con 24 capas, dimension oculta de 1536, 16 cabezas de atencion y 4 cabezas KV (Grouped-Query Attention), dimension de cabeza 96 y MLP SwiGLU de 2560. Incorpora embeddings posicionales rotatorios (RoPE) con theta 10000, weight tying entre embedding de entrada y capa de salida, y una longitud maxima de secuencia de 2048 tokens. Un elemento distintivo es un modulo de memoria tipo "engram" de aproximadamente 350 millones de parametros almacenados en CPU, con 227.865 buckets, que actua como memoria asociativa dispersa.

El modelo lleva entrenados unos 13,5 mil millones de tokens sobre mezclas derivadas de Ultra-FineWeb-L3, FineWeb y el dataset propio CrowdGPT. El estado declarado es "entrenamiento en curso", por lo que sus pesos iniciales contienen conocimiento linguistico parcial y no debe esperarse una generacion de texto plenamente coherente. Es relevante ahora por su caracter abierto y comunitario, y porque ejemplifica un enfoque de entrenamiento distribuido con pesos intermedios publicados, algo poco habitual en el ecosistema.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (causal, chunked attention) |
| Parametros totales | 1.007.787.392 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ia (idioma declarado en la model card; no especificado) |
| Licencia | GPL-3.0 (la model card menciona MIT en el cuerpo, pero el campo license y los tags indican gpl-3.0) |
| Formato de pesos | safetensors (model_bf16.safetensors y engram_bf16.safetensors) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de tipo causal con atencion agrupada por consultas (GQA): 16 cabezas de atencion y 4 cabezas KV con factor de repeticion 4, dimension de cabeza 96. Cada bloque combina un LayerNorm previo a la atencion y al MLP, atencion con RoPE (theta 10000) y un MLP SwiGLU con dimension intermedia de 2560. El vocabulario es de 151.669 tokens y el modelo usa weight tying entre la matriz de embedding y la proyeccion de salida. La inicializacion de pesos sigue una distribucion normal con sigma 0,02.

El componente mas singular es el modulo de memoria "engram": una tabla de embedding dispersa de 227.865 buckets con dimension 1536, mantenida en CPU (unos 350 millones de parametros), que se indexa mediante hashes de los tokens previos y actua como memoria asociativa de pares. Esto anade capacidad efectiva sin ocupar VRAM de GPU. El entrenamiento se ha realizado sobre mezclas de Ultra-FineWeb-L3, FineWeb y el dataset propio CrowdGPT, acumulando aproximadamente 13,5 mil millones de tokens hasta la fecha. No se documentan fases de RLHF, DPO ni preferencia alineada; el proceso es de preentrenamiento puro y sigue en curso.

## Capacidades

- Generacion de texto autoregresiva basica, limitada por el estado parcial de entrenamiento.
- Razonamiento y coherencia de texto limitados: la propia model card advierte que no debe esperarse texto muy coherente.
- Capacidad multilingue: no disponible (solo se declara el codigo de idioma "ia").
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades especiales: memoria asociativa tipo engram en CPU; no se documentan modos de pensamiento, vision ni audio.
- Entrenamiento distribuido: el modelo esta pensado para ser consumido por la infraestructura de CrowdGPT y continuar su entrenamiento de forma colaborativa.

## Casos de uso

- Investigacion en entrenamiento distribuido: sirve como base reproducible para estudiar como convergen modelos entrenados por multiples participantes con pesos parciales y sincronizacion de actualizaciones.
- Experimentacion con memoria asociativa: el modulo engram permite investigar tecnicas de memoria externa en CPU que reducen el coste de VRAM en inferencia y entrenamiento.
- Desarrollo de infraestructura CrowdGPT: los clientes del proyecto lo descargan para aportar computo y continuar el preentrenamiento, validando el pipeline de pesos y formato safetensors.
- Docencia y formacion: su tamano de ~1B parametros y su codigo de inferencia explicito lo hacen util para estudiar la implementacion de GQA, RoPE y SwiGLU desde cero.
- Pruebas de tooling de transformers: al publicarse con codigo de inferencia propio y pesos bf16, es un banco de pruebas para validar cargadores, conversores y pipelines alternativos (llama.cpp, vLLM) antes de escalar a modelos mayores.
- Baseline para comparativas de arquitectura: permite medir el impacto del modulo engram frente a un transformer equivalente sin memoria externa en tareas de modelado de lenguaje.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo principal en bf16 ocupa aproximadamente 2 GB (unos 1.000 millones de parametros). El modulo engram se mantiene en CPU (unos 350 millones de parametros, alrededor de 700 MB en bf16 o 1,4 GB en fp32).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM puede alojar el modelo principal en bf16; una RTX 3060, RTX 4060 o superior es suficiente. Para entrenamiento continuado se recomienda A100, H100 o GPUs de 24 GB o mas.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna con 4 GB o mas de VRAM.
- Opciones de despliegue: el codigo de inferencia publicado usa PyTorch, transformers (solo tokenizer), huggingface_hub y safetensors. No se documenta soporte directo para vLLM, llama.cpp, Ollama ni TGI; la model card advierte que el codigo de inferencia se depreciara en versiones futuras.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| Crowd-v1.6 | ~1.000 M | 2048 | GPL-3.0 | Preentrenamiento en curso |
| TinyLlama-1.1B | ~1.100 M | 2048 | Apache 2.0 | Entrenado y publicado |
| Qwen2.5-1.5B | ~1.500 M | 32.768 | Apache 2.0 | Entrenado y publicado |
| SmolLM2-1.7B | ~1.700 M | 8192 | Apache 2.0 | Entrenado y publicado |

La comparativa es orientativa: Crowd-v1.6 no es un modelo finalizado y no se han publicado benchmarks que permitan una comparacion de rendimiento directa con estas alternativas.

## Limitaciones y advertencias

- Modelo en estado de preentrenamiento parcial: no debe esperarse coherencia textual ni utilidad en produccion; la propia model card lo advierte.
- Inconsistencia de licencia: los metadatos y tags indican GPL-3.0, mientras que el cuerpo de la model card menciona MIT. Debe aclararse antes de cualquier uso comercial.
- Idioma declarado "ia" sin especificacion adicional; no hay evidencia de capacidades multilingues reales.
- Riesgo alto de alucinacion y de generacion incoherente por el estado incompleto del entrenamiento.
- Contexto limitado a 2048 tokens, inferior a los modelos contemporaneos de tamano similar.
- El codigo de inferencia publicado es de prueba y se depreciara en versiones futuras, lo que complica su integracion estable.
- El modulo engram introduce dependencia de CPU y de un formato de pesos especifico (engram_bf16.safetensors) que puede no ser compatible con tooling estandar.
- No se documentan sesgos, datos de alineacion ni evaluaciones de seguridad.

## Enlaces

- Hugging Face: https://huggingface.co/Vxtzq/Crowd-v1.6
- Repositorio GitHub: https://github.com/Vxtzq/CrowdGPT
- Sitio del proyecto: https://crowdgpt.net
- Dataset Ultra-FineWeb-L3: https://huggingface.co/datasets/openbmb/Ultra-FineWeb-L3
- Dataset FineWeb: https://huggingface.co/datasets/HuggingFaceFW/fineweb
- Dataset CrowdGPT: https://huggingface.co/datasets/Vxtzq/CrowdGPT
