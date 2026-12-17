# TraitorYomi/DiT-Reward-SD35-Medium

## Resumen

DiT-Reward SD3.5-Medium es un modelo de recompensa (reward model) para puntuar pares imagen-texto, desarrollado por TraitorYomi y presentado como la publicacion oficial de DiT-Reward (ICLR 2027). No es un pipeline de generacion de imagenes: recibe una imagen y un prompt de texto y devuelve una puntuacion escalar que indica la preferencia predicha por el modelo. Las puntuaciones solo son comparables dentro de este mismo modelo, no entre distintos reward models.

El modelo se construye sobre el backbone de difusion stabilityai/stable-diffusion-3.5-medium, del que reutiliza el transformer de difusion (DiT) congelado y los codificadores de texto CLIP-L, CLIP-G y T5, anadiendo una cabeza MLP de recompensa. Los pesos completos del repositorio suman 2.558.465.892 parametros (aproximadamente 2,56 mil millones) y ocupan 5,1 GB en formato safetensors. La extraccion de caracteristicas se realiza en los bloques 11, 17 y 23 del transformer, con un coeficiente de ruido de flow-matching fijado en 0,005.

Su relevancia radica en que proporciona un scorer reproducible y auditable para evaluar la alineacion imagen-texto en flujos de generacion, filtrado de datasets o entrenamiento con RLHF/DPO sobre modelos de difusion, con verificacion de hashes SHA-256 y sin estados de optimizador ni credenciales en el release.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Transformer (DiT) de SD3.5-Medium con cabeza MLP de recompensa (pooled features concatenadas → 1024 → 256 → 1, GELU) |
| Parametros totales | 2.558.465.892 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (depende de los codificadores de texto CLIP-L, CLIP-G y T5 del backbone) |
| Tipos de cuantizacion | no disponible (pesos en safetensors sin recodificacion de tensores) |
| Idiomas soportados | ingles (en) |
| Licencia | Stability AI Community License (etiquetada como "other"); el codigo Python tiene licencia MIT separada |
| Formato de pesos | safetensors (sharded, sin recodificacion de tensores; dtypes y shapes originales) |

## Arquitectura y entrenamiento

El modelo reutiliza el transformer de difusion de Stable Diffusion 3.5 Medium como extractor de caracteristicas congelado. Las caracteristicas se capturan mediante hooks en los bloques zero-indexados [11, 17, 23], se agrupan (pooling) y normalizan, y se concatenan para alimentar una MLP de recompensa con capas 1024 → 256 → 1, activacion GELU y dropout en entrenamiento. El proceso conserva la muestreo posterior del VAE, el ruido de flow-matching (coeficiente 0,005) y la codificacion completa del prompt; se exige condicionamiento de texto real y no se permite un fallback silencioso solo de vision.

El checkpoint liberado corresponde al paso 19000 de entrenamiento (`checkpoint_step: 19000`). No se especifican en la informacion disponible el numero de tokens, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO durante el entrenamiento del reward model. El preprocesado de imagen es un redimensionado bicubico del lado corto a 512, recorte central a 512×512 en RGB y normalizacion a [-1, 1]. Los codificadores de texto CLIP-L, CLIP-G y T5 no forman parte del checkpoint de recompensa y se descargan del repositorio base oficial.

## Capacidades

