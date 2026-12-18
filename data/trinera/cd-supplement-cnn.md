# Trinera/cd-supplement-cnn

## Resumen

Trinera/cd-supplement-cnn es una red neuronal convolucional (CNN) pequena, de aproximadamente 800 KB, distribuida en formato ONNX y etiquetada para la tarea de clasificacion de imagenes. Su proposito es identificar que tipo de elemento de un CD aparece en un escaneo: la portada (cover), una pagina del libreto (booklet) o el propio disco (imgdisc). Es un modelo de nicho, orientado a la digitalizacion de colecciones de CDs de audio.

El modelo se enmarca en el proyecto dilinka, una herramienta de digitalizacion de audio, y se utiliza para clasificar automaticamente los escaneos de embalaje de CDs. La arquitectura es una CNN de cinco bloques de convolucion con entrada en escala de grises de 128 x 128 pixeles y salida de tres probabilidades. Es relevante por su ligereza (menos de 1 MB) y su despliegue sencillo via ONNX Runtime, aunque su dominio de aplicacion es muy especifico y no dispone de informacion publica sobre datos de entrenamiento, benchmarks ni licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN de 5 bloques de convolucion |
| Parametros totales | no disponible (el autor indica ~800 KB de pesos) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (clasificacion de imagenes) |
| Licencia | no disponible |
| Formato de pesos | ONNX |
| Entrada | uint8, shape (batch, 128, 128), escala de grises |
| Salida | float32, shape (batch, 3): cover, booklet, imgdisc |
| Tamano del repositorio | 0.0 GB (aprox. 800 KB segun la model card) |

## Arquitectura y entrenamiento

El modelo es una CNN compacta compuesta por cinco bloques de convolucion, segun indica la model card del autor. La entrada es una imagen en escala de grises de 128 x 128 pixeles, ajustada manteniendo la relacion de aspecto y centrada sobre fondo negro. La estandarizacion por imagen esta integrada dentro del grafo ONNX, por lo que el consumidor solo necesita proporcionar el tensor uint8.

La salida es un tensor float32 de tres probabilidades correspondientes a las clases cover, booklet e imgdisc, en ese orden. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de ajuste fino o regularizacion. El autor menciona que el entrenamiento y la exportacion se realizan mediante el script `train_supplement_classifier.py` del proyecto page_metadator.

## Capacidades

- Clasificacion de imagenes en tres clases: portada, pagina de libreto y disco.
- Entrada en escala de grises con normalizacion integrada en el grafo ONNX.
- Salida con probabilidades por clase, lo que permite aplicar umbrales de confianza.
- Inferencia ligera y rapida gracias al tamano reducido del modelo.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues.
- No dispone de modo thinking, vision general, audio ni otras capacidades.

## Casos de uso

- Clasificacion automatica de escaneos de CDs: el modelo asigna cada imagen a cover, booklet o imgdisc, lo que permite organizar el material digitalizado sin intervencion manual.
- Integracion en pipelines de digitalizacion (como dilinka): el modelo procesa lotes de escaneos y deja sin etiquetar aquellas imagenes cuya probabilidad maxima sea inferior a 0.9, segun la logica descrita por el autor.
- Archivado y catalogacion de colecciones musicales: permite separar portadas, libretos y discos para generar metadatos y estructuras de carpetas coherentes.
- Control de calidad en procesos de escaneo: las imagenes con baja confianza pueden marcarse para revision manual, detectando escaneos defectuosos o ambiguos.
- Clasificacion en dispositivos con recursos limitados: al ocupar menos de 1 MB y ejecutarse via ONNX Runtime, puede desplegarse en entornos sin GPU.
- Filtrado previo en sistemas de reconocimiento: separar el tipo de elemento antes de aplicar OCR u otras tecnicas especificas por tipo de imagen.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB; el modelo pesa aproximadamente 800 KB y procesa imagenes de 128 x 128 en escala de grises.
- GPU recomendadas: no se requiere GPU; cualquier CPU moderna es suficiente para inferencia.
- Cabe en cualquier GPU de consumo, incluida la gama integrada, y tambien en CPU.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, Java), con soporte opcional de aceleracion por CPU o GPU.
- Latencia y throughput: no disponibles; por el tamano del modelo se espera una latencia muy baja, pero no hay cifras publicadas.

## Comparativa con modelos similares

No disponible. No se han identificado modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido.
- Dominio muy restringido: solo clasifica escaneos de embalaje de CDs en tres clases; no es un modelo de vision general.
- Entrada fija de 128 x 128 en escala de grises: no admite imagenes en color ni resoluciones mayores sin preprocesado.
- Riesgo de clasificacion erronea en escaneos ambiguos o de baja calidad; el autor recomienda aplicar un umbral de confianza de 0.9.
- No se dispone de informacion sobre sesgos, composicion del dataset de entrenamiento ni evaluacion cuantitativa.
- Dependencia del ecosistema ONNX Runtime para su ejecucion.
- El repositorio indica un tamano de 0.0 GB, coherente con el peso aproximado de 800 KB descrito en la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Trinera/cd-supplement-cnn
- Proyecto dilinka y script de entrenamiento (`train_supplement_classifier.py` en page_metadator): no se proporciona URL en la informacion disponible.
