# Xylolabs/ETA0-27B-NVFP4

## Resumen

ETA0-27B-NVFP4 es la version cuantizada en NVFP4 de OpenMOSS-Team/ETA0-27B, un modelo multimodal de tipo image-text-to-text construido sobre la arquitectura qwen3_5 y empaquetado con `compressed-tensors`. La cuantizacion la ha realizado Xylolabs aplicando GPTQ/OBS en las 64 capas del decoder, manteniendo en BF16 los embeddings, el `lm_head`, las proyecciones `linear_attn.in_proj_a/b`, las normalizaciones y el codificador de vision (`model.visual.*`). El resultado ocupa 19,74 GB y esta pensado para servirse en vLLM con cuantizacion `compressed-tensors`.

El modelo base cuenta con aproximadamente 27.000 millones de parametros (segun el nombre del checkpoint) y su publicacion original se asocio a la familia ETA0 de OpenMOSS, orientada a conversacion multimodal de contexto medio. La relevancia de esta ficha radica en que reduce el peso de un modelo multimodal de 27B a menos de 20 GB, permitiendo su despliegue en una unica GPU de 32 GB (como una NVIDIA DGX Spark) y manteniendo una calidad medida contra BF16 con una divergencia KL media de 0,0335 (W4A16) y un 93,92 % de coincidencia top-1.

El modelo se distribuye bajo licencia Apache-2.0, lo que facilita su uso comercial y su integracion en pipelines de produccion. Su perfil encaja con casos de atencion al cliente multimodal, analisis de imagenes con generacion de texto y agentes que requieren contexto largo (hasta 32.768 tokens segun la configuracion mostrada).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal qwen3_5 (image-text-to-text) con modulos de atencion linear (`linear_attn.in_proj_a/b`) |
| Parametros totales | ~27B (segun nombre del checkpoint; dato de parametros no verificado) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | 32.768 tokens (configuracion de ejemplo en vLLM) |
| Tipos de cuantizacion | NVFP4 W4A16 y NVFP4 W4A4 (`compressed-tensors`, `nvfp4-pack-quantized`); pesos en 8-bit segun tags |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repo de 19,8 GB; pesos de 19,74 GB) |

## Arquitectura y entrenamiento

La arquitectura corresponde a la familia qwen3_5 en su variante multimodal: un decoder de 64 capas (segun la descripcion de la cuantizacion) al que se anade un codificador de vision (`model.visual.*`) encargado de proyectar imagenes hacia el espacio de embeddings del transformer. Los tensores `linear_attn.in_proj_a` y `linear_attn.in_proj_b` indican la presencia de capas de atencion linear hibridas, tipicas de las variantes qwen3_5 con eficiencia en contexto largo. La cuantizacion se aplico con GPTQ basado en OBS (Optimal Brain Surgeon) sobre las 64 capas del decoder, manteniendo en BF16 las piezas sensibles: embeddings, `lm_head`, proyecciones de atencion linear, normalizaciones y el codificador de vision.

No hay informacion disponible sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplico RLHF o DPO en el modelo base. Tampoco se detallan innovaciones de entrenamiento especificas en la informacion proporcionada. Los detalles de entrenamiento del modelo original deben consultarse en la model card de OpenMOSS-Team/ETA0-27B.

## Capacidades

- Generacion de texto a partir de imagenes (pipeline `image-text-to-text`).
- Razonamiento conversacional de multiples turnos con ventana de hasta 32.768 tokens.
- Codificacion de imagenes mediante codificador de vision integrado en BF16.
- Soporte de cuantizacion NVFP4 compatible con vLLM (`compressed-tensors`).
- Despliegue compatible con endpoints mediante el tag `endpoints_compatible`.
- Capacidades multilingues: no disponible.
- Tool calling / function calling: no disponible.
- Modo thinking o etiquetas think: no disponible.
- Capacidades de audio: no disponible.

## Casos de uso

- Atencion al cliente multimodal: el modelo puede gestionar conversaciones en las que el usuario adjunta capturas, fotos de producto o documentos escaneados, con una ventana de 32.768 tokens que permite mantener historial extenso y contexto de la empresa.
- Analisis de imagenes en soporte tecnico: dado un codificador de vision integrado, se puede alimentar al modelo con fotografias de errores o equipos para generar diagnosticos textuales y pasos de resolucion.
- Agentes conversacionales con contexto largo: la ventana de 32K y los modulos de atencion linear permiten mantener hilos de conversacion extensos sin truncado agresivo.
- Despliegue en GPU unica de 32 GB: al ocupar 19,7 GB de pesos mas 2,1 GB de cache para 32K de contexto, es adecuado para entornos con una DGX Spark o una GPU de 32 GB dedicada.
- Evaluacion comparativa de cuantizacion: el modelo sirve como referencia para medir la perdida de calidad (KL 0,0335 y top-1 93,92 % frente a BF16) al adoptar NVFP4 en modelos multimodales de 27B.
- Generacion de descripciones y alt-text: para catalogos de producto o pipelines de accesibilidad donde se necesita convertir imagenes en texto descriptivo con calidad controlada.
- Extraccion de informacion de documentos visuales: combinando vision y generacion de texto se pueden extraer campos estructurados de facturas o formularios.
- Prototipado rapido en vLLM: el comando de arranque documentado permite levantar el endpoint con una sola linea, ideal para demos y pruebas internas.

