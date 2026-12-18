# Syninresearch/acestep-v15-xl-turbo

## Resumen

ACE-Step 1.5 XL Turbo es un modelo de generacion de musica a partir de texto (text-to-music) desarrollado por ACE Studio y StepFun, publicado en el Hub bajo el identificador `Syninresearch/acestep-v15-xl-turbo`. Se trata de la variante "turbo" de la arquitectura XL de 4B parametros, destilada para generar audio de alta calidad en solo 8 pasos de inferencia y sin classifier-free guidance (CFG), lo que reduce drasticamente el coste computacional frente a las variantes base y SFT de 50 pasos.

El modelo emplea una arquitectura DiT (Diffusion Transformer) con un decoder de 32 capas y `hidden_size` de 2560, acompanado de un encoder de 8 capas con `hidden_size` de 2048. El pipeline completo combina el modelo DiT con un modelo de lenguaje opcional (LM de 0.6B, 1.7B o 4B) que aporta comprension de audio y composicion. Su relevancia actual reside en que ofrece generacion musical de calidad "Very High" con requisitos de VRAM moderados (desde 12 GB con cuantizacion INT8 y offload) y con una licencia MIT que permite uso comercial, algo poco comun en modelos de generacion musical.

El modelo esta entrenado sobre datasets legalmente conformes (musica con licencia, royalty-free, dominio publico y datos sinteticos MIDI-to-Audio), lo que lo hace apto para produccion comercial sin las restricciones habituales de otros modelos de generacion de audio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (Diffusion Transformer) con encoder y decoder separados; decoder de 32 capas, `hidden_size` 2560, 32 cabezas de atencion; encoder de 8 capas, `hidden_size` 2048 |
| Parametros totales | ~4B (4.987.310.726 segun metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | bf16 (pesos originales, ~18.8 GB), INT8 (soportado con CPU offload) |
| Idiomas soportados | No disponible (modelo de generacion musical, no de texto) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria `transformers`, requiere `custom_code`) |
| Pasos de inferencia | 8 (destilado, sin CFG) |
| Tamano del repo | 20.0 GB |
| Pipeline | text-to-audio |
| Tarea | text2music, feature-extraction, audio |

## Arquitectura y entrenamiento

ACE-Step 1.5 XL Turbo se basa en una arquitectura de difusion con backbone DiT (Diffusion Transformer). El decoder consta de 32 capas con `hidden_size` de 2560 y 32 cabezas de atencion, mientras que el encoder tiene 8 capas con `hidden_size` de 2048. El modelo total ronda los 4B parametros, con un peso en bf16 de aproximadamente 18.8 GB. La variante "turbo" ha sido destilada para operar en 8 pasos de inferencia sin classifier-free guidance, lo que elimina la necesidad de evaluar el modelo dos veces por paso (condicional e incondicional) y reduce el coste de generacion en un orden de magnitud respecto a las variantes de 50 pasos.

El entrenamiento se realizo sobre datasets legalmente conformes: musica con licencia, material royalty-free y de dominio publico, y datos sinteticos generados mediante MIDI-to-Audio. No se dispone de informacion sobre el numero exacto de tokens de audio, la composicion detallada del dataset ni sobre el uso de tecnicas de RLHF o DPO. El modelo se integra con modelos de lenguaje auxiliares (ACE-Step 5Hz LM de 0.6B, 1.7B y 4B) que aportan comprension de audio y capacidades de composicion, y que son compatibles con la variante XL. La innovacion tecnica principal es la destilacion para 8 pasos sin CFG, que mantiene calidad "Very High" con una fraccion del coste de inferencia.

## Capacidades

