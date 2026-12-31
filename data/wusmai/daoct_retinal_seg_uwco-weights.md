# wusmai/daoct_retinal_seg_uwco-weights

## Resumen

`daoct_retinal_seg_uwco` es un bundle de MONAI Model Zoo con pesos publicados de forma externa en este repositorio de Hugging Face, orientado a la segmentacion de capas de la retina sobre imagenes de tomografia de coherencia optica (OCT) en el marco del DA-OCT Challenge. El checkpoint es de estilo RETFound (un encoder tipo ViT preentrenado con aprendizaje autosupervisado sobre imagenes oftalmologicas) con cabecera de segmentacion, y corresponde al pipeline StarSeg del equipo UWCO.

Los pesos publicados ocupan aproximadamente 1,4 GB (el fichero `models/model.pt` pesa 1388 MB) y han sido validados en la plataforma oficial del reto con una puntuacion de 0,80372; una repeticion fiel del pipeline sin modificar sobre las 658 imagenes ocultas de test alcanzo 0,80490, y la ruta de consumo via el bundle reprodujo las mascaras originales byte a byte (sha256 identico en 658/658 imagenes, con un Dice medio por clase que coincide con una diferencia maxima de 4e-05).

Es relevante porque documenta una cadena de procedencia poco habitual en el ambito de los retos medicos: puntuacion oficial, reproduccion independiente, verificacion de determinismo y exclusion por politica de los componentes DeviceGAN (§S-scrubbed). La licencia BSD 2-Clause, sin embargo, restringe explicitamente el uso a investigacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | encoder estilo RETFound (ViT con preentrenamiento autosupervisado oftalmologico) con cabecera de segmentacion; configuracion exacta no disponible |
| Parametros totales | no disponible (el checkpoint `model.pt` pesa 1388 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (entrada multimodal de imagen OCT) |
| Licencia | BSD 2-Clause, uso solo para investigacion |
| Formato de pesos | PyTorch (`models/model.pt`), empaquetado como MONAI Bundle con `large_files.yml` |

## Arquitectura y entrenamiento

El checkpoint es de estilo RETFound, es decir, un transformer de vision preentrenado de forma autosupervisada sobre conjuntos masivos de imagenes oftalmologicas al que se anade una cabecera de segmentacion densa de 10 clases (mapa de etiquetas definido en la documentacion del bundle). El repositorio de Hugging Face no contiene la arquitectura completa, sino unicamente los ficheros grandes declarados en `large_files.yml` del bundle `daoct_retinal_seg_uwco` alojado en el MONAI Model Zoo; alli se describe la procedencia, el uso y el mapa de etiquetas.

Los datos publicados sobre entrenamiento se limitan al contexto del DA-OCT Challenge y al pipeline StarSeg del equipo. No se informa del numero de tokens o imagenes de preentrenamiento, de la composicion exacta del dataset, ni de si hubo ajuste fino con datos etiquetados adicionales o con etapas de refinamiento. Se indica que los componentes DeviceGAN fueron eliminados por politica (§S-scrubbed) y no estan presentes en ningun fichero alojado.

## Capacidades

- Segmentacion densa de capas de la retina en imagenes OCT, con un mapa de 10 clases definido en el bundle.
- Inferencia determinista: la repeticion por la ruta del bundle produce mascaras identicas byte a byte a las del run original.
- Prediccion por imagen de manera aislada; no es un modelo de texto, codigo, matematicas ni vision general.
- No tiene capacidad de tool calling, function calling ni de agentes.
- No tiene soporte multilingue ni generacion de lenguaje.
- No se describen modos especiales (thinking, audio, video) ni umbrales configrables por clase en el repositorio.

## Casos de uso

- Segmentacion automatizada de cohortes OCT en investigacion clinica: el modelo se ejecuta sobre lotes de volumenes OCT y produce mascaras de 10 clases que se usan para medir espesores de capa y comparar grupos de pacientes.
- Reproduccion de resultados de reto: dado que el bundle reproduce byte a byte las mascaras del envio original, sirve para auditar y replicar la puntuacion de 0,80372 obtenida en la plataforma oficial.
- Comparacion de metodos: como referencia de RENDIMIENTO en tareas de segmentacion de capas, permite fijar una linea base (Dice medio por clase cercano al run verificado) frente a nuevos desarrollos.
- Integracion en pipelines MONAI: el formato de bundle con `large_files.yml` permite descargar pesos y ejecutar inferencia estandarizada en flujos de MONAI Model Zoo.
- Extraccion de biomarcadores morfologicos: las mascaras por clase sirven de entrada a analisis posteriores de espesor y contorno de capas en estudios de retinopatias.
- Control de calidad de etiquetado: las predicciones pueden compararse con anotaciones manuales para detectar casos discrepantes en conjuntos de entrenamiento y validacion.
- Pruebas de determinismo de infraestructura: al ser una inferencia determinista, se usa para validar que un nuevo entorno de despliegue (vease versiones de CUDA, drivers) devuelve las mismas mascaras.

## Benchmarks y rendimiento

| Metrica | Valor | Contexto |
|---|---|---|
| Puntuacion oficial del reto | 0,80372 | Plataforma del DA-OCT Challenge |
| Repeticion fiel sobre test oculto | 0,80490 | 658 imagenes, pipeline del equipo sin modificar |
| Concordancia de mascaras | 658/658 identicas por sha256 | Ruta de consumo del bundle frente al run original |
| Concordancia de Dice medio por clase | diferencia <= 4e-05 | Misma comparacion |

No se han publicado benchmarks adicionales (por ejemplo, Dice por clase, IoU o comparativas con otros metodos) en la informacion disponible.

## Requisitos de hardware

- El checkpoint pesa 1388 MB en precision de entrenamiento, por lo que la inferencia requiere al menos del orden de 2-4 GB de memoria de GPU dependiendo del tamano de entrada y del batch.
- Cabe en GPU de consumo (por ejemplo, tarjetas con 8-12 GB o superiores) siempre que se use un batch pequeno; no se especifica el modelo exacto de GPU recomendado.
- GPU de datacenter (A100, H100) recomendadas si se procesan lotes grandes de imagenes OCT o se requiere mayor rendimiento agregado.
- Opciones de despliegue: MONAI Bundle / MONAI Model Zoo como via principal; no se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI (no son aplicables a un modelo de vision de segmentacion).
- Latencia y throughput no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `daoct_retinal_seg_uwco` | Segmentacion OCT (ViT estilo RETFound) | no disponible | 10 clases, imagenes OCT | BSD 2-Clause (solo investigacion) | Hugging Face + MONAI Model Zoo |
| RETFound (base) | Encoder ViT autosupervisado oftalmologico | no disponible | imagenes de fondo de ojo y OCT | MIT (version publica de referencia) | Codigo y pesos publicos |
| Otros bundles MONAI para OCT | Segmentacion medica | no disponible | dependiente del bundle | variable | MONAI Model Zoo |

La comparativa cuantitativa con alternativas concretas no esta disponible en la informacion proporcionada; no se han publicado resultados de dichos modelos junto a los de este bundle.

## Limitaciones y advertencias

- Uso restringido: la propia model card declara "Research use only" pese a la licencia BSD 2-Clause; no debe emplearse en produccion clinica ni en decisiones sobre pacientes sin validacion regulatoria.
- Dominio estrecho: solo segmentacion de capas de retina en OCT; fuera de ese ambito no hay garantia de comportamiento.
- No se documentan sesgos conocidos ni evaluaciones de robustez frente a distintos dispositivos, centros o poblaciones.
- Riesgo de alucinacion en el sentido de predicciones erroneas en zonas de baja calidad de imagen o patologia severa; no se aportan tasas de error por clase.
- El repositorio contiene solo los pesos; la documentacion completa, el mapa de 10 clases y la cadena de procedencia residen en el bundle del MONAI Model Zoo.
- Los componentes DeviceGAN han sido eliminados del paquete, de modo que no puede reproducirse cualquier etapa que dependiera de ellos.
- La licencia incluye avisos de copyright de 2026 de los autores de StarSeg y de la Washington University in St. Louis; deben conservarse en redistribuciones.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/wusmai/daoct_retinal_seg_uwco-weights
- MONAI Model Zoo (bundle `daoct_retinal_seg_uwco`): no disponible en la informacion proporcionada
- Paper del DA-OCT Challenge: no disponible
- Articulo de RETFound: no disponible
- Repositorio de codigo del pipeline StarSeg: no disponible
