# Omega-Factory/Qwen4-35B-A3B-Turbo-GGUF

## Resumen

Qwen4-35B-A3B-Turbo-GGUF es una compilacion cuantizada y comprimida del modelo multimodal Qwen/Qwen4-35B-A3B, publicada por Omega-Factory. Se distribuye en formato GGUF para su uso con llama.cpp y Ollama, e incluye pesos en varias precisiones (Q8_0, Q4_K_M y Q2_K) junto con un proyector multimodal en BF16 para tareas de imagen-texto. El repositorio ocupa 265,7 GB e incluye todas las variantes; la variante recomendada Q4_K_M pesa 41,05 GB en disco.

El modelo base es un transformer de tipo mezcla de expertos (MoE) con 50.481.624.192 parametros totales y 40 capas, con 256 expertos enrutados de los que se activan los 8 principales (top-8) por token. La model card declara una longitud de contexto de 1.048.576 tokens, lo que lo situa en la categoria de contexto muy largo, y capacidades multimodales de texto y vision. La licencia es Apache 2.0.

La relevancia de esta ficha radica en que ofrece una via practica para ejecutar un modelo MoE multimodal de gran tamano en hardware de gama alta (la model card menciona evaluacion en 2x NVIDIA H200) reduciendo el peso en disco un 63,1 % respecto a los pesos BF16 originales (111,09 GB). El autor publica ademas una matriz de precision y una evaluacion pareada con McNemar para documentar la perdida de calidad introducida por la cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos), 40 capas, 256 expertos enrutados con top-8 |
| Parametros totales | 50.481.624.192 |
| Parametros activos | no disponible (top-8 de 256 expertos enrutados; numero exacto de parametros activos no indicado) |
| Longitud de contexto | 1.048.576 tokens (segun model card) |
| Tipos de cuantizacion | Q8_0, Q4_K_M (recomendada), Q2_K; proyector mmproj en BF16 |
| Idiomas soportados | en |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); incluye mmproj BF16 para vision |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 40 capas y 256 expertos enrutados, de los que se activan los 8 principales por token. Esta ficha corresponde a una compilacion cuantizada, no a un reentrenamiento: los pesos se derivan de Qwen/Qwen4-35B-A3B (revision c06f0c19d941) y se distribuyen en formato GGUF con cuantizaciones Q8_0, Q4_K_M y Q2_K, acompanados de un proyector multimodal mmproj en BF16 para el procesamiento de imagenes. La model card indica el uso de imatrix en el proceso de cuantizacion.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base uso RLHF o DPO; esos datos corresponden a la model card del modelo base, que no se incluye en la informacion proporcionada. La innovacion tecnica documentada por el autor es el proceso de compresion: reduce el peso de 111,09 GB a 41,05 GB (63,1 %) y publica una evaluacion pareada con intervalos de confianza al 95 % y recuento de flips McNemar (preguntas que pasan de correctas a incorrectas y viceversa) para cada variante.

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno.
- Razonamiento matematico (evaluado en GSM8K y MATH-500) y resolucion de preguntas de conocimiento (ARC-MC).
- Capacidades multimodales de imagen a texto: el repositorio incluye un proyector mmproj BF16 que permite describir imagenes y responder preguntas sobre ellas mediante `llama-mtmd-cli`.
- Contexto muy largo de hasta 1.048.576 tokens, adecuado para documentos extensos y conversaciones prolongadas.
- Compatibilidad con endpoints OpenAI a traves de `llama-server`.
- Soporte de inferencia en llama.cpp y Ollama.
- Capacidades de tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: la model card solo declara ingles (`en`).

## Casos de uso

- Analisis de documentos extensos: gracias a su ventana de contexto de 1.048.576 tokens, puede procesar libros tecnicos, expedientes o bases de codigo completas en una sola pasada sin trocear el contenido, lo que facilita tareas de resumen y extraccion de datos.
- Descripcion y comprension de imagenes: con el proyector mmproj BF16 y `llama-mtmd-cli`, se puede usar para generar descripciones de fotografias, transcribir contenido visual o responder preguntas sobre diagramas y capturas.
- Asistente conversacional local: desplegado con `llama-server` en modo compatible con la API de OpenAI, sirve como backend de chat multi-turno en entornos con requisitos de privacidad, ya que la inferencia se ejecuta en hardware propio.
- Razonamiento matematico asistido: sus resultados en GSM8K (95,00 % en Q4_K_M) y MATH-500 (47,00 %) lo hacen util para tutoria de problemas y verificacion de calculos en flujos educativos.
- Evaluacion de calidad de cuantizaciones: la matriz de precision y los datos McNemar publicados permiten a un equipo comparar el comportamiento de Q8_0, Q4_K_M y Q2_K frente al BF16 antes de elegir la variante para produccion.
- Prototipado rapido en estaciones de trabajo: con Ollama (`ollama run hf.co/Omega-Factory/Qwen4-35B-A3B-Turbo-GGUF`) se puede levantar un entorno de pruebas sin infraestructura de servidores dedicada, siempre que se disponga de memoria suficiente.
- Procesamiento por lotes con llama.cpp: la integracion con `-ngl 99 -fa on` permite descargar capas en GPU y ajustar el uso de memoria segun la longitud de contexto objetivo.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (evaluacion pareada, 200 preguntas por categoria):