- Generacion de musica a partir de texto (text-to-music) en 8 pasos de inferencia.
- Generacion de audio de alta calidad (calidad "Very High" segun la model card) con el backbone de 4B parametros.
- Compatibilidad con modelos LM auxiliares (0.6B, 1.7B, 4B) para comprension de audio y composicion.
- Tareas estandar de generacion musical: la variante turbo soporta tareas "Standard" (no soporta las tareas de extraccion, lego ni completado, reservadas a la variante base).
- Inferencia sin classifier-free guidance (CFG desactivado), lo que reduce el coste computacional.
- Capacidades de feature-extraction y audio, segun los tags del Hub.
- No se dispone de informacion sobre soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingues (no aplica al ser un modelo de audio).

## Casos de uso

- **Produccion musical comercial**: el modelo puede generar pistas musicales completas a partir de descripciones textuales y utilizarse en proyectos comerciales gracias a la licencia MIT y al entrenamiento sobre datos legalmente conformes, evitando los riesgos legales de otros modelos de generacion musical.
- **Prototipado rapido de bandas sonoras**: con solo 8 pasos de inferencia y sin CFG, el modelo permite iterar rapidamente sobre ideas musicales para videojuegos, cortometrajes o contenido audiovisual, generando candidatos en segundos en GPUs de 20-24 GB.
- **Generacion de musica de fondo para contenido digital**: creadores de contenido pueden generar pistas royalty-free adaptadas a descripciones textuales concretas (genero, instrumentacion, tempo, estado de animo) sin depender de bibliotecas de terceros.
- **Integracion en pipelines de produccion con modelos LM**: al ser compatible con los LM de 0.6B, 1.7B y 4B, el modelo puede combinarse con un LM para tareas de comprension de audio y composicion, habilitando flujos de trabajo mas complejos como la generacion guiada por analisis de audio existente.
- **Despliegue en entornos con VRAM limitada**: con cuantizacion INT8 y CPU offload, el modelo puede ejecutarse en GPUs de 12 GB, lo que permite usarlo en estaciones de trabajo consumer o en entornos de desarrollo con recursos moderados.
- **Investigacion en generacion musical**: la arquitectura DiT de 4B con destilacion a 8 pasos y el tech report asociado (arXiv:2602.00744) lo convierten en una base para experimentos de destilacion, difusion y generacion condicionada por texto en el ambito de la musica.
- **Generacion de datos sinteticos de audio**: el modelo puede emplearse para producir datasets sinteticos de musica que alimenten otros modelos o sistemas de analisis de audio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas objetivas (FAD, CLAP score, MOS u otras) ni comparaciones numericas con modelos similares. La unica informacion cualitativa disponible es la tabla del Model Zoo, que clasifica la calidad como "Very High" y la diversidad como "Medium" para la variante turbo, frente a "Very High"/"Medium" de la variante SFT y "High"/"High" de la variante base.

## Requisitos de hardware

- **VRAM estimada para inferencia**: 12 GB con CPU offload y cuantizacion INT8; 16 GB con CPU offload; 20 GB sin offload (recomendado); 24 GB para calidad completa (XL + LM de 4B).
- **GPU recomendadas**: GPUs con 20-24 GB de VRAM para uso sin offload (por ejemplo, RTX 4090 de 24 GB, A100, H100); GPUs de 12-16 GB para uso con offload y cuantizacion.
- **Cabe en consumer GPU**: si, en RTX 4090 (24 GB) sin offload y en GPUs de 12-16 GB con INT8 y CPU offload.
- **Opciones de despliegue**: el modelo se distribuye para la libreria `transformers` con `custom_code`; la model card indica instalacion via `pip install -e .` del repositorio `ACE-Step-1.5` y ejecucion con interfaz Gradio (`python acestep --config-path acestep-v15-xl-turbo`). No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de difusion de audio).
- **Latencia y throughput estimados**: no disponibles. La model card solo indica que la inferencia requiere 8 pasos sin CFG, lo que supone una reduccion significativa frente a los 50 pasos de las variantes base y SFT, pero no se proporcionan tiempos concretos.
- **Tamano de pesos**: ~18.8 GB en bf16; el repositorio completo ocupa 20.0 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Pasos | CFG | Calidad | Diversidad | Tareas | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|---|
| `acestep-v15-xl-turbo` (este) | ~4B | 8 | No | Very High | Medium | Standard | MIT | Hugging Face, ModelScope |
| `acestep-v15-xl-base` | ~4B | 50 | Si | High | High | All (extract, lego, complete) | MIT | Hugging Face, ModelScope |
| `acestep-v15-xl-sft` | ~4B | 50 | Si | Very High | Medium | Standard | MIT | Hugging Face, ModelScope |

