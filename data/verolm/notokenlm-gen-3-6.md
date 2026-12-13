# VeroLM/NoTokenLM-Gen-3.6

## Resumen

NoTokenLM-Gen-3.6 es un modelo de lenguaje de 13,87 millones de parametros desarrollado por VeroLM, entrenado desde cero sobre una mezcla de texto en ingles y frances. Su rasgo definitorio es que prescinde por completo de tokenizador subword: opera directamente sobre bytes UTF-8 en la entrada y genera bytes UTF-8 en la salida, sin vocabulario BPE ni ningun otro esquema de segmentacion. Es, por tanto, un experimento de investigacion sobre los limites de los modelos genuinamente pequenos cuando la arquitectura y el entrenamiento se cuidan en lugar de compensar con escala.

Forma parte de la familia NoTokenLM, una serie de modelos pequenos construidos en torno a la pregunta de cuanto puede hacer un modelo de este tamano sin apoyarse en el escalado. Gen-3.6 se distingue de Gen-4.5 (entrenado solo con cuentos infantiles) por emplear una mezcla amplia de texto web educativo, Wikipedia, cuentos simples y texto de estilo libro de texto, lo que afecta tanto a sus aciertos como a sus carencias.

Es relevante ahora como referencia practica para quienes investigan modelos sin tokenizador, arquitecturas eficientes a escala reducida o el impacto de la composicion del dataset en modelos de pocos millones de parametros. No es un modelo conversacional ni de razonamiento: la propia model card lo advierte explicitamente. La version descrita corresponde al paso 13.000 de preentrenamiento, con pesos EMA y sin ajuste por instrucciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con I/O a nivel de byte, RoPE, RMSNorm, SwiGLU, convolucion de entrada corta, QK-norm, value residual y puertas de salida por cabeza |
| Parametros totales | 13.874.556 (13,87 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrenado con secuencias de 1.024 bytes) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles y frances |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (requiere `trust_remote_code=True`) |

Otros datos tecnicos: 12 capas, `d_model=320`, tamano del repositorio 0,1 GB, creado el 22 de septiembre de 2026 y actualizado el 13 de diciembre de 2026, 516 descargas y 2 likes en Hugging Face.

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 12 capas y dimension de modelo 320, con un vocabulario implicito de 256 bytes. Incorpora varias decisiones de diseno poco habituales en modelos de este tamano: RoPE para el posicionamiento, RMSNorm en lugar de LayerNorm, activacion SwiGLU, una convolucion corta sobre la entrada, QK-norm, value residual y puertas de salida por cabeza de atencion. El modelo incluye su propio codigo de arquitectura en el repositorio, por lo que es necesario cargarlo con `trust_remote_code=True`; el `AutoTokenizer` que proporciona es solo un mapeo byte a id para que el modelo se cargue por la via estandar de Hugging Face.

El entrenamiento consistio en 13.000 pasos con batch 16, acumulacion de gradientes 4 y secuencias de 1.024 bytes, lo que equivale a aproximadamente 0,85 GB de texto procesado. La tasa de aprendizaje maxima fue 1e-3, con 500 pasos de calentamiento y weight decay de 0,1. La mejor perdida de validacion registrada fue 0,8915 nats por byte (aproximadamente 1,29 bits por byte) sobre una particion reservada de la mezcla de entrenamiento. Los pesos publicados son los EMA del paso 13.000. Se trata exclusivamente de preentrenamiento: no hay ajuste por instrucciones, RLHF ni DPO. La mezcla de datos combina texto web educativo, Wikipedia, cuentos simples y texto de estilo libro de texto en ingles y frances.

## Capacidades

- Continuacion de texto a nivel de byte: genera texto byte a byte sin tokenizador, con coherencia gramatical y semantica limitada pero medible a corto plazo.
- Generacion en ingles y frances: ambos idiomas estan presentes en la mezcla de entrenamiento.
- Coherencia local: en la evaluacion de 1.000 continuaciones de 35 bytes, el 62,7 % se etiquetaron como totalmente coherentes y el 36,2 % como gramaticalmente correctas pero con fallos semanticos.
- Sin soporte de tool calling ni function calling: no hay ajuste para ello ni capacidad documentada.
- Sin soporte de agentes ni razonamiento multi-paso: la model card descarta explicitamente el uso conversacional, matematico o de respuesta a preguntas.
- Sin capacidades multimodales (vision, audio) ni modo de razonamiento extendido.
- Sin etiquetas think ni mecanismos de pensamiento explicito.

## Casos de uso

