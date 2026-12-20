# omar122250/nexus-300m

## Resumen

Nexus 300M (Alpha 0.1) es un modelo de lenguaje decoder-only de aproximadamente 303,3 millones de parametros, desarrollado por Omar Al-Dahamsheh (handle UZX_OMAR) y publicado en Hugging Face bajo el identificador `omar122250/nexus-300m`. Se trata de un modelo base experimental entrenado desde inicializacion aleatoria, sin pesos preentrenados de terceros, con tokenizador BPE propio de 32.768 tokens y objetivo de prediccion del siguiente token.

El modelo esta orientado a generacion de texto en arabe e ingles y se distribuye como un checkpoint de investigacion, no como un asistente listo para produccion: el propio autor advierte de que no esta ajustado por instrucciones y de que no se espera que responda preguntas de forma fiable tras esta primera fase de entrenamiento. Su relevancia radica en ser un ejemplo de entrenamiento desde cero con datos abiertos (corpus de libros electronicos en arabe, IADD y Wikipedia) y en servir como base para experimentos de ajuste fino o para estudiar el comportamiento de modelos pequenos en regimen bilingue arabe-ingles.

El repositorio ocupa 4,9 GB, lo que sugiere la presencia de pesos en precision alta junto con posibles artefactos de entrenamiento; la informacion disponible no detalla el desglose.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only |
| Parametros totales | ~303,3 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | arabe (ar), ingles (en) |
| Licencia | other |
| Formato de pesos | pesos PyTorch (libreria `pytorch`); no se especifica si safetensors o bin |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only entrenado desde inicializacion aleatoria, con un tokenizador BPE propio denominado NEXUS BPE y un vocabulario de 32.768 entradas. El objetivo de entrenamiento es la prediccion del siguiente token (next-token prediction) y el modelo se describe como un modelo base experimental en su version Alpha 0.1.

Las fuentes de datos declaradas son tres: The Arabic E-Book Corpus (CC BY 4.0), IADD (CC BY 4.0) y una instantanea de Wikimedia Wikipedia del 1 de noviembre de 2023 (CC BY-SA 3.0 / GFDL). No se indica el numero total de tokens de entrenamiento, la composicion exacta del dataset, la duracion del entrenamiento ni si se aplicaron fases de ajuste (SFT, RLHF o DPO). Tampoco se documentan innovaciones tecnicas como atencion lineal, decodificacion especulativa o modos de razonamiento.

## Capacidades

- Generacion de texto autoregresiva mediante prediccion del siguiente token.
- Modelo base sin ajuste por instrucciones: no mantiene conversaciones ni sigue instrucciones de forma fiable.
- Cobertura bilingue declarada: arabe e ingles.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta vision, audio ni modo de razonamiento extendido.
- No se documenta capacidad de codigo o matematicas mas alla de lo que pueda emerger de los datos de Wikipedia y corpus de libros.

## Casos de uso

- Investigacion academica sobre entrenamiento desde cero: el modelo sirve como referencia reproducible para estudiar el comportamiento de un transformer de ~300 M entrenado con datos abiertos en arabe e ingles.
- Punto de partida para ajuste fino (fine-tuning): al ser un modelo base pequeno, es adecuado como inicializacion para tareas especificas como clasificacion de texto, resumen o generacion controlada tras un SFT propio.
- Experimentos de tokenizacion bilingue: el tokenizador NEXUS BPE de 32.768 tokens puede evaluarse frente a tokenizadores de modelos multilingues establecidos en tareas arabe-ingles.
- Docencia y formacion: su tamano (~300 M) permite ejecutarlo en hardware modesto y estudiar el ciclo completo de entrenamiento, evaluacion y despliegue.
- Evaluacion de calidad de datos: permite medir el impacto de los corpus declarados (libros electronicos en arabe, IADD, Wikipedia) en el rendimiento del modelo.
- Generacion de texto de continuacion en contextos de investigacion: util para tareas de continuacion de texto o completado en dominios cercanos a los datos de entrenamiento, siempre con revision humana.
- No se recomienda su uso en atencion al cliente, generacion de codigo en produccion ni aplicaciones comerciales sin una evaluacion y un ajuste previos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con ~303,3 M de parametros, los pesos en FP32 ocupan aproximadamente 1,2 GB; en FP16/BF16 unos 0,6 GB; en cuantizaciones de 8 bits o 4 bits (si se generan) rondarian 0,3 GB y 0,15 GB respectivamente, mas el overhead de activaciones y del tokenizador.
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM es suficiente para inferencia en FP16; para entrenamiento o ajuste fino conviene una GPU de 16 GB o superior (RTX 4090, A100, H100).
- Cabe en GPU consumer: si, en tarjetas como RTX 3060, RTX 4060, RTX 4070 o superiores.
- Opciones de despliegue: al publicarse como pesos PyTorch, el despliegue directo se hace con la libreria `transformers` de Hugging Face; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, y no se indica si existen conversiones a GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Nexus 300M (Alpha 0.1) | ~303,3 M | no disponible | other | Hugging Face (`omar122250/nexus-300m`) | Base experimental, arabe e ingles, entrenado desde cero |
| GPT-2 small | 124 M | 1.024 tokens | MIT | Hugging Face | Ingles, ampliamente evaluado, base de referencia |
| GPT-2 medium | 355 M | 1.024 tokens | MIT | Hugging Face | Ingles, tamano comparable |
| Qwen2.5-0.5B | ~0,5 B | 32.768 tokens | Apache 2.0 | Hugging Face | Multilingue, ajustado por instrucciones |

La comparacion se limita a datos publicos de los modelos alternativos; no hay benchmarks del modelo Nexus 300M que permitan una comparacion cuantitativa de rendimiento.

## Limitaciones y advertencias

- Modelo base experimental: el autor indica explicitamente que no esta ajustado por instrucciones y que no se espera que responda preguntas de forma fiable.
- Riesgo de alucinacion alto en generacion libre, especialmente fuera de los dominios de los datos de entrenamiento.
- Sesgos conocidos: no se documentan; los sesgos de los corpus de origen (Wikipedia, libros electronicos, IADD) pueden trasladarse al modelo.
- Cobertura limitada a arabe e ingles; no se garantiza un rendimiento equilibrado entre ambos idiomas.
- Longitud de contexto no documentada, lo que impide planificar aplicaciones que requieran ventanas largas.
- Licencia "other": es necesario revisar los terminos del repositorio y de los datasets de origen (CC BY 4.0, CC BY-SA 3.0 / GFDL) antes de cualquier redistribucion o uso comercial.
- El repositorio ocupa 4,9 GB para un modelo de ~300 M, lo que puede indicar artefactos adicionales de entrenamiento; conviene revisar el contenido antes de descargarlo.
- No se documenta soporte de cuantizacion ni de formatos de despliegue eficientes (GGUF, vLLM), lo que limita su uso en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/omar122250/nexus-300m
- The Arabic E-Book Corpus: https://huggingface.co/datasets/mohres/The_Arabic_E-Book_Corpus
- IADD: https://huggingface.co/datasets/evageon/IADD
- Wikimedia Wikipedia: https://huggingface.co/datasets/wikimedia/wikipedia
