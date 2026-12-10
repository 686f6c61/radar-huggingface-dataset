# OneScience-Group/Chainsaw

## Resumen

Chainsaw es una red neuronal totalmente convolucional disenada para predecir los limites de dominios proteicos a partir de la estructura tridimensional de una proteina. Lo desarrolla el grupo OneScience-Group y se distribuye bajo licencia MIT. A diferencia de los modelos de lenguaje, no procesa secuencias de texto: toma como entrada un fichero PDB o mmCIF, extrae una matriz de distancias entre residuos y caracteristicas de estructura secundaria calculadas con STRIDE, y predice la probabilidad de que cada par de residuos pertenezca al mismo dominio estructural.

El modelo resuelve un problema clasico de bioinformatica estructural: la segmentacion automatica de cadenas proteicas en dominios, que es relevante para anotacion funcional, analisis de estructuras predichas por AlphaFold y estudios de evolucion de dominios. El paquete incluye tres versiones de pesos preentrenados oficiales (model_v1, model_v2 y model_v3, esta ultima por defecto), de modo que la inferencia basica no requiere reentrenamiento ni descargas adicionales.

La relevancia actual del modelo radica en su aplicabilidad directa sobre el creciente volumen de estructuras generadas por AlphaFold y en su capacidad de ejecutarse tanto en CPU como en aceleradores DCU, lo que lo hace accesible sin infraestructura GPU dedicada. La arquitectura es convolucional pura, no un transformer, por lo que los parametros de contexto en tokens no aplican.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal totalmente convolucional (fully convolutional) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada estructural, no secuencial en tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (documentacion y metadatos) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`weights.pt`) |

## Arquitectura y entrenamiento

Chainsaw es una red totalmente convolucional que opera sobre una representacion matricial de la estructura proteica. El pipeline consta de cuatro etapas: parseo de la cadena proteica y generacion de la matriz de distancias entre residuos; ejecucion de STRIDE para calcular caracteristicas de estructura secundaria; prediccion, mediante la red convolucional, de la co-pertenencia de cada par de residuos a un mismo dominio; y post-procesado de esa matriz para producir fronteras de dominio continuas o discontinuas acompanadas de puntuaciones de confianza.

El modelo se publica con tres versiones de pesos oficiales (model_v1, model_v2 y model_v3, esta ultima por defecto). No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni innovaciones como decodificacion especulativa, dado que no es un modelo generativo de lenguaje. La innovacion principal es el enfoque estructural: predecir dominios a partir de la geometria 3D en lugar de la secuencia de aminoacidos, lo que permite capturar dominios discontinuos en la secuencia pero proximos en el espacio.

## Capacidades

- Prediccion de limites de dominios proteicos a partir de estructuras 3D en formato PDB o mmCIF.
- Segmentacion de cadenas proteicas en dominios continuos y discontinuos.
- Salida de puntuaciones de confianza por prediccion de dominio.
- Procesamiento por lotes de multiples ficheros de estructura en un directorio.
- Analisis de estructuras predichas por AlphaFold para identificar fronteras de dominio.
- Salida tabular (TSV) con numero de dominios, rangos de residuos, confianza y tiempo de ejecucion por cadena.
- Ejecucion en CPU y en aceleradores DCU.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso; no es un modelo de lenguaje.

## Casos de uso

- Segmentacion de una estructura individual: dado un fichero PDB o mmCIF, el modelo divide la cadena en dominios estructurales y devuelve los rangos de residuos, util para anotacion funcional manual o automatizada.
- Procesamiento por lotes de repositorios estructurales: apuntando `--structure_directory` a un directorio con multiples estructuras, se obtiene un TSV con una fila por cadena, adecuado para pipelines de anotacion a gran escala.
- Analisis de estructuras AlphaFold: el modelo identifica fronteras de dominio en modelos predichos, lo que ayuda a validar la plausibilidad del plegamiento y a delimitar regiones para estudios de docking o diseno.
- Cribado de fronteras de dominio: la salida incluye numero de dominios, rangos de residuos, confianza y tiempo de ejecucion, lo que permite filtrar candidatos antes de analisis downstream como busquedas de homologia o clasificacion CATH/SCOP.
- Integracion en entornos de bioinformatica con CPU: al ejecutarse en CPU (con STRIDE y parte del post-procesado tambien en CPU), puede desplegarse en servidores sin GPU para tareas de anotacion estructural.
- Despliegue en infraestructura DCU: el paquete `onescience[bio-dcu]` y las instrucciones de inferencia en DCU permiten usar aceleradores domesticos en lugar de GPU NVIDIA.
- Validacion rapida con ficheros de ejemplo: `scripts/example_files/` permite comprobar la instalacion y el pipeline sin descargar datasets de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Inferencia en CPU: soportada; STRIDE, el parseo de estructura y parte del post-procesado se ejecutan en CPU.
- Inferencia en DCU: soportada mediante el paquete `onescience[bio-dcu]`.
- VRAM estimada: no disponible.
- GPU recomendadas: no disponible; la documentacion solo menciona CPU y DCU.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: scripts de inferencia incluidos (`scripts/get_predictions.py`); requiere compilar STRIDE desde `scripts/stride/` con `make`.
- Latencia y throughput: no disponibles; la salida incluye el tiempo de ejecucion por cadena, que puede medirse en el propio entorno.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| Chainsaw | CNN totalmente convolucional | Estructura 3D (PDB/mmCIF) | MIT | Hugging Face |
| Alternativas de segmentacion de dominios (p. ej. metodos basados en secuencia o en estructura) | no disponible en la informacion proporcionada | no disponible | no disponible | no disponible |

No se dispone de datos comparativos de rendimiento frente a otros segmentadores de dominios en la informacion proporcionada.

## Limitaciones y advertencias

- Requiere como entrada una estructura 3D en PDB o mmCIF; no acepta secuencia de aminoacidos sola.
- Depende de STRIDE, que debe compilarse manualmente antes del primer uso.
- La documentacion y los metadatos estan unicamente en ingles.
- No se han publicado resultados de benchmarks en la informacion disponible, por lo que el rendimiento relativo frente a otros metodos no puede evaluarse con los datos aportados.
- El numero de parametros, los tipos de cuantizacion y los requisitos de VRAM no estan documentados.
- Licencia MIT: permite uso comercial, pero conviene revisar las dependencias (STRIDE y otras) por si tuvieran condiciones propias.
- Riesgo de error en cadenas con dominios ambiguos o estructuras de baja resolucion; las puntuaciones de confianza deben usarse para filtrar resultados.
- El modelo tiene 21 descargas y 0 likes en el momento de la consulta, lo que indica una validacion comunitaria limitada.

## Enlaces

- Hugging Face: https://huggingface.co/OneScience-Group/Chainsaw
- Paper: https://doi.org/10.1093/bioinformatics/btae296
- Entorno OneCode para AI4S: https://web-2069360198568017922-iaaj.ksai.scnet.cn:58043/home
