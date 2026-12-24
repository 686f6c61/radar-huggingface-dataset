# Neurobrix/medgemma-2-26B-A4B-it-nbx

## Resumen

MedGemma-2-26B-A4B-it-nbx es una redistribucion del modelo multimodal medico google/medgemma-2-26B-A4B-it, publicada por Neurobrix (autor: Neurobrix) en Hugging Face. El modelo original es un modelo de tipo image-text-to-text orientado al ambito sanitario, desarrollado por Google, y esta version concreta se distribuye bajo la libreria propia `neurobrix` con soporte declarado para inferencia local con Triton. El repositorio ocupa 106,3 GB y se encuentra en acceso restringido: es necesario aceptar las condiciones de uso en Hugging Face antes de descargarlo.

El identificador "26B-A4B" indica una arquitectura de mezcla de expertos (MoE) con aproximadamente 26.000 millones de parametros totales y unos 4.000 millones activos por token, lo que situa al modelo en la franja de modelos de gran capacidad pero con coste de inferencia reducido por paso. La variante "it" corresponde a una version ajustada para instrucciones. Al tratarse de un modelo medico multimodal, su interes principal reside en tareas que combinan imagen (por ejemplo, radiografias o imagenes clinicas) y texto.

La relevancia de esta ficha radica en que se trata de una redistribucion muy reciente (creada el 21 de diciembre de 2026 y actualizada el 23 de diciembre de 2026) con apenas 5 descargas y 0 likes. No hay informacion publica sobre idiomas, cuantizaciones ni resultados de benchmarks en los datos disponibles, por lo que muchas casillas de la especificacion quedan como "no disponible". La licencia heredada del modelo base, health-ai-developer-foundations, impone condiciones especificas para uso sanitario que deben revisarse con detalle antes de cualquier despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) de tipo transformer multimodal image-text-to-text, segun el identificador "26B-A4B" del modelo base |
| Parametros totales | Aproximadamente 26.000 millones (deducido del identificador "26B" del modelo base) |
| Parametros activos | Aproximadamente 4.000 millones (deducido del identificador "A4B" del modelo base) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | health-ai-developer-foundations (etiqueta `license:other` en Hugging Face) |
| Formato de pesos | No disponible; el repo ocupa 106,3 GB y la libreria declarada es `neurobrix` |

## Arquitectura y entrenamiento

La arquitectura del modelo base google/medgemma-2-26B-A4B-it es de mezcla de expertos (MoE) multimodal, tal como se desprende de la nomenclatura "26B-A4B" y de la etiqueta `pipeline: image-text-to-text`. Esto implica que el modelo procesa simultaneamente imagenes y texto y genera texto como salida, con un total de parametros del orden de 26.000 millones de los cuales solo una fraccion (aproximadamente 4.000 millones) se activa por token. No se dispone de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO en el modelo base, ya que esa informacion no figura en los datos proporcionados.

La version redistribuida por Neurobrix anade la etiqueta `triton`, lo que sugiere que el repositorio incluye kernels o rutas de ejecucion optimizadas para GPU mediante Triton, y la etiqueta `local-inference`, que apunta a un enfoque de despliegue en local. La libreria `neurobrix` es la declarada en la metadata del repositorio, lo que indica que la carga del modelo se realiza a traves de ese paquete en lugar de bibliotecas estandar como transformers. No hay informacion disponible sobre innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, modos de razonamiento u otras) en el modelo redistribuido.

## Capacidades

- Generacion de texto multimodal: la etiqueta `image-text-to-text` indica que el modelo acepta imagenes y texto como entrada y produce texto como salida.
- Ambito medico: las etiquetas `medical` del repositorio y el nombre del modelo base (MedGemma) apuntan a un ajuste orientado a tareas de salud, como interpretacion de imagenes clinicas y respuesta a preguntas de dominio medico.
- Version de instrucciones: el sufijo `-it` del modelo base corresponde a una variante ajustada para seguir instrucciones.
- Soporte de tool calling o function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; la metadata indica explicitamente que no hay idiomas disponibles.
- Capacidades especiales (modo de pensamiento, audio, vision): solo se confirma el procesamiento de imagenes y texto; no hay informacion sobre audio ni sobre etiquetas think.

## Casos de uso

