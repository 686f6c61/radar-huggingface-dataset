# zoria-lm/Zoria-OCR-Mini

## Resumen

Zoria-OCR-Mini es un modelo multimodal de tipo image-text-to-text especializado en OCR y reconocimiento de texto manuscrito (HTR) en ucraniano, desarrollado por zoria-lm. Se obtiene mediante un fine-tuning completo de Qwen/Qwen3.5-9B (9.409.813.744 parametros, segun los metadatos del Hub) sobre el split de entrenamiento del dataset UkrainianCatholicUniversity/rukopys. El modelo recibe una imagen de pagina (foto o escaneo) y devuelve una salida estructurada con un registro por region: `x1 y1 x2 y2 <tipo> texto`, con coordenadas normalizadas en el rango 0..999.

Forma parte de la familia Zoria OCR Trio, donde Mini aporta la variante especializada en reconocimiento de manuscrito ucraniano con deteccion de regiones y clasificacion de tipo de contenido. Sobre el benchmark oficial RUKOPYS (382 paginas de test, presupuesto de imagen de 4.19 MP) alcanza un composite de 0.943 con el pipeline completo de MBR y bandas horizontales, frente a 0.951 del Trio completo y 0.944 de Karb-4B en modo nativo y greedy.

Su interes practico reside en tres decisiones de diseno poco habituales: salida compacta de una linea por region, vocabulario de decodificacion restringido a caracteres vistos en entrenamiento (modelo por caracteres, no por subpalabras) y un presupuesto de resolucion de imagen acotado a 4.19 MP. El modelo esta publicado bajo licencia Apache 2.0 y el repositorio ocupa 18.8 GB en formato safetensors BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal Qwen3.5 (fine-tuning de Qwen/Qwen3.5-9B) |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible (no se indica que el modelo base sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los pesos publicados estan en BF16) |
| Idiomas soportados | ucraniano (uk) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16; repo de 18.8 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B y se somete a un fine-tuning completo (no LoRA) sobre el split `train` de RUKOPYS, excluyendo `dev`, tras eliminar del entrenamiento las lineas `silver` de dev y las paginas sinteticas de cuadernos. El proceso dura 4 epocas; la ultima se realiza solo sobre `train` a resolucion completa, y los pesos finales son la media de tres checkpoints. El encoder de imagen y el decoder comparten el mismo transformer multimodal del modelo base, con un presupuesto de imagen de 4.19 MP por pagina.

Las tecnicas de entrenamiento aplicadas incluyen token dropout en la entrada bajo teacher forcing, una penalizacion por confusion entre letras visualmente similares (parte de los pares proviene de la lista publicada por Karb-4B), una variante de Interline CutMix que mezcla lineas procedentes de paginas distintas y una salida compacta de un registro por region. La decodificacion es por caracteres y el vocabulario de salida se limita a los simbolos presentes en los datos de entrenamiento (lista en `zoria_vocab.json`), lo que se aplica tambien en `eval_v2.py`. El objetivo declarado es que el modelo lea el texto en lugar de inferir palabras conocidas.

A nivel de inferencia, el pipeline de evaluacion combina varias pasadas: lectura de la pagina seis veces con votacion por consenso MBR y dos pasadas adicionales con bandas horizontales de 2 y 3, cuyos textos de linea se votan en `zoria_mini/combine.py`. En modo greedy y con una sola pasada la puntuacion cae a 0.939.

## Capacidades

- Generacion estructurada de regiones y texto: salida de una linea por region con formato `x1 y1 x2 y2 <tipo> texto`, coordenadas 0..999 y `↵` como marca de salto de linea interno.
- Clasificacion de tipo de region entre siete clases: `handwritten`, `printed`, `formula`, `table`, `annotation`, `image` y `graph`, funcionalmente equivalente a un analisis de layout.
- Reconocimiento de texto manuscrito (HTR) y OCR de texto impreso en ucraniano, incluido texto de archivo, dictados, ejercicios escolares y apuntes universitarios.
- Reconocimiento de formulas y tablas como tipo de region, con texto extraido en la misma linea que la deteccion.
- Funcion `parse()` en `zoria_mini/train_v2.py` que transforma la respuesta del modelo en regiones JSON compatibles con RUKOPYS.
- Decodificacion restringida por vocabulario de caracteres aprendido, orientada a reducir la generacion de palabras plausibles pero incorrectas.
- Convencionalismos conversacionales heredados del modelo base (tag `conversational`), aunque la tarea principal es de extraccion en un solo turno.
- No hay evidencia en la informacion disponible de soporte de tool calling, function calling, modo thinking, audio ni capacidades agenticas.

