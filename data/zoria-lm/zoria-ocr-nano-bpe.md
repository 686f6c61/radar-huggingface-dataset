# zoria-lm/Zoria-OCR-Nano-BPE

## Resumen
Zoria-OCR-Nano-BPE es un modelo de reconocimiento optico de caracteres (OCR) y reconocimiento de texto manuscrito (HTR) para ucraniano, desarrollado por zoria-lm como parte de la familia Zoria OCR Trio. Se trata de un fine-tuning completo de Qwen/Qwen3.5-4B (4.539.265.536 parametros) orientado a la pipeline image-text-to-text, que recibe una imagen de pagina (foto o escaneo) y devuelve las regiones detectadas junto con su tipo y su transcripcion en un formato compacto de una linea por region. La version "Nano" es la mas rapida de las tres: emplea tokenizacion BPE en lugar de tokenizacion por caracteres, lo que reduce la longitud de la respuesta aproximadamente 1,7 veces y baja el tiempo por pagina a unos 2,7 s en una RTX PRO 6000 en modo por lotes, frente a 4,5-5,1 s de las variantes por caracteres.

Su relevancia actual reside en que combina deteccion de layout, clasificacion de regiones y transcripcion en una sola pasada con un presupuesto de imagen de 4,19 MP, y publica resultados verificables con el scorer oficial rukopys-eval: 0,933 de Composite frente a 0,951 de la variante Trio completa, en un benchmark de 382 paginas nunca vistas durante el entrenamiento. La licencia Apache 2.0 y el formato safetensors lo hacen directamente utilizable en entornos de document AI en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (base Qwen/Qwen3.5-4B, fine-tune completo) para image-text-to-text |
| Parametros totales | 4.539.265.536 |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo publica safetensors sin cuantizar; no se documentan cuantizaciones) |
| Idiomas soportados | ucraniano (uk) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tamano del repo: 9,1 GB) |

## Arquitectura y entrenamiento
El modelo parte de Qwen/Qwen3.5-4B y se ha sometido a un fine-tuning completo (no adaptadores) sobre el split de entrenamiento del dataset UkrainianCatholicUniversity/rukopys, depurado de filas `silver` del conjunto dev y de paginas sinteticas de cuaderno. El entrenamiento consta de 4 epocas, la ultima solo sobre `train` y a resolucion completa, y los pesos finales son la media de tres checkpoints. El presupuesto de imagen es de 4,19 MP y el formato de salida es deliberadamente compacto: una linea por region con el esquema `x1 y1 x2 y2 <tipo> texto`, coordenadas normalizadas en el rango 0-999 y el simbolo `↵` para representar saltos de linea dentro de una region. Los tipos de region previstos son `handwritten`, `printed`, `formula`, `table`, `annotation`, `image` y `graph`.

El proceso de entrenamiento aplica tecnicas de regularizacion especificas de OCR: token dropout en la entrada bajo teacher forcing, mezcla de lineas de paginas distintas (Interline CutMix) y, frente a las variantes por caracteres, un vocabulario BPE mediante el cual una misma pagina se codifica en aproximadamente 1,7 veces menos tokens. La decodificacion mas robusta utiliza consenso MBR sobre 6 muestras y dos escalas de imagen (1,0 y 0,85); en modo greedy la inferencia es unas 6 veces mas rapida pero la precision cae ligeramente. La funcion `parse()` de `zoria_mini/train_v2.py` convierte la salida de texto en regiones JSON compatibles con RUKOPYS. El ajuste de hiperparametros se selecciono sobre 48 paginas de dev excluidas del entrenamiento y nunca se usaron paginas de test.

## Capacidades
- Deteccion de layout de pagina: devuelve las cajas de cada region en coordenadas normalizadas 0-999.
- Clasificacion de tipo de region: `handwritten`, `printed`, `formula`, `table`, `annotation`, `image` y `graph`.
- Transcripcion de texto manuscrito y de texto impreso en ucraniano.
- Salida conjunta de layout y transcripcion en una sola pasada (image-text-to-text), sin pipeline de deteccion externa.
- Formato de salida compacto y parseable: una linea por region, con `↵` como marca de salto de linea interna.
- Consenso de decodificacion mediante MBR con multiples muestras y escalas de imagen para reducir el CER.
- Reconocimiento sobre imagenes de alta resolucion, con presupuesto de imagen de 4,19 MP.
- Capacidades conversacionales heredadas del model card del Hub (tag `conversational`), si bien la funcion principal es OCR/HTR.
- Soporte de inferencia por lotes mediante vLLM 0.33.0.
- No se documentan en la informacion disponible capacidades de tool calling, agentes, razonamiento multi-paso, vision generativa ni audio.

