# nitpicky-app/gector-deberta-large-5k-onnx

## Resumen

El modelo `nitpicky-app/gector-deberta-large-5k-onnx` es una conversion a formato ONNX (16 bits) del modelo de correccion gramatical GECToR basado en DeBERTa-large, originalmente publicado por el autor `gotutiyan` bajo el identificador `gotutiyan/gector-deberta-large-5k`. Esta version no ha sido reentrenada: unicamente se ha exportado a ONNX para su uso en inferencia optimizada, y forma parte de la infraestructura del proyecto Nitpicky, una herramienta de correccion de texto en ingles.

La relevancia de esta ficha radica en que el modelo combina dos elementos practicos: por un lado, la arquitectura encoder-only de DeBERTa-large aplicada a la tarea de Grammatical Error Correction (GEC) mediante el paradigma GECToR (prediccion de ediciones token a token en lugar de generacion secuencial); por otro, el empaquetado en ONNX con cuantizacion de 16 bits que reduce el peso del repositorio a 0,8 GB y facilita el despliegue en entornos de produccion sin necesidad de frameworks de entrenamiento.

El modelo esta orientado exclusivamente al idioma ingles y su licencia es "other", con una restriccion explicita del autor de uso unicamente no comercial. No se dispone de datos publicados sobre numero de parametros exactos, longitud de contexto, benchmarks ni cuantizaciones adicionales mas alla de la exportacion ONNX de 16 bits descrita en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-only (DeBERTa-large, tarea GECToR) |
| Parametros totales | no disponible (modelo base DeBERTa-large; cifra exacta no publicada en la informacion disponible) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | ONNX en 16 bits (conversion de la model card); no se detallan otras variantes |
| Idiomas soportados | ingles (en) |
| Licencia | other (uso no comercial, segun indicacion del autor) |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura DeBERTa-large en configuracion encoder-only del modelo base `gotutiyan/gector-deberta-large-5k`. Sobre esa representacion se aplica el paradigma GECToR, que reformula la correccion gramatical como una tarea de etiquetado secuencial: en lugar de generar texto libre, el modelo predice para cada token un conjunto de operaciones de edicion (mantener, reemplazar, insertar, eliminar, fusionar o dividir) condicionadas por etiquetas especiales. La inferencia itera hasta que no se detectan ediciones adicionales o se alcanza el limite de iteraciones configurado.

La model card no documenta el volumen de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO, que en un modelo encoder-only de correccion no resultan aplicables en el sentido habitual. Tampoco se detallan innovaciones adicionales mas alla del propio paradigma GECToR. Como unico hiperparametro operativo relevante se menciona `min_error_prob` en `config.json` con valor 0,7: se trata del umbral de estriccion que usa Nitpicky, mientras que los autores del modelo base emplean 0,6, un valor ligeramente mas permisivo que produce mas correcciones.

El proceso de conversion a ONNX no ha implicado entrenamiento adicional; es una transformacion de formato y precision (16 bits) que facilita la ejecucion con runtimes de inferencia compatibles con ONNX y reduce el tamano del repositorio a 0,8 GB.

## Capacidades

- Correccion gramatical en ingles mediante prediccion de ediciones token a token (paradigma GECToR).
- Deteccion de errores ortograficos, de puntuacion y de concordancia en texto en ingles.
- Iteracion de edicion controlada por el umbral `min_error_prob` configurable (0,6 por defecto en los autores, 0,7 en Nitpicky).
- Inferencia optimizada mediante formato ONNX en 16 bits, compatible con runtimes que soportan el formato.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- No se documenta capacidad multilingue: unicamente ingles.
- No se documentan capacidades de vision, audio, modo thinking ni generacion libre de texto.

## Casos de uso