- Investigacion sobre modelos sin tokenizador: permite estudiar como un transformer pequeno aprende representaciones directamente sobre bytes UTF-8, util para comparar con arquitecturas basadas en BPE en experimentos controlados.
- Generacion de continuaciones cortas de cuentos y texto narrativo simple: con temperature 0,5 y top-k 40 produce fragmentos de 35 bytes mayoritariamente coherentes, adecuado para demos de generacion literaria a pequena escala.
- Prototipado de arquitecturas eficientes: sus componentes (QK-norm, value residual, puertas por cabeza, convolucion de entrada) sirven como banco de pruebas de tecnicas que luego se escalan a modelos mayores.
- Educacion y divulgacion: el modelo y su notebook interactivo en Colab/Kaggle permiten ilustrar como funciona un modelo de lenguaje a nivel de byte sin la capa de abstraccion del tokenizador.
- Experimentos de mezcla de datos: al contrastarse con Gen-4.5 (solo cuentos), permite medir el efecto de una mezcla amplia (web educativa, Wikipedia, libros de texto) en un presupuesto de entrenamiento fijo.
- Generacion de texto en entornos con recursos minimos: con 13,87 M de parametros y un repositorio de 0,1 GB, puede ejecutarse en CPU o en GPU de gama baja para pruebas de integracion y pipelines de inferencia ligeros.
- Estudio de multilingueismo a pequena escala: la presencia de ingles y frances permite analizar como un modelo diminuto distribuye capacidad entre dos idiomas.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Perdida de validacion (mejor) | 0,8915 nats/byte (aprox. 1,29 bits/byte) |
| Continuaciones totalmente coherentes (1.000 prompts, 35 bytes) | 627 (62,7 %) |
| Continuaciones solo gramaticalmente coherentes | 362 (36,2 %) |
| Continuaciones completamente rotas | 11 (1,1 %) |

La evaluacion de coherencia se realizo con temperature 0,5, top-k 40, 35 bytes nuevos, semilla `numpy default_rng(1000 + prompt_id)`, pesos EMA del paso 13.000 y una implementacion independiente en numpy de la arquitectura. Las etiquetas las asigno Claude (un modelo de IA). Doscientos resultados se calificaron con los nombres de modelo ocultos y mezclados con salidas de otro modelo que el evaluador habia visto una vez (63,0 % totalmente coherentes); los otros 800 se calificaron conociendo el modelo (62,6 %). Una pasada anterior de un unico anotador etiqueto las mismas salidas como 78,0 / 21,5 / 0,5 %, diferencia atribuida al evaluador, por lo que las cifras de distintos evaluadores no son comparables. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa (13,87 M de parametros en fp32 ocupan unos 55 MB, mas overhead de activaciones y codigo); cuantizado a 8 bits o 4 bits seria aun menor, aunque no se documentan cuantizaciones oficiales.
- GPU recomendadas: cualquier GPU moderna es suficiente; no se requiere A100 ni H100. Una RTX 4090 o incluso una GPU integrada pueden ejecutarlo.
- Cabe en GPU de consumo: si, en cualquier GPU de consumo actual e incluso en CPU.
- Opciones de despliegue: la via documentada es `transformers` con `trust_remote_code=True`; no se mencionan vLLM, llama.cpp, Ollama ni TGI, y la naturaleza byte-level con codigo personalizado complica el soporte en esos motores sin adaptaciones.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NoTokenLM-Gen-3.6 | 13,87 M | 1.024 bytes (entrenamiento) | Byte-level sin tokenizador, mezcla amplia EN/FR | Apache 2.0 | Hugging Face |
| NoTokenLM Gen-4.5 | no disponible | no disponible | Byte-level sin tokenizador, solo cuentos infantiles | no disponible | Hugging Face (familia VeroLM) |
| Modelos BPE pequenos de referencia | no disponible | no disponible | Tokenizador subword estandar | variable | variable |

La unica comparacion directa documentada es con Gen-4.5 de la misma familia, entrenado exclusivamente con cuentos infantiles; Gen-3.6 usa una mezcla mas amplia, lo que segun la model card explica tanto sus mejoras como sus carencias relativas. No se proporcionan datos de benchmarks frente a modelos de otros autores.

## Limitaciones y advertencias

- No es un modelo conversacional: no responde preguntas, no hace matematicas y no mantiene una conversacion, segun advierte explicitamente la model card.
- Coherencia limitada: el 36,2 % de las continuaciones evaluadas presentan fallos semanticos o logicos (pronombres incorrectos, detalles sin justificar) y el 1,1 % son completamente incoherentes.
- Riesgo de alucinacion estructural: al ser un modelo de preentrenamiento puro sin ajuste, genera texto plausible sin verificacion factual; los ejemplos documentados incluyen transformaciones absurdas de objetos en la escena.
- Ventana de contexto corta: entrenado con secuencias de 1.024 bytes, lo que limita la coherencia a muy corto plazo.
- Cobertura idiomatica restringida a ingles y frances; no hay soporte documentado de castellano.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo personalizado del autor; conviene auditar el codigo antes de usarlo en produccion.
- Sin ajuste por instrucciones, RLHF ni DPO: no debe esperarse que siga instrucciones complejas.
- Licencia Apache 2.0: permite uso comercial, pero las limitaciones tecnicas hacen inviable su uso en produccion para tareas que requieran fiabilidad.
- Las cifras de coherencia dependen del evaluador (Claude frente a un anotador humano), por lo que no deben compararse entre si ni con las de otros modelos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/VeroLM/NoTokenLM-Gen-3.6
- Notebook interactivo (Colab/Kaggle): `notebook.ipynb` en el repositorio del modelo
- Datos de evaluacion (1.000 prompts, salidas y etiquetas): `gen36_1000_graded.json` en el repositorio del modelo
- Banner del modelo: `Gen-3_6-Banner.png` en el repositorio del modelo