## Casos de uso
- Digitalizacion de archivos historicos: el modelo permite ingerir un escaneo de pagina y obtener simultaneamente la segmentacion por regiones y la transcripcion del texto manuscrito en ucraniano, lo que evita mantener por separado un detector de layout y un transcriptor. El soporte de 4,19 MP encaja con digitalizaciones de archivo a resolucion moderada.
- Procesamiento de cuadernos y examenes escolares: la clasificacion automatica de regiones `handwritten`, `annotation` y `formula` permite separar respuestas del alumnado, anotaciones del docente y formulas, y exportarlas a JSON para su correccion automatica o su archivado.
- Extraccion de datos de formularios y tablas administrativas: el tipo de region `table` y `printed` permiten distinguir el cuerpo impreso del formulario de los campos rellenados a mano, facilitando la extraccion estructurada de registros manuscritos.
- Gestion documental de back-office con requisitos de latencia: en modo por lotes sobre una RTX PRO 6000 el modelo procesa una pagina en aproximadamente 2,7 s con consenso MBR, y en modo greedy es unas 6 veces mas rapido, lo que lo hace adecuado para pipelines de digitalizacion masiva donde el coste por pagina es critico.
- Investigacion en HTR comparado: al publicar la configuracion exacta de evaluacion (rukopys-eval, 382 paginas, presupuesto 4,19 MP, MBR con 6 variantes) y ser reproducible con `eval_v2.py`, sirve como linea base para comparar nuevos modelos de siguiente generacion sobre el mismo benchmark.
- Sistemas de accesibilidad y catalogacion de bibliotecas: la combinacion de transcripcion y deteccion de imagenes/graficos permite generar descripciones estructurales de paginas de libros antiguos y etiquetar automaticamente los elementos no textuales.
- Integracion en flujos con vLLM: la compatibilidad con vLLM 0.33.0 y con la API de transformers permite desplegar el modelo como servicio HTTP para que aplicaciones de terceros envien imagenes de pagina y reciban las regiones en JSON.

## Benchmarks y rendimiento
Evaluacion con el scorer oficial `rukopys-eval` sobre 382 paginas del split test de RUKOPYS (paginas no vistas en entrenamiento), con presupuesto de imagen de 4,19 MP y consenso MBR sobre 6 variantes de reconocimiento. Las metricas de error (RegionCER y PageCER) son menores cuando son mas bajas.

| Modelo | Composite ↑ | DetF1 ↑ | ClassAcc ↑ | RegionCER ↓ | PageCER ↓ |
|---|---|---|---|---|---|
| Zoria OCR Nano BPE | 0,933 | 0,939 | 0,983 | 0,068 | 0,074 |
| Zoria OCR Trio | 0,951 | 0,942 | 0,989 | 0,041 | 0,056 |

Desglose de Zoria OCR Trio por tipo de fuente: archivo 0,945, dictados 0,948, escuela 0,918 y universidad 0,913.

Tiempo por pagina en RTX PRO 6000, modo por lotes con MBR: ~2,7 s por pagina para Zoria OCR Nano BPE frente a 4,5-5,1 s para las variantes por caracteres de la familia. En modo greedy la inferencia es aproximadamente 6 veces mas rapida que con consenso MBR, con una precision algo inferior.

