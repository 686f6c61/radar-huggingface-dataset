# PharosAIFactory/Phos-M3-14B-sft-preview

## Resumen

Phos-M3-14B-sft-preview es un modelo de 14.000 millones de parametros de tipo decoder-only transformer con codificador de vision, basado en la arquitectura Mistral 3. Lo desarrolla PharosAIFactory, un consorcio del proyecto Pharos AI Factory que incluye el Centro de Investigacion ATHENA, la Universidad Tecnica Nacional de Atenas (NTUA) y el NCSRD "Demokritos". Su objetivo es el entrenamiento y ajuste de modelos multilingues con enfasis particular en griego, dentro de la vertical de Lengua y Cultura del proyecto.

El modelo toma como punto de partida Phos-M3-14B-base (continuacion del preentrenamiento de Ministral-3-14B-Base-2512 con unos 206.000 millones de tokens, con sesgo hacia el griego) y aplica una fase de ajuste supervisado (SFT) seguida de una fusion de pesos con Ministral-3-14B-Instruct-2512. Es relevante ahora porque cubre una laguna historica: los modelos multilingues de proposito general suelen rendir de forma deficiente en griego, y esta familia aborda de forma explicita tanto el griego moderno como el griego antiguo y mas de veinte lenguas europeas adicionales.

Esta ficha corresponde a la etapa SFT, no a la version final alineada por RL. La propia model card advierte que el modelo no ha recibido optimizacion por preferencias ni refuerzo, y que las mejoras en matematicas, codigo y seguridad provienen de la etapa posterior representada por Phos-M3-14B-instruct. Para evaluar la etapa SFT como tal, los datos de referencia mas utiles son los de griego, donde ya supera a Ministral-3-14B-Instruct-2512 en generacion y conocimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder-only transformer con codificador de vision (arquitectura Mistral 3); entrada de texto e imagen, salida de texto |
| Parametros totales | 13.945.031.680 (~14B) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | 32.768 tokens (el ejemplo oficial con vLLM usa `--max-model-len 32768`); las conversaciones de entrenamiento llegan hasta 16K tokens |
| Tipos de cuantizacion | no disponible (solo se documenta bfloat16 en el ejemplo oficial con transformers; no se publican pesos GGUF ni AWQ/GPTQ) |
| Idiomas soportados | 40 codigos de idioma: el, grc, en, bg, cs, da, de, es, et, fi, fr, ga, hr, hu, it, lt, lv, mt, nl, pl, pt, ro, sk, sl, sv, be, ca, eu, gl, hy, hyw, is, la, mk, nb, nn, ru, sq, sr, tr, uk |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria transformers); plantilla de chat propia en `chat_template.jinja` |
| Tokenizador | Tokenizador original de Ministral 3 |
| Tamano del repositorio | 27,9 GB |
| Pipeline declarado | image-text-to-text |
| Endpoint compatible | si (etiqueta `endpoints_compatible`) |

## Arquitectura y entrenamiento

La arquitectura corresponde a Mistral 3 en configuracion decoder-only con un codificador de vision acoplado, lo que permite entrada multimodal de texto e imagen con salida unicamente de texto. El modelo no introduce cambios de arquitectura respecto a la linea Ministral 3: la innovacion del linaje Pharos esta en el dato y en el post-entrenamiento, no en el diagrama de bloques.

El entrenamiento se organizo en tres fases documentadas. Primero, un preentrenamiento continuado de Ministral-3-14B-Base-2512 sobre aproximadamente 206.000 millones de tokens con enfasis en griego, que produce Phos-M3-14B-base. Segundo, un ajuste supervisado sobre la mezcla PHAROS SFT v2, de unos 5.100 millones de tokens por epoca, con 1,6 millones de conversaciones de hasta 16K tokens que cubren chat y dialogo multiturno, seguimiento de instrucciones, STEM y razonamiento, programacion, llamadas a herramientas y tareas agenticas, traduccion y preguntas de conocimiento; el griego representa aproximadamente el 8,5 % de los tokens, junto con ingles y mas de 20 lenguas europeas. Tercero, una fusion de pesos del checkpoint SFT con Ministral-3-14B-Instruct-2512.

Hay dos incertidumbres que la propia model card deja explicitas mediante anotaciones TODO: el numero exacto de epocas e iteraciones del SFT con el checkpoint concreto usado, y el metodo de fusion junto con los pesos aplicados. La model card tambien marca como pendiente de confirmar cual de los modelos Ministral se empleo en la fusion. No consta el uso de RLHF, DPO ni aprendizaje por refuerzo en esta etapa.

