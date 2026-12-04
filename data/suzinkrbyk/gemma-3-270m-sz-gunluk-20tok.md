# suzinkrbyk/gemma-3-270m-sz-gunluk-20tok

## Resumen

Gemma-3-270m-sz-gunluk-20tok es un fine-tune experimental del modelo google/gemma-3-270m publicado por el usuario suzinkrbyk bajo el paraguas del proyecto Magibu. Su proposito no es mejorar la calidad generativa del modelo base, sino demostrar una tecnica concreta de extension de vocabulario: anadir 20 palabras del turco coloquial (mas 4 subpalabras necesarias para formarlas, 24 tokens en total) como tokens unicos al tokenizer de Gemma, y medir si el modelo aprende a utilizarlos tras un entrenamiento selectivo de las filas de embedding correspondientes.

El modelo parte de la arquitectura Gemma 3 text (transformer decoder-only) con 268.114.176 parametros, cuantizacion no disponible en la informacion y ventana de contexto no especificada en la model card. La innovacion tecnica reside en el procedimiento: seleccion de tokens por ahorro de fragmentacion sobre un corpus diario turco, inicializacion de cada vector nuevo como la media de los embeddings de los fragmentos antiguos (FVT), y congelacion del resto del modelo durante 1.500 pasos con learning rate 1e-3.

Es relevante ahora porque ejemplifica una linea de trabajo poco frecuente en la comunidad: la adaptacion del tokenizer a lenguas con morfologia aglutinante y registro informal, con medicion cuantitativa del exito. Los resultados son modestos pero documentados: el modelo pasa de usar 0 tokens nuevos a usar 20, con una tasa de acierto del 9% en posiciones donde el token nuevo deberia aparecer y una reduccion del 0,4% en el numero de tokens necesarios para escribir texto coloquial turco.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3 text) |
| Parametros totales | 268.114.176 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; repo de 0,6 GB) |
| Idiomas soportados | Turco (tr); el modelo base soporta multilingue, pero la model card solo declara tr |
| Licencia | Gemma (terminos de uso de Google) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo base es google/gemma-3-270m, un transformer decoder-only de la familia Gemma 3. Sobre el se aplica una extension de vocabulario: se anaden 24 tokens (20 palabras completas del turco diario mas 4 subpalabras: `sevin`, `maales`, `inş`, `dened`). Las palabras anadidas son: falan, tavsiye, işlemci, yoksa, oldum, sıkıntı, aldım, sevinirim, sanırım, maalesef, bişey, birşey, bilgisayar, gayet, inşallah, kesinlikle, denedim, alıp, işe, işi. Los merge rules se anaden al final de las reglas de Gemma, de modo que los IDs de los tokens especiales no cambian y el texto se recupera sin perdida.

El procedimiento de entrenamiento consta de varias fases documentadas. Primero, seleccion de tokens sobre un corpus de lenguaje diario (foros, Eksi Sozluk, YouTube y Twitter) dividido en 30% seleccion, 50% entrenamiento y 20% test; se exige que cada palabra aparezca en al menos 5 fuentes y en 3 de las 4 categorias, y se eligen las 20 con mayor ahorro de fragmentacion. Segundo, inicializacion de cada vector nuevo como la media de los embeddings de los fragmentos antiguos que Gemma usaba para esa palabra (FVT). Tercero, entrenamiento de solo las filas nuevas de embedding, con el resto del modelo congelado, durante 1.500 pasos con learning rate 1e-3. No se menciona RLHF ni DPO. La model card reconoce que es un unico intento con una sola semilla.

## Capacidades

- Generacion de texto en turco coloquial, con uso parcial de los 20 tokens nuevos anadidos.
- Uso de tokens unicos para palabras que antes se fragmentaban (por ejemplo, `falan` pasa de `▁f · alan` a un solo token).
- Conservacion de las capacidades del modelo base en ingles y codigo: la model card afirma que no hay degradacion en esos dominios.
- Tokenizer extendido compatible con el de Gemma: los IDs especiales no cambian y el texto se reconstruye sin perdida.
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio.
- No se documenta modo de razonamiento explicito ni etiquetas think.
- Capacidad multilingue limitada al turco en la practica segun la model card, aunque el modelo base es multilingue.

## Casos de uso

