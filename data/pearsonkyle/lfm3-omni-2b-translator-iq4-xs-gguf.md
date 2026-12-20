# pearsonkyle/lfm3-omni-2b-translator-iq4-xs-gguf

## Resumen

LFM3 Omni 2B es un modelo multimodal de LiquidAI (familia LFM3, disenada para inferencia en dispositivo) que combina un decodificador de lenguaje con proyectores de vision y audio. Esta ficha cubre una cuantizacion comunitaria en formato GGUF realizada por pearsonkyle, que aplica cuantizacion IQ4_XS con matriz de importancia (imatrix) sobre el modelo base LiquidAI/LFM3-Omni-2B, sin fine-tuning adicional. El resultado son dos ficheros (decodificador de 1.003,8 MB y proyector multimodal de 255,8 MB) que permiten ejecutar el modelo en local con llama.cpp, incluyendo vision y audio.

La relevancia de esta publicacion es practica: demuestra que un modelo omni de 1.728.801.600 parametros puede ejecutarse en un portatil o incluso en el navegador con un peso combinado de 1,26 GB, manteniendo tool calling y capacidades multimodales. El autor lo empaqueta como motor de una aplicacion de aprendizaje de mandarin ("Free Live Translator"), con soporte de ingles y chino, y publica evaluaciones sinteticas de seleccion de herramientas (21/24 casos superados) y de transcripcion de audio.

Es importante entender que se trata de una cuantizacion experimental y no de un modelo nuevo: la calidad final depende del modelo base de LiquidAI y de la agresividad de la cuantizacion IQ4_XS.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en la informacion proporcionada (modelo base multimodal con decodificador de lenguaje y proyectores de vision/audio) |
| Parametros totales | 1.728.801.600 |
| Parametros activos | No disponible |
| Longitud de contexto | 8192 tokens (valor usado en el comando de ejemplo con `-c 8192`; no se indica el maximo del modelo base) |
| Tipos de cuantizacion | IQ4_XS (decodificador y proyector multimodal) |
| Idiomas soportados | Ingles (en) y chino (zh); las pruebas incluyen mandarin y cantonés |
| Licencia | LFM Open License v1.0 (con condiciones de uso comercial en la seccion 5) |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

No se dispone de detalles de arquitectura del modelo base en la informacion proporcionada. Por la model card se deduce que LFM3-Omni-2B es un modelo multimodal con un decodificador de texto y proyectores separados para imagen y audio: el autor indica que para chat de texto local basta el decodificador y que, para imagenes y audio, hay que anadir el fichero `mmproj` correspondiente. El modelo base es LiquidAI/LFM3-Omni-2B y esta cuantizacion parte de LiquidAI/LFM3-Omni-2B-GGUF.

El proceso de cuantizacion lo realizo la herramienta Quant-Tuner del autor. La matriz de importancia (imatrix) se calculo con un piloto de 128 x 1.024 tokens muestreados de una mezcla bilingue de los datasets LLMTK (pearsonkyle/llmtk-sft-corpus-v2) y OPUS-100 (Helsinki-NLP/opus-100). El proyector multimodal se convirtio con un esquema independiente de solo pesos. No hubo fine-tuning adicional sobre el modelo base; los manifiestos JSON y los checksums SHA-256 estan publicados en el repositorio.

## Capacidades

- Generacion de texto conversacional en ingles y chino (incluye mandarin y ejemplos en cantonés).
- Capacidades multimodales: comprension de imagenes y de audio mediante el proyector `mmproj-LFM3-Omni-2B-IQ4_XS.gguf`.
- Tool calling y function calling: la model card menciona soporte de herramientas y MCP, con una evaluacion de 21/24 casos superados en seleccion de primera accion.
- Integracion con agentes mediante esquemas MCP (Model Context Protocol) definidos en la aplicacion del autor.
- Traduccion y practica de idiomas: el caso de uso principal declarado es la traduccion y el aprendizaje de mandarin con transcripciones y palabras clave.
- Razonamiento multi-turno en conversaciones cortas, segun el diseno de la aplicacion ("short Mandarin turns").
- No se documentan capacidades de generacion de codigo, matematicas avanzadas ni modo de razonamiento explicito (thinking) en la informacion disponible.

## Casos de uso

- Aprendizaje de idiomas en local: la aplicacion del autor usa el modelo para conversaciones cortas en mandarin con ayuda contextual (seleccionar una palabra para ver su traduccion al ingles). La ventana de 8192 tokens y el bajo peso (1,26 GB) permiten ejecutarlo en el navegador sin conexion.
- Traduccion asistida ingles-chino en dispositivo: el modelo puede traducir y explicar frases en entornos sin red, util en escuelas, viajes o entornos con restricciones de privacidad, gracias a que no requiere enviar datos a la nube.
- Seleccion de herramientas en agentes MCP: con tool calling y esquemas MCP, puede decidir que accion ejecutar (por ejemplo, abrir una leccion, guardar una nota o pedir una repeticion) a partir de la intencion del usuario.
- Analisis de imagenes en aplicaciones educativas: con el proyector multimodal puede extraer palabras clave de capturas o ilustraciones (la evaluacion del autor reporta 6/6 aciertos en palabras clave de imagen tanto en F16 como en IQ4_XS).
- Transcripcion y comprension de audio en practicas de pronunciacion: el proyector de audio permite identificar palabras clave en grabaciones de mandarin (6/6 en la evaluacion del autor), util para feedback basico de pronunciacion.
- Chat de bajo consumo en portatiles o moviles: al caber en CPU con llama.cpp y ocupar ~1 GB, es adecuado para asistentes locales de texto en equipos sin GPU dedicada.
- Prototipado de agentes multimodales: investigadores pueden usar esta cuantizacion para probar pipelines de vision-lenguaje-audio con coste minimo antes de pasar a modelos mayores.

