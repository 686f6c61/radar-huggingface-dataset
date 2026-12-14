# NTRanch/manga-ocr-base

## Resumen

manga-ocr-base es un modelo de reconocimiento optico de caracteres (OCR) especializado en texto japones presente en paginas de manga. Lo desarrolla kha-white en el marco del proyecto Manga OCR, y esta entrada concreta de Hugging Face es un espejo sin modificaciones (`NTRanch/manga-ocr-base`) publicado por NTRanch con fines de archivo y redistribucion. El modelo resuelve el problema del OCR sobre texto vertical y horizontal en japones, con furigana y tipografias de rotulacion propias del manga, un escenario donde los OCR genericos rinden mal.

Tecnicamente es un modelo vision-encoder-decoder de tipo transformer: un encoder visual procesa la imagen del recorte de texto y un decoder autoregresivo genera la transcripcion caracter a caracter. El repositorio ocupa aproximadamente 0,4 GB y los pesos estan en formato PyTorch. La licencia es Apache 2.0, lo que permite uso comercial sin restricciones adicionales mas alla de la atribucion.

Su relevancia practica esta en que cubre un nicho muy concreto (traduccion y digitalizacion de manga) con un modelo pequeno que puede ejecutarse en CPU y en GPU de consumo, y en que este espejo garantiza la disponibilidad de los pesos originales aunque el repositorio upstream cambie o desaparezca. No es un modelo de proposito general: no conversa, no razona y no genera codigo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-encoder-decoder (transformer), segun el tag `vision-encoder-decoder` |
| Parametros totales | no disponible (el repo pesa ~0,4 GB, lo que sugiere un orden de decenas de millones de parametros) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos distribuidos en formato original PyTorch) |
| Idiomas soportados | japones (el modelo esta especializado en texto japones de manga; la model card no declara lista formal de idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (checkpoint nativo); no se distribuye GGUF ni safetensors en este espejo |

## Arquitectura y entrenamiento

El modelo sigue el esquema vision-encoder-decoder: un encoder visual convierte la imagen del recorte de texto en una secuencia de caracteristicas y un decoder transformer autoregresivo genera la secuencia de caracteres japoneses correspondiente. Este diseno permite alimentar directamente la imagen de la pagina o del globo de dialogo sin necesidad de un detector de texto separado en muchos flujos, y funciona tanto con texto horizontal como vertical, algo habitual en el manga japones.

La informacion disponible no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o ajuste supervisado mas alla del entrenamiento supervisado tipico en tareas OCR. Tampoco se documentan innovaciones como decodificacion especulativa o atencion lineal. El espejo es byte a byte identico al original (verificado por sha256 contra el hash LFS publicado upstream), por lo que las caracteristicas tecnicas coinciden exactamente con las de `kha-white/manga-ocr-base`.

## Capacidades

- Reconocimiento de texto japones en imagenes: extrae la transcripcion de recortes de texto de manga, incluyendo kanji, hiragana y katakana.
- Manejo de texto vertical y horizontal, frecuente en la rotulacion de manga.
- Tolerancia a tipografias de rotulacion y a la presencia de furigana junto al texto principal.
- Entrada basada en imagen (recorte o region de pagina) y salida de texto plano.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento agentico.
- No tiene modo thinking ni capacidades de audio o video.
- Capacidad multilingue limitada al japones; no se declara soporte de otros idiomas.

## Casos de uso

- Digitalizacion de mangas escaneados: se recorta cada globo de dialogo o bloque de texto y se pasa al modelo para obtener la transcripcion, que despues se almacena en una base de datos o se usa para generar subtitulos.
- Traduccion asistida de manga: el texto japones extraido por el modelo se envia a un traductor automatico y se compone una version localizada; el OCR es el primer eslabon del pipeline y su calidad condiciona el resultado final.
- Creacion de corpus para investigacion en PLN japones: permite construir datasets de texto japones a partir de material grafico con licencia adecuada, utiles para entrenar o evaluar otros modelos.
- Accesibilidad: generar transcripciones de paginas de manga para lectores con discapacidad visual o para integrarlas en lectores de pantalla.
- Indexacion y busqueda de contenido: extraer el texto de una coleccion de manga para permitir busquedas por dialogo o personaje dentro de una biblioteca digital.
- Verificacion de calidad en flujos de escaneo: comparar la transcripcion del modelo con el texto esperado para detectar paginas mal escaneadas, desenfocadas o con recortes defectuosos.
- Preprocesado en proyectos de fansub o localizacion no comercial: automatizar la extraccion de texto antes de la revision humana, reduciendo el trabajo manual de transcripcion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de ~0,4 GB en pesos, la inferencia cabe holgadamente en menos de 2 GB de VRAM en precision completa; con cuantizacion o en CPU el consumo es aun menor.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente; una RTX 3060, RTX 4060 o superior ofrece margen de sobra. Tambien funciona en CPU para volumenes moderados.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna e incluso en equipos sin GPU dedicada.
- Opciones de despliegue: el proyecto upstream Manga OCR proporciona su propia CLI y API Python; al ser un checkpoint PyTorch estandar, puede cargarse con `transformers` (clase vision-encoder-decoder) y servirse con frameworks de inferencia genericos. No se documentan integraciones especificas con vLLM, llama.cpp u Ollama en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|
| manga-ocr-base (este espejo) | Vision-encoder-decoder OCR | Japones | Apache 2.0 | Hugging Face (espejo) |
| kha-white/manga-ocr-base (upstream) | Vision-encoder-decoder OCR | Japones | Apache 2.0 | Hugging Face (original) |
| Tesseract OCR | OCR clasico (no neuronal end-to-end) | Multiples, japones con paquete de idioma | Apache 2.0 | Local / open source |
| PaddleOCR | OCR neuronal (deteccion + reconocimiento) | Multiples, incluido japones | Apache 2.0 | Local / open source |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada; la comparacion se limita a tipo de modelo, licencia y disponibilidad.

## Limitaciones y advertencias

- Modelo de nicho: solo reconoce texto japones; no es un modelo conversacional ni de proposito general.
- Riesgo de error en tipografias muy estilizadas, texto deformado por perspectiva o imagenes de baja resolucion; la calidad del recorte de entrada es determinante.
- Posibles sesgos derivados de los datos de entrenamiento del proyecto original (tipos de manga, epocas y estilos concretos), no documentados en la informacion disponible.
- Riesgo de alucinacion en el decoder: puede generar caracteres plausibles que no aparecen en la imagen, especialmente en recortes ambiguos.
- Licencia Apache 2.0: permite uso comercial con atribucion; conviene revisar igualmente las condiciones del proyecto upstream y de los datos de entrenamiento originales.
- Este repositorio es un espejo sin mantenimiento declarado por parte de NTRanch; para actualizaciones y soporte debe consultarse el repositorio original de kha-white.
- No se declaran limitaciones de longitud de contexto ni de idioma mas alla de las propias del modelo.

## Enlaces

- Repositorio espejo en Hugging Face: https://huggingface.co/NTRanch/manga-ocr-base
- Repositorio original: https://huggingface.co/kha-white/manga-ocr-base
- Proyecto Manga OCR (codigo y CLI): no disponible en la informacion proporcionada
- Paper o blog tecnico: no disponible en la informacion proporcionada