La variante turbo se diferencia de la base y la SFT por su destilacion a 8 pasos sin CFG, lo que la hace la variante XL mas rapida. La base ofrece mayor diversidad y soporta todas las tareas (extraccion, lego, completado), mientras que la SFT prioriza calidad sobre diversidad con 50 pasos. No se dispone de informacion sobre modelos comparables de otros desarrolladores en la informacion proporcionada.

## Limitaciones y advertencias

- **Diversidad limitada**: la model card clasifica la diversidad de la variante turbo como "Medium", inferior a la de la variante base ("High"), lo que puede traducirse en menor variedad en las generaciones.
- **Tareas restringidas**: la variante turbo solo soporta tareas "Standard"; no soporta extraccion, lego ni completado de audio, que requieren la variante base.
- **Riesgo de alucinacion**: no se dispone de informacion especifica sobre alucinacion en generacion musical; al ser un modelo generativo de audio, existe el riesgo de producir resultados que no se ajusten fielmente a la descripcion textual.
- **Sesgos conocidos**: no se dispone de informacion sobre sesgos en la informacion proporcionada.
- **Limitaciones de idioma**: el modelo no procesa texto multilingue como un LLM; la cobertura de idiomas para las descripciones textuales no esta documentada.
- **Restricciones de licencia**: la licencia MIT permite uso comercial, pero el modelo requiere `custom_code` y la instalacion del repositorio `ACE-Step-1.5`, lo que implica dependencias adicionales para su despliegue.
- **Requisitos de hardware**: sin offload se recomiendan 20 GB de VRAM; el uso en GPUs de 12-16 GB exige CPU offload y, en el caso de 12 GB, cuantizacion INT8, con la consiguiente penalizacion de latencia.
- **Dependencia de modelos LM auxiliares**: para aprovechar las capacidades de comprension de audio y composicion es necesario integrar los modelos LM de ACE-Step (0.6B, 1.7B o 4B), lo que incrementa los requisitos de VRAM (hasta 24 GB para la configuracion completa con LM de 4B).
- **Madurez del repositorio**: el modelo tiene 0 descargas y 0 likes en el Hub en el momento de la consulta, y el identificador del autor (`Syninresearch`) difiere del repositorio oficial (`ACE-Step`), lo que conviene verificar antes de usarlo en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Syninresearch/acestep-v15-xl-turbo
- Proyecto: https://ace-step.github.io/ace-step-v1.5.github.io/
- Coleccion en Hugging Face: https://huggingface.co/collections/ACE-Step/ace-step-15
- ModelScope: https://modelscope.cn/collections/ACE-Step/Ace-Step-15-xl
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/ACE-Step/Ace-Step-v1.5
- Discord: https://discord.gg/PeWDxrkdj7
- Tech Report (arXiv): https://arxiv.org/abs/2602.00744
- Repositorio GitHub: https://github.com/ace-step/ACE-Step-1.5
- Variante base: https://huggingface.co/ACE-Step/acestep-v15-xl-base
- Variante SFT: https://huggingface.co/ACE-Step/acestep-v15-xl-sft
- LM 0.6B: https://huggingface.co/ACE-Step/acestep-5Hz-lm-0.6B
- LM 4B: https://huggingface.co/ACE-Step/acestep-5Hz-lm-4B