La plantilla de chat es propia del repositorio y no anade prompt de sistema por defecto; cuando se pasan herramientas junto a un prompt de sistema, las instrucciones de uso de herramientas se concatenan a dicho prompt de sistema. La configuracion de muestreo recomendada es temperatura 0,4-0,6 y top_p 0,95; con temperaturas muy bajas (<= 0,2) aumenta el riesgo de bucles de repeticion, un detalle relevante para despliegues en produccion.

## Capacidades

- Generacion de texto en griego moderno, griego antiguo y mas de veinte lenguas europeas adicionales, con especial atencion al registro cultural griego.
- Razonamiento y conocimiento general: la evaluacion en MMLU-Pro (el) pasa de 48,5 en Ministral-3-14B-Instruct-2512 a 61,7 en esta version.
- Seguimiento de instrucciones (IFEval en griego, prompt strict) con 74,5 frente a 50,3 del modelo de referencia.
- Programacion y tareas STEM: el SFT incluye datos de codigo y matemematicas en la mezcla, aunque la model card atribuye las mejoras sustanciales en estas areas a la etapa RL de la version instruct.
- Llamada a herramientas y function calling, con instrucciones de uso de herramientas inyectadas en el prompt de sistema cuando se proporcionan herramientas.
- Tareas agenticas y razonamiento multietapa, presentes en la mezcla de SFT.
- Traduccion, incluida traduccion cultural en el par ingles-griego.
- Preguntas y respuestas de conocimiento, con un banco especifico de cultura griega (Greek Culture Bench).
- Entrada multimodal de imagen y texto (pipeline image-text-to-text), con salida de texto.
- Modo de razonamiento extendido (thinking mode) no documentado para esta version; las columnas marcadas con † en los benchmarks corresponden a modelos de referencia ejecutados en ese modo, no a Phos.

## Casos de uso

- Atencion al cliente en griego y en lenguas europeas: el modelo mantiene conversaciones multiturno con un contexto de hasta 32.768 tokens, suficiente para historiales largos de incidencia, y el SFT se entreno explicitamente con 1,6 millones de conversaciones de hasta 16K tokens.
- Sistemas de retrieval-augmented generation sobre documentacion griega: la ventana de 32K permite insertar varios fragmentos largos y el modelo responde con conocimiento cultural y linguoistico local que los modelos de proposito general no capturan, como muestran los 54,5 puntos en Greek Culture Bench frente a 46,5 de Ministral-3-14B-Instruct-2512.
- Traduccion editorial y cultural en par ingles-griego: obtiene 67,7 chrF en Cultural MT y 39,8 BLEU en WMT24++ en->el, por encima del modelo base de Ministral en el segundo caso (36,4 BLEU), lo que lo hace adecuado para localizacion de contenidos con carga cultural.
- Pipeline de agentes con llamadas a herramientas: la plantilla de chat admite herramientas y las incorpora al prompt de sistema, de modo que puede usarse en flujos de orquestacion donde el modelo decide invocar funciones y encadenar varios pasos.
- Apoyo a la ensenanza y evaluacion de griego clasico: al incluir griego antiguo (grc) y latin (la) entre los idiomas declarados, sirve para asistencia en traduccion de textos y generacion de ejercicios con contexto largo.
- Extraccion de informacion de documentos con imagenes: el pipeline es image-text-to-text, asi que puede procesar formularios, capturas o paginas escaneadas y devolver texto estructurado, siempre que se valide la salida al no existir datos publicados de rendimiento en OCR o tareas visuales.
- Asistente de documentacion tecnica multiidioma para equipos europeos: con 40 idiomas declarados y datos de SFT en mas de 20 lenguas europeas, es util como modelo unico en organizaciones con plantilla en varios paises, reduciendo el numero de modelos a mantener.
- Generacion de codigo como paso intermedio: el SFT aporta datos de programacion, pero para produccion se recomienda esperar a la version instruct con etapa RL, segun la propia recomendacion del autor.

## Benchmarks y rendimiento

La evaluacion publicada cubre griego y usa el Pharos Evaluation Suite (Inspect, lm-evaluation-harness y LiveCodeBench). Los modelos Phos se muestrearon con temperatura 0,4, top_p 0,95, top_k 40 y penalizacion de presencia 1,0; el resto de modelos uso sus ajustes recomendados. Las cifras marcadas con † corresponden a modelos ejecutados en modo thinking y se muestran en cursiva como referencia, ya que consumen muchos mas tokens de salida por respuesta.

