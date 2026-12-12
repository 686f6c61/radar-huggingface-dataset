# THA-zhang/LUS-Consolidation-Benchmark-Weights

## Resumen

LUS Consolidation Benchmark es una coleccion de checkpoints de pesos publicada por el usuario THA-zhang (vinculado al repositorio de codigo THA-NJU) para la evaluacion estandarizada de segmentacion de imagenes de ecografia pulmonar (lung ultrasound, LUS). No se trata de un modelo unico entrenado de forma original, sino de un artefacto de benchmark: 72 checkpoints que corresponden a 36 arquitecturas o variantes de segmentacion evaluadas en dos pistas de resolucion, 512 x 512 y 224 x 224.

El problema que aborda es la falta de comparaciones reproducibles en segmentacion de ecografia pulmonar, un dominio donde la variabilidad de adquisicion y la heterogeneidad de los conjuntos de datos dificultan la comparacion entre familias de modelos. La publicacion incluye un manifiesto (`weights_manifest.json`) que mapea cada modelo y pista a su checkpoint probado con hash SHA-256, y un fichero `SHA256SUMS` para verificacion independiente de la descarga.

Es relevante ahora porque estandariza rutas de inferencia y particiones por paciente, y porque el repositorio de codigo asociado se distribuye bajo Apache-2.0, aunque la licencia de los pesos es especifica de cada modelo upstream. El repositorio ocupa 23,1 GB y no contiene un modelo Transformers unico: cada checkpoint conserva su serializacion nativa y debe cargarse mediante el adaptador de su familia de modelos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (coleccion heterogenea de modelos de segmentacion; cada checkpoint conserva su serializacion nativa) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (segmentacion de imagen; entradas de 512 x 512 y 224 x 224) |
| Tipos de cuantizacion | no disponible (se distribuyen pesos en su serializacion original, sin cuantizacion publicada) |
| Idiomas soportados | en (metadatos de la model card; la tarea es de vision, no linguistica) |
| Licencia | no disponible a nivel de coleccion; licencia especifica por modelo, con aviso de que Apache-2.0 del codigo no cubre los pesos upstream (incluye SAM License para SAM3) |
| Formato de pesos | checkpoints en serializacion nativa por familia de modelos (no safetensors unificado, no GGUF); incluye `weights_manifest.json` y `SHA256SUMS` |

## Arquitectura y entrenamiento

La coleccion no define una arquitectura propia. Agrupa 72 checkpoints organizados en dos pistas: 36 modelos para entradas de 512 x 512 y 36 para 224 x 224. Cada checkpoint pertenece a una familia de segmentacion distinta y debe cargarse con el adaptador correspondiente del repositorio de codigo, usando los entornos por familia de modelos que indica el README del codigo. No es, por tanto, un modelo Transformers unico ni un pipeline estandar de Hugging Face, pese a la etiqueta `image-segmentation`.

Respecto al entrenamiento, la model card no aporta numero de tokens ni composicion del dataset, y el conjunto de datos de entrenamiento no esta incluido: su publicacion esta prevista tras la aceptacion del articulo. La pista de 224 se genero mediante recortes deslizantes (sliding crops) y se reparticiono por paciente; las dos pistas usan particiones de pacientes independientes. Ambas pistas superaron una evaluacion de cinco imagenes con cinco pacientes de test distintos por pista, lo que confirma las rutas de inferencia probadas, no las puntuaciones completas del benchmark ni una validacion de despliegue clinico. Las 35 comprobaciones minimas de entrenamiento del codigo no establecen reproduccion completa ni convergencia.

## Capacidades

- Segmentacion de imagenes de ecografia pulmonar en dos resoluciones de entrada, 512 x 512 y 224 x 224.
- Evaluacion comparativa entre familias de modelos de segmentacion bajo particiones por paciente.
- Verificacion de integridad de pesos mediante SHA-256 (`weights_manifest.json` y `SHA256SUMS`).
- Carga mediante adaptadores especificos por familia de modelos, con entornos de ejecucion separados.
- Reproduccion de rutas de inferencia validadas con cinco imagenes y cinco pacientes de test por pista.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un artefacto de vision por computador.
- No dispone de capacidades multilingues ni de generacion de texto.

## Casos de uso

