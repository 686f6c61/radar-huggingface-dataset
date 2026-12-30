# Xylolabs/Muse-Glimmer-1.5-30B-Uncensored-MLX-8bit

## Resumen
Muse-Glimmer-1.5-30B-Uncensored-MLX-8bit es una version cuantizada a 8 bits en formato MLX del modelo Muse-Glimmer-1.5-30B de meta-models, publicada por Xylolabs el 20 de diciembre de 2026. El modelo base es multimodal de tipo image-text-to-text, con 30 000 millones de parametros nominales, enfocado a conversacion y generacion de texto a partir de imagenes. La variante "Uncensored" emplea una tecnica de abliteration, que elimina las direcciones de rechazo de los pesos para reducir las negativas a ambas consultas.

La relevancia de esta publicacion es doble: por un lado, ofrece una conversion lista para el framework MLX de Apple, lo que permite inferencia con aceleracion en chips Apple Silicon; por otro, la cuantizacion a 8 bits reduce el peso de 33,5 GB del repositorio frente al modelo en precision completa, facilitando su uso en estaciones de trabajo con memoria unificada de 48 o 64 GB. La model card no detalla idiomas, datos de entrenamiento ni resultados de benchmarks.

El acceso al repositorio esta restringido: requiere aceptar condiciones en Hugging Face antes de descargar los pesos. La licencia declarada es Apache 2.0, aunque las implicaciones de la abliteration sobre el uso comercial deben evaluarse con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text); detalles internos no disponibles |
| Parametros totales | 30 000 millones (nominales, segun el nombre del modelo; recuento sin verificar) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 8 bits en formato MLX |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (safetensors) |
| Repositorio | 33,5 GB |

## Arquitectura y entrenamiento
La informacion disponible solo identifica la arquitectura a nivel funcional: un modelo multimodal de tipo image-text-to-text de 30 000 millones de parametros, derivado de Muse-Glimmer-1.5-30B. Los tags incluyen referencias arxiv (2504.13181 y 2609.19969) y las categorias "quantized" y "abliterated". No se especifican en la informacion proporcionada detalles del numero de capas, dimensiones del modelo, mecanismo de atencion ni del encoder de vision.

El proceso de conversion combina dos intervenciones: cuantizacion a 8 bits para MLX y una abliteration que modifica los pesos del modelo base para eliminar comportamientos de rechazo. No consta informacion sobre el dataset de entrenamiento del modelo original, el uso de RLHF o DPO, ni sobre el proceso concreto de abliteration aplicado por Xylolabs. Tampoco se indica si la cuantizacion se aplico antes o despues de la abliteration.

## Capacidades
- Generacion de texto conversacional multi-turno (pipeline image-text-to-text).
- Comprension de imagenes en entrada, con generacion de texto en salida.
- Comportamiento menos restrictivo que el modelo base gracias a la abliteration, orientado a uso editorial o investigación sin filtros de rechazo.
- No consta soporte documentado de tool calling, function calling ni agentes.
- No consta modo de thinking ni etiquetas think en la informacion proporcionada.
- Capacidades multilingues no documentadas.
- No se documentan capacidades de audio ni generacion de imagenes.

## Casos de uso
- Descripcion y analisis de imagenes en flujos local-first en macOS: con el formato MLX el modelo puede ejecutarse en Apple Silicon sin depender de la nube, utili para prototipos de vision por computador asistida por lenguaje.
- Investigacion sobre alineacion y censura: la variante abliterated permite estudiar como cambia el comportamiento del modelo al eliminar direcciones de rechazo, en entornos academicos con acceso controlado.
- Generacion de contenido editorial sin filtros de rechazo: redaccion de textos sobre temas sensibles donde los filtros estandar bloquean consultas legitimas, con revision humana posterior.
- Asistente multimodal conversacional de escritorio: integracion en aplicaciones Electron o Swift con MLX como backend, aprovechando la memoria unificada de los chips M-series.
- Evaluacion comparativa de cuantizaciones: el modelo sirve como referencia 8-bit frente al modelo base en precision completa para medir degradacion de calidad y latencia.
- Prototipado de pipelines image-text-to-text: con la libreria mlx y la pipeline image-text-to-text de Hugging Face se puede construir un demo de captioning y question answering sobre imagenes antes de migrar a despliegue de mayor escala.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM o memoria unificada estimada: los pesos del repositorio ocupan 33,5 GB; para inferencia hay que sumar KV cache y overhead, por lo que se recomienda al menos 40-48 GB de memoria.
- GPU recomendadas: no disponibles datos especificos; el formato MLX esta orientado a Apple Silicon (M1/M2/M3/M4 Max y Ultra con 48 GB o mas). En GPU NVIDIA seria necesario reconvertir el formato, no sirve directamente.
- Cabe en GPU de consumo con 48 GB o mas (por ejemplo RTX 4090 de 24 GB no es suficiente; RTX A6000 de 48 GB si, aunque la cuantizacion MLX no es su formato nativo).
- Opciones de despliegue: la libreria MLX es la unica via documentada para estos pesos; no constan conversiones GGUF, vLLM ni TGI publicadas por el autor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/Muse-Glimmer-1.5-30B-Uncensored-MLX-8bit | 30 000 M (nominal) | No disponible | MLX 8-bit | Apache 2.0 | Variante abliterated y cuantizada |
| meta-models/Muse-Glimmer-1.5-30B | 30 000 M (nominal) | No disponible | Safetensors (precision completa) | No disponible | Modelo base sin abliteration |
| Otras variantes de Muse-Glimmer | No disponible | No disponible | No disponible | No disponible | No consta informacion |

## Limitaciones y advertencias
- La abliteration puede degradar la calidad general, la coherencia en temas sensibles y la seguridad en produccion: comportamientos indeseados sin filtros de rechazo.
- Riesgo de alucinacion no cuantificado; no hay benchmarks publicados que permitan estimarlo.
- La cuantizacion a 8 bits introduce una perdida de precision adicional respecto al modelo base, no medida en la informacion disponible.
- El acceso al repositorio esta restringido (gated): es necesario aceptar las condiciones en Hugging Face.
- La licencia declarada es Apache 2.0, pero debe revisarse la licencia del modelo base y las condiciones de uso de las derivadas abliterated antes de uso comercial.
- El recuento de parametros aparece en el nombre pero esta marcado como no verificado; no debe asumirse la VRAM en funcion de el sin comprobacion previa.
- Solo esta documentada la ejecucion con MLX: no es directamente usable en servidores Linux con CUDA sin reconversion.
- No consta que el modelo mantenga alineacion con directrices de seguridad: cualquier despliegue en atencion al cliente o produccion requiere capas de moderacion propias.

## Enlaces
- Hugging Face: https://huggingface.co/Xylolabs/Muse-Glimmer-1.5-30B-Uncensored-MLX-8bit
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Paper referenciado 1: https://arxiv.org/abs/2504.13181
- Paper referenciado 2: https://arxiv.org/abs/2609.19969
- Libreria MLX: https://github.com/ml-explore/mlx
- Documentacion de MLX en Hugging Face: https://huggingface.co/docs/hub/mlx