- Apoyo a la lectura de imagenes medicas en entornos de investigacion: el modelo puede recibir una imagen (por ejemplo, una radiografia o una fotografia de una lesion) junto con una pregunta en texto y devolver una descripcion o interpretacion preliminar. Es adecuado porque su pipeline declarado es image-text-to-text y su base esta ajustada al dominio medico, pero siempre como herramienta de apoyo y no como sustituto del criterio clinico.
- Generacion de informes estructurados a partir de hallazgos: dado un conjunto de observaciones en texto acompanadas de imagenes, el modelo puede redactar borradores de informes o resumenes. La condicion de instrucciones (`-it`) favorece este uso.
- Asistente de documentacion clinica: integrado en un flujo interno, el modelo puede responder preguntas sobre guias o protocolos textuales y resumir historiales, siempre que se haya validado su comportamiento en el idioma y dominio concretos, dado que los idiomas soportados no estan disponibles.
- Investigacion academica sobre modelos medicos multimodales: el modelo sirve como objeto de estudio para evaluar el comportamiento de arquitecturas MoE (26B totales, 4B activos) en tareas de vision y lenguaje aplicadas a salud.
- Prototipos de inferencia local con Triton: la etiqueta `triton` y la libreria `neurobrix` apuntan a escenarios donde el equipo quiere ejecutar el modelo en infraestructura propia con kernels optimizados, por ejemplo en un nodo GPU dedicado dentro de una red aislada.
- Evaluacion comparativa frente al modelo base original: al derivar de google/medgemma-2-26B-A4B-it, puede usarse para medir si la redistribucion con soporte neurobrix/triton mantiene la calidad del original en un conjunto de pruebas propio.
- Generacion de codigo y matematicas: no hay evidencia en los datos proporcionados de que el modelo haya sido ajustado para estas tareas, por lo que no se recomienda como caso de uso principal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa basada en el tamano del repositorio (106,3 GB), los pesos completos en precision de 16 bits de un modelo MoE de unos 26.000 millones de parametros ocuparian del orden de 50 a 55 GB, mientras que una cuantizacion a 8 bits reduciria el peso a unos 26 a 30 GB y a 4 bits a unos 13 a 15 GB. Estas cifras son estimaciones derivadas del tamano, no datos confirmados por el autor.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por el volumen del repositorio, el modelo completo no cabe en GPUs de consumo de 24 GB sin cuantizacion ni descarga de pesos por capas; seria necesario hardware de centro de datos o cuantizacion agresiva.
- Compatibilidad con GPU de consumo: no confirmada; con cuantizacion a 4 bits podria ser viable en GPUs de 24 GB como la RTX 4090, pero es una inferencia no verificada.
- Opciones de despliegue: la libreria declarada es `neurobrix`, con soporte de Triton; no se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Neurobrix/medgemma-2-26B-A4B-it-nbx | Aprox. 26B totales / 4B activos (MoE) | No disponible | No disponible | health-ai-developer-foundations | Acceso restringido (gated) en Hugging Face |
| google/medgemma-2-26B-A4B-it (modelo base) | Aprox. 26B totales / 4B activos (MoE) | No disponible | No disponible | health-ai-developer-foundations | No disponible en los datos proporcionados |

No se dispone de informacion sobre otros modelos comparables de la misma categoria en los datos proporcionados.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada. Al tratarse de un modelo de dominio medico, es esperable que herede sesgos de los datos clinicos de entrenamiento del modelo base, pero no hay documentacion al respecto en esta ficha.
- Riesgo de alucinacion: no hay datos especificos para esta redistribucion. En modelos medicos, el riesgo de generar afirmaciones clinicas incorrectas es critico y exige validacion humana obligatoria.
- Limitaciones de contexto o idioma: la longitud de contexto no esta disponible y la metadata no declara idiomas soportados, lo que impide garantizar un rendimiento adecuado en castellano u otros idiomas.
- Restricciones de licencia: la licencia health-ai-developer-foundations impone condiciones especificas para el uso de modelos de salud; deben revisarse antes de cualquier uso comercial o clinico. El acceso al repositorio es restringido y requiere aceptar condiciones en Hugging Face.
- Caveats para produccion: el modelo es una redistribucion reciente con 5 descargas y 0 likes, sin benchmarks publicados ni documentacion de cuantizaciones; no se recomienda su uso en produccion sin una evaluacion propia previa. El tamano del repositorio (106,3 GB) implica requisitos de almacenamiento y transferencia considerables. La dependencia de la libreria propietaria `neurobrix` puede limitar la portabilidad frente a ecosistemas estandar.

## Enlaces

- Hugging Face: https://huggingface.co/Neurobrix/medgemma-2-26B-A4B-it-nbx
- Modelo base: https://huggingface.co/google/medgemma-2-26B-A4B-it
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion proporcionada.
