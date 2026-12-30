# Xylolabs/Ling-3.0-tiny-MLX-6bit

## Resumen

Ling-3.0-tiny-MLX-6bit es una cuantizacion en 6 bits del modelo inclusionAI/Ling-3.0-tiny, publicada por Xylolabs en formato MLX para su ejecucion en Apple Silicon mediante `mlx-lm`. El modelo base es un MoE hibrido de razonamiento con 7,9B de parametros totales y 1,3B activos por token, disenado para despliegue local y en dispositivos de borde.

La relevancia de esta ficha concreta es practica: ofrece pesos de 6,607 GB (frente a los 8,868 GB de la variante 8-bit y los 5,521 GB de la 4-bit) con una perdida de fidelidad medida frente a BF16 (KL de 0,0168 en WikiText-2 y 94,14% de coincidencia top-1), lo que lo convierte en un punto intermedio de la curva tamano/precision para MacBook y Mac mini.

El modelo base combina atencion lineal KDA y MLA en proporcion 3:1, con un FFN MoE de 128 expertos enrutados (8 activos por token) mas 1 experto compartido, y soporta modo de razonamiento configurable por peticion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida KDA + MLA (bailing_hybrid), MoE disperso, 3:1 KDA:MLA por bloque de 4 capas |
| Parametros totales | 7,9B (modelo base) |
| Parametros activos | 1,3B por token |
| Longitud de contexto | no disponible (la model card menciona validacion con 8K de contexto) |
| Tipos de cuantizacion | 6-bit (este repo); variantes 4-bit y 8-bit publicadas por el mismo autor; el modelo base ofrece BF16, FP8 e INT4 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | MLX (safetensors, custom_code) |
| Tamano del repositorio | 6,6 GB |
| Expertos | 128 enrutados, 8 activos por token + 1 compartido |
| Libreria | mlx-lm |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura hibrida lineal que alterna 3 capas de Kimi Delta Attention y 1 capa de Multi-Head Latent Attention por cada bloque de 4 capas, disenada para reducir el coste de modelar contextos largos. El FFN es un MoE disperso de 128 expertos enrutados, con 8 activos por token y un experto compartido adicional, lo que permite 7,9B de capacidad con solo 1,3B de computo por token. Incluye un modo de razonamiento hibrido activable por peticion mediante el parametro `enable_thinking`.

En cuanto a datos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO), la informacion disponible no los detalla. Esta cuantizacion concreta de Xylolabs aplica un mapa de precision mixto: `embed_q` y `unembed_out` de las capas 3, 7, 11, 15, 19 y 23, junto con norms y convoluciones, se conservan en BF16 o FP32 sin perdida; `lm_head`, las capas `.mlp.*` de la capa 0, el resto de proyecciones de atencion y los expertos compartidos se cuantizan a 8 bits afines con `group_size=64`; y `word_embeddings` junto con las 23x128 capas `switch_mlp` (gate, up, down) se cuantizan a 6 bits afines con `group_size=64`.

## Capacidades

- Generacion de texto y conversacion multi-turno.
- Razonamiento hibrido: respuestas rapidas y razonamiento multi-paso en el mismo modelo, con modo de pensamiento configurable por peticion (`enable_thinking`).
- Codigo y tareas de ingenieria de software.
- Razonamiento matematico y cientifico.
- Seguimiento de instrucciones.
- Capacidades agenticas: tareas de agente generales y flujos multi-paso.
- Capacidades multilingues: no disponibles en la informacion.

## Casos de uso

- Asistente de codigo local: integrar el modelo en un flujo con `mlx-lm` en un MacBook para autocompletado, refactorizacion y explicacion de codigo sin enviar datos a la nube, aprovechando que solo activa 1,3B parametros por token.
- Agentes multi-paso en dispositivo de borde: ejecutar tareas de agente sobre DGX Spark o Mac mini con un pico de memoria de unos 8,34 GiB a 8K de contexto, sin GPU de datacenter.
- Razonamiento hibrido con control de coste: usar `enable_thinking` desactivado para consultas rutinarias de baja latencia y activado para problemas matematicos o cientificos complejos.
- Analisis de documentos largos: emplear la mezcla 3:1 de KDA y MLA para procesar contextos largos de forma mas eficiente en recursos que una atencion cuadratica pura.
- Prototipado de investigacion en Apple Silicon: evaluar el comportamiento cuantizado frente a BF16 con las metricas KL y top-1 publicadas en el repo antes de elegir una variante de precision.
- Despliegue conversacional de bajo consumo: servicio de chat en Mac mini o MacBook con pesos de 6,607 GB y throughput declarado de 86-90 tokens/s en M4 Pro (con FP8 del modelo base).

