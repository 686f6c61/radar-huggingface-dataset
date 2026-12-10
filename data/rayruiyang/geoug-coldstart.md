# rayruiyang/GeoUG-ColdStart

## Resumen

GeoUG-ColdStart es un checkpoint de inicialización supervisada (cold start) para el entrenamiento mediante aprendizaje por refuerzo de políticas espaciales del proyecto GeoUG, desarrollado por el autor rayruiyang (contacto institucional en la Universidad de Hong Kong). No es un modelo final de inferencia, sino el punto de partida SFT sobre el que se entrena GeoUG-Spatial, el modelo adaptativo definitivo de razonamiento espacial. Resuelve el problema de arrancar un proceso de RL con una política razonablemente alineada en tareas de geometría y profundidad métrica a partir de entradas imagen-texto.

El checkpoint se construye sobre la arquitectura BAGEL/MoT (Mixture of Transformers), con pesos EMA en BF16 de aproximadamente 27,21 GiB, acompañados de un VAE y configuraciones separadas de LLM y ViT. Corresponde al paso 1500 (EMA) de la ejecución de SFT de razonamiento intercalado v6, que parte de la inicialización v5 en el paso 1000. Su relevancia es acotada: sirve para reproducir la receta de RL espacial publicada por el proyecto y para trazabilidad experimental, no como modelo listo para producción.

La información disponible no detalla el número de parámetros, la longitud de contexto ni los idiomas más allá del inglés declarado. El repositorio ocupa 29,5 GB e incluye pesos personalizados que requieren el runtime propio de GeoUG en lugar de una llamada genérica a `AutoModel.from_pretrained`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BAGEL/MoT (Mixture of Transformers), pesos personalizados de la familia BAGEL |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16) |
| Idiomas soportados | en |
| Licencia | other (licencia mixta del código GeoUG; restricciones CC BY-NC en archivos derivados de BAGEL/DiT) |
| Formato de pesos | safetensors (ema.safetensors BF16 ~27,21 GiB; ae.safetensors para el VAE) |

## Arquitectura y entrenamiento

El modelo se apoya en la arquitectura BAGEL/MoT, un diseño multimodal que combina componentes de transformer para lenguaje (LLM) y visión (ViT), además de un VAE para la parte generativa, según se deduce de los archivos de configuración incluidos (`llm_config.json`, `vit_config.json`, `ae.safetensors`). El checkpoint es el resultado de un ajuste supervisado de razonamiento intercalado (interleaved reasoning SFT) en su versión v6, del que se publica el peso EMA del paso 1500. La etapa SFT original arranca de la inicialización v5 en el paso 1000.

No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset de SFT ni si hubo RLHF o DPO en esta etapa. El preprocesamiento de imagen y profundidad se define en `transform_config.yaml`, que aplica normalización multiescala de disparidad con `c: [2.0, 8.0, 32.0]`. El cargador de RL utiliza `ema.safetensors`, coherente con la inicialización de la receta liberada. La innovación principal del proyecto es el uso de este cold start como base para un RL de política espacial, pero los detalles algorítmicos del RL no figuran en la model card.

## Capacidades

- Generación multimodal imagen-texto a texto, orientada a razonamiento geométrico y espacial.
- Razonamiento intercalado (interleaved reasoning), entrenado específicamente para tareas de geometría.
- Estimación de profundidad métrica como componente del pipeline (el proyecto separa GeoUG-Depth para generación de profundidad autónoma).
- Procesamiento de metadatos de cámara y cachés de profundidad generadas, según el formato del parquet de entrenamiento.
- Soporte de tool calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente; el diseño de política espacial sugiere razonamiento multi-paso, pero no se documenta.
- Capacidades multilingües: limitadas al inglés (`en`).
- Modo thinking: no disponible.

## Casos de uso

