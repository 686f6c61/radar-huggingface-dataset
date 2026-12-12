# proofbird/gector-bert-ru

## Resumen

gector-bert-ru es un modelo de correccion gramatical del ruso desarrollado por Proofbird, pensado para ejecutarse en local sobre CPU. Se trata de un etiquetador de secuencias de estilo GECToR construido sobre el encoder ai-forever/ruBert-base (ruBERT-base, Apache-2.0) y exportado a ONNX en fp32. En lugar de reescribir el texto, predice para cada token una etiqueta de edicion (mantener, borrar, reemplazar, cambiar mayusculas, cambiar desinencia, cambiar forma verbal, alternar -тся/-ться, anadir guion, unir palabras) y aplica las ediciones de forma iterativa hasta cinco pasadas.

El modelo forma parte de Proofbird, un asistente de escritura que funciona donde el usuario escribe, y se publica para que cualquiera pueda inspeccionar lo que se ejecuta en su maquina. Cubre errores tipicos del ruso: concordancia verbo-sujeto en presente, futuro y pasado (genero y numero), uso de -тся frente a -ться, concordancia de adjetivo y sustantivo, caso tras preposicion, forma de la preposicion, palabras escritas juntas o separadas, guiones omitidos, palabras duplicadas y mayuscula inicial.

La relevancia actual reside en su enfoque on-device: no requiere GPU ni clave de API, se distribuye como un unico archivo ONNX y devuelve sugerencias con posiciones de caracter sobre el texto original, lo que facilita integrarlo en interfaces de edicion. La version es la 1.0.0 (run 2026-12-11-1952), fijable mediante la revision v1.0.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT) con cabeza de etiquetado de ediciones y cabeza de deteccion de errores, estilo GECToR |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | exportacion ONNX en fp32 (no se documentan otras) |
| Idiomas soportados | ruso (ru) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (fp32) |
| Modelo base | ai-forever/ruBert-base |
| Etiquetas de edicion | 842 |
| Tamano del repositorio | 0,7 GB |
| Libreria | onnx (ONNX Runtime) |

## Arquitectura y entrenamiento

El modelo sigue el paradigma GECToR: un encoder BERT (ruBERT-base de SberDevices, que conserva mayusculas, й y ё) con una cabeza de etiquetado de 842 etiquetas de edicion y una cabeza adicional de deteccion de errores. La correccion es iterativa: se predicen etiquetas por token, se aplican las ediciones, se vuelve a etiquetar la frase y se repite hasta cinco veces. El modelo solo propone ediciones locales; nunca parafrasea ni reescribe libremente.

El entrenamiento es exclusivamente sintetico, con 3,0 millones de frases (2.999.656 tras limpieza): 1,5 millones de Wikipedia en ruso (wikimedia/wikipedia, 20231101.ru), 750.000 de documentos de Naciones Unidas (United Nations Parallel Corpus v1.0, ruso) y 750.000 de Tatoeba. El texto se corrompio con reglas de error escritas a mano, entre una y cuatro erratas por frase (habitualmente una), dejando cerca del 10% de frases limpias para que el modelo aprenda a no tocar texto correcto. Las reglas se validaron sobre texto real y los datos se revisaron para detectar contradicciones; solo se modifican palabras donde todas las lecturas de diccionario coinciden (por ejemplo, un verbo solo se altera tras un sujeto inequivoco: pronombre o sustantivo en nominativo, nunca un nombre propio, numeral o colectivo como большинство).

## Capacidades

- Correccion de concordancia verbo-sujeto en presente y futuro (Дети играет → играют, Я идёт → иду, Ты хочу → хочешь).
- Correccion de concordancia en pasado, genero y numero (Девочка пошёл → пошла, Они был → были), incluidos sujetos que son cosas (туман рассеялось → рассеялся).
- Distincion de -тся y -ться (Мне нравиться → нравится, Она хочет учится → учиться).
- Concordancia de adjetivo y sustantivo (в большой городе → большом, красивый девушка → красивая).
- Correccion de caso tras preposicion que rige caso (о погода → погоде, без сахар → сахара).
- Ajuste de la forma de la preposicion (в вторник → во, с всеми → со, о этом → об).
- Union de palabras escritas separadas (Так же → Также, что бы → чтобы, Не смотря → Несмотря).
- Insercion de guiones omitidos (что то → что-то, из за → из-за, по прежнему → по-прежнему).
- Correccion de locuciones prepositivas (В течении года → В течение, По приезду → По приезде).
- Eliminacion de palabras duplicadas y mayuscula al inicio de frase.
- Salida con sugerencias posicionadas: start, length, original y replacement sobre el texto del usuario.
- Ejecucion on-device en CPU sin GPU ni clave de API, mediante ONNX Runtime.

