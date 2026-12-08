# tysirai/ASTER-STR

## Resumen

ASTER-STR es un modelo de reconocimiento de texto en escena (scene text recognition, STR), es decir, un sistema de vision por computador que transcribe el texto presente en imagenes naturales (letreros, senalizacion, productos, documentos fotografiados). Lo desarrolla el usuario tysirai y se distribuye bajo licencia MIT. A diferencia de los modelos de lenguaje generativos, su tarea es puramente image-to-text: recibe una imagen recortada de texto y devuelve la cadena de caracteres correspondiente.

El modelo es muy compacto: 21.086.601 parametros totales y un repositorio de apenas 0,1 GB en formato safetensors. Esta escala lo situa en la categoria de modelos ligeros desplegables en CPU o GPU de consumo, pensados para integrarse en pipelines de OCR con requisitos de latencia bajos. Segun los metadatos, se entreno sobre los datasets sinteticos MJSynth y SynthText, un enfoque habitual en STR para reducir la dependencia de datos anotados reales.

Su relevancia actual reside en que ofrece un punto de partida abierto (MIT) para tareas de lectura de texto en imagenes, con resultados declarados por el autor en los benchmarks clasicos de STR (IIIT5K, SVT, IC03, IC13, IC15, SVTP, CUTE80, SVHN, COCO-Text y TextZoom). No obstante, la model card no documenta arquitectura, contexto ni idiomas, por lo que varios apartados de esta ficha quedan como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de reconocimiento de texto en escena, image-to-text) |
| Parametros totales | 21.086.601 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT (codigo y pesos); datos de entrenamiento: desconocido |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo. Por el nombre (ASTER-STR) y la tarea declarada (str/recognition, image-to-text), se trata de un reconocedor de texto en escena, una familia de modelos que habitualmente combina un extractor de caracteristicas visuales con un decodificador de secuencias. No se especifica si usa un backbone convolucional, un transformer o un esquema hibrido, ni el tamano de las imagenes de entrada.

En cuanto a entrenamiento, los metadatos indican que se uso MJSynth y SynthText, dos datasets sinteticos generados por composicion de texto sobre fondos naturales, muy utilizados para preentrenar reconocedores STR. No se documenta el numero de tokens ni de imagenes, la composicion exacta del dataset, ni si hubo etapas de ajuste fino supervisado, RLHF o DPO (tecnicas propias de modelos generativos que no aplican directamente aqui). La licencia de los datos de entrenamiento figura como "unknown".

## Capacidades

- Reconocimiento de texto en escena: transcribe el contenido textual de imagenes recortadas de palabras o lineas.
- Tarea image-to-text: entrada de imagen, salida de cadena de caracteres.
- Entrenado sobre datos sinteticos (MJSynth, SynthText), lo que favorece la generalizacion a tipografias y fondos variados.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingues: no disponibles (no se declaran idiomas).
- No se documentan capacidades especiales como vision general, audio o modo de razonamiento.

## Casos de uso

- Digitalizacion de letreros y senalizacion: el modelo puede leer texto en fotografias de carteles o paneles y devolver la transcripcion, util para inventarios urbanos o accesibilidad.
- Extraccion de texto en documentos escaneados: integrado en un pipeline OCR, procesa recortes de lineas para reconstruir el contenido de facturas o formularios.
- Lectura de matriculas y etiquetas: con 21 M de parametros, cabe en dispositivos con recursos limitados para leer identificadores en imagenes.
- Preprocesado en sistemas de vision para retail: reconocer nombres de producto o precios en estanterias fotografiadas.
- Automatizacion de archivo fotografico: indexar imagenes por el texto que contienen (nombres de calles, comercios) para busqueda posterior.
- Componente en pipelines de moderacion o analisis de imagenes: detectar y transcribir texto superpuesto en capturas o memes.
- Prototipado rapido en investigacion: al ser MIT y ligero, sirve como baseline reproducible para experimentos de STR.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados, `verified: false`), fuente: TysirAI str board 2026.3, run c64afcbf28a9c874.

| Dataset | Word accuracy | 1 - NED |
|---|---|---|
| IIIT5K | 93,00 | 97,55 |
| SVT | 87,48 | 94,74 |
| IC03 | 89,37 | 93,94 |
| IC13 | 91,14 | 95,43 |
| IC15 | 73,86 | 87,17 |
| SVTP | 77,98 | 89,77 |
| CUTE80 | 81,25 | 90,90 |
| SVHN | 54,03 | 54,39 |
| COCO-Text-V2 (valid) | 52,37 | 69,00 |
| TextZoom | 85,52 | 91,70 |
| Union14M-L curve | 29,88 | 62,41 |
| Union14M-L multi-oriented | 10,15 | 25,02 |
| Union14M-L artistic | 25,67 | 64,92 |

Los resultados son solidos en los benchmarks clasicos de palabras recortadas (IIIT5K, IC13, IC03) y caen notablemente en escenarios dificiles: texto curvo, multi-orientado y artistico de Union14M-L, y en SVHN (digitos en escenas naturales). Esto es coherente con un entrenamiento exclusivamente sintetico sobre palabras horizontales.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 dado el tamano del modelo (21 M de parametros, ~84 MB en fp32); en fp16 o int8 aun menos.
- GPU recomendadas: cualquier GPU moderna sirve; no requiere A100 ni H100. Una RTX 4090 o incluso una GTX 1650 son mas que suficientes.
- Cabe en GPU de consumo y probablemente en CPU para cargas moderadas.
- Opciones de despliegue: al usar `library_name: tysirai` (libreria propia, no estandar), no se garantiza compatibilidad directa con vLLM, llama.cpp, Ollama o TGI; habria que consultar el codigo del autor.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de arquitectura ni de resultados comparables de otros modelos en la informacion proporcionada, por lo que la comparativa cuantitativa queda como "no disponible". Como referencia cualitativa, los reconocedores STR clasicos de la literatura (CRNN, ASTER original, PARSeq, ABINet) operan en rangos de parametros similares y se evaluan en los mismos benchmarks (IIIT5K, SVT, IC13, IC15), pero no se aportan sus cifras aqui para no inventar datos.

## Limitaciones y advertencias

- Entrenamiento exclusivamente sintetico (MJSynth, SynthText): el rendimiento cae drasticamente en texto curvo, multi-orientado y artistico, como muestran los resultados de Union14M-L.
- Mal rendimiento en SVHN (54,03 de word accuracy), lo que sugiere dificultades con digitos en escenas naturales.
- No se declaran idiomas soportados; probablemente limitado a caracteres latinos por los datasets de entrenamiento, pero no esta confirmado.
- Riesgo de alucinacion de caracteres en imagenes de baja calidad o con oclusiones, comun en modelos STR.
- Licencia MIT para codigo y pesos, pero licencia de los datos de entrenamiento desconocida, lo que puede afectar a un uso comercial estricto.
- Resultados de benchmarks no verificados por terceros (`verified: false`).
- La libreria de carga (`tysirai`) no es estandar, lo que puede complicar la integracion en stacks existentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tysirai/ASTER-STR
- Resultados del leaderboard: https://huggingface.co/datasets/tysirai/STR-Leaderboard-results/tree/2026.3