## Benchmarks y rendimiento

Metricas de fidelidad de cuantizacion frente a BF16 en `mlx-lm` 0.32.2 (WikiText-2 80x512, chat 37x512, prosa reservada 40x512):

| Variante | Tamano (GB) | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Prosa KL | Top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| MLX 6-bit (este repo) | 6,607 | 0,016817 | 94,14% | 0,008599 | 96,29% | 0,012662 | 94,72% |
| MLX 8-bit | 8,868 | 0,011073 | 95,44% | 0,005724 | 96,97% | 0,008039 | 95,87% |
| MLX 4-bit | 5,521 | 0,061203 | 89,65% | 0,027711 | 93,25% | 0,038613 | 90,60% |

La card menciona que, con FP8, el modelo base alcanza unos 100-105 tokens/s en DGX Spark y 86-90 tokens/s en un M4 Pro MacBook, con aproximadamente 8,34 GiB de memoria pico a 8K de contexto. No se publican resultados de MMLU, HumanEval ni GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada: los pesos 6-bit ocupan 6,607 GB; el modelo base declara unos 8,34 GiB de pico a 8K de contexto con FP8, por lo que conviene reservar margen adicional para KV cache y prompt.
- GPU/Macs recomendados: validado en NVIDIA DGX Spark, Apple Silicon MacBook y Mac mini. Esta variante MLX esta pensada especificamente para Apple Silicon.
- Cabe en GPU consumer y en equipos Apple Silicon con al menos 16 GB de memoria unificada (no disponible la cifra exacta validada por el autor para esta cuantizacion).
- Despliegue: `mlx-lm` (el repo es de libreria MLX); el modelo base ofrece BF16, FP8 e INT4 para otros motores.
- Latencia y throughput: 86-90 tokens/s en M4 Pro y 100-105 tokens/s en DGX Spark reportados para FP8 del base; para esta cuantizacion MLX 6-bit no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Ling-3.0-tiny-MLX-6bit (este) | 7,9B / 1,3B | no disponible | MIT | MLX 6-bit | 6,607 GB, 94,14% top-1 en WikiText-2 vs BF16 |
| Ling-3.0-tiny-MLX-8bit | 7,9B / 1,3B | no disponible | MIT | MLX 8-bit | 8,868 GB, 95,44% top-1, mayor fidelidad |
| Ling-3.0-tiny-MLX-4bit | 7,9B / 1,3B | no disponible | MIT | MLX 4-bit | 5,521 GB, 89,65% top-1, menor huella |
| inclusionAI/Ling-3.0-tiny | 7,9B / 1,3B | no disponible | MIT | BF16 / FP8 / INT4 | Modelo base sin cuantizar |

No hay en la informacion disponible comparativas con modelos de otros fabricantes de la misma categoria.

## Limitaciones y advertencias

- Los resultados publicados son de fidelidad de cuantizacion (KL y top-1 frente a BF16), no de calidad de tarea; no hay MMLU, HumanEval ni GSM8K que permitan juzgar el rendimiento absoluto.
- El repo esta etiquetado con `custom_code` y requiere `mlx-lm`; no es portable directamente a vLLM, TGI o llama.cpp sin conversion.
- El modelo base hereda los sesgos de su dataset de entrenamiento, cuya composicion no se detalla; riesgo de alucinacion en tareas de razonamiento y codigo no cuantificado en la informacion.
- Idiomas soportados no disponibles: no se puede asumir calidad uniforme en castellano u otros idiomas.
- Licencia MIT sin restricciones comerciales declaradas, pero conviene verificar el aviso de licencia del modelo base inclusionAI/Ling-3.0-tiny antes de uso en produccion.
- La cuantizacion 6-bit reduce la fidelidad respecto a 8-bit (top-1 94,14% frente a 95,44% en WikiText-2); en tareas sensibles a precision puede degradar el rendimiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Ling-3.0-tiny-MLX-6bit
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.0-tiny
- Variante 8-bit: https://huggingface.co/Xylolabs/Ling-3.0-tiny-MLX-8bit
- Variante 4-bit: https://huggingface.co/Xylolabs/Ling-3.0-tiny-MLX-4bit
- Guia Model Zoo: https://modelzoo.xylolabs.com/m/ling-3.0-tiny-mlx-6bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Organizacion inclusionAI en Hugging Face: https://huggingface.co/inclusionAI
- Organizacion inclusionAI en ModelScope: https://modelscope.cn/organization/inclusionAI
- Modelo en OpenRouter: https://openrouter.ai/inclusionai/ling-3.0-tiny:free