| Benchmark | Phos sft | Phos instruct | Ministral-3-14B-Instruct | Qwen3.5-9B | Gemma-4-12B-it | Apertus-v1.5-70B | EuroLLM-22B | Llama-Krikri-8B |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| MMLU-Pro (el) | 61,7 | 66,3 | 48,5 | 61,0 | 67,1 | 45,3 | 35,7 | 32,9 |
| Examenes Panhelenicos | 60,7 | 64,5 | 60,5 | 59,6 | 55,2 | 50,0 | 42,9 | 40,7 |
| Examenes Protipa | 65,5 | 69,0 | 63,4 | 68,4 | 63,2 | 58,9 | 49,2 | 47,8 |
| Greek Culture Bench | 54,5 | 54,7 | 46,5 | 46,6 | 45,1 | 50,5 | 43,9 | 49,4 |
| IFEval (el), prompt strict | 74,5 | 81,3 | 50,3 | 68,0 | 74,5 | 74,3 | 58,6 | 60,8 |
| Cultural MT en<->el (chrF) | 67,7 | 69,2 | 61,2 | 64,4 | 65,9 | 69,2 | 66,4 | 56,9 |
| WMT24++ en->el (BLEU) | 39,8 | 41,0 | no disponible (el dato de 10,5 BLEU publicado se descarta como anomalia de evaluacion) | 33,3 | 36,0 | 39,1 | 40,0 | 36,4 |

En modo thinking, los dos modelos de referencia adicionales registran: Qwen3.5-9B con 73,5 en MMLU-Pro (el), 69,8 en Panhelenicos, 74,6 en Protipa, 52,3 en Greek Culture Bench, 81,0 en IFEval (el), 65,9 chrF en Cultural MT y 34,4 BLEU en WMT24++; Gemma-4-12B-it con 75,8, 68,6, 72,7, 52,3, 83,2, 67,0 y 36,9 respectivamente.

No se han publicado resultados de benchmarks en ingles ni en el resto de lenguas europeas en la informacion disponible. Tampoco hay datos publicados de evaluacion en tareas visuales, pese a que el pipeline declarado es image-text-to-text.

## Requisitos de hardware

- Inferencia en bfloat16: 13.945.031.680 parametros equivalen a aproximadamente 27,9 GB de pesos (coincide con el tamano del repositorio), por lo que se necesita un dispositivo con unos 30 GB de VRAM o mas. Una unica GPU de 40 GB (A100 40GB) o de 80 GB (A100 80GB, H100) permite cargar el modelo sin cuantizar, con margen para la cache KV.
- Contexto largo: con 32.768 tokens de ventana, la cache KV crece de forma apreciable; para exprimir el maximo de contexto conviene H100/A100 80GB o tensor parallelism sobre dos o mas GPU.
- GPU de consumo: una RTX 4090 (24 GB) no puede cargar los pesos en bf16 completos. La model card no documenta cuantizaciones disponibles, de modo que no se puede confirmar que existan GGUF o AWQ equivalentes para este checkpoint; hasta que se publiquen, la ejecucion en GPU de consumo no esta soportada por la documentacion.
- Opciones de despliegue: vLLM (documentado por el autor, con `--max-model-len 32768`) y transformers con `AutoModelForImageTextToText` y `torch_dtype=torch.bfloat16`. No se documentan instrucciones para llama.cpp, Ollama o TGI.
- Compatibilidad de endpoints: la etiqueta `endpoints_compatible` indica que el repositorio puede servirse como endpoint, con el ejemplo `vllm serve PharosAIFactory/Phos-M3-14B-sft --max-model-len 32768`.
- Latencia y throughput: no disponibles. No hay medidas publicadas de tokens por segundo ni de tiempo a primer token.
- Almacenamiento: aproximadamente 27,9 GB para los pesos en safetensors, mas espacio adicional si se despliega con motor de inferencia y cache.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en griego | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Phos-M3-14B-sft | ~14B | 32.768 tokens | MMLU-Pro (el) 61,7; IFEval (el) 74,5; Culture Bench 54,5; WMT24++ 39,8 BLEU | Apache-2.0 | Hugging Face, transformers y vLLM |
| Ministral-3-14B-Instruct-2512 | ~14B | no disponible | MMLU-Pro (el) 48,5; IFEval (el) 50,3; Culture Bench 46,5; WMT24++ no disponible | no disponible en la informacion | Hugging Face (referenciado como base) |
| Qwen3.5-9B | ~9B | no disponible | MMLU-Pro (el) 61,0; IFEval (el) 68,0; Culture Bench 46,6; WMT24++ 33,3 BLEU | no disponible en la informacion | usado como referencia de evaluacion |
| Gemma-4-12B-it | ~12B | no disponible | MMLU-Pro (el) 67,1; IFEval (el) 74,5; Culture Bench 45,1; WMT24++ 36,0 BLEU | no disponible en la informacion | usado como referencia de evaluacion |
| EuroLLM-22B | ~22B | no disponible | MMLU-Pro (el) 35,7; IFEval (el) 58,6; Culture Bench 43,9; WMT24++ 40,0 BLEU | no disponible en la informacion | usado como referencia de evaluacion |
| Llama-Krikri-8B | ~8B | no disponible | MMLU-Pro (el) 32,9; IFEval (el) 60,8; Culture Bench 49,4; WMT24++ 36,4 BLEU | no disponible en la informacion | usado como referencia de evaluacion |