## Casos de uso

- Digitalizacion de archivos historicos ucranianos: el modelo reconoce manuscritos cursivos con bounding boxes y tipo de region, lo que permite indexar paginas de archivo por region y texto. En RUKOPYS, el subconjunto de archivo obtiene 0.954 con MBR y bandas, el resultado mas alto de la variante Mini.
- Correccion y transcripcion de dictados: con 0.964 en el subconjunto de dictados, Mini es adecuado para pasa a limpio de transcripciones escolares o actas escritas a mano, separando texto manuscrito de anotaciones.
- Extraccion de formulas en apuntes tecnicos: la clase `formula` permite aislar formulas antes de pasarlas a un motor de conversion a LaTeX, en lugar de perderlas en una transcripcion plana de la pagina.
- Deteccion de tablas y regiones graficas en documentos mixtos: las clases `table`, `image` y `graph` permiten segmentar una pagina para aplicarle un pipeline distinto a cada bloque.
- Procesamiento masivo de expedientes escolares: con 0.927 en el subconjunto escolar y salida por region, se puede construir un indice estructurado a partir de lotes de escaneos y posteriormente filtrar por campos anotados.
- Evaluacion comparativa de motores OCR ucranianos: el pipeline `eval_v2.py`, `reread.py` y `combine.py` permite reproduciblemente medir este modelo y otros sobre RUKOPYS con distintas estrategias de lectura, util para seleccion de proveedor interno.
- Investigacion en HTR con salida estructurada: el codigo de combinacion MBR y el recorte en bandas sirven de linea base para experimentos con vocabulario de caracteres restringido y votacion de hipotesis.

## Benchmarks y rendimiento

Resultados en RUKOPYS test (382 paginas), con `rukopys-eval`:

| Modelo | Composite | DetF1 | ClassAcc | RegionCER | PageCER |
|---|---|---|---|---|---|
| Zoria OCR Mini (MBR + bandas) | 0.943 | 0.943 | 0.985 | 0.053 | 0.064 |
| Zoria OCR Mini (solo MBR) | 0.941 | 0.943 | 0.985 | 0.055 | 0.066 |
| Zoria OCR Mini (greedy, 1 pasada) | 0.939 | 0.936 | 0.989 | 0.063 | 0.064 |
| Karb-4B (nativo, greedy) | 0.944 | 0.949 | 0.987 | 0.048 | 0.067 |
| Zoria OCR Trio | 0.951 | 0.942 | 0.989 | 0.041 | 0.056 |

Desglose por fuente (Zoria OCR Mini con MBR + bandas frente a Karb-4B nativo):

| Fuente | Zoria OCR Mini | Karb-4B |
|---|---|---|
| Archivo | 0.954 | 0.949 |
| Dictados | 0.964 | 0.965 |
| Escuela | 0.927 | 0.924 |
| Universidad | 0.913 | 0.924 |

## Requisitos de hardware

