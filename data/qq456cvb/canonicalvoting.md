# qq456cvb/CanonicalVoting

## Resumen

CanonicalVoting es el conjunto de pesos preentrenados del metodo Canonical Voting, presentado en el articulo "Canonical Voting: Towards Robust Oriented Bounding Box Detection in 3D Scenes" (CVPR 2022) por Yang You, Zelin Ye, Yujing Lou, Chengkun Li, Yong-Lu Li, Lizhuang Ma, Weiming Wang y Cewu Lu. No es un modelo de lenguaje, sino un modelo de vision 3D para deteccion de objetos y estimacion de cajas delimitadoras orientadas (OBB) en nubes de puntos de escenas interiores. El repositorio lo publica el usuario qq456cvb bajo licencia MIT.

El modelo aborda el problema de la deteccion de objetos 3D en escenas reales, donde la oclusion, el ruido de los sensores RGB-D y la variabilidad de orientaciones hacen fragiles los metodos basados en votacion directa de centros. Canonical Voting propone transformar los puntos a un espacio canonico y votar por centros y orientaciones de forma robusta. Se distribuyen checkpoints entrenados sobre ScanNet (un modelo conjunto para todas las categorias y modelos separados por categoria) y sobre SUN RGB-D.

Es relevante para desarrolladores e investigadores que trabajen en percepcion 3D, robotica de interiores, realidad aumentada o reconstruccion de escenas, ya que ofrece pesos listos para usar (2,0 GB en total) junto con el codigo oficial y los datos procesados publicados en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de deteccion de objetos 3D sobre nube de puntos (metodo Canonical Voting); arquitectura interna detallada no disponible en la informacion proporcionada |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (modelo de vision 3D, no de lenguaje) |
| Tipos de cuantizacion | No disponibles |
| Idiomas soportados | No aplica (modelo de vision 3D) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`.pth`) |

## Arquitectura y entrenamiento

Canonical Voting es un metodo de deteccion de cajas delimitadoras orientadas en escenas 3D a partir de nubes de puntos. La idea central es realizar la votacion en un espacio canonico para mejorar la robustez frente a oclusiones y ruido, en lugar de votar directamente por centros en el espacio original. El articulo se publico en CVPR 2022 (arXiv:2011.12001).

El repositorio incluye tres grupos de checkpoints: `scannet/joint.pth`, un modelo entrenado conjuntamente para todas las categorias sobre ScanNet (aproximadamente 15,4 mAP); `scannet/separate/<wordnet_id>.pth`, modelos entrenados por separado para cada categoria sobre ScanNet (aproximadamente 21,7 mAP global), que cubren los wordnet ids `02747177`, `02808440`, `02871439`, `02933112`, `03001627`, `03211117`, `04256520`, `04379243` y `others`; y `sunrgbd/checkpoint.pth`, un modelo preentrenado para SUN RGB-D que se usa junto con BRNetCanon. No se dispone de detalles sobre el numero de tokens, la composicion exacta del dataset ni el uso de tecnicas de refinamiento como RLHF o DPO, que no aplican a este tipo de modelo.

## Capacidades

- Deteccion de objetos 3D y estimacion de cajas delimitadoras orientadas en nubes de puntos de escenas interiores.
- Funcionamiento sobre los datasets ScanNet y SUN RGB-D.
- Modelo conjunto para todas las categorias (ScanNet) y modelos especializados por categoria (ScanNet), lo que permite elegir entre mayor generalidad o mayor precision.
- Integracion con BRNetCanon para el checkpoint de SUN RGB-D.
- No dispone de generacion de texto, razonamiento linguístico, codigo, matematicas, vision 2D, tool calling, agentes ni capacidades multilingues.
- No dispone de modo de razonamiento ni de etiquetas think.

## Casos de uso

