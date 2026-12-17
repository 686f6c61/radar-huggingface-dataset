# TraitorYomi/DiT-Reward-SD35-Large

## Resumen

DiT-Reward-SD35-Large es un modelo de recompensa (reward model) para evaluar pares imagen-texto, desarrollado por el usuario TraitorYomi como publicacion oficial del trabajo DiT-Reward presentado en ICLR 2027. No es un generador de imagenes: recibe una imagen y un prompt de texto y devuelve una puntuacion escalar que estima la preferencia predicha. Se construye sobre el backbone de difusion stabilityai/stable-diffusion-3.5-large y aprovecha sus bloques de caracteristicas internos para extraer representaciones multimodales que alimentan una cabeza de recompensa tipo MLP.

El modelo tiene 8.245.634.788 parametros (aproximadamente 8,2 mil millones) en formato PyTorch safetensors, con pesos fragmentados en shards sin recodificacion tensorial, y un tamano de repositorio de 16,5 GB. Su relevancia radica en que permite puntuar alineacion imagen-prompt en pipelines de generacion, filtrado o RLHF para modelos de difusion, usando una arquitectura DiT (Diffusion Transformer) en lugar de clasificadores CLIP convencionales.

La licencia es la Stability AI Community License (no Apache ni MIT), lo que condiciona su uso comercial. El modelo esta etiquetado unicamente para ingles y no incluye los codificadores de texto congelados (CLIP-L, CLIP-G y T5), que deben descargarse por separado del repositorio base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Transformer (DiT) sobre SD3.5-Large con cabeza de recompensa MLP |
| Parametros totales | 8.245.634.788 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (depende de los codificadores T5/CLIP del backbone) |
| Tipos de cuantizacion | no disponible (pesos en safetensors sin recodificacion) |
| Idiomas soportados | en |
| Licencia | stability-ai-community (Stability AI Community License) |
| Formato de pesos | safetensors (PyTorch), sharded |

## Arquitectura y entrenamiento

El modelo reutiliza el backbone de Stable Diffusion 3.5 Large, un Diffusion Transformer multimodal. La puntuacion se obtiene extrayendo caracteristicas de los bloques zero-indexados [15, 23, 28, 37] del transformer, aplicando pooling y normalizacion, y pasandolas por una MLP de recompensa con estructura 1536 -> 384 -> 1 con activacion GELU y dropout en entrenamiento. El proceso de inferencia preserva el muestreo posterior del VAE, el ruido de flow-matching con coeficiente 0.005, la codificacion completa del prompt y los hooks de caracteristicas originales.

El checkpoint liberado corresponde al paso 9000 de entrenamiento (checkpoint_step 9000). Los pesos se publican fragmentados sin recodificacion tensorial, conservando nombres, dtypes, formas y bytes; solo se elimino metadatos identificativos de cabecera y se registran hashes anonimos en checkpoint_provenance.json. No se incluyen estados del optimizador, argumentos de entrenamiento originales, logs ni credenciales. El preprocesado de imagen es redimensionado bicubico del lado corto a 512, recorte central a 512x512, RGB y normalizacion a [-1, 1]. Se exige condicionamiento de texto real, sin fallback silencioso solo-vision. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF o DPO.

## Capacidades

- Puntuacion escalar de pares imagen-texto (reward scoring), con valores mas altos indicando mayor preferencia predicha dentro de este modelo.
- Evaluacion de alineacion prompt-imagen para modelos de difusion.
- Procesamiento por lotes mediante CLI (--batch-size) y API programatica (metodo score).
- Verificacion de integridad de shards mediante manifiesto SHA-256 (--verify-hashes).
- Rechazo de checkpoints incompletos o con formas incompatibles y de pesos o puntuaciones no finitos.
- Compatibilidad opcional con txt_seq_lens de Qwen.
- No es un pipeline de generacion de imagenes.
- No dispone de tool calling, capacidades de agente ni modo de razonamiento.
- Capacidades multilingues limitadas al ingles.

## Casos de uso

