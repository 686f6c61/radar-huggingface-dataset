# saladday1/Qwen4-35B-A3B-MFlashKV

## Resumen

Qwen4-35B-A3B-MFlashKV es un parche de pesos de aproximadamente 65 MiB publicado por el usuario saladday1 que actualiza los diez indexadores de atención dispersa del modelo Qwen4-35B-A3B. No es un modelo completo, sino un componente de inferencia que se combina con el modelo base RadixArk/Qwen4-35B-A3B-NVFP4 (una variante en NVFP4 de Qwen4-35B-A3B, de arquitectura Mixture-of-Experts con 35.000 millones de parámetros totales y 3.000 millones activos, según la nomenclatura del identificador).

El parche está diseñado para MFlashKV, un sistema que utiliza los indexadores para prefetchear páginas KV desde NVMe tres capas por delante y seleccionar las páginas finales desde la memoria de la GPU. De este modo se aborda el cuello de botella de memoria en atención con contexto largo, permitiendo servir contextos extensos con una fracción de la VRAM que exigiría mantener todo el KV cache en memoria.

Su relevancia actual es práctica: demuestra un patrón de despliegue híbrido GPU+NVMe para modelos MoE de gran contexto, con un runtime propio basado en SGLang y scripts de instalación y entrenamiento incluidos en el repositorio. El repositorio tiene un tamaño de 0,1 GB, 0 descargas y 3 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) derivada de Qwen4-35B-A3B, con diez indexadores de atención dispersa actualizados por este parche; el parche en sí es un conjunto de pesos safetensors de ~65 MiB |
| Parametros totales | 35.000 millones (según el identificador Qwen4-35B-A3B del modelo base; no se detalla en la model card) |
| Parametros activos | 3.000 millones (según el identificador A3B del modelo base; no se detalla en la model card) |
| Longitud de contexto | No disponible (el tag long-context indica soporte de contexto largo, sin cifra concreta) |
| Tipos de cuantizacion | NVFP4 en el modelo base (RadixArk/Qwen4-35B-A3B-NVFP4); no se especifican otras cuantizaciones |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (archivo weights/qwen4-index.safetensors de ~65 MiB) |

## Arquitectura y entrenamiento

El artefacto publicado es un ajuste fino (base_model_relation: finetune) sobre RadixArk/Qwen4-35B-A3B-NVFP4 que modifica exclusivamente los diez indexadores de atención dispersa del modelo base Qwen4-35B-A3B. MFlashKV emplea estos indexadores para decidir qué páginas del KV cache deben prefetchearse desde NVMe con tres capas de antelación y cuáles se seleccionan finalmente en memoria de GPU, una estrategia de atención dispersa orientada a reducir la presión de VRAM en contextos largos.

El repositorio incluye un runtime de Qwen4 (engine/scripts/serve.py), una guía de instalación (setup/README.md) y una guía de entrenamiento (training/README.md), lo que indica que el parche se entrenó con un flujo propio documentado. El instalador comprueba el host, compila MFlashKV con el runtime incluido y descarga el modelo base fijado a un commit concreto (b5e5f103d0413640b83981af5b9cb932fd0e6d53). No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon RLHF o DPO.

## Capacidades

- Generación de texto en el modelo base Qwen4-35B-A3B, con el parche actuando sobre el mecanismo de atención dispersa.
- Atención dispersa con indexadores entrenados para seleccionar páginas KV relevantes.
- Prefetch de páginas KV desde NVMe tres capas por delante de la consulta actual.
- Selección final de páginas en memoria de GPU a partir de los candidatos prefetcheados.
- Soporte de contexto largo (tag long-context), sin longitud máxima documentada.
- Runtime de inferencia propio basado en SGLang (tag sglang).
- Modo de entrenamiento con scripts y guía dedicados (setup/install.py --train, training/README.md).
- Soporte de tool calling, agentes, visión, audio o modo de razonamiento: no disponible en la información proporcionada.

## Casos de uso

