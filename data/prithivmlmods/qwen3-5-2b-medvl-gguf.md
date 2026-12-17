# prithivMLmods/Qwen3.5-2B-MedVL-GGUF

## Resumen

Qwen3.5-2B-MedVL-GGUF es la distribucion en formato GGUF del modelo Qwen3.5-2B-MedVL, un modelo de 2.000 millones de parametros especializado en respuesta visual a preguntas (VQA) en el ambito medico. Fue desarrollado por OpenMed en marzo de 2026 como un ajuste fino (LoRA) del modelo base Qwen/Qwen3.5-2B sobre 200.000 registros sinteticos de VQA medica generados con el pipeline SynthVision. Esta version GGUF la publica el usuario prithivMLmods.

El modelo resuelve la tarea de responder preguntas sobre imagenes medicas (radiografias, patologia, etc.) con un tamano muy reducido, lo que permite desplegarlo en hardware de consumo. Su relevancia radica en que mejora la precision exact-match de su modelo base de 0,4972 a 0,5716 (+15,0 % relativo) en benchmarks medicos estandar, manteniendo una licencia Apache 2.0 permisiva.

La distribucion GGUF incluye cuantizaciones desde 3 bits hasta BF16, con archivos que van de 1,05 GB a 3,9 GB, e incorpora soporte de decodificacion especulativa mediante Multi-Token Prediction (MTP) integrado en los propios pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (base Qwen3.5-2B, con vision para VQA) |
| Parametros totales | 1.942.653.248 (~1,94 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16, Q3_K_S, Q3_K_M, Q3_K_L, IQ3_S, IQ3_M, Q4_0, Q4_1, Q4_K_S, Q4_K_M, Q4_K_XL, IQ4_XS, IQ4_NL, Q5_0, Q5_1, Q5_K_S, Q5_K_M, Q5_K_XL |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (tambien checkpoint BF16 de 4,43 GB en el modelo base) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B y se ajusta mediante LoRA con rango 64 y alpha 64 sobre todas las proyecciones de atencion y MLP (`q_proj`, `v_proj`, `k_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`). El entrenamiento se realizo durante 350 pasos, aproximadamente una hora en 4 GPU NVIDIA A100 de 80 GB, sobre 200.000 registros de VQA medica sintetica con validacion cruzada, generados por el pipeline open source SynthVision usando Qwen3.5-397B-A17B y Kimi K2.5.

La innovacion tecnica destacada de esta version GGUF es el soporte de Multi-Token Prediction (MTP) para decodificacion especulativa. En lugar de requerir un modelo borrador separado, los archivos MTP GGUF incluyen cabeceras de salida adicionales dentro de la arquitectura principal que predicen varios tokens futuros en una sola pasada, acelerando la inferencia local. El ajuste fino se aplico sobre el modelo multimodal base, por lo que conserva la capacidad de procesar imagenes para responder preguntas.

## Capacidades

- Respuesta visual a preguntas (VQA) en el dominio medico: interpretacion de imagenes clinicas y respuesta textual.
- Generacion de texto conversacional en ingles.
- Razonamiento sobre contenido visual con contexto de multiples turnos (pipeline conversacional).
- Soporte de decodificacion especulativa mediante MTP integrado (aceleracion de inferencia local).
- Capacidades multilingues limitadas al ingles segun los metadatos.
- Compatibilidad con `Transformers` (>=5.3.0), `vLLM`, `SGLang` y el ecosistema `llama.cpp` (`llama-cli`).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Asistencia en triaje de imagenes medicas: el modelo puede responder preguntas sobre radiografias o imagenes de patologia en un entorno de apoyo a la decision, gracias a su ajuste especifico en VQA medica y su tamano reducido que permite despliegue local.
- Educacion medica interactiva: integrado en una aplicacion de estudio, responde preguntas de estudiantes sobre imagenes clinicas de referencia, aprovechando el pipeline conversacional y el contexto multi-turno.
- Preprocesamiento de informes clinicos: en un pipeline de documentacion, el modelo genera descripciones preliminares de imagenes que luego revisa un profesional, reduciendo el tiempo de redaccion.
- Despliegue en entornos con recursos limitados: al caber en GPU de consumo con cuantizaciones de 4 bits (1,24-1,53 GB), es adecuado para clinicas o laboratorios sin infraestructura de servidor dedicada.
- Prototipado rapido de aplicaciones VQA: los archivos GGUF permiten ejecutar el modelo con `llama.cpp` en portatiles para validar ideas antes de escalar a modelos mayores.
- Filtrado y clasificacion de imagenes medicas en lotes: el modelo puede responder preguntas estandarizadas sobre conjuntos de imagenes para etiquetado asistido, con la ventaja de la decodificacion especulativa MTP para acelerar el throughput.
- Integracion en pipelines de investigacion reproducibles: al estar bajo Apache 2.0 y en formato GGUF, se puede versionar y distribuir sin restricciones comerciales.

## Benchmarks y rendimiento

Resultados de precision exact-match publicados en la model card, comparando el modelo ajustado con su base Qwen3.5-2B:

| Benchmark | Qwen3.5-2B (base) | Qwen3.5-2B-MedVL | Mejora relativa |
|---|---|---|---|
| Media estandar de benchmarks medicos | 0,4972 | 0,5716 | +15,0 % |
| SLAKE | No disponible | 0,6880 | +22,5 % |
| PathVQA | No disponible | 0,4748 | +24,2 % |
| VQA-RAD | No disponible | 0,5521 | +0,8 % |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,1-1,5 GB con cuantizaciones de 3-4 bits; 1,4-1,7 GB con 5 bits; 3,9 GB con BF16 (mas overhead de contexto y vision).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para cuantizaciones de 4 bits; NVIDIA A100/H100 para BF16 y mayor throughput; RTX 4090, RTX 3090 o RTX 4070 sobradas para cuantizaciones de 4-5 bits.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna con 4-8 GB de VRAM (RTX 3060, RTX 4060, etc.).
- Opciones de despliegue: `llama.cpp` (`llama-cli`), Ollama, vLLM, SGLang, `Transformers` (>=5.3.0, sin `flash-linear-attention` en Python 3.10), text-generation-inference.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; la decodificacion especulativa MTP deberia reducir la latencia frente a la generacion autoregresiva estandar.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento VQA medico | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen3.5-2B-MedVL-GGUF (este) | ~1,94 B | No disponible | 0,5716 media; SLAKE 0,6880 | Apache 2.0 | GGUF |
| Qwen3.5-2B (base) | ~1,94 B | No disponible | 0,4972 media | Apache 2.0 | Safetensors |
| Qwen3.5-397B-A17B | 397 B (17 B activos) | No disponible | Usado como generador de datos SynthVision | No disponible | No disponible |
| Kimi K2.5 | No disponible | No disponible | Usado como generador de datos SynthVision | No disponible | No disponible |

No se dispone de datos de benchmarks de modelos comparables de la misma categoria (VQA medica de ~2 B) en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al entrenarse sobre datos sinteticos generados por modelos, puede heredar sesgos de estos.
- Riesgo de alucinacion: presente como en cualquier modelo generativo; en dominio medico es critico y requiere supervision humana.
- Limitaciones de contexto o idioma: solo ingles; la longitud de contexto no esta documentada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el dominio medico puede estar sujeto a regulaciones adicionales (dispositivos medicos, privacidad de datos).
- Caveat para produccion: el modelo es un ajuste LoRA de solo 350 pasos sobre datos sinteticos; no sustituye a un profesional sanitario ni debe usarse para diagnostico autonomo. Verificar la calidad de las cuantizaciones de 3 bits antes de desplegar en entornos sensibles.
- La model card no documenta el proceso de cuantizacion (por ejemplo, calibracion imatrix) ni la perdida de calidad asociada a cada nivel de cuantizacion.

## Enlaces

- Hugging Face: https://huggingface.co/prithivMLmods/Qwen3.5-2B-MedVL-GGUF
- Modelo base: https://huggingface.co/OpenMed/Qwen3.5-2B-MedVL
- Modelo Qwen3.5-2B: https://huggingface.co/Qwen/Qwen3.5-2B
- Archivo BF16 GGUF: https://huggingface.co/prithivMLmods/Qwen3.5-2B-MedVL-GGUF/blob/main/Qwen3.5-2B-MedVL.BF16.gguf
- Pipeline SynthVision: no disponible como enlace en la informacion proporcionada
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada
