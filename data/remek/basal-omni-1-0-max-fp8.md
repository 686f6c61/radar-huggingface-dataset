# Remek/basal-omni-1.0-max-FP8

## Resumen

basal-omni-1.0-max-FP8 es un checkpoint cuantizado en FP8 del modelo basal-omni-1.0-max, un modelo de 12B parametros construido sobre Gemma 4 12B y desarrollado por Remek (rkinas). No es un modelo generativo de proposito general al uso: esta disenado como una capa de decision tipada que recibe un estado textual y un conjunto de opciones (hasta 255) y devuelve una eleccion calibrada, con distintos modos como `choice`, `noul`, `score`, `multi`, `act` y `tool`. Se sirve a traves del motor propietario basal-serve sobre vLLM.

La relevancia de esta version FP8 es practica: reduce los pesos de 24 GB a 14 GB y mejora el rendimiento (8,7 decisiones/s frente a 5,6 del bf16 en una RTX PRO 6000), manteniendo la precision dentro de margenes verificados contra el modelo bf16 original. El autor publica una puerta de calidad ("port gate") con metricas de acuerdo, exactitud y ECE que el checkpoint supera.

Es un modelo experimental, solo texto en este formato, con soporte para polaco e ingles, licencia Apache 2.0 y un pipeline declarado de text-generation aunque su uso real sea clasificacion y toma de decisiones calibrada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 4 unified, `gemma4_unified`), con capas lineales cuantizadas en FP8 |
| Parametros totales | 11.959.730.176 (~12B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 16.384 tokens configurados en el ejemplo de despliegue (`--max-len 16384`) |
| Tipos de cuantizacion | FP8 E4M3 (pesos y activaciones) con escalas estaticas por tensor; capas 0, 1, 46, 47, embeddings, output head y encoders de imagen/audio en bf16 |
| Idiomas soportados | pl, en |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (ModelOpt FP8, leido nativamente por vLLM) + `hf_quant_config.json` |

## Arquitectura y entrenamiento

El modelo base es basal-omni-1.0-max, construido sobre Gemma 4 12B con una arquitectura `gemma4_unified` que integra capacidades de texto, imagen y audio en el modelo bf16 original. Esta version FP8 conserva la estructura del transformer pero cuantiza 301 de las capas lineales del modelo de lenguaje a FP8 (E4M3) con escalas estaticas por tensor, dejando en bf16 las capas decoder 0, 1, 46 y 47, los embeddings, la cabeza de salida y los encoders de imagen y audio. La cuantizacion se realizo con NVIDIA ModelOpt 0.47, calibrada sobre 2.048 prompts de decision en polaco e ingles en el formato de prompt del modelo.

El entrenamiento original del modelo base no se detalla en la informacion disponible (numero de tokens, composicion del dataset, uso de RLHF/DPO). La innovacion tecnica destacable de esta version es el proceso de calibracion de la capa de decision: el archivo `CALIBRATION.vllm.json` contiene temperaturas por tipo y umbrales certificados para 1% y 5% de error, ajustados sobre las propias lecturas de vLLM de este checkpoint, con un unico orden de opciones. El autor ofrece `basal-calibrate` para reajustar la calibracion sobre datos etiquetados propios.

## Capacidades

- Toma de decisiones tipada sobre un conjunto de opciones (hasta 255), con modos `choice`, `noul`, `score`, `multi`, `act` y `tool`.
- Clasificacion calibrada con umbrales de error configurables (1% y 5%), lo que permite automatizar decisiones con garantia estadistica.
- Puntuacion (`score`) de opciones, util para ranking y seleccion.
- Soporte de tool calling mediante el modo `tool`.
- Razonamiento multi-paso a traves del modo `act` y estados de hasta 10.000 tokens.
- Capacidades multilingues limitadas a polaco e ingles.
- En esta version FP8, solo texto: las entradas de imagen y audio (`media`) requieren el modelo bf16 con `--mode eager --media on`.
- Modo de decision repetible mediante `VLLM_BATCH_INVARIANT=1`.

## Casos de uso

- Enrutamiento de tickets de soporte: dado el texto de una incidencia, el modelo elige entre categorias predefinidas (facturacion, tecnico, cuenta, etc.) con umbrales calibrados que permiten derivar automaticamente el 45,4% de los casos a 1% de error y el 82,5% a 5%, reduciendo la intervencion manual.
- Clasificacion de documentos en pipelines de ingestion: uso del modo `choice` sobre estados de hasta 16.384 tokens para asignar tipos documentales o etiquetas fiscales en flujos de back office en polaco e ingles.
- Moderacion y triaje de contenido: seleccion entre niveles de riesgo con calibracion que permite fijar la tasa de falsos positivos y derivar solo los casos dudosos a revision humana.
- Agentes con function calling: el modo `tool` permite seleccionar la herramienta adecuada entre un catalogo amplio y el modo `act` encadenar decisiones intermedias en flujos multi-paso.
- Seleccion de respuestas en sistemas RAG: el modo `score` puntua candidatos generados por otro modelo y elige el mas adecuado, con la ventaja de que la calibracion permite descartar respuestas de baja confianza.
- Automatizacion de encuestas y formularios: dado un estado con las respuestas previas, el modelo elige la siguiente pregunta o la opcion mas probable, con throughput de 8,7 decisiones/s y latencia p50 de 118 ms en una RTX PRO 6000.
- Verificacion de cumplimiento normativo: clasificacion binaria o multietiqueta de contratos y comunicaciones con umbrales certificados para auditoria.

## Benchmarks y rendimiento

Resultados del checkpoint FP8 medidos contra el modelo bf16 sobre el conjunto dev v2 (10.606 decisiones), en una RTX PRO 6000 96 GB (Blackwell):

| Metrica | FP8 | bf16 | Diferencia | Umbral (gate) |
|---|---|---|---|---|
| Acuerdo en 2-10 opciones | 0,9688 | 1,0 (referencia) | - | >= 0,9552 |
| Acuerdo con margen bf16 >= 0,2 | 0,9893 | 1,0 (referencia) | - | >= 0,9893 |
| Exactitud (2-10 opciones) | 0,8555 | 0,8589 | -0,34 pt | dentro de 1 pt |
| ECE (2-10 opciones) | 0,0182 | 0,0192 | -0,001 | <= +0,01 |
| Acuerdo global (hasta 255 opciones) | 96,0% | 1,0 (referencia) | - | - |
| Exactitud global | 0,8159 | 0,8195 | -0,36 pt | - |
| Automatizacion a 1% error | 45,4% | 47,2% | -1,8 pt | - |
| Automatizacion a 5% error | 82,5% | 83,0% | -0,5 pt | - |
| Repetibilidad (2.000 decisiones, 1 vs 8 en vuelo) | 96,9% | - | - | - |

El benchmark Werdykt v1 (0,823) y los conjuntos en polaco e ingles estan publicados para el modelo base basal-omni-1.0-max, no para este port FP8.

Rendimiento en una RTX PRO 6000 96 GB, 16 peticiones en vuelo:

| Servido como | Una pregunta sobre estado de ~1.500 tokens | 5 preguntas sobre estado de 3.000-10.000 tokens |
|---|---|---|
| Este checkpoint FP8, `--mode vllm` | 8,7 decisiones/s, p50/p95 118/177 ms | 4,8 preguntas/s, 1,07/2,05 s por peticion |
| bf16, `--mode vllm` | 5,6 decisiones/s, 176/263 ms | 3,4 preguntas/s, 1,51/2,92 s por peticion |

## Requisitos de hardware

- VRAM para inferencia: 14 GB de pesos en FP8; con `--gpu-memory 0.9` en una RTX PRO 6000 de 96 GB, vLLM reserva 211.329 tokens de cache de estado (frente a 182.836 en bf16).
- GPU recomendadas: RTX PRO 6000 96 GB (verificada), A100, H100, H200 y Blackwell; FP8 requiere sm89 o superior (Ada, Hopper, Blackwell).
- En GPU de consumo: cabe en tarjetas Ada o superiores con al menos 24 GB de VRAM (RTX 4090, RTX 5090), aunque el autor solo ha verificado en RTX PRO 6000.
- Despliegue: basal-serve sobre vLLM 0.31.0 (build PyPI con CUDA 13, driver NVIDIA 580 o superior); instalacion via `uv pip install vllm==0.31.0 "basal @ https://github.com/rkinas/basal/archive/refs/tags/v2.8.1.tar.gz"`.
- Latencia y throughput: ver tabla de rendimiento; activar `VLLM_BATCH_INVARIANT=1` reduce aproximadamente un 23% las decisiones por segundo a cambio de repetibilidad exacta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| basal-omni-1.0-max-FP8 | ~12B | 16.384 | Decision tipada calibrada, FP8 | Apache 2.0 | Hugging Face, motor basal |
| basal-omni-1.0-max (bf16) | ~12B | 16.384 | Decision tipada calibrada, multimodal (texto, imagen, audio) | Apache 2.0 | Hugging Face, motor basal |
| Gemma 4 12B | 12B | no disponible | LLM generativo de proposito general | Gemma license | Hugging Face |

La comparacion con modelos de clasificacion genericos (BERT, DeBERTa) no esta disponible en la informacion proporcionada, y el autor no publica comparativas directas con otros modelos de decision.

## Limitaciones y advertencias

- Modelo experimental: el autor lo etiqueta explicitamente como tal y su uso en produccion requiere validacion propia.
- Solo texto en esta version: las entradas de imagen y audio requieren el modelo bf16 con `--mode eager --media on`.
- Calibracion ajustada para un unico orden de opciones (el predeterminado); cambiar el orden invalida los umbrales certificados.
- Repetibilidad no garantizada en `--mode vllm` sin `VLLM_BATCH_INVARIANT=1`: una decision cercana a un empate puede cambiar entre ejecuciones segun la carga y la cache de prefijos.
- El acuerdo con bf16 cae al 56% en decisiones con margen inferior a 0,05, por lo que las decisiones muy ajustadas son fragiles.
- Idiomas limitados a polaco e ingles; el rendimiento en castellano no esta documentado.
- Riesgo de alucinacion y sesgos del modelo base no cuantificado en la informacion disponible.
- Requiere el motor propietario basal-serve y vLLM 0.31.0 con CUDA 13 y driver 580 o superior, lo que limita el despliegue en entornos con versiones antiguas.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Gemma 4 puede imponer condiciones adicionales que no se detallan en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Remek/basal-omni-1.0-max-FP8
- Modelo base: https://huggingface.co/Remek/basal-omni-1.0-max
- Repositorio del motor: https://github.com/rkinas/basal
- Sitio web: https://basal.si5.pl/