## Benchmarks y rendimiento

La model card del cuantizador publica metricas de fidelidad frente a BF16 (no benchmarks academicos tipo MMLU o HumanEval). Se muestran a continuacion tal cual se documentan.

Fidelidad por ventanas de 512 tokens (80 de WikiText-2, 39 de chat, 40 held-out):

| Cuantizacion | Tamano | WikiText-2 KL | Chat KL | Held-out KL | Mean KL | Top-1 |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4 (W4A16) | 19,74 GB | 0,01782 | 0,05266 | 0,03015 | 0,03354 | 93,92 % |
| Xylolabs NVFP4 (W4A4) | 19,74 GB | 0,04713 | 0,08973 | 0,06766 | 0,06817 | 90,42 % |

Perplejidad servido en vLLM sobre NVIDIA DGX Spark:

| Configuracion | Cuantizacion de pesos y activaciones | WikiText-2 perplexity | Held-out perplexity |
|---|---|---:|---:|
| Xylolabs NVFP4 | pesos y activaciones | 10,3 | 12,8 |
| BF16 | - | 10,0 | 12,5 |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 19,7 GB para pesos mas 2,1 GB de cache para 32K de contexto; contando los buffers de vLLM, la model card recomienda planificar 32 GB de GPU.
- GPU recomendadas: NVIDIA DGX Spark (probada segun la model card); cualquier GPU con 32 GB o mas (A100 40GB, H100, L40S, RTX 5090 32GB) en principio seria suficiente, aunque solo DGX Spark se cita como verificada.
- Consumer GPU: cabe previsiblemente en GPUs con 32 GB (por ejemplo, RTX 5090) segun el calculo de la model card; no se documentan pruebas en GPUs de 24 GB (RTX 4090) y probablemente no entren con un contexto de 32K.
- Despliegue: vLLM (0.35.0rc1.dev1031o superior) con `--quantization compressed-tensors`; la model card muestra el comando `vllm serve Xylolabs/ETA0-27B-NVFP4 --quantization compressed-tensors --max-model-len 32768 --gpu-memory-utilization 0.8`.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

No se han facilitado datos de comparativas con modelos de la misma categoria. Se comparan a continuacion las variantes de cuantizacion del propio modelo, que son las unicas con numeros disponibles.

| Modelo | Parametros | Contexto | Calidad frente a BF16 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ETA0-27B-NVFP4 (W4A16) | ~27B | 32.768 | Mean KL 0,0335 / Top-1 93,92 % | Apache-2.0 | Hugging Face |
| ETA0-27B-NVFP4 (W4A4) | ~27B | 32.768 | Mean KL 0,0682 / Top-1 90,42 % | Apache-2.0 | Hugging Face |
| OpenMOSS-Team/ETA0-27B (BF16) | ~27B | no disponible | Referencia | Apache-2.0 | Hugging Face |

Comparativa con modelos externos de categoria similar: no disponible.

## Limitaciones y advertencias

- La model card indica que el recuento de parametros no esta verificado; el tamano de ~27B proviene del nombre del checkpoint, no de un conteo validado.
- La cuantizacion NVFP4 introduce una perdida de calidad frente a BF16 medida en KL (0,0335 en W4A16 y 0,0682 en W4A4) y un descenso de la coincidencia top-1 de aproximadamente el 6 % y el 10 % respectivamente.
- Los idiomas soportados no estan documentados; no se puede asumir cobertura multilingue sin verificar.
- No hay informacion disponible sobre sesgos conocidos, tasas de alucinacion ni rendimiento en tareas de codigo o matematicas.
- El codificador de vision permanece en BF16, por lo que el modelo consume memoria mixta y no es puramente 4 bits.
- La model card documenta una actualizacion el 2026-12-23 en la que se reemplazaron los dos shards de pesos y se unificaron escalas en capas que vLLM fusiona; descargar versiones antiguas puede producir inconsistencias.
- Requiere vLLM reciente (documentado en 0.35.0rc1.dev1031); versiones anteriores pueden no soportar `compressed-tensors` NVFP4.
- El despliegue en una unica GPU de 32 GB deja poco margen para contextos superiores a 32K o para batching agresivo.
- La licencia Apache-2.0 permite uso comercial, pero conviene revisar el archivo NOTICE del repositorio para cumplir las atribuciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/ETA0-27B-NVFP4
- Modelo base: https://huggingface.co/OpenMOSS-Team/ETA0-27B
- Guia de despliegue del autor: https://modelzoo.xylolabs.com/m/eta0-27b-nvfp4/
- Repositorio de vLLM: https://github.com/vllm-project/vllm
- Repositorio del proyecto de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Detalles adicionales de cuantizacion: https://huggingface.co/Xylolabs/ETA0-27B-NVFP4/blob/main/BENCHMARKS.md
- Grafica de KL por tamano: https://huggingface.co/Xylolabs/ETA0-27B-NVFP4/resolve/main/accuracy-mean-kl-dark.png
- Grafica de top-1 por tamano: https://huggingface.co/Xylolabs/ETA0-27B-NVFP4/resolve/main/accuracy-top1-dark.png
