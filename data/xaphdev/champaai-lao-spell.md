# xaphdev/champaai-lao-spell

## Resumen

champaai-lao-spell es un modelo especializado en correccion ortografica de lao, desarrollado por xaphdev bajo el paraguas del proyecto ChampaAI. Resuelve un problema muy concreto: detectar y corregir errores tipograficos en texto lao, como letras visualmente parecidas, marcas de tono ausentes o incorrectas, letras duplicadas, sobrantes o eliminadas, y palabras partidas por espacios espurios. A diferencia de los grandes modelos de lenguaje generativos, no reescribe frases: decide caracter a caracter si conservar, eliminar, sustituir o insertar una letra, y solo aplica el cambio cuando la confianza supera un umbral configurable.

El modelo tiene 15,6 millones de parametros y se distribuye como un archivo ONNX de 16 MB en int8, disenado para ejecutarse en CPU o incluso en navegador sin GPU. Su relevancia radica en cubrir un idioma de bajos recursos como el lao con una herramienta ligera, desplegable en entornos con recursos limitados y con un enfoque conservador que minimiza falsos positivos (1,6 % de lineas correctas modificadas frente a un 94,1 % de errores corregidos en pruebas sinteticas). La licencia Apache 2.0 permite uso comercial sin restricciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo secuencial caracter a caracter, tipo text2text-generation) |
| Parametros totales | 15,6 millones |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 200 caracteres por fragmento (las lineas largas se cortan en trozos de hasta 200 caracteres) |
| Tipos de cuantizacion | int8 (ONNX), precision completa (ONNX), pesos PyTorch |
| Idiomas soportados | lao (lo) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (spell.int8.onnx, spell.onnx) y PyTorch (spell.pt) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de indicar que es un modelo de generacion texto-a-texto que opera caracter a caracter: para cada caracter decide entre mantenerlo, eliminarlo, reemplazarlo o anadir una letra faltante despues. El modelo espera cuatro posiciones en blanco tras el texto (que el script `spell.py` anade automaticamente); omitirlas reduce la precision en unos 3 puntos. Los archivos auxiliares incluyen `chars.json` (vocabulario de caracteres) y `settings.json` (umbrales de confianza por tipo de cambio).

El entrenamiento se realizo desde cero sobre texto web en lao (con atribucion en `ATTRIBUTION.md`), inyectando errores ortograficos de forma dinamica durante el entrenamiento, junto con un pequeno conjunto de frases cotidianas. No se incluyeron datos de audio ni datos personales. No se especifica el numero de tokens de entrenamiento ni si se emplearon tecnicas como RLHF o DPO.

## Capacidades

- Correccion ortografica en lao: letras erroneas o visualmente parecidas, marcas de tono ausentes o incorrectas, letras faltantes, duplicadas o sobrantes, y palabras rotas por espacios espurios.
- Decision caracter a caracter con umbral de confianza configurable (`careful=True` reduce tanto los cambios como las correcciones).
- Ejecucion en CPU sin GPU mediante ONNX Runtime y NumPy (sin necesidad de PyTorch).
- Ejecucion en navegador (demo web con procesamiento local en el dispositivo).
- No reescribe frases ni realiza correccion gramatical o de estilo.
- No soporta tool calling, agentes, vision, audio ni modo de razonamiento.

## Casos de uso

- Normalizacion de texto lao en pipelines de datos: limpiar articulos web o corpus recopilados antes de alimentar modelos de lenguaje o indices de busqueda, reduciendo el ruido tipografico con un modelo de 16 MB ejecutable en CPU.
- Correccion de entradas de usuario en formularios y buscadores: integrar el modelo en el backend para corregir consultas escritas con errores tipicos (marcas de tono, letras parecidas) antes de ejecutar la busqueda, mejorando la tasa de coincidencia.
- Postprocesado de OCR en lao: segun la model card, sobre 40 imagenes reales redujo la tasa de errores de caracteres del modelo OCR propio de 10,41 a 10,13 por cada 100, un beneficio pequeno pero medible; util como capa opcional tras un OCR en documentos escaneados.
- Edicion asistida en navegador: la demo web procesa el texto localmente, por lo que puede embeberse en un editor o corrector de textos lao sin enviar datos a servidores, adecuado para entornos con requisitos de privacidad.
- Limpieza de contenidos en plataformas de publicacion: corregir automaticamente errores ortograficos frecuentes en comentarios o articulos antes de publicarlos, con la opcion `careful=True` para minimizar cambios en texto ya correcto.
- Herramienta de escritorio offline: al requerir solo ONNX Runtime y NumPy y caber en 16 MB, puede distribuirse dentro de aplicaciones de escritorio o moviles para correccion ortografica sin conexion.
- Preprocesado de transcripciones manuales: aunque no se recomienda para salidas de reconocimiento de voz automatico, puede aplicarse a transcripciones tecleadas por humanos en lao para homogeneizar la ortografia antes de su analisis.

