# RayNene/gnm-v4

## Resumen

GNM v4.0 (Generative aNthropometric Model) es un modelo estadistico parametrico 3D de la cabeza humana desarrollado por Google, publicado como pesos oficiales en el repositorio `RayNene/gnm-v4` de Hugging Face. No es un modelo de lenguaje: es un 3D Morphable Model (3DMM) entrenado sobre un gran conjunto de escaneos 3D de alta resolucion que permite control desacoplado y de grano fino sobre identidad facial, expresiones, pose de cabeza y anatomia interna (globos oculares, dientes, encias y lengua).

Resuelve el problema de representar geometria humana de forma compacta y controlable para vision por computador, graficos y realidad extendida. Su relevancia radica en que ofrece una representacion parametrica con backend unificado para NumPy, JAX, PyTorch y TensorFlow, mapeos UV multicapa con soporte UDIM y muestreo semantico de parametros de identidad y expresion mediante `IdentitySampler` y `ExpressionSampler` preentrenados.

El repositorio tiene un tamano de 0,2 GB e incluye tres ficheros de pesos: variantes Head, Body (preview) y OpenXR Head. La version documentada es la 4.0, con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo estadistico parametrico 3D (3DMM) basado en escaneos 3D de alta resolucion; espacios de parametros ortogonales (identidad, expresion, pose/rotaciones articulares y traslacion) |
| Parametros totales | no disponible (no se publican recuentos de parametros; el repo pesa 0,2 GB) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica |
| Tipos de cuantizacion | no disponible; los pesos se distribuyen en formato `.npz` (NumPy) |
| Idiomas soportados | no disponible (modelo geometria, no lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.npz` (NumPy); variantes `gnm_body.npz`, `gnm_head.npz`, `gnm_openxr_head.npz` con checksums SHA-256 publicados |

## Arquitectura y entrenamiento

GNM es una representacion parametrica de la geometria humana aprendida a partir de un gran conjunto de escaneos 3D de alta resolucion. El modelo descompone la malla en espacios de parametros desacoplados y ortogonales: identidad (proporciones especificas del sujeto de cabeza, globo ocular y dientes), expresion (blendshapes sobre ojos, mitad inferior del rostro, lengua e iris), pose de cabeza y rotaciones articulares (cuello y mirada binocular en formato eje-angulo) y traslacion global en coordenadas cartesianas 3D.

La malla generada es densa e incluye piel craneal/facial y de cuello, estructuras internas del globo ocular (esclera, pupila, iris y cornea externa), denticion superior e inferior articulada y superficie lingual con soporte de deformacion intramandibular y articulaciones del habla. Proporciona mapeos UV estructurados para topologia de cuadrilateros (`quad_uvs`, forma `[Q, 4, 2]`) y triangulada (`triangle_uvs`, forma `[T, 3, 2]`) en seis regiones logicas, ademas de un layout UDIM recomendado (`quad_uvs_udim`, `triangle_uvs_udim`) con los mosaicos `1001`–`1007`. Los coeficientes de identidad de Head no son intercambiables con los de Body, que emplea rotaciones alineadas a huesos y una base de identidad separada. No se detallan en la informacion disponible el numero de tokens, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generacion de malla 3D densa de la cabeza humana con piel craneal, facial y de cuello.
- Anatomia interna controlable: globos oculares (esclera, pupila, iris, cornea externa), dientes y encias articulados, y lengua articulada.
- Control desacoplado de identidad, expresion, pose de cabeza, rotaciones articulares (cuello y mirada binocular) y traslacion.
- Blendshapes de expresion sobre ojos, mitad inferior del rostro, lengua e iris.
- Mapeo UV multitopologia (cuadrilateros y triangulos) con layout UDIM en siete mosaicos.
- Backends nativos unificados para NumPy, JAX, PyTorch y TensorFlow.
- Muestreo semantico de parametros mediante los modelos preentrenados `IdentitySampler` y `ExpressionSampler`.
- Variante Body (preview) que combina cuerpo, manos y rostro en una sola malla.
- Variante OpenXR Head orientada a seguimiento de cabeza.
- No es un modelo de lenguaje: no tiene generacion de texto, tool calling ni capacidades multilingues.

## Casos de uso

- Animacion facial en produccion audiovisual: los blendshapes de expresion y la rotacion articular permiten dirigir actuaciones faciales de personajes digitales a partir de parametros de identidad fijos y curvas de animacion.
- Seguimiento de cabeza en XR: la variante `gnm_openxr_head.npz` se cargaria con el backend correspondiente para estimar pose de cabeza y oculares en aplicaciones de realidad extendida, como demuestra la muestra XR Blocks GNM Head.
- Generacion de avatares personalizados: el `IdentitySampler` preentrenado permitiria muestrear identidades de alto nivel por etiquetas (por ejemplo, grupos demograficos o morfologias) para crear catalogos de avatares sin escaneos propios.
- Reconstruccion 3D a partir de imagen o video: encajando los parametros de identidad, expresion y pose de GNM sobre observaciones 2D se obtendria una malla facial coherente para telepresencia o analisis biomedico, aprovechando los espacios ortogonales.
- Investigacion en vision por computador y graficos: los 3DMM son la base de pipelines de reconstruccion facial, retargeting y sintesis de datos; GNM v4 serviria como referencia actualizada con anatomia interna explota para tareas que requieren boca y ojos realistas (habla, mirada).
- Prototipado de odontologia o logopedia digital: la denticion articulada y la lengua con deformacion intramandibular permiten simular apertura mandibular y articulaciones del habla en herramientas de formacion.
- Integracion en motores y pipelines de render: los UV UDIM por region (1001–1007) permitirian pintar texturas independientes por region y resolverlas en herramientas DCC estandar; calculando el layout UDIM en runtime desde los grupos de vertices, no se necesita almacenar texturas en el fichero `.npz`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card describe capacidades y estructura de ficheros, pero no incluye metricas cuantitativas de reconstruccion, error geometrico ni comparativas numericas con otros 3DMM.

## Requisitos de hardware

- Inferencia en CPU: viabilidad plausible dado que los pesos suman 0,2 GB en `.npz` y el backend NumPy es nativo; no se especifican cifras de latencia.
- VRAM estimada: no disponible en la informacion proporcionada; el tamano de 0,2 GB sugiere que el modelo no deberia ser restrictivo en memoria, pero no hay mediciones.
- GPU recomendadas: no disponibles; al ser un modelo de geometria pequeno, cualquier GPU consumer reciente seria un candidato a priori, sin datos publicados que lo confirmen.
- Cabe en GPU consumer: no se dispone de datos concretos; el repo de 0,2 GB cabe en memoria de cualquier GPU moderna, pero no hay benchmarks.
- Opciones de despliegue: paquete Python `google-gnm` instalado desde el repositorio GitHub, con extras `.[jax]`, `.[pytorch]` y `.[all]`; backends nativos NumPy, JAX, PyTorch y TensorFlow.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| GNM v4.0 (Google) | 3DMM de cabeza con anatomia interna | no disponible (repo 0,2 GB) | no aplica | sin benchmarks publicados | Apache 2.0 | Hugging Face (RayNene/gnm-v4), Kaggle Models, GitHub |
| FLAME / otros 3DMM faciales | 3DMM de cabeza | no disponible en la informacion | no aplica | no disponible | no disponible | no disponible |
| SMPL-X (cuerpo+manos+rostro) | Modelo parametrico corporal | no disponible en la informacion | no aplica | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la informacion proporcionada para establecer una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos en la informacion disponible; al entrenarse con escaneos 3D, la cobertura demografica del dataset de entrenamiento podria condicionar la representacion de identidades fuera de su distribucion.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto; el equivalente seria el error de reconstruccion geometrica o de extrapolacion de parametros fuera de rango, no cuantificado.
- Limitaciones de contexto o idioma: no aplica; el modelo no procesa lenguaje.
- Restricciones de licencia: Apache 2.0, permisiva y apta para uso comercial y academico, segun la propia model card.
- Caveats de produccion: los coeficientes de identidad de Head no son intercambiables con los de Body; Body esta marcado como "preview". Los UV UDIM se calculan en runtime y no estan almacenados en el `.npz`; la documentacion recomienda usarlos frente a `quad_uvs` y `triangle_uvs`, que se conservan por compatibilidad. Verificar los checksums SHA-256 publicados al descargar los pesos.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el campo `pipeline` no esta disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RayNene/gnm-v4
- Modelo oficial en Hugging Face (referencia de la model card): https://huggingface.co/google/gnm-v4
- Modelo en Kaggle Models (referencia de la model card): https://www.kaggle.com/models/google/gnm-v4
- Repositorio GitHub: https://github.com/google/GNM
- Informe tecnico arXiv: https://arxiv.org/abs/2607.23687
- Demo XR Blocks GNM Head: https://xrblocks.github.io/docs/samples/GNM-Head/
- Licencia Apache 2.0: https://opensource.org/licenses/Apache-2.0