## Benchmarks y rendimiento

Los unicos datos publicados son evaluaciones sinteticas del autor sobre la aplicacion, no benchmarks estandar (MMLU, HumanEval, GSM8K, etc. no estan disponibles).

| Prueba | F16 (original) | IQ4_XS |
|---|---|---|
| Seleccion de primera accion MCP (24 casos) | No disponible | 21/24 |
| Palabras clave de imagen (6 casos) | 6/6 | 6/6 |
| Palabras clave en grabaciones de mandarin (6 casos) | 6/6 | 6/6 |
| Lineas completas de mandarin (18 grabaciones) | 14/18 | 15/18 |

El autor advierte que estas muestras son demasiado pequenas para establecer una ventaja general de calidad y que pueden no detectar errores de transcripcion, nombres incorrectos, errores de pronunciacion o perdida de detalle visual fino. Los fallos en la prueba MCP fueron sentence-en, next-en y note-en.

## Requisitos de hardware

- VRAM/RAM estimada: el decodificador pesa 1.003,8 MB y el proyector multimodal 255,8 MB (1,26 GB combinados en disco). En ejecucion hay que sumar memoria de trabajo, contexto y el propio servidor de llama.cpp; con contexto de 8192 tokens y un solo slot (`-np 1`) es razonable esperar un uso de RAM en el rango de 1,5 a 2,5 GB, aunque no se publica una cifra exacta.
- GPU recomendadas: no se especifican. Por tamano, cabe en cualquier GPU consumer con 4 GB o mas de VRAM (por ejemplo, GTX 1650, RTX 3050, RTX 4060) y en GPUs de datacenter (A100, H100) sin aprovechar su capacidad.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna con al menos 4 GB de VRAM. Tambien puede ejecutarse solo en CPU.
- Opciones de despliegue: llama.cpp (llama-server), con soporte de `--mmproj` para vision y audio y `--jinja` para plantillas de chat. El autor indica compatibilidad con endpoints estilo OpenAI en `http://127.0.0.1:8080/v1`. No se mencionan vLLM, TGI, Ollama ni otros motores.
- Latencia y throughput: no disponibles. El autor solo indica que las pruebas se hicieron con temperatura cero, thinking desactivado y limite de 160 tokens de respuesta, sin cifras de velocidad.

## Comparativa con modelos similares

No se dispone de comparativas publicadas en la informacion proporcionada. Como referencia estructural, se puede situar frente a otros modelos pequenos multimodales en GGUF, pero sin datos de rendimiento verificables:

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| LFM3-Omni-2B IQ4_XS (esta ficha) | 1.728.801.600 | 8192 (usado en ejemplo) | LFM Open License v1.0 | GGUF |
| LFM3-Omni-2B (base, LiquidAI) | No disponible | No disponible | LFM Open License v1.0 | safetensors / GGUF oficial |
| Alternativas de ~2B multimodales | No disponible | No disponible | No disponible | No disponible |

No se han identificado en la informacion disponible modelos comparables concretos con datos de rendimiento para establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- Cuantizacion agresiva IQ4_XS: puede degradar detalles finos de vision, transcripcion de audio y nombres propios; el autor recomienda verificar el material de aprendizaje contra un diccionario.
- Evaluaciones muy pequenas (6 y 18 casos): no permiten concluir superioridad ni equivalencia respecto al modelo en F16.
- Idiomas limitados a ingles y chino; no hay soporte declarado de castellano.
- Riesgo de alucinacion propio de un modelo de ~2B: no se han publicado evaluaciones de fidelidad factual.
- La licencia LFM Open License v1.0 incluye condiciones de uso comercial en su seccion 5; es necesario revisarlas antes de uso en produccion.
- El modelo no genera voz: la reproduccion de audio en la aplicacion del autor usa un motor de voz separado, y el reconocimiento de microfono es una descarga independiente.
- El contexto de 8192 tokens es el valor usado en el ejemplo de despliegue; no se confirma si es el maximo del modelo base.
- Los casos de prueba MCP son sinteticos y no se ejecutaron acciones reales de herramientas ni se usaron datos de alumnos.
- El repositorio tiene 0 likes y unas 1014 descargas en el momento de la consulta: es una publicacion comunitaria reciente, sin validacion amplia de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/pearsonkyle/lfm3-omni-2b-translator-iq4-xs-gguf
- Modelo base: https://huggingface.co/LiquidAI/LFM3-Omni-2B
- GGUF oficial del modelo base: https://huggingface.co/LiquidAI/LFM3-Omni-2B-GGUF
- Aplicacion Free Live Translator: https://pearsonkyle.github.io/learn-chinese-for-free/me/ai
- Chat con Mo: https://pearsonkyle.github.io/learn-chinese-for-free/talk/free
- Hugging Face Space: https://huggingface.co/spaces/pearsonkyle/Learn-Chinese-For-Free
- Codigo fuente de la aplicacion: https://github.com/pearsonkyle/learn-chinese-for-free
- Herramienta de cuantizacion Quant-Tuner: https://github.com/pearsonkyle/Quant-Tuner
- Dataset LLMTK: https://huggingface.co/datasets/pearsonkyle/llmtk-sft-corpus-v2
- Dataset OPUS-100: https://huggingface.co/datasets/Helsinki-NLP/opus-100
