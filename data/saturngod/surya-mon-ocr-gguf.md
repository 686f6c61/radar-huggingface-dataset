# saturngod/surya-mon-ocr-gguf

## Resumen

surya-mon-ocr-gguf es la conversion a formato GGUF de 8 bits del modelo saikchan/surya-mon-ocr, un modelo multimodal de tipo image-text-to-text especializado en OCR de texto Mon (mnw) impreso, con capacidad de reconocer tambien texto mezclado en birmano (my) e ingles (en). Lo publica el usuario saturngod y deriva, a su vez, de Surya OCR 2.5 de Datalab, que fue afinado por saikchan para la escritura Mon.

El modelo recibe una imagen (una pagina completa, un parrafo o una linea recortada) junto con un prompt fijo y devuelve la transcripcion en HTML. Su relevancia practica esta en que permite ejecutar OCR de una escritura de bajos recursos como el Mon en entornos sin GPU dedicada mediante llama.cpp, algo que no cubren los modelos OCR genericos.

La cuantizacion a 8 bits reduce el peso de los ficheros GGUF a 629 MB para el modelo de lenguaje y 205 MB para el codificador visual, frente a los aproximadamente 1,4 GB de los pesos originales. El repositorio tiene 588.763.968 parametros totales y ocupa 0,8 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multimodal image-text-to-text con arquitectura declarada `qwen35` en llama.cpp (codificador visual mas modelo de lenguaje) |
| Parametros totales | 588.763.968 |
| Parametros activos | No disponible (no consta que sea MoE) |
| Longitud de contexto | 16.384 tokens en los ejemplos de llama.cpp (`-c 16384`) |
| Tipos de cuantizacion | Q8_0 para el modelo de lenguaje; F16 para el codificador visual; version alternativa int8 con bitsandbytes para transformers |
| Idiomas soportados | mnw (mon), my (birmano), en (ingles) |
| Licencia | openrail (Modified AI Pubs OpenRAIL-M) |
| Formato de pesos | GGUF, safetensors (repositorio int8 para transformers) |

## Arquitectura y entrenamiento

El modelo sigue un esquema multimodal de dos componentes: un codificador visual en 16 bits que procesa la imagen y un modelo de lenguaje cuantizado a 8 bits (Q8_0) que genera la transcripcion en formato HTML. En llama.cpp se declar a la arquitectura `qwen35` y se ejecuta con `llama-mtmd-cli` o `llama-server`, que requieren cargar dos ficheros GGUF: el modelo de lenguaje y el `mmproj` del codificador visual.

El autor indica que no se realizo entrenamiento adicional en esta version: solo cambiaron el formato y la precision de los pesos. El modelo base, saikchan/surya-mon-ocr, es un afinado de Surya OCR 2.5 de Datalab para texto Mon impreso. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO. El prompt de entrenamiento es exactamente `OCR this block image to HTML.`, por lo que se recomienda usarlo literalmente.

## Capacidades

- Reconocimiento optico de caracteres sobre texto Mon impreso, incluyendo texto mixto con birmano e ingles.
- Entrada de pagina completa, parrafo o linea recortada por imagen.
- Salida en HTML: envuelve el texto en etiquetas como `<p>` o `<h1>`, que el cliente puede limpiar para obtener texto plano.
- Temperatura determinista recomendada (`0`) y longitud de salida de hasta 4600 tokens para una pagina completa.
- Dimensionamiento de imagen de aproximadamente 2 millones de pixeles para paginas completas; se recomienda ampliar imagenes de pagina pequenas antes de la inferencia.
- Compatibilidad con `llama-mtmd-cli`, `llama-server` y, de forma no probada segun el autor, con `transformers` y bitsandbytes.
- No soporta escritura manuscrita.

## Casos de uso