- Reproducción de la receta de RL espacial: descargar el checkpoint, desempaquetar `train_geoug_rl.parquet` con `pack_data_parquet.py unpack-rl` y lanzar el entrenamiento con las variables `MODEL_PATH`, `RL_TRANSFORM_CONFIG`, `RL_DATASET` y `DEPTH_CACHE_DIR`. Es el uso principal documentado.
- Investigación en aprendizaje por refuerzo multimodal: sirve como inicialización controlada para experimentos que comparen distintas recompensas o hiperparámetros de RL sobre una base SFT fija.
- Trazabilidad experimental: permite auditar el paso 1500 (EMA) de la ejecución v6 y comparar con la inicialización v5 del paso 1000.
- Desarrollo de pipelines de geometría y profundidad: el transform config y el VAE incluidos permiten integrar el preprocesamiento de imagen y profundidad en flujos propios de investigación.
- Fine-tuning supervisado adicional: al ser un checkpoint SFT, puede servir de base para nuevos ajustes en dominios geométricos específicos antes de aplicar RL.
- Evaluación comparativa de modelos espaciales: útil como referencia intermedia entre el modelo base BAGEL y el modelo final GeoUG-Spatial en estudios académicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que las puntuaciones de RL reportadas para GeoUG-Spatial no deben atribuirse a GeoUG-ColdStart.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; los pesos BF16 suman aproximadamente 27,21 GiB solo para `ema.safetensors`, más el VAE y los componentes del LLM/ViT, por lo que se requiere al menos una GPU de 40 GB o superior para carga completa en BF16.
- GPU recomendadas: A100 40/80 GB, H100 80 GB; no se documentan requisitos oficiales.
- ¿Cabe en GPU de consumo? No es probable en BF16 con los pesos completos; no se ofrecen cuantizaciones publicadas (GGUF, AWQ, GPTQ) en el repositorio.
- Opciones de despliegue: runtime propio de GeoUG (no compatible con `AutoModel.from_pretrained`); no se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Rol | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GeoUG-ColdStart | Inicialización SFT para RL espacial | no disponible | no disponible | other (mixta) | Hugging Face, 17 descargas |
| GeoUG-Spatial | Política espacial adaptativa final | no disponible | no disponible | other (mixta) | Hugging Face |
| GeoUG-Depth | Generación de profundidad métrica autónoma | no disponible | no disponible | other (mixta) | Hugging Face |

No se dispone de datos de benchmarks ni de parámetros para establecer una comparación cuantitativa con alternativas externas al proyecto.

## Limitaciones y advertencias

- No es un modelo final: es un checkpoint de inicialización; para uso adaptativo debe emplearse GeoUG-Spatial.
- Las puntuaciones de benchmarks de GeoUG-Spatial no son atribuibles a este checkpoint.
- Los datos de entrenamiento del cold start no están incluidos y su liberación está pendiente; no forman parte del parquet de RL de 800 muestras.
- El subconjunto interno de evaluación de RL no se distribuye, por lo que la reproducibilidad completa de las métricas no está garantizada.
- Licencia mixta con restricciones CC BY-NC en archivos derivados de BAGEL/DiT: el uso comercial puede estar limitado; es necesario revisar `LICENSE` y `THIRD_PARTY_NOTICES.md` en el checkout de código.
- Solo inglés declarado; no se documentan capacidades multilingües.
- Requiere el runtime propio de GeoUG; no funciona con cargadores genéricos de Hugging Face.
- No se han publicado cuantizaciones, por lo que el despliegue en hardware de consumo no está soportado de forma oficial.
- Riesgo de alucinación y sesgos: no documentados en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/rayruiyang/GeoUG-ColdStart
- Página del proyecto: https://yangr116.github.io/geoug-project-page/
- Paper: https://yangr116.github.io/geoug-project-page/assets/geoug-paper.pdf
- Paper en Hugging Face: https://huggingface.co/papers/2610.36022
- Modelo final GeoUG-Spatial: https://huggingface.co/rayruiyang/GeoUG-Spatial
- Modelo de profundidad GeoUG-Depth: https://huggingface.co/rayruiyang/GeoUG-Depth
- Dataset de RL: https://huggingface.co/datasets/rayruiyang/GeoUG_data/blob/main/train_geoug_rl.parquet
- Contacto: rayyang0116@connect.hku.hk