- Investigacion sobre extension de vocabulario: sirve como referencia reproducible para estudiar como afecta anadir tokens a un modelo pequeno y que tasa de adopcion se alcanza con entrenamiento selectivo de embeddings.
- Tokenizacion eficiente de turco informal: en pipelines de procesamiento de texto de foros, redes sociales o comentarios, el tokenizer extendido reduce el numero de tokens necesarios en un 0,4% en textos de lenguaje diario, lo que se traduce en menor coste de inferencia a gran escala.
- Prototipado de modelos para lenguas de bajos recursos: el metodo (seleccion por ahorro de fragmentacion, FVT, congelacion del resto) es replicable para otras lenguas aglutinantes o con registro informal.
- Analisis de morfologia y segmentacion: util para estudiar como un modelo pequeno distribuye probabilidad entre tokens nuevos y fragmentos antiguos en contextos reales.
- Educacion y divulgacion: ejemplo didactico de como se mide si un modelo "aprende" un token nuevo, con metricas antes/despues sobre un conjunto de test reservado.
- Base para experimentos de comparacion: punto de partida para comparar distintos numeros de tokens anadidos o distintas estrategias de inicializacion, tal como propone la propia model card como siguiente paso.

## Benchmarks y rendimiento

La model card reporta una evaluacion propia sobre 200 textos de test no vistos, pidiendo al modelo continuar el texto:

| Metrica | Antes del entrenamiento | Despues del entrenamiento |
|---|---:|---:|
| Tokens nuevos escritos por el modelo | 0 | 20 |
| Tasa de seleccion del token nuevo donde corresponde | 0% | 29% |
| Acierto en posiciones donde deberia aparecer el token nuevo | 0 / 238 | 22 / 238 (9%) |
| Precision cuando el modelo predice un token nuevo | no disponible | 25% |
| Reduccion de tokens en texto diario | no disponible | 0,4% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo pesa 0,6 GB en safetensors, por lo que en fp32 cabria en GPUs con 2-3 GB de VRAM; en cuantizaciones de 8 o 4 bits el requisito seria inferior a 1 GB. No se especifican cuantizaciones publicadas.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente por tamano; para lotes grandes o entrenamiento de embeddings, una A100 o H100 aportaria mas throughput pero no es necesaria.
- Cabe en GPU consumer: si, practicamente en cualquier GPU con 4 GB o mas, e incluso en CPU para inferencia de baja latencia.
- Opciones de despliegue: transformers con el tokenizer extendido incluido en el repo; llama.cpp u Ollama requeririan conversion a GGUF y regeneracion del tokenizer, no documentada. vLLM y TGI no estan documentados para este fine-tune.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| suzinkrbyk/gemma-3-270m-sz-gunluk-20tok | 268.114.176 | no disponible | Gemma | Gemma 3 270m con 24 tokens turcos anadidos |
| google/gemma-3-270m | 270M (aprox.) | no disponible | Gemma | Modelo base multilingue sin extension de vocabulario |
| suzinkrbyk/sz-turkce-bpe-128k | no disponible | no disponible | no disponible | Tokenizer BPE turco del mismo autor, fuente de los tokens anadidos |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada. La comparacion con alternativas de la misma categoria (modelos de ~270M parametros especializados en turco) no esta disponible.

## Limitaciones y advertencias

- Entrenamiento limitado: un solo intento, una sola semilla, 1.500 pasos y solo las filas nuevas de embedding entrenadas; los resultados pueden no ser estables.
- Tasa de adopcion baja: el modelo solo elige el token nuevo en el 29% de las ocasiones en que escribe esas palabras, y acierta en el 9% de las posiciones donde deberia aparecer.
- Precision del 25% cuando predice un token nuevo, lo que implica que tres de cada cuatro predicciones de token nuevo son incorrectas.
- Cobertura de formas limitada: los tokens solo se anadieron en minuscula y con espacio inicial; las formas con mayuscula inicial (por ejemplo, "Bilgisayar") siguen fragmentandose.
- Idiomas: la model card solo declara turco; el comportamiento en otros idiomas no se ha medido mas alla de la afirmacion de que no hay degradacion en ingles y codigo.
- Riesgo de alucinacion: no evaluado en la informacion disponible; es un modelo de 270M parametros, con la capacidad generativa limitada que ello implica.
- Sesgos: no documentados; el corpus de entrenamiento (foros, Eksi Sozluk, YouTube, Twitter) puede introducir sesgos de registro y de comunidad.
- Licencia Gemma: el uso comercial esta sujeto a los terminos de uso de Google para la familia Gemma, que incluyen restricciones y obligaciones de atribucion; conviene revisarlos antes de un despliegue en produccion.
- Madurez: 26 descargas y 0 likes en el momento de la consulta; es un artefacto de investigacion, no un modelo listo para produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/suzinkrbyk/gemma-3-270m-sz-gunluk-20tok
- Modelo base: https://huggingface.co/google/gemma-3-270m
- Tokenizer turco del autor: https://huggingface.co/suzinkrbyk/sz-turkce-bpe-128k