- Puntuacion escalar de pares imagen-texto (reward scoring) para medir la preferencia predicha dentro de este modelo.
- Evaluacion de alineacion prompt-imagen en pipelines de generacion de imagenes.
- Procesamiento por lotes mediante CLI (`--input-jsonl` con registros `{"image": ..., "prompt": ...}` y `--batch-size`) y uso programatico via la clase `DiTReward`.
- Verificacion de integridad de pesos con `--verify-hashes` (manifiesto SHA-256) y rechazo de checkpoints incompletos, con formas incoherentes o valores no finitos.
- Compatibilidad opcional con `txt_seq_lens` de Qwen para la codificacion de texto.
- No soporta generacion de texto, codigo, matematicas, tool calling, agentes ni vision mas alla de la puntuacion de imagen-texto.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Filtrado de datasets de imagenes sinteticas: puntuar cada par imagen-prompt generado y descartar aquellos con recompensa baja antes de incorporarlos a un dataset de entrenamiento o fine-tuning.
- Evaluacion de modelos de difusion: usar el scorer como metrica automatica de alineacion prompt-imagen para comparar checkpoints o configuraciones de muestreo en un mismo modelo generador.
- Entrenamiento con RLHF/DPO sobre modelos de difusion: emplear la recompensa como senal de preferencia en pipelines de optimizacion de politicas de generacion.
- Control de calidad en produccion de contenido: puntuar imagenes candidatas frente a un prompt de marca o estilo y seleccionar automaticamente la mejor variante.
- A/B testing de prompts: comparar variantes de prompt para una misma imagen o conjunto de imagenes y elegir la que maximiza la recompensa predicha.
- Auditoria reproducible de evaluaciones: fijar semilla, batch size, orden de evaluacion y versiones de dependencias para reproducir puntuaciones, apoyandose en la verificacion de hashes del release.
- Investigacion en modelos de recompensa: analizar la contribucion de los bloques [11, 17, 23] y del coeficiente de ruido de flow-matching mediante ablaciones sobre el checkpoint liberado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que la liberacion del checkpoint no reclama ningun resultado nuevo de benchmark; `verification.json` solo recoge el entorno de ejecucion probado y una verificacion de inferencia a pequena escala, no una reevaluacion completa de benchmarks.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma exacta; el modelo pesa 5,1 GB en safetensors y requiere ademas cargar los codificadores de texto CLIP-L, CLIP-G y T5 del backbone SD3.5-Medium, por lo que el consumo total supera ampliamente el tamano de los pesos del reward model. La model card recomienda empezar con batch size 1 y senala que la VRAM depende del backbone y de la longitud de los prompts.
- GPU recomendadas: no disponible en la informacion proporcionada. El script de inferencia usa `--device cuda` con PyTorch y torchvision compatibles con CUDA.
- Cabe en GPU consumer: no disponible; no se especifican modelos concretos de GPU.
- Opciones de despliegue: script de inferencia propio (`inference.py`) con PyTorch y `requirements-inference.txt`; uso programatico via `DiTReward`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (reward models para difusion) ni datos de rendimiento que permitan establecer una comparativa.

## Limitaciones y advertencias

- No es un pipeline de generacion de imagenes: solo asigna una puntuacion escalar a pares imagen-texto.
- Las puntuaciones no estan calibradas entre distintos reward models; solo son comparables dentro de este modelo.
- Requiere condicionamiento de texto real; no se permite un fallback silencioso solo de vision.
- Las puntuaciones pueden no ser identicas bit a bit entre ejecuciones independientes debido al muestreo estocastico de latentes/ruido y a los kernels de GPU; es necesario fijar semilla y registrar batch size, orden de evaluacion, dispositivo y versiones de dependencias.
- Soporte de idiomas limitado al ingles.
- Restricciones de licencia: los pesos son obras derivadas bajo la Stability AI Community License, no una liberacion Apache/MIT sin restricciones; es necesario revisar `LICENSE.md` y `NOTICE` para uso comercial. El codigo Python tiene licencia MIT separada.
- Los codificadores de texto CLIP-L, CLIP-G y T5 no estan incluidos en el checkpoint y deben descargarse del repositorio base oficial, aceptando sus condiciones de acceso y autenticandose si es necesario.
- Riesgo de sesgo y alucinacion: no se documentan sesgos conocidos ni tasas de alucinacion en la informacion disponible; al tratarse de un scorer, el riesgo se manifiesta como preferencias mal calibradas o sesgadas heredadas del backbone y del dataset de entrenamiento no especificado.
- El release elimina estados de optimizador, argumentos de entrenamiento originales, logs, rutas personales y credenciales; solo se conservan los pesos y metadatos anonimizados.

## Enlaces

- Hugging Face: https://huggingface.co/TraitorYomi/DiT-Reward-SD35-Medium
- Paper (arXiv): https://arxiv.org/abs/2606.23626
- Codigo y documentacion: https://github.com/yomi1117/DiT-Reward
- Modelo base: https://huggingface.co/stabilityai/stable-diffusion-3.5-medium