## Casos de uso

- Asistente de escritura en navegador o escritorio: el modelo devuelve posiciones de caracter y reemplazos, de modo que la interfaz puede subrayar el error y ofrecer la correccion sin reescribir el texto del usuario; su naturaleza on-device evita enviar el texto a un servidor.
- Revision de textos academicos y periodisticos en ruso: corrige concordancias y locuciones prepositivas frecuentes en registros formales, apoyandose en el componente de Naciones Unidas del entrenamiento para ese registro.
- Preprocesado de corpus y datasets: limpieza de erratas gramaticales en textos rusos antes de alimentar otros modelos o pipelines de analisis, con ediciones locales y trazables.
- Extension de corrector ortografico en editores de codigo o wikis: integracion via ONNX Runtime en plugins que necesiten correccion gramatical ligera sin dependencias de red.
- Herramienta de aprendizaje de ruso: las sugerencias con original y replacement permiten mostrar al estudiante que cambio y por que, sin parafrasear su redaccion.
- Moderacion y normalizacion de contenido generado por usuarios: normalizacion de mayusculas iniciales, palabras duplicadas y guiones omitidos en comentarios o formularios antes de su publicacion.
- Procesamiento por lotes en CPU: al ser un unico archivo ONNX fp32 y no requerir GPU, puede ejecutarse en servidores sin acelerador para corregir grandes volumenes de texto con latencia moderada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Inferencia en CPU con ONNX Runtime; no requiere GPU ni clave de API.
- VRAM estimada: no aplica en el caso CPU; para ejecucion en GPU no se documentan requisitos.
- GPU recomendadas: no disponible (el modelo esta disenado para CPU).
- Cabe en GPU de consumo: no disponible; el diseno apunta a ejecucion en CPU.
- Opciones de despliegue: ONNX Runtime (libreria onnx), con el script quickstart.py y la dependencia tokenizers y huggingface_hub.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones completas de alternativas en la informacion proporcionada; la comparativa cuantitativa no esta disponible. Como referencia cualitativa, el modelo se apoya en ai-forever/ruBert-base (Apache-2.0) y comparte categoria con correctores gramaticales rusos basados en GECToR o en modelos encoder, pero no se aportan parametros, contexto ni resultados comparables.

## Limitaciones y advertencias

- Modelo especializado unicamente en ruso; no soporta otros idiomas.
- Solo realiza ediciones locales: no parafrasea ni reescribe frases, por lo que no corrige problemas de estilo o estructura global.
- Entrenado exclusivamente con datos sinteticos generados por reglas; los errores no cubiertos por esas reglas pueden no detectarse.
- Riesgo de falsos positivos en construcciones validas que se parezcan a un error, aunque el entrenamiento incluye un 10% de frases limpias y reglas restrictivas para reducir este riesgo.
- Riesgo de alucinacion limitado por el diseno (solo aplica etiquetas de edicion), pero las sustituciones pueden ser incorrectas en contextos ambiguos.
- Longitud de contexto no documentada; no se garantiza el comportamiento en textos muy largos.
- Licencia Apache-2.0, que permite uso comercial con atribucion y sin garantias; conviene fijar la revision v1.0.0 para reproducibilidad.
- No se documentan sesgos especificos ni evaluaciones de robustez fuera de los conjuntos de validacion descritos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/proofbird/gector-bert-ru
- Repositorio con revision fijada: https://huggingface.co/proofbird/gector-bert-ru/tree/v1.0.0
- Aplicacion Proofbird: https://proofbird.app
- Modelo base ruBERT-base: https://huggingface.co/ai-forever/ruBert-base
- Dataset Wikipedia en ruso: https://huggingface.co/datasets/wikimedia/wikipedia
- Tatoeba: https://tatoeba.org
- Paper de referencia (arxiv:2309.10931): https://arxiv.org/abs/2309.10931
- Quickstart en Colab: https://colab.research.google.com/#fileId=https%3A//huggingface.co/proofbird/gector-bert-ru/blob/main/quickstart.ipynb
