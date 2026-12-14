# yusufpapurcu/Bilge-gemma3-27b-translate-mlx-6bit

## Resumen

Bilge-gemma3-27b-translate-mlx-6bit es una cuantizacion en 6 bits del modelo Bilge-gemma3-27b-translate, desarrollado por BILGEM-AI (Instituto de Investigacion de Tecnologias de la Informacion y Seguridad del Consejo de Investigacion Cientifica y Tecnologica de Turquia, TUBITAK). El modelo original parte de la familia Gemma 3 de Google y ha sido ajustado especificamente para tareas de traduccion entre turco e ingles. Esta version concreta la publica el usuario yusufpapurcu en formato MLX, pensada para ejecucion eficiente en hardware Apple Silicon.

El modelo resuelve el problema de la traduccion automatica de alta calidad entre turco e ingles con un modelo de gran tamano (27B segun la nomenclatura del nombre) que puede ejecutarse en equipos con memoria unificada de Apple mediante la cuantizacion de 6 bits y el framework MLX. Es relevante para desarrolladores que trabajan en entornos macOS y necesitan traduccion local sin depender de APIs en la nube.

La ficha se basa exclusivamente en los metadatos disponibles en Hugging Face. No se dispone de informacion detallada sobre arquitectura interna, datos de entrenamiento ni benchmarks en la informacion proporcionada, por lo que varios campos se indican como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Basada en Gemma 3 (detalles internos no disponibles) |
| Parametros totales | 27B segun nomenclatura del nombre (recuento no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6 bits (MLX) |
| Idiomas soportados | turco (tr), ingles (en) |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | safetensors en formato MLX |
| Tamano del repositorio | 22,0 GB |
| Libreria | mlx |
| Acceso | restringido (gated) |

## Arquitectura y entrenamiento

El modelo base es Bilge-gemma3-27b-translate, un ajuste de la familia Gemma 3 orientado a traduccion turco-ingles. La arquitectura subyacente corresponde a Gemma 3, aunque no se dispone en la informacion proporcionada de detalles sobre el numero exacto de capas, dimensiones, mecanismos de atencion ni si incorpora innovaciones como atencion lineal o decodificacion especulativa.

Esta version concreta es una cuantizacion de 6 bits realizada con MLX, el framework de aprendizaje automatico de Apple para Apple Silicon. La cuantizacion reduce el peso del modelo a 22,0 GB en disco, lo que permite su ejecucion en equipos con memoria unificada suficiente. No se dispone de informacion sobre el proceso de entrenamiento del modelo base: numero de tokens, composicion del dataset, uso de RLHF o DPO, ni detalles del ajuste fino para traduccion.

## Capacidades

- Traduccion de texto entre turco e ingles, segun la denominacion y los tags del modelo.
- Generacion de texto conversacional (pipeline text-generation, tag conversational).
- Capacidad de mantener conversaciones multi-turno, segun el tag conversational.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues limitadas a turco e ingles segun los metadatos.
- Capacidades de vision, audio o modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Traduccion local turco-ingles en equipos Apple Silicon: el modelo puede ejecutarse integramente en un Mac con memoria unificada suficiente, sin enviar datos a servicios externos, lo que resulta adecuado para contenido sensible o trabajo offline.
- Traduccion de documentacion tecnica: para equipos que mantienen documentacion en turco e ingles y necesitan traducciones consistentes sin coste por token de API.
- Preprocesamiento de datasets multilingues: traduccion por lotes de corpus turcos a ingles (o viceversa) para entrenamiento de otros modelos o para analisis, aprovechando la ejecucion local.
- Atencion al cliente bilingue: generacion de respuestas conversacionales en turco e ingles para soporte en organizaciones que operan en ambos idiomas, dado el tag conversational.
- Traduccion en herramientas de escritorio para macOS: integracion en aplicaciones nativas mediante MLX, aprovechando la aceleracion en Apple Silicon.
- Prototipado e investigacion en traduccion automatica: uso del modelo cuantizado para experimentar con traduccion neuronal en entornos de desarrollo con recursos limitados, sin necesidad de GPUs dedicadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el repositorio ocupa 22,0 GB en cuantizacion de 6 bits; se requiere memoria unificada disponible en torno a esa cifra mas margen para el contexto y el runtime de MLX.
- GPU recomendadas: hardware Apple Silicon (series M1, M2, M3, M4 y variantes Pro, Max y Ultra) con memoria unificada suficiente; no esta pensado para GPUs NVIDIA.
- Cabe en GPU de consumo: si, en equipos Apple Silicon con memoria unificada de 32 GB o superior; en configuraciones de 24 GB puede resultar ajustado segun el contexto.
- Opciones de despliegue: framework MLX (libreria mlx), con herramientas del ecosistema MLX para Apple Silicon; no es compatible directamente con vLLM, llama.cpp, Ollama ni TGI en su formato actual.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Bilge-gemma3-27b-translate-mlx-6bit | 27B (no verificado) | no disponible | tr, en | gemma | MLX safetensors 6 bits |
| BILGEM-AI/Bilge-gemma3-27b-translate (base) | 27B (no verificado) | no disponible | tr, en | gemma | safetensors (sin cuantizar) |
| Gemma 3 (familia original de Google) | no disponible | no disponible | multilingue | gemma | safetensors, GGUF y otros |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada. La comparativa se limita a parametros, licencia y formato.

## Limitaciones y advertencias

- El acceso al modelo esta restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargarlo.
- La licencia es la de Gemma (Gemma Terms of Use), que impone restricciones de uso comercial y requiere el cumplimiento de sus terminos; conviene revisarla antes de un despliegue en produccion.
- El modelo esta especializado en traduccion turco-ingles; su rendimiento en otras tareas o idiomas no esta documentado y probablemente sea limitado.
- La cuantizacion de 6 bits puede introducir una ligera perdida de calidad respecto al modelo base sin cuantizar; no se dispone de mediciones al respecto.
- Riesgo de alucinacion inherente a los modelos generativos; no se dispone de evaluaciones especificas para este ajuste.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- El recuento de parametros no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir de el.
- El modelo esta disenado para MLX y Apple Silicon; no es portable directamente a otros runtimes sin conversion.
- El repositorio tiene muy pocas descargas (2) y ningun like, lo que sugiere una validacion comunitaria practicamente nula.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yusufpapurcu/Bilge-gemma3-27b-translate-mlx-6bit
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-gemma3-27b-translate
- Framework MLX: https://github.com/ml-explore/mlx
- Terminos de licencia Gemma: https://ai.google.dev/gemma/terms