Las cifras son las publicadas en la model card, con el mismo arnes de evaluacion para todos los modelos comparados excepto el muestreo propio de cada uno. La comparativa contra Phos-M3-14B-instruct tambien es directa, al ser el modelo siguiente de la misma familia: la etapa RL mejora MMLU-Pro (el) de 61,7 a 66,3, IFEval (el) de 74,5 a 81,3 y WMT24++ de 39,8 a 41,0 BLEU.

## Limitaciones y advertencias

- Modelo en fase SFT: no ha recibido optimizacion por preferencias (DPO, RLHF) ni aprendizaje por refuerzo. La propia model card remite a Phos-M3-14B-instruct para el modelo entrenado con RL y advierte de limitaciones conocidas.
- Matematicas, codigo y seguridad: la model card atribuye estas capacidades principalmente a la etapa RL del modelo instruct, por lo que la etapa SFT no debe emplearse en produccion para tareas criticas de codigo o para guardarrailes de seguridad.
- Riesgo de repeticion con temperaturas bajas: con temperatura <= 0,2 aumentan los bucles de repeticion; se recomienda 0,4-0,6 y top_p 0,95. Cualquier despliegue que fije temperatura 0 o muy baja debe revisarse.
- Evaluacion incompleta: los benchmarks publicados cubren solo griego. No hay resultados en ingles, en las otras lenguas europeas ni en tareas visuales, pese a que el pipeline declarado acepta imagenes.
- Sesgos y calidad por lengua: la mezcla de SFT dedica aproximadamente un 8,5 % de tokens al griego y el resto a ingles y otras lenguas europeas; el rendimiento en idiomas con baja representacion no esta documentado y la model card remite a una actualizacion futura para el resto de lenguas. No se documentan auditorias de sesgo.
- Anotaciones pendientes en la documentacion: la model card contiene TODOs sobre el numero de epocas e iteraciones del SFT, el checkpoint empleado, el metodo de fusion y los pesos de fusión, y duda sobre que modelo Ministral concreto se uso en la munxsa. Esto reduce la reproducibilidad del entrenamiento.
- Reproducibilidad del preentrenamiento: los datos del preentrenamiento continuado (unos 206.000 millones de tokens con enfasis en griego) se describen a alto nivel, sin composicion de dataset detallada.
- Licencia Apache-2.0: permite uso comercial y modificacion con las obligaciones propias de la licencia, pero las condiciones de la licencia deben verificarse contra los modelos base de la fusion (Ministral-3 y Pharos base), cuya licencia no se detalla en la informacion disponible.
- Preview: el identificador incluye "preview", por lo que los pesos, la plantilla de chat o las recomendaciones pueden cambiar; fijar una revision concreta del repositorio en produccion.
- La model card no publica numero de descargas ni telemetria de uso relevante para estimar adopcion; en la fecha de consulta figura con 222 descargas y 2 likes, lo que sugiere una comunidad pequena y menos validacion externa.

## Enlaces

- Repositorio del modelo: https://huggingface.co/PharosAIFactory/Phos-M3-14B-sft-preview
- Modelo base (preentrenamiento continuado): https://huggingface.co/PharosAIFactory/Phos-M3-14B-base
- Modelo tras etapa RL: https://huggingface.co/PharosAIFactory/Phos-M3-14B-instruct
- Modelo Ministral de referencia en la fusion: https://huggingface.co/mistralai/Ministral-3-14B-Instruct-2512
- Proyecto Pharos AI Factory: https://www.pharos-aifactory.eu/
- Metodo de ficha y evaluacion (Inspect): https://inspect.aisi.org.uk/
- Sumario y modelo oficial: no se han encontrado otros enlaces en la informacion proporcionada.