- Correccion de textos academicos y profesionales en ingles: el modelo aplica ediciones gramaticales y ortograficas sobre el texto de entrada, y su integracion en ONNX permite ejecutarlo localmente en el flujo de edicion sin enviar el contenido a servicios externos.
- Revision automatizada de articulos y contenidos web: gracias a su naturaleza encoder-only y al empaquetado ONNX, puede integrarse en pipelines de prepublicacion que marcan errores antes del lanzamiento editorial.
- Procesamiento por lotes de documentacion tecnica en ingles: la ejecucion ONNX permite desplegar el modelo en servidores de CPU o GPU sin dependencias de PyTorch, lo que reduce la huella del entorno de produccion.
- Integracion en editores de texto y extensiones de navegador: el formato ONNX y el tamano de 0,8 GB lo hacen viable para su descarga y ejecucion local por parte de clientes que necesitan sugerencias de correccion sin latencia de red.
- Feedback educativo para estudiantes de ingles: el modelo puede señalar errores gramaticales de forma iterativa, y el umbral `min_error_prob` permite ajustar el nivel de estriccion de las correcciones que se muestran.
- Preprocesado de datasets de texto para entrenamiento o analisis: se puede usar para limpiar correcciones gramaticales en corpus en ingles antes de otras tareas de NLP, aprovechando el formato ONNX para paralelizar la inferencia en lotes.
- Filtro de calidad en plataformas de publicacion de contenido generado por usuarios: el modelo puede marcar textos con numerosos errores como candidatos a revision manual antes de su publicacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa 0,8 GB en formato ONNX de 16 bits, por lo que la huella en memoria sera del orden de esa magnitud mas el overhead de activaciones, que no se detalla.
- GPU recomendadas: no disponible. Por tamano (derivado de DeBERTa-large en 16 bits) y naturaleza encoder-only, cabe esperar compatibilidad con GPUs consumer de gama media y alta (por ejemplo, RTX 3060 o superiores) y con GPUs de datacenter (A100, H100), aunque la model card no lo verifica.
- Cabe en consumer GPU: si, por dimension del artefacto (0,8 GB en ONNX 16 bits), aunque no se especifica VRAM exacta ni se listan modelos concretos.
- Opciones de despliegue: runtime de ONNX Runtime y entornos compatibles con el formato ONNX; el proyecto Nitpicky descarga los ficheros directamente. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que en principio no son compatibles con el formato ONNX o estan orientados a modelos generativos.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Contexto | Licencia | Formato | Idiomas |
|---|---|---|---|---|---|---|
| nitpicky-app/gector-deberta-large-5k-onnx | DeBERTa-large GECToR (encoder-only) | no disponible | no disponible | other (no comercial) | ONNX | en |
| gotutiyan/gector-deberta-large-5k (modelo base) | DeBERTa-large GECToR (encoder-only) | no disponible | no disponible | other (no comercial) | Pesos originales del autor, no detallados en la informacion | en |

No se dispone de informacion sobre otros modelos comparables (por ejemplo, otras variantes GECToR o modelos GEC de la misma categoria) en la informacion proporcionada; por tanto, la comparativa se limita al modelo base frente a su conversion ONNX.

## Limitaciones y advertencias

- Solo soporta ingles: no debe emplearse para correccion gramatical en castellano ni en otros idiomas.
- Licencia "other" con restriccion explicita de uso no comercial, segun indican los autores del modelo base y recoge la model card. Cualquier despliegue comercial queda prohibido sin autorizacion expresa.
- No se han publicado benchmarks ni evaluaciones cuantitativas verificables, por lo que no es posible estimar su rendimiento frente a alternativas.
- Se desconoce la longitud de contexto efectiva: los textos largos pueden requerir truncado o segmentacion, cuyo impacto en la calidad de las correcciones no esta documentado.
- Como todo modelo de correccion basado en clasificacion de ediciones, puede introducir cambios innecesarios o incorrectos en funcion del umbral `min_error_prob`; el valor 0,7 de Nitpicky es mas conservador que el 0,6 de los autores y puede omitir errores menos evidentes.
- No se documentan sesgos conocidos, pero al ser un modelo DeBERTa entrenado con datos en ingles, cabe esperar sesgos propios del dominio de entrenamiento no especificado.
- La ausencia de datos sobre datos de entrenamiento impide auditar potenciales problematicas de privacidad, contaminacion de datos o sobreajuste a distribuciones concretas.
- Es un artefacto derivado sin entrenamiento adicional: cualquier mejora o defecto proviene del modelo base `gotutiyan/gector-deberta-large-5k`.
- No apto para tareas generativas: su paradigma GECToR no genera texto libre y no debe emplearse en aplicaciones de chat, resumen o razonamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nitpicky-app/gector-deberta-large-5k-onnx
- Modelo base: https://huggingface.co/gotutiyan/gector-deberta-large-5k
- Repositorio del proyecto Nitpicky: https://github.com/nitpicky-app/nitpicky