- Inferencia en BF16: el autor indica que se necesita una GPU de 40 GB o mas, coherente con un modelo de 9.4 mil millones de parametros y pesos en BF16 (18.8 GB de repositorio, mas cache KV y preprocesado de imagenes).
- GPU recomendadas: A100 40/80 GB, H100, L40S de 48 GB, o cualquier acelerador con 40 GB o mas de memoria. Ademas, el pipeline de evaluacion requiere leer la pagina en 6 pasadas MBR mas 2 pasadas por bandas (en total 8 inferencias por pagina, escalas 1.0 y 0.85), por lo que conviene dimensionar para cargas batch.
- GPU de consumo: no cabe en RTX 4090 (24 GB) en BF16. No se han publicado cuantizaciones oficiales (GGUF, AWQ, FP8, GPTQ), por lo que no hay una ruta documentada de despliegue en consumer GPU.
- Despliegue: la documentacion recomienda `vllm==0.33.0` junto con `rapidfuzz`. La libreria `transformers` aparece como libreria oficial del modelo; no se documentan integraciones con llama.cpp, Ollama ni TGI.
- Latencia y throughput: el autor solo cuantifica una diferencia: sin `--samples`, `--scales` y bandas, la inferencia greedy es aproximadamente 11 veces mas rapida, a costa de bajar de 0.943 a 0.939 de composite. No se publican valores absolutos de tokens por segundo ni latencia por pagina.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Composite RUKOPYS | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zoria-OCR-Mini | 9.41 B | no disponible | 0.943 (MBR + bandas) / 0.939 (greedy) | Apache 2.0 | Hugging Face |
| Zoria-OCR-Trio | no disponible | no disponible | 0.951 | no disponible en la informacion disponible | Hugging Face |
| Karb-4B | no disponible | no disponible | 0.944 (nativo, greedy) | no disponible en la informacion disponible | Hugging Face |

Las tres referencias cubren la misma tarea sobre el mismo benchmark. Mini es mas precisa en archivo y escuela que Karb-4B, pero queda por detras en apuntes universitarios (0.913 frente a 0.924) y en RegionCER (0.053 frente a 0.048). El Trio completo supera a Mini en RegionCER (0.041) y PageCER (0.056).

## Limitaciones y advertencias

- Alcance linguistico restringido a ucraniano; no hay evidencia de rendimiento en castellano ni en otros idiomas.
- Punto debil claro en apuntes universitarios: 0.913 en el subconjunto `universidad`, el mas bajo de las cuatro fuentes, por detras de Karb-4B en ese escenario.
- Decompilacion de salida: las coordenadas estan normalizadas a 0..999 y las regiones se devuelven como texto plano; es necesario aplicar `parse()` para obtener JSON valido.
- Vocabulario cerrado: la decodificacion esta limitada a los caracteres vistos en entrenamiento (`zoria_vocab.json`). Simbolos fuera de ese conjunto pueden omitirse o corromperse.
- Coste computacional del modo de maxima precision: MBR mas bandas multiplica por 8 el numero de inferencias por pagina, con requisito de GPU de 40 GB o mas y sin cuantizaciones oficiales.
- Validacion experimental: la configuracion se eligio sobre 48 paginas de `dev` y el test se consulto dos veces (solo MBR y MBR + bandas). Las cifras de 0.943 corresponden a ese ajuste acotado; no hay informacion sobre variaciones en dominio distinto de RUKOPYS.
- No hay resultados de benchmarks estandar de lenguaje (MMLU, HumanEval, GSM8K) ni evaluacion de alucinacion en OCR de paginas fuera de distribucion.
- Las paginas de test no participaron en entrenamiento, pero si se excluyeron pares de lineas de dev y paginas sinteticas de cuadernos, lo que sesga el entrenamiento hacia el formato RUKOPYS.
- No se documentan sesgos derivados de la distribucion del dataset (manuscritos de origen escolar, universitario y de archivo).
- La licencia Apache 2.0 permite uso comercial sin restricciones adicionales conocidas, pero el rendimiento fuera del dominio ucraniano no esta respaldado por evaluaciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zoria-lm/Zoria-OCR-Mini
- Model card de la familia Zoria OCR Trio: https://huggingface.co/zoria-lm/Zoria-OCR-Trio
- Codigo de entrenamiento y parseo: https://huggingface.co/zoria-lm/Zoria-OCR-Trio/blob/main/zoria_mini/train_v2.py
- Scorer oficial: https://huggingface.co/UkrainianCatholicUniversity/rukopys-eval
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Referencia Karb-4B: https://huggingface.co/Deelle/Karb-4B
- Dataset RUKOPYS: https://huggingface.co/datasets/UkrainianCatholicUniversity/rukopys
