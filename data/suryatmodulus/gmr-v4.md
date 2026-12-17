# suryatmodulus/gmr-v4

## Resumen

GMR (GNM Mesh Regressor) v4.0 es un modelo de vision por computador desarrollado por Google que predice los parametros 3D de una cabeza humana a partir de una unica imagen RGB recortada de la cara. Sus salidas alimentan directamente el modelo parametrico de cabeza GNM v4.0 (identidad, expresion, rotaciones articulares y traslacion en espacio de camara), lo que permite reconstruccion y seguimiento facial 3D sin necesidad de un pipeline de ajuste iterativo.

Tecnicamente es un Vision Transformer (ViT-L, preentrenado con TIPSv2) a resolucion 252 x 252, acoplado a una cabeza de decodificacion con cross-attention que predice cada grupo de parametros GNM desde un token dedicado. Se distribuye como modelo TFLite en fp32 con batch estatico 1, acompanado de un `metadata.json` con la configuracion de ROI y las firmas de servicio.

Su relevancia radica en que sustituye el ajuste offline clasico de modelos 3DMM por una regresion directa en una sola pasada, con salidas compatibles con el esquema GNM V4_0 HEAD y bajo licencia Apache 2.0, lo que facilita su integracion en pipelines de avatares 3D, telepresencia y animacion facial para VFX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-L, preentrenado con TIPSv2) con cabeza de decodificacion por cross-attention |
| Parametros totales | no disponible (peso del artefacto TFLite fp32: ~1,87 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada fija 252 x 252 x 3) |
| Tipos de cuantizacion | fp32 (unica variante publicada; no se documentan versiones int8/fp16) |
| Idiomas soportados | no aplica (modelo de vision, sin componente de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | TFLite (fp32, batch estatico 1) + `metadata.json` (~1,6 KB) |

## Arquitectura y entrenamiento

GMR Head (`gmr_head_v4_0`) combina un encoder ViT-L preentrenado con TIPSv2 a 252 x 252 con una cabeza transformer de cross-attention. Cada grupo de parametros GNM se predice desde un token dedicado: coeficientes de identidad (253), coeficientes de expresion (383), matrices de rotacion ortonormales 3 x 3 para las 4 articulaciones cinematicas de la cabeza (`ROTMATS`) y traslacion raiz 3D en espacio de camara en metros. Se exportan dos firmas de servicio: `inference` (solo imagen) e `inference_with_camera_to_image` (imagen mas matriz intrinseca pinhole 3 x 3 en espacio de pixeles del recorte ROI).

El entrenamiento combina renderizados sinteticos fotorrealistas de cabezas (identidades 3D diversas, peinados, ropa, accesorios como gafas y sombreros, expresiones y condiciones de iluminacion simuladas) con capturas de estudio multivista sincronizadas de participantes con consentimiento y demografia diversa. La evaluacion se realizo sobre un conjunto balanceado de 7.282 secuencias de video de 149 sujetos (75 mujeres, 74 hombres), midiendo el error medio por punto (MPPE 2D, en pixeles) de las proyecciones 2D de los vertices del mesh GNM reconstruido frente a ground truth 3D multivista proyectado a 2D. No se documenta en la informacion disponible el uso de RLHF, DPO ni tecnicas de alineamiento, ni el numero exacto de tokens o imagenes de entrenamiento.

## Capacidades

- Regresion directa de parametros 3D de cabeza humana desde una unica imagen RGB recortada (252 x 252 x 3, uint8).
- Prediccion de identidad (253 coeficientes PCA), expresion facial (383 coeficientes PCA), rotaciones articulares (4 matrices 3 x 3 ortonormales) y traslacion raiz en espacio de camara.
- Integracion con el modelo parametrico GNM v4.0 (variante HEAD) para reconstruccion y seguimiento facial 3D.
- Extraccion de ROI a partir de imagen completa mediante `roi_from_box(...)` y prediccion por lotes de ROIs con `predict_from_rois(...)` (expansion factor 0,2, padding por replicacion).
- Soporte opcional de intrinsecos de camara pinhole para la firma `inference_with_camera_to_image`.
- Procesamiento de fotogramas de video individuales para seguimiento facial cuadro a cuadro.
- No incluye generacion de texto, razonamiento, codigo, tool calling, agentes ni capacidades multilingues: es un modelo puramente de vision 3D.

## Casos de uso

- Reconstruccion facial 3D en avatares de telepresencia: a partir de un recorte de cara de la webcam, el modelo predice identidad, expresion y pose en una sola pasada, lo que permite animar un avatar GNM en tiempo real sin ajuste iterativo.
- Animacion facial para VFX: sobre secuencias de video, la prediccion por fotograma de coeficientes de expresion y rotaciones articulares alimenta un rig GNM v4.0 para retargeting de actuaciones faciales.
- Anotacion offline de datasets: procesamiento por lotes de imagenes para etiquetar caras con parametros 3D GNM, util en investigacion de vision por computador que necesite ground truth 3D a escala.
- Captura de movimiento facial con multiples vistas: combinando predicciones por vista con intrinsecos de camara (`inference_with_camera_to_image`) se pueden fusionar reconstrucciones para aumentar la fidelidad geometrica.
- Filtros y efectos de realidad aumentada: superposicion de accesorios o maquillaje virtual anclados al mesh GNM reconstruido a partir de la camara del dispositivo.
- Analisis de expresion facial en estudios de interaccion: extraccion de coeficientes de expresion (383 dimensiones) como representacion compacta para clasificacion o analisis de emociones en video.
- Prototipado de digital humans: generacion rapida de cabezas 3D personalizadas a partir de una foto para pipelines de creacion de personajes digitales.

## Benchmarks y rendimiento

La model card describe una evaluacion con MPPE 2D (error medio por punto en pixeles) sobre 7.282 secuencias, desglosada por genero, franjas de edad (13-19, 20-35, 36-55, 56+), 8 categorias etnicas y Monk Skin Tone (MST 1-10). Sin embargo, la tabla de resultados cuantitativos aparece truncada en la informacion proporcionada, por lo que no se dispone de las cifras numericas.

No se han publicado resultados de benchmarks numericos completos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el artefacto TFLite fp32 ocupa ~1,87 GB, por lo que se requiere al menos ~2-3 GB de memoria para cargar el modelo y ejecutar inferencia con batch 1.
- GPU recomendadas: no se especifican en la documentacion; al ser TFLite, es compatible con aceleracion por GPU movil (GPU delegate) y con CPU. Para alto throughput en servidor se puede usar cualquier GPU con >=4 GB de VRAM.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna (por ejemplo, GTX 1060 6 GB o superiores) y tambien en dispositivos moviles con GPU delegate.
- Opciones de despliegue: TFLite Runtime (Python, C++, Android, iOS), con soporte de GPU delegate; el SDK de GNM (`gnm.prediction.predictors.gmr`) descarga y cachea el modelo desde un mirror HTTP, Hugging Face o Kaggle.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GMR v4.0 (GNM Mesh Regressor) | no disponible (ViT-L, ~1,87 GB fp32) | Imagen 252 x 252 x 3 | Regresion de parametros GNM v4.0 | Apache 2.0 | TFLite en Hugging Face / Kaggle |
| Modelos 3DMM clasicos (p. ej. ajuste de FLAME o BFM) | no disponible | Imagen + optimizacion iterativa | Ajuste parametrico de cara | variable segun modelo | Implementaciones de investigacion |
| Otros regresores de cabezas 3D basados en ViT | no disponible | Imagen | Prediccion de parametros 3D | variable | no disponible |

No se dispone en la informacion proporcionada de comparativas cuantitativas con alternativas concretas; los modelos citados se incluyen solo como referencia de categoria.

## Limitaciones y advertencias

- Requiere un recorte (bounding box) alrededor de una unica cara humana; no es un detector multi-persona ni funciona sobre imagenes sin recortar.
- Uso biometrico y de vigilancia fuera de alcance: no esta soportado para reconocimiento facial, perfilado biometrico ni vigilancia.
- No apto para diagnostico medico ni evaluacion sanitaria.
- Solo se publica una variante en fp32 con batch estatico 1; no hay versiones cuantizadas documentadas, lo que limita el despliegue en dispositivos con poca memoria.
- La evaluacion se centra en MPPE 2D de proyecciones de vertices; no se reportan metricas de error 3D absoluto ni de profundidad en la informacion disponible.
- Al depender de un modelo parametrico (GNM v4.0) y de un esquema de ROI concreto (expansion factor 0,2), los resultados son sensibles a la calidad del recorte y a la calibracion de la camara.
- Riesgo de sesgo demografico: aunque se evalua por genero, edad, etnia y tono de piel, no se dispone de las cifras para valorar la equidad cuantitativamente.
- La fecha de creacion del repositorio (2026-12-17) y el hecho de que no tenga descargas ni likes sugieren que es un artefacto reciente o poco validado por la comunidad; conviene verificar su procedencia antes de usarlo en produccion.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin garantias; revisar las condiciones del proyecto GNM de Google para dependencias asociadas.

## Enlaces

- Hugging Face: https://huggingface.co/suryatmodulus/gmr-v4
- Repositorio GitHub de GNM: https://github.com/google/GNM
- Licencia Apache 2.0: https://opensource.org/licenses/Apache-2.0