## Benchmarks y rendimiento

Evaluacion sobre 3.000 lineas reservadas de texto web lao, cada una con un unico error tipografico inyectado por programa (letras parecidas, marcas de tono, letras eliminadas, duplicadas o sobrantes, teclas vecinas, palabras partidas). Los ajustes se eligieron en un conjunto separado.

| Metrica | Resultado |
|---|---|
| Lineas cuyo error se corrigio completamente | 94,1 % |
| Lineas correctas que fueron modificadas | 1,6 % |

Otras observaciones publicadas por el autor:
- Salida de reconocimiento de voz: no usar; sobre la salida del modelo de voz del autor empeoro ligeramente los resultados.
- Salida de OCR: sobre 40 imagenes reales, redujo los errores de caracteres del modelo OCR propio de 10,41 a 10,13 por cada 100; sobre la salida de Tesseract no hubo diferencia util.

## Requisitos de hardware

- VRAM estimada: no requiere GPU; el archivo int8 ONNX ocupa 16 MB y el repositorio completo 0,1 GB.
- GPU recomendadas: ninguna; disenado para CPU.
- Cabe en cualquier GPU consumer, pero no es necesario; funciona en CPU de gama baja y en navegador.
- Opciones de despliegue: ONNX Runtime con NumPy (dependencias declaradas: `pip install onnxruntime numpy`), script `spell.py` para linea de comandos y clase `Speller` en Python; tambien pesos PyTorch (`spell.pt` con `model.py`).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. Los correctores ortograficos para lao son escasos y no se han encontrado alternativas con especificaciones verificables en el material disponible. Como referencia de categoria, los correctores ortograficos neuronales ligeros basados en ONNX para idiomas de bajos recursos suelen situarse en el rango de 5 a 50 millones de parametros y ejecutarse en CPU, pero no se aportan datos concretos de otros modelos.

## Limitaciones y advertencias

- El modelo se guia por la apariencia habitual de las palabras, no por el significado: puede cambiar un nombre propio o una palabra rara por una comun.
- Solo comprueba ortografia, no gramatica ni estilo.
- Una marca de tono eliminada que deja otra palabra real es una decision ambigua en cualquier caso.
- No debe usarse donde un cambio no verificado sea critico: nombres, numeros o textos legales.
- Las metricas de precision se obtuvieron con errores generados por programa del mismo tipo que los vistos en entrenamiento; en texto real se esperan resultados inferiores, y el autor no ha medido errores de tecleo reales.
- No usar sobre salida de reconocimiento de voz automatico: empeora los resultados.
- Algunos cambios en lineas "correctas" del test eran en realidad errores reales del texto web; otros fueron cambios erroneos en nombres y en palabras con dos formas aceptadas.
- Los errores que solo mueven un espacio o signo de puntuacion, y los intercambios entre dos palabras reales correctas (como ກໍ y ກໍ່), quedaron fuera del test porque ningun corrector puede saber cual se pretende.
- Las lineas largas se cortan en fragmentos de hasta 200 caracteres, lo que puede afectar a errores en los limites de corte.
- Licencia Apache 2.0: uso libre, incluido comercial, sin necesidad de permiso; debe conservarse el aviso de licencia en las copias compartidas y respetarse la atribucion de las fuentes de texto en `ATTRIBUTION.md`.

## Enlaces

- Hugging Face: https://huggingface.co/xaphdev/champaai-lao-spell
- Demo en navegador: https://laospell.champaai.com
