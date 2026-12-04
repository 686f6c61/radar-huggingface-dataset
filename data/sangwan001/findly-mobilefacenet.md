# sangwan001/findly-mobilefacenet

## Resumen

Findly MobileFaceNet es un modelo de reconocimiento facial (face recognition) empaquetado como un unico fichero ONNX de 4,3 MB. No es un modelo de lenguaje: es una red convolucional ligera disenada para extraer embeddings faciales y verificar identidades. El autor, sangwan001, actua aqui como redistribuidor: el modelo original procede del Qualcomm AI Hub (release universal float ONNX v0.68.0), que a su vez se basa en la implementacion de MobileFaceNet de foamliu.

La relevancia de esta ficha es acotada y conviene dejarla clara desde el principio. El repositorio no aporta pesos nuevos ni reentrena nada: el autor indica explicitamente que se limito a incrustar los datos tensoriales externos en un unico ONNX para que funcione como fichero autonomo. No hay model card propia con detalles de entrenamiento, dataset o metricas, y el repositorio tiene 0 descargas y 0 likes en el momento de la consulta.

Por tanto, esta ficha documenta un artefacto de despliegue (un grafo ONNX listo para Android/edge) mas que un modelo con contribucion cientifica. Para detalles de arquitectura y entrenamiento hay que remitirse a la model card upstream de Qualcomm y al repositorio de foamliu, enlazados mas abajo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MobileFaceNet (CNN ligera para reconocimiento facial; detalles exactos no disponibles en la informacion proporcionada) |
| Parametros totales | no disponible (el fichero ONNX ocupa 4.319.820 bytes) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible; el release de origen es float ONNX (sin cuantizar) |
| Idiomas soportados | no aplica (procesa imagenes, no texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (fichero unico con datos tensoriales incrustados) |

## Arquitectura y entrenamiento

El modelo es una red convolucional MobileFaceNet, una familia de arquitecturas disenada para reconocimiento facial eficiente en dispositivos moviles. Segun la model card, Qualcomm tomo como base la implementacion de foamliu y la publico en su AI Hub. Findly no ha reentrenado, cuantizado ni modificado los pesos: solo ha repaquetado el ONNX incrustando los datos tensoriales externos. El SHA-256 del archivo fuente original es `a768d3a279973aa366b36186f273fcfa060e8da59845fc139157d656fd7b163c`, y el del ONNX resultante es `de7150c674bf0102a5dd35967beec8c69b784051fed4de0ff0b685354dbd5b52`.

No se dispone en la informacion proporcionada de datos sobre el conjunto de entrenamiento, numero de identidades, funcion de perdida (habitualmente ArcFace o similar en esta familia) ni proceso de optimizacion. Cualquier afirmacion al respecto seria especulativa y se omite.

## Capacidades

- Extraccion de embeddings faciales a partir de imagenes de rostro (salida tipica: vector de caracteristicas para comparacion por distancia coseno o euclidea).
- Verificacion de identidad (1:1) y, con un indice externo, identificacion (1:N).
- Inferencia en dispositivo: el formato ONNX y el tamano reducido permiten ejecucion en Android y entornos edge.
- No soporta generacion de texto, razonamiento, codigo ni matematicas.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues (no procesa lenguaje).
- No dispone de modo thinking, vision general, audio ni otras capacidades multimodales mas alla del reconocimiento facial.

## Casos de uso

- Control de acceso en aplicaciones Android: el ONNX de 4,3 MB puede integrarse en una app movil para verificar al usuario contra un embedding almacenado localmente, sin enviar imagenes a un servidor.
- Autenticacion en kioscos o terminales de punto de venta: inferencia local con latencia baja y sin dependencia de red.
- Etiquetado de fotos en galerias personales: calculo de embeddings en dispositivo y agrupacion por similitud para organizar albumes.
- Verificacion de identidad en procesos de onboarding: comparacion entre una selfie y la foto de un documento, con el modelo como extractor de caracteristicas y un umbral de decision definido por la aplicacion.
- Sistemas de asistencia presencial: reconocimiento de empleados o clientes habituales en recepciones y comercios, siempre con base legal y consentimiento.
- Pruebas de concepto de vision en edge: al ser un unico fichero ONNX sin dependencias externas, sirve para validar pipelines de inferencia (ONNX Runtime, NNAPI, etc.) antes de adoptar un modelo mayor.
- Filtrado previo en pipelines de videovigilancia con cumplimiento normativo: deteccion y agrupacion de rostros para revision humana, no para identificacion automatica masiva.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de precision (LFW, MegaFace, etc.), latencia ni throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; el fichero ONNX ocupa 4,3 MB en float, por lo que cabe en cualquier GPU consumer y en memoria de telefono.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU y en aceleradores moviles (NNAPI, Qualcomm Hexagon, etc.).
- Cabe en GPU consumer: si, en cualquier modelo (RTX 3050 o inferior incluidos); tambien en CPU.
- Opciones de despliegue: ONNX Runtime (incluido ONNX Runtime Mobile), ejecucion via NNAPI en Android, y conversores a otros runtimes (TFLite, CoreML) mediante herramientas externas.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Findly MobileFaceNet (este) | no disponible (ONNX 4,3 MB) | no aplica | no disponible | Apache-2.0 | HF, 0 descargas |
| Qualcomm MobileFaceNet (upstream) | no disponible | no aplica | no disponible en esta ficha | ver model card upstream | HF (qualcomm/MobileFaceNet) |
| MobileFaceNet de foamliu | no disponible | no aplica | no disponible en esta ficha | ver repositorio upstream | GitHub |

No se dispone de datos de rendimiento comparables en la informacion proporcionada; la comparativa se limita a procedencia y licencia.

## Limitaciones y advertencias

- El repositorio no aporta model card propia con detalles de entrenamiento, dataset ni metricas; la trazabilidad depende de la model card upstream de Qualcomm.
- Riesgo de sesgo: los modelos de reconocimiento facial pueden presentar disparidad de precision entre demografias; no hay datos en la informacion proporcionada para evaluarlo.
- Riesgo de falsos positivos y negativos: sin umbrales documentados ni curvas ROC, la aplicacion debe calibrar su propia politica de decision.
- Limitaciones de contexto e idioma: no aplica, pero conviene recordar que el modelo solo procesa rostros; no valida documentos, no detecta vivacidad (liveness) y no sustituye a un sistema antifraude.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero se deben conservar los avisos de atribucion a Qualcomm y a foamliu.
- Caveat para produccion: el modelo se distribuye como mirror sin garantias del autor del repositorio; conviene verificar los hashes SHA-256 indicados antes de desplegarlo.
- Consideraciones legales: el reconocimiento facial esta sujeto a normativa de proteccion de datos (RGPD, AI Act) y requiere base juridica y evaluacion de impacto en muchos casos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/sangwan001/findly-mobilefacenet
- Modelo upstream de Qualcomm: https://huggingface.co/qualcomm/MobileFaceNet
- Release assets de Qualcomm (v0.68.0): https://huggingface.co/qualcomm/MobileFaceNet/blob/c2347ba8f4c3aefab4021b93d6981fea53105677/release_assets.json
- Implementacion de referencia de foamliu: https://github.com/foamliu/MobileFaceNet