No se han publicado en la informacion disponible resultados de benchmarks generales (MMLU, HumanEval, GSM8K ni similares) para este modelo.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explicita. Como referencia de peso, 4,539.265.536 parametros en fp16 equivalen a unos 9,1 GB, lo que coincide con el tamano publicado del repo; en bf16 se requiere esa misma magnitud mas el overhead de activaciones y del tramo visual.
- GPU muy recomendada: RTX PRO 6000, donde se han medido los tiempos de ~2,7 s por pagina con MBR por lotes.
- GPU de datacenter equivalentes o superiores (A100, H100) pueden ejecutar el modelo con holgura para el presupuesto de imagen de 4,19 MP; no se publican cifras concretas para esas GPU.
- GPU de consumo: con precision fp16/bf16 el modelo ronda los 9 GB de solo pesos, por lo que no cabe en GPU de 8 GB sin cuantizacion; cabria teoricamente en GPUs de 12-24 GB (por ejemplo, RTX 4090 de 24 GB) siempre que el overhead de atencion sobre imagenes de 4,19 MP se gestione con el presupuesto indicado. No se documentan pruebas en hardware de consumo.
- Opciones de despliegue: vLLM 0.33.0 (probado y documentado) y transformers (biblioteca indicada en los metadatos del Hub). No se documenta soporte de llama.cpp, Ollama ni TGI.
- Latencia y throughput: ~2,7 s por pagina en RTX PRO 6000 en modo por lotes con MBR; aproximadamente 6 veces menor en modo greedy. No se publica throughput agregado ni latencia p99.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Composite RUKOPYS test | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zoria-OCR-Nano-BPE | 4.539.265.536 | no disponible | 0,933 | Apache 2.0 | Hugging Face, safetensors, transformers/vLLM |
| Zoria OCR Trio | no disponible | no disponible | 0,951 | no disponible en la informacion proporcionada | Hugging Face (familia zoria-lm) |
| Karb-4B | no disponible | no disponible | no evaluado en la info disponible | no disponible | Hugging Face (Deelle/Karb-4B); base metodologica del entrenamiento |

Dentro de la misma familia, Zoria OCR Nano BPE sacrifica 0,018 puntos de Composite respecto a Zoria OCR Trio (0,933 frente a 0,951) y duplica el PageCER (0,074 frente a 0,056), a cambio de ser significativamente mas rapida gracias a la tokenizacion BPE. El detalles de Zoria OCR Trio (parametros exactos, licencia) no figuran en la informacion proporcionada. Karb-4B se cita como origen del recetario de entrenamiento (salida compacta, token dropout, Interline CutMix, presupuesto de imagen), pero no hay datos de benchmark suyos en la informacion disponible. No se conocen otros modelos comparables de OCR ucraniano publicados en la informacion proporcionada.

## Limitaciones y advertencias
- Alcance linguistico restringido a ucraniano (`uk`); se desconoce el comportamiento sobre otros idiomas o sobre texto mixto.
- Riesgo de alucinacion y de transcripcion errata en regiones de baja calidad de escaneo; el propio benchmark refleja un PageCER del 7,4% en condiciones ya filtradas y una RegionCER del 6,8%.
- El rendimiento cae en secciones mas dificiles: en el desglose por fuente de la familia, escuela (0,918) y universidad (0,913) obtienen resultados inferiores a archivo (0,945) y dictados (0,948).
- El consenso MBR, que da los mejores valores de CER, multiplica por 6 las muestras (y combina dos escalas), con un coste de ~2,7 s por pagina; el modo greedy es mucho mas rapido pero menos preciso.
- La salida es sensible al formato: requiere coordenadas 0-999 y el esquema `x1 y1 x2 y2 <tipo> texto`; consumidores externos deben usar `parse()` o replicar el parser para obtener JSON valido.
- Rendimiento medido en una unica GPU (RTX PRO 6000) y con vLLM 0.33.0; no hay datos sobre otras GPU ni sobre cuantizacion en 8 bits/4 bits.
- Sesgos no documentados: no se detalla la composicion demografica, geografica ni de estilo de escritura del corpus de entrenamiento, mas alla de fuentes como archivo, dictados, escuela y universidad.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda revisar los terminos del dataset RUKOPYS y del scorer rukopys-eval, cuya licencia no se explicita en la informacion disponible.
- Tamano del repositorio de 9,1 GB y solo 52 descargas en el momento de la ficha: ecosistema muy joven, con documentacion parcial (contexto y cuantizaciones sin publicar).

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/zoria-lm/Zoria-OCR-Nano-BPE
- Familia Zoria OCR Trio: https://huggingface.co/zoria-lm/Zoria-OCR-Trio
- Detalles de entrenamiento de la familia: https://huggingface.co/zoria-lm/Zoria-OCR-Trio#навчання
- Script de entrenamiento/parsing: https://huggingface.co/zoria-lm/Zoria-OCR-Trio/blob/main/zoria_mini/train_v2.py
- Scorer oficial de evaluacion: https://huggingface.co/UkrainianCatholicUniversity/rukopys-eval
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset RUKOPYS: https://huggingface.co/datasets/UkrainianCatholicUniversity/rukopys
- Karb-4B (referencia metodologica): https://huggingface.co/Deelle/Karb-4B