- Robotica de interiores: el modelo detecta y orienta objetos (sillas, mesas, camas, sofás) en nubes de puntos de habitaciones para planificacion de manipulacion y navegacion, usando los modelos por categoria de ScanNet para mayor precision.
- Realidad aumentada: colocacion de contenido virtual sobre objetos reales requiere estimar la orientacion de las cajas 3D; Canonical Voting proporciona OBB robustas a oclusion en escenas capturadas con sensores RGB-D.
- Reconstruccion y modelado de escenas: a partir de escaneos de interiores, el modelo segmenta y encaja cajas orientadas que sirven como base para modelos BIM o gemelos digitales.
- Analisis de espacios en arquitectura: inventariado automatico de mobiliario y elementos de una estancia a partir de nubes de puntos, con categorias alineadas a WordNet.
- Investigacion en percepcion 3D: los checkpoints preentrenados permiten reproducir los resultados del articulo (aproximadamente 15,4 mAP conjunto y 21,7 mAP por categoria en ScanNet) y servir de base para fine-tuning en nuevos datasets.
- Sistemas de inventario y aforo en entornos controlados: deteccion de objetos fijos en escenas interiores capturadas con profundidad, aprovechando el modelo conjunto para categorias no cubiertas por los modelos separados.
- Benchmarking de metodos de deteccion 3D: comparacion de nuevos enfoques frente a Canonical Voting sobre ScanNet y SUN RGB-D usando los pesos oficiales.

## Benchmarks y rendimiento

Los unicos datos de rendimiento disponibles en la informacion proporcionada son los mAP indicados en la model card:

| Modelo | Dataset | mAP |
|---|---|---|
| `scannet/joint.pth` (conjunto, todas las categorias) | ScanNet | ~15,4 |
| `scannet/separate/<wordnet_id>.pth` (por categoria) | ScanNet | ~21,7 (global) |
| `sunrgbd/checkpoint.pth` | SUN RGB-D | No disponible |

No se han publicado en la informacion disponible resultados detallados por categoria ni comparativas con otros metodos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; el repositorio ocupa 2,0 GB, lo que da una cota superior del espacio en disco de los pesos.
- GPU recomendadas: no disponibles en la informacion proporcionada; al tratarse de un modelo de vision 3D en PyTorch, se requiere una GPU con soporte CUDA, pero no se especifican modelos concretos.
- Cabe en GPU consumer: no disponible.
- Opciones de despliegue: inferencia en PyTorch con el codigo oficial del repositorio (https://github.com/qq456cvb/CanonicalVoting); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| CanonicalVoting | Deteccion 3D en nubes de puntos | No disponible | No aplica | ~15,4 mAP conjunto y ~21,7 mAP por categoria en ScanNet | MIT | Pesos en Hugging Face y codigo en GitHub |
| BRNetCanon | Deteccion 3D (usado junto al checkpoint SUN RGB-D) | No disponible | No aplica | No disponible | No disponible | Referenciado en la model card |
| Otras alternativas de deteccion 3D en nubes de puntos | Deteccion 3D | No disponible | No aplica | No disponible | No disponible | No disponible |

No se dispone de datos suficientes en la informacion proporcionada para una comparativa cuantitativa con modelos alternativos.

## Limitaciones y advertencias

- El modelo esta especializado en deteccion de objetos 3D en escenas interiores de ScanNet y SUN RGB-D; su rendimiento fuera de esas distribuciones no esta documentado.
- Los modelos por categoria de ScanNet cubren unicamente los wordnet ids listados mas `others`; categorias fuera de esa lista dependen del modelo conjunto, con menor precision (~15,4 mAP frente a ~21,7 mAP).
- El checkpoint de SUN RGB-D esta pensado para usarse con BRNetCanon; su uso aislado puede requerir adaptaciones.
- No se dispone de informacion sobre sesgos, tasas de alucinacion (no aplica a un detector) ni limitaciones de idioma.
- La licencia MIT permite uso comercial siempre que se conserve el aviso de copyright y la licencia; se recomienda revisar las condiciones de los datasets subyacentes (ScanNet y SUN RGB-D), cuyos terminos de uso no se detallan en la informacion proporcionada.
- Para produccion, conviene validar el modelo en el dominio concreto de captura (tipo de sensor, densidad de nube, ruido) antes de desplegarlo.

## Enlaces

- Hugging Face: https://huggingface.co/qq456cvb/CanonicalVoting
- Dataset procesado: https://huggingface.co/datasets/qq456cvb/CanonicalVoting
- Codigo: https://github.com/qq456cvb/CanonicalVoting
- Paper (arXiv): https://arxiv.org/abs/2011.12001
- Paper (Hugging Face): https://huggingface.co/papers/2011.12001
- Paper (CVPR 2022): https://openaccess.thecvf.com/content/CVPR2022/html/You_Canonical_Voting_Towards_Robust_Oriented_Bounding_Box_Detection_in_3D_CVPR_2022_paper.html
- Pagina del proyecto: https://qq456cvb.github.io/projects/canonical-voting