- Digitalizacion de libros y documentos impresos en Mon: se convierten las paginas del PDF a imagenes (por ejemplo con `pdftoppm -r 150 -png`) y se envian al modelo, que devuelve la transcripcion en HTML lista para archivar. Es adecuado porque el modelo esta afinado especificamente para Mon impreso.
- Servicio OCR local sin GPU: `llama-server` expone un endpoint compatible con OpenAI que puede consumirse desde un cliente Python sin dependencias adicionales, util en equipos con Apple Silicon o CPU.
- Recuperacion de texto para corpus linguisticos de baja representacion: documentacion, prensa o material educativo Mon en soportes impresos.
- Integracion en pipelines de gestion documental: el cliente puede limpiar las etiquetas HTML y volcar el texto a bases de datos o sistemas de busqueda.
- OCR de contenido mixto Mon-birmano-ingles: el modelo reconoce el cambio de escritura dentro del mismo bloque, util en publicaciones bilingues.
- Prototipado e investigacion sobre OCR de escrituras de Myanmar: permite experimentar con un modelo de ~589 millones de parametros en un portatil, sin infraestructura de servidor.
- Verificacion asistida de textos historicos: como paso previo a revision humana en documentos donde la precision de 99 % a nivel de caracter del modelo base puede no ser suficiente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible para esta version cuantizada. El autor indica que la precision de la version de 8 bits no se ha medido y que los ficheros GGUF solo se verificaron con una imagen de linea y una portada de libro. La model card del modelo base reporta un 99,0 % de exactitud a nivel de caracter en 4 paginas reales y 98,5 % en 24 recortes, sin contar espacios; esas cifras corresponden a los pesos originales, no a esta cuantizacion.

## Requisitos de hardware

- VRAM estimada para inferencia: los ficheros GGUF suman 629 MB (modelo de lenguaje Q8_0) + 205 MB (codificador visual F16), es decir, menos de 1 GB de pesos. La memoria real depende de la ventana de contexto y de la resolucion de la imagen; con `-c 16384` la KV cache puede anadir entre 1 y 2 GB.
- GPU recomendadas: cualquier GPU con 4 GB de VRAM o mas es suficiente dado el tamano del modelo; en practica, tambien funciona en CPU.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4070 o RTX 4090, e incluso en equipos Apple Silicon. El autor probo las ordenes con el build `b13712` de llama.cpp en un Mac Apple Silicon.
- Opciones de despliegue: llama.cpp (`llama-mtmd-cli` y `llama-server`), con soporte de la arquitectura `qwen35`; para `transformers` existe el checkpoint `surya-mon-ocr-int8/` con bitsandbytes, aunque el autor no lo ha probado y recomienda los GGUF. Requiere `transformers==5.17.0`.
- Latencia y throughput estimados: no disponible. La longitud de salida maxima recomendada es de 4600 tokens por pagina.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| saturngod/surya-mon-ocr-gguf (este modelo) | 588.763.968 | 16.384 tokens | No medido para la cuantizacion Q8_0 | openrail | Hugging Face, GGUF |
| saikchan/surya-mon-ocr (base) | No disponible | No disponible | 99,0 % de exactitud de caracter en 4 paginas reales; 98,5 % en 24 recortes | openrail | Hugging Face, pesos originales |
| datalab-to/surya-ocr-2.5 (origen) | No disponible | No disponible | No disponible | No disponible en la informacion proporcionada | Hugging Face |

## Limitaciones y advertencias

- El caracter `င` se emite como `ၚ`, un error sistematico heredado del modelo base.
- Las cabeceras en negrita o decorativas y la impresion desgastada concentran la mayoria de los errores; tambien se confunden letras visualmente parecidas.
- Las tablas se devuelven como texto plano, sin filas ni columnas.
- Puede producir repeticiones en bucle; en ese caso el autor recomienda recortar la imagen en partes mas pequenas.
- No soporta escritura manuscrita.
- La precision de la cuantizacion a 8 bits no se ha medido; la validacion fue minima (una linea y una portada).
- Licencia Modified AI Pubs OpenRAIL-M: uso gratuito para investigacion, uso personal y organizaciones con menos de 5 millones de dolares de ingresos y financiacion; prohibido usarla para competir con Datalab. Conviene revisar el fichero LICENSE para los terminos exactos.
- No esta afiliado ni respaldado por Datalab.
- Se recomienda revision humana de cualquier texto critico.
- Riesgo de alucinacion: no se documenta explicitamente, pero al ser un modelo generativo de OCR puede insertar o repetir texto; el prompt y la temperatura 0 mitigan parte del riesgo.
- La inferencia con `transformers` requiere la version exacta 5.17.0; versiones posteriores cargan mal el tokenizador del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/saturngod/surya-mon-ocr-gguf
- Modelo base: https://huggingface.co/saikchan/surya-mon-ocr
- Modelo origen (Surya OCR 2.5): https://huggingface.co/datalab-to/surya-ocr-2.5
- Codigo de entrenamiento del afinado Mon: https://github.com/NaiSaikChan/mon-ocr
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Releases de llama.cpp: https://github.com/ggml-org/llama.cpp/releases
- Licencia: https://huggingface.co/saturngod/surya-mon-ocr-gguf/blob/main/LICENSE