- Servicio de contexto largo con VRAM limitada: desplegar Qwen4-35B-A3B con MFlashKV permite atender peticiones con KV cache que excede la memoria de GPU, ya que las páginas se van trayendo desde NVMe tres capas antes de necesitarse.
- Análisis de documentos extensos en producción: el modelo base procesa entradas largas y el sistema de atención dispersa mantiene la latencia acotada al no cargar en GPU todas las páginas KV.
- Despliegue en estaciones de trabajo con un único acelerador: la combinación de MoE con 3.000 millones de parámetros activos y prefetch desde NVMe reduce los requisitos de VRAM frente a mantener todo el KV cache residente.
- Experimentación en investigación sobre atención dispersa: los diez indexadores son un objetivo de ajuste fino aislado (65 MiB), lo que facilita iterar sobre políticas de selección de páginas sin reentrenar el modelo completo.
- Evaluación de arquitecturas GPU+NVMe para inferencia: el repositorio incluye scripts de comprobación de host (setup/check.py) y de instalación, útiles para validar el rendimiento de un sistema de almacenamiento antes de activar el serving.
- Integración en un pipeline SGLang existente: el runtime incluido (engine/scripts/serve.py) permite levantar el servicio con el parche aplicado sobre el modelo base fijado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El requisito depende del modelo base en NVFP4 (35.000 millones de parámetros totales, 3.000 millones activos) y de la fracción de KV cache que permanezca en GPU; la model card no ofrece cifras.
- GPU recomendadas: no disponible en la información proporcionada. El perfil "GPU only" del instalador (setup/check.py --gpu-only) sugiere compatibilidad con configuraciones sin NVMe, pero no se listan modelos concretos.
- Encaje en GPU de consumo: no disponible.
- Almacenamiento: se requiere una partición de scratch en NVMe para el serving con MFlashKV. El instalador deja el driver descargado y la model card advierte de que el serving con NVMe sobrescribe datos en esa partición; hay que revisar la partición de scratch antes de activar la función (setup/README.md#3-activate-shared-nvme).
- Opciones de despliegue: runtime propio de Qwen4 basado en SGLang (engine/scripts/serve.py), con instalación mediante setup/install.py y comprobaciones mediante setup/check.py. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Mecanismo | Licencia | Notas |
|---|---|---|---|---|---|
| saladday1/Qwen4-35B-A3B-MFlashKV | Parche de ~65 MiB sobre base de 35B totales / 3B activos | No disponible | Atención dispersa con prefetch NVMe vía MFlashKV | Apache 2.0 | Requiere el modelo base RadixArk/Qwen4-35B-A3B-NVFP4 y el runtime incluido |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos | No disponible | MoE | No disponible en la información proporcionada | Modelo base sin el parche de indexadores |
| RadixArk/Qwen4-35B-A3B-NVFP4 | 35B totales / 3B activos | No disponible | MoE en NVFP4 | No disponible en la información proporcionada | Base fijada a commit que descarga el instalador |

No se dispone de datos de rendimiento para establecer una comparación cuantitativa entre estas variantes.

## Limitaciones y advertencias

- El repositorio no contiene un modelo completo: es un parche de indexadores que debe combinarse con RadixArk/Qwen4-35B-A3B-NVFP4 en el commit fijado; usarlo con otra revisión del base puede no funcionar.
- La model card marca inference: false a nivel de repositorio, por lo que no se puede cargar directamente como modelo de text-generation estándar sin el runtime incluido.
- El serving con NVMe sobrescribe datos en la partición de scratch; es obligatorio revisar qué partición se usa antes de activar la función.
- El instalador deja el driver de NVMe descargado; la activación es un paso manual documentado en setup/README.md.
- No hay información sobre sesgos, idiomas soportados ni evaluación de alucinación.
- No hay cifras de latencia, throughput ni benchmarks publicados.
- Repositorio con 0 descargas y 3 likes: es un artefacto reciente (creado el 24 de diciembre de 2026) sin validación comunitaria amplia.
- Licencia Apache 2.0 en el repositorio del parche; la licencia y condiciones del modelo base deben verificarse por separado antes de uso comercial.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/saladday1/Qwen4-35B-A3B-MFlashKV
- Proyecto MFlashKV (GitHub): https://github.com/MiniMax-AI/MFlashKV
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Modelo base en NVFP4: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
- Commit fijado del modelo base: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4/tree/b5e5f103d0413640b83981af5b9cb932fd0e6d53
- Runtime de inferencia: ./engine/scripts/serve.py (incluido en el repositorio)
- Guía de instalación: ./setup/README.md (incluida en el repositorio)
- Guía de entrenamiento: ./training/README.md (incluida en el repositorio)