- Comparacion de familias de segmentacion en ecografia pulmonar: cargar los 36 checkpoints de una pista con sus adaptadores y evaluar sobre la misma particion de pacientes para obtener una comparativa controlada por la variabilidad inter-paciente.
- Reproduccion de resultados de articulo: usar `weights_manifest.json` para fijar la version exacta de cada checkpoint evaluado y `SHA256SUMS` para garantizar que los pesos descargados coinciden con los reportados.
- Auditoria de integridad en pipelines de investigacion: verificar hashes antes de lanzar campanas de evaluacion largas, evitando resultados contaminados por descargas corruptas o parciales.
- Estudio de sensibilidad a resolucion: contrastar el mismo modelo en las pistas de 512 x 512 y 224 x 224 para medir el impacto de la resolucion de entrada y del recorte deslizante en la segmentacion.
- Punto de partida para fine-tuning en dominios LUS especificos: reutilizar checkpoints preentrenados como inicializacion, respetando las licencias upstream de cada familia.
- Docencia y formacion en segmentacion medica: emplear la estructura de dos pistas y particiones independientes por paciente como ejemplo de diseno experimental correcto en imagen medica.
- Validacion de adaptadores de inferencia: comprobar que las rutas de carga de cada familia de modelos funcionan antes de integrarlas en un sistema mayor, dado que la coleccion ya valido cinco imagenes por pista.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al manuscrito para las puntuaciones del benchmark y aclara que la evaluacion de cinco imagenes por pista confirma unicamente las rutas de inferencia, no las metricas completas ni la validacion clinica.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; depende de la familia de modelos de cada checkpoint y de la resolucion de entrada (512 x 512 o 224 x 224).
- GPU recomendadas: no disponibles en la informacion proporcionada; el repositorio de codigo define entornos por familia de modelos, que determinan los requisitos reales.
- Cabe en GPU de consumo: no disponible; debe comprobarse por familia de modelos, ya que la coleccion mezcla arquitecturas distintas.
- Opciones de despliegue: carga mediante los adaptadores del repositorio https://github.com/THA-NJU/LUS-Consolidation-Benchmark, con el directorio descargado como entrada `--pth`. No es compatible con vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput: no disponibles.
- Almacenamiento: 23,1 GB para el repositorio completo; es necesario preservar la estructura de carpetas al descargar.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto o entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LUS Consolidation Benchmark (esta coleccion) | Coleccion de 72 checkpoints de segmentacion LUS | no disponible | 512 x 512 y 224 x 224 | especifica por modelo upstream | Hugging Face, 23,1 GB |
| SAM3 (referenciado en la model card) | Segmentacion | no disponible | no disponible | SAM License | upstream, citado como dependencia |
| Alternativas de segmentacion medica | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre esta coleccion y modelos alternativos en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo unico ni un pipeline Transformers estandar: requiere adaptadores y entornos por familia de modelos.
- La evaluacion publicada cubre cinco imagenes y cinco pacientes de test por pista; no constituye una validacion clinica ni puntuaciones completas del benchmark.
- Las 35 comprobaciones minimas de entrenamiento no demuestran reproduccion completa del entrenamiento ni convergencia.
- El dataset de entrenamiento no esta incluido y su publicacion queda condicionada a la aceptacion del articulo.
- La licencia es especifica de cada modelo; Apache-2.0 del codigo no ampara los pesos upstream ni los checkpoints derivados. Deben conservarse los avisos y terminos aplicables, incluida la SAM License para SAM3, y consultarse `THIRD_PARTY_NOTICES.md`.
- Riesgo de sesgo y de generalizacion limitada: las particiones por paciente son independientes entre pistas, pero el dominio es exclusivamente ecografia pulmonar en ingles y no hay evidencia de transferencia a otras modalidades.
- Riesgo de alucinacion no aplica en el sentido linguistico, pero si existe riesgo de segmentaciones erroneas fuera de la distribucion de entrenamiento.
- No apto para uso clinico directo sin validacion externa adicional.

## Enlaces

- Hugging Face: https://huggingface.co/THA-zhang/LUS-Consolidation-Benchmark-Weights
- Repositorio de codigo: https://github.com/THA-NJU/LUS-Consolidation-Benchmark
- Manifiesto de pesos: `weights_manifest.json` (dentro del repositorio de Hugging Face)
- Verificacion de integridad: `SHA256SUMS` (dentro del repositorio de Hugging Face)
- Avisos de terceros: `THIRD_PARTY_NOTICES.md` (en el repositorio de codigo)
- Manuscrito con resultados del benchmark: no disponible como enlace en la informacion proporcionada