| Variante | Tamano en disco | Compresion | ARC-MC | GSM8K | MATH-500 |
|---|---:|---|---:|---:|---:|
| Base-BF16 | 111,09 GB | 1,00x | 98,00 % | 96,00 % | 48,00 % |
| Q8_0 | 44,98 GB | 2,47x | 98,50 % (+0,50 pp) | 94,50 % (-1,50 pp) | 41,50 % (-6,50 pp) |
| Q4_K_M (recomendada) | 41,05 GB | 2,71x | 97,50 % (-0,50 pp) | 95,00 % (-1,00 pp) | 47,00 % (-1,00 pp) |
| Q2_K | 34,36 GB | 3,23x | 97,50 % (-0,50 pp) | 95,00 % (-1,00 pp) | 47,50 % (-0,50 pp) |

El autor senala que las diferencias con intervalos de confianza al 95 % que cruzan cero no son estadisticamente distinguibles del BF16 a ese tamano de muestra. Destaca la perdida de MATH-500 en Q8_0 (-6,50 pp), mayor que en Q4_K_M y Q2_K, lo que el autor atribuye a variacion de evaluacion.

## Requisitos de hardware

- VRAM estimada: el autor advierte que el tamano del artefacto es uso de disco, no un requisito de VRAM medido; la memoria en tiempo de ejecucion depende de la arquitectura, el backend, el batch y la longitud de contexto. El modelo fue evaluado en 2x NVIDIA H200.
- GPU recomendadas: NVIDIA H200 (entorno de evaluacion del autor); para el resto de configuraciones no hay datos publicados.
- GPU de consumo: no disponible. Con 50.481 millones de parametros totales y una variante Q4_K_M de 41,05 GB, no se confirma que quepa en GPU de consumo; el autor no publica cifras al respecto.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`, `llama-mtmd-cli` para vision) y Ollama; no se mencionan vLLM ni TGI.
- Ajustes recomendados: `-ngl 99 -fa on` para descarga en GPU; temperatura 0,0 y semilla 42 para evaluacion determinista; temperatura 0,6-0,7 y min_p 0,01 para chat interactivo.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Formato | Licencia | Notas |
|---|---:|---|---|---|---|
| Qwen4-35B-A3B-Turbo-GGUF (esta ficha) | 50.481.624.192 | 1.048.576 | GGUF (Q8_0, Q4_K_M, Q2_K) | Apache 2.0 | Multimodal, evaluado en 2x H200 |
| Qwen/Qwen4-35B-A3B (base) | 50.481.624.192 | no disponible | BF16 (safetensors) | no disponible | Modelo original sin cuantizar |
| Alternativas de otros fabricantes | no disponible | no disponible | no disponible | no disponible | No se dispone de datos en la informacion proporcionada |

## Limitaciones y advertencias

- La cuantizacion no anade capacidades: reduce el peso en disco y memoria, pero no mejora al modelo base; cualquier mejora aparente en las metricas es varianza de evaluacion.
- Las evaluaciones se basan en 200 preguntas por categoria; los intervalos de confianza al 95 % cruzan cero en varias comparaciones, por lo que no se puede concluir equivalencia exacta con el BF16 en todos los prompts.
- Q8_0 muestra una caida de -6,50 pp en MATH-500 respecto al BF16, con 26 preguntas que pasan de correctas a incorrectas; conviene validar esta variante en tareas matematicas antes de usarla en produccion.
- El unico idioma declarado es ingles (`en`); el rendimiento en castellano no esta documentado.
- Sesgos conocidos y riesgo de alucinacion: no disponible en la informacion proporcionada; se aplican los sesgos del modelo base, no documentados aqui.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen/Qwen4-35B-A3B por si anaden requisitos adicionales.
- El requisito real de VRAM no esta medido; el autor recomienda hacer perfilado de memoria pico para la longitud de contexto objetivo antes de desplegar.
- Soporte de tool calling y de agentes no confirmado en la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Omega-Factory/Qwen4-35B-A3B-Turbo-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Pagina de verificacion y benchmarks del autor: https://omega-factory.ai/models/qwen4-35b-a3b-turbo-gguf-v1
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