- Filtrado de datos sinteticos en generacion de imagenes: puntuar cada par imagen-prompt generado por un modelo de difusion y descartar los que queden por debajo de un umbral, mejorando la calidad del dataset antes de entrenar o ajustar otro modelo.
- RLHF y ajuste por preferencias para modelos de difusion: usar la puntuacion escalar como recompensa en pipelines de optimizacion (por ejemplo, PPO o DPO sobre SD3.5), ya que el modelo esta disenado especificamente para predecir preferencia imagen-texto.
- Seleccion de mejores candidatas en generacion multi-muestra: generar N imagenes por prompt y ordenarlas con el reward model para entregar al usuario la de mayor puntuacion, reduciendo la necesidad de revision humana.
- Control de calidad en pipelines de produccion: integrar el scorer como paso de validacion en un flujo de generacion de contenido donde se exige que la imagen respete el prompt, rechazando automaticamente desviaciones.
- Evaluacion comparativa de prompts: medir de forma objetiva que redaccion de prompt produce imagenes mejor alineadas, ejecutando el scorer sobre un mismo conjunto de imagenes con variantes de texto.
- Investigacion en alineacion multimodal: usar el modelo como baseline o componente en estudios sobre recompensas para modelos de difusion, aprovechando la reproducibilidad documentada (semilla fija, batch size, orden de evaluacion y versiones de dependencias).
- Auditoria de conjuntos de datos imagen-texto: puntuar pares existentes para detectar imagenes mal etiquetadas o prompts incoherentes antes de reutilizarlos en entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que la liberacion del checkpoint no reclama ningun resultado nuevo de benchmark; verification.json solo registra el entorno de ejecucion probado y una pequena verificacion de inferencia, no una reevaluacion completa.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa 16,5 GB en safetensors, por lo que se requiere al menos esa cantidad de memoria mas la de los codificadores de texto (CLIP-L, CLIP-G y T5) descargados aparte, y el VAE incluido en la liberacion.
- GPU recomendadas: no disponible en la informacion proporcionada; por el tamano del backbone (SD3.5-Large, ~8,2 mil millones de parametros) son razonables GPU de datacenter como A100 o H100, aunque no se confirma en la documentacion.
- Cabe en GPU consumer: no disponible; el tamano del checkpoint (16,5 GB) sugiere que no cabe en GPUs consumer de 16 GB o menos sin tecnicas adicionales, pero no se especifica.
- Opciones de despliegue: inferencia via PyTorch con el script inference.py incluido y el modulo sd3_reward_model.py; requiere Python 3.10+ y requirements-inference.txt. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un reward model de difusion).
- Latencia y throughput estimados: no disponible. La model card recomienda empezar con batch size 1 y senala que la VRAM depende del backbone y de la longitud de los prompts.
- Nota de reproducibilidad: las puntuaciones no son necesariamente identicas bit a bit entre ejecuciones por el muestreo estocastico de latentes/ruido y los kernels de GPU; se recomienda fijar semilla y registrar batch size, orden de evaluacion, dispositivo y versiones.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparativas publicadas en la informacion proporcionada. Como referencia estructural, el modelo se apoya en stabilityai/stable-diffusion-3.5-large (mismo backbone, ~8,2 mil millones de parametros, licencia Stability AI Community) y se distingue de clasificadores de alineacion basados en CLIP por emplear caracteristicas internas de un Diffusion Transformer. No se han facilitado resultados numericos frente a alternativas como PickScore, HPSv2 o ImageReward, por lo que la comparativa cuantitativa queda como no disponible.

| Modelo | Tipo | Parametros | Contexto | Licencia | Datos de rendimiento |
|---|---|---|---|---|---|
| DiT-Reward-SD35-Large | Reward model (DiT) | 8.245.634.788 | no disponible | stability-ai-community | no disponible |
| SD3.5-Large (base) | Generador de imagenes | ~8,2 mil millones | no disponible | stability-ai-community | no aplica (no es reward model) |
| Alternativas de reward para difusion (PickScore, HPSv2, ImageReward) | Reward models | no disponible | no disponible | no disponible | no disponible en esta ficha |

## Limitaciones y advertencias

- No es un generador de imagenes: solo asigna una puntuacion escalar a un par imagen-texto. Usarlo como pipeline de generacion es un error de uso.
- Las puntuaciones solo son comparables dentro de este modelo; no estan calibradas frente a las de otros reward models.
- Licencia Stability AI Community: los pesos son obras derivadas sujetas a esa licencia, no una liberacion Apache/MIT sin restricciones. El uso comercial esta condicionado por dicha licencia.
- El codigo Python tiene licencia MIT separada (LICENSE-code), distinta de la de los pesos.
- Solo soporta ingles; no hay evidencias de rendimiento multilingue.
- Requiere condicionamiento de texto real: no se permite fallback silencioso solo-vision.
- Las puntuaciones pueden variar entre ejecuciones por el muestreo estocastico y los kernels de GPU; no son deterministas bit a bit.
- Los codificadores de texto (CLIP-L, CLIP-G, T5) no forman parte del checkpoint y deben descargarse del repositorio base aceptando sus condiciones de acceso.
- Riesgo de sesgo y alucinacion: no se documentan sesgos conocidos en la informacion disponible, pero al ser un modelo de preferencia aprendido de datos, hereda los sesgos de su distribucion de entrenamiento.
- No se han publicado benchmarks que avalen su rendimiento frente a alternativas; la verificacion incluida es minima.
- El modelo tiene 0 descargas y 0 likes en el Hub en el momento de la consulta, lo que indica ausencia de validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/TraitorYomi/DiT-Reward-SD35-Large
- Paper (arXiv): https://arxiv.org/abs/2606.23626
- Codigo y documentacion (GitHub): https://github.com/yomi1117/DiT-Reward
- Modelo base: https://huggingface.co/stabilityai/stable-diffusion-3.5-large
