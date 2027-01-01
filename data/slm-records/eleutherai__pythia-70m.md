# SLM-Records/EleutherAI__pythia-70m

## Resumen
Pythia-70M es el modelo mas pequeno de la Pythia Scaling Suite, una coleccion de ocho modelos de lenguaje desarrollada por EleutherAI especificamente para investigacion en interpretabilidad. Es un transformer causal de tipo GPT-NeoX con 70 millones de parametros nominales (95,6 millones contando embeddings si atendemos a los metadatos del Hub; 18,9 millones sin embeddings segun la model card), entrenado sobre el dataset The Pile en ingles.

Su relevancia no radica en el rendimiento en tareas downstream, sino en el diseno experimental: todos los tamanos de la suite se entrenaron con exactamente los mismos datos y en el mismo orden, y se publican 154 checkpoints intermedios por modelo como ramas del repositorio. Esto permite estudiar la evolucion del comportamiento del modelo durante el entrenamiento, analizar circuitos internos y comparar escalado de forma controlada.

Es un modelo de investigacion, no un producto: la propia model card indica que no esta destinado a despliegue ni a interacciones con usuarios finales. Su licencia Apache 2.0 permite uso comercial y fine-tuning, siempre que se realice una evaluacion propia de sesgos y riesgos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (GPT-NeoX), 6 capas, 512 de dimension, 8 cabezas |
| Parametros totales | 95.592.496 (metadatos del Hub); 18.915.328 sin embeddings |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizable a posteriori con llama.cpp, GPTQ, etc.) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, PyTorch |
| Libreria | gpt-neox (compatible con Transformers) |
| Dataset de entrenamiento | EleutherAI/pile |
| Batch size de entrenamiento | 2M tokens |
| Learning rate | 1.0 x 10^-3 |
| Checkpoints intermedios | 154 (ramas del repo) |
| Tamano del repositorio | 0,3 GB |

## Arquitectura y entrenamiento
Pythia-70M es un transformer causal denso con la arquitectura GPT-NeoX: 6 capas, dimension de modelo 512 y 8 cabezas de atencion. La suite completa abarca 70M, 160M, 410M, 1B, 1,4B, 2,8B, 6,9B y 12B, y para cada tamano existen dos variantes: una entrenada sobre The Pile y otra sobre The Pile deduplicado globalmente. Todos los modelos de un mismo tamano comparten hiperparametros, y los ocho tamanos se entrenaron con los mismos datos y en el mismo orden, lo que convierte a la suite en un entorno controlado para experimentos cientificos.

El entrenamiento uso la libreria GPT-NeoX de EleutherAI con un batch size de 2 millones de tokens y un learning rate de 1,0 x 10^-3 para la variante de 70M. Se publican 154 checkpoints por modelo: `step0`, diez checkpoints con espaciado logaritmico (`step1` a `step512`) y 143 con espaciado uniforme desde `step1000` hasta `step143000`. La rama `143000` coincide con el checkpoint de la rama `main`. La model card no detalla si hubo fases de RLHF o DPO; el objetivo del proyecto es la investigacion en interpretabilidad, no la alineacion para uso conversacional.

## Capacidades
- Generacion de texto autoregresiva en ingles (modelo causal de lenguaje).
- Modelado de lenguaje y calculo de perplejidad, util para analisis de distribuciones internas.
- Extraccion de representaciones internas y activaciones capa por capa para estudios de interpretabilidad.
- Analisis de la evolucion del aprendizaje mediante los 154 checkpoints intermedios.
- Fine-tuning sobre tareas especificas en ingles con la libreria Transformers.
- No dispone de tool calling, function calling, modo de razonamiento, vision, audio ni capacidades de agente.
- Capacidad multilingue limitada al ingles; la model card lo declara explicitamente no apto para traduccion.

## Casos de uso
- Investigacion en interpretabilidad: analizar circuitos, neuronas y representaciones internas en un modelo pequeno y completamente abierto, con checkpoints intermedios que permiten estudiar como emergen las estructuras durante el entrenamiento.
- Estudios de escalado controlado: comparar el comportamiento de Pythia-70M con el resto de la suite (hasta 12B) entrenada con los mismos datos y orden, para aislar el efecto del tamano.
- Analisis de deduplicacion de datos: comparar la variante entrenada con The Pile original frente a la deduplicada para medir el impacto de la duplicacion en memorizacion y perplejidad.
- Prototipado rapido de pipelines de NLP: validar tokenizacion, formateo de datos y bucles de evaluacion en un modelo de 0,3 GB antes de escalar a modelos mayores.
- Ensenanza de conceptos de LLM: inspeccionar pesos, activaciones y logits con un modelo que cabe en cualquier GPU consumer y cuyo entrenamiento esta totalmente documentado.
- Experimentos de fine-tuning de bajo coste: ajustar el modelo sobre tareas acotadas en ingles (clasificacion, generacion de plantillas) como banco de pruebas metodologico antes de aplicar las mismas tecnicas a modelos de mayor tamano.
- Evaluacion de tecnicas de cuantizacion y compresion: medir la degradacion de perplejidad en un modelo pequeno con arquitectura conocida.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card indica de forma cualitativa que los modelos de la suite igualan o superan a modelos similares y del mismo tamano, como los de las familias OPT y GPT-Neo, pero no incluye cifras concretas en la informacion proporcionada.

## Requisitos de hardware
- VRAM estimada para inferencia en FP32: aproximadamente 0,4 GB (95,6 millones de parametros). En FP16/BF16: unos 0,2 GB. En cuantizacion de 8 bits: menos de 0,1 GB.
- Cabe holgadamente en cualquier GPU consumer, incluida una GTX 1060 de 6 GB o cualquier iGPU con suficiente memoria compartida; tambien se ejecuta en CPU sin problemas.
- GPU recomendadas: no requiere GPU dedicada para inferencia; para fine-tuning y experimentos de interpretabilidad, cualquier GPU con 4-8 GB (RTX 3060, RTX 4060, T4) es mas que suficiente.
- Opciones de despliegue: Transformers (libreria nativa), llama.cpp, Ollama y vLLM para servir el modelo; los pesos safetensors permiten conversion a GGUF para inferencia en CPU.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo, la inferencia es del orden de milisegundos por token en GPU consumer y CPU moderna.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros sin embeddings | Capas | Dimension | Contexto | Licencia | Notas |
|---|---|---|---|---|---|---|---|
| Pythia-70M | 95,6M | 18,9M | 6 | 512 | no disponible | Apache 2.0 | 154 checkpoints intermedios, ingles |
| GPT-Neo 125M | no disponible | no disponible | no disponible | no disponible | no disponible | MIT (segun documentacion publica de EleutherAI) | Equivalente arquitectonico de Pythia-160M, no de 70M |
| OPT-125M | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible en la informacion | Equivalente arquitectonico de Pythia-160M |

La model card identifica explicitamente GPT-Neo 125M y OPT-125M como equivalentes arquitectonicos de Pythia-160M, y OPT-350M como equivalente de Pythia-410M. Para Pythia-70M no se indica modelo equivalente en la informacion proporcionada, por lo que la comparativa a ese tamano queda como no disponible.

## Limitaciones y advertencias
- La model card declara que la suite Pythia no esta destinada a despliegue ni a interacciones con personas: el modelo puede generar texto danino u ofensivo.
- Solo soporta ingles; no es adecuado para traduccion ni generacion en otros idiomas.
- No ha sido ajustado para contextos downstream de uso comun, como prosa de generacion o chatbots comerciales.
- No se proporcionan datos sobre sesgos; la model card recomienda realizar una evaluacion propia de riesgos y sesgos antes de usar el modelo o cualquier derivado fine-tuned.
- Riesgo de alucinacion alto por su tamano y su entrenamiento exclusivamente como modelo de lenguaje; no debe usarse como fuente de hechos.
- La licencia Apache 2.0 permite uso comercial, pero con la advertencia de que el usuario asume la evaluacion de riesgos.
- La longitud de contexto no esta documentada en la informacion disponible, lo que limita su uso en tareas que requieran ventanas largas.
- El repositorio corresponde al usuario `SLM-Records`, con 0 descargas y 0 likes en el momento de la consulta; no es el repositorio oficial de EleutherAI, aunque los metadatos apunten al modelo original. Conviene verificar la integridad de los pesos frente al repositorio oficial `EleutherAI/pythia-70m`.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/SLM-Records/EleutherAI__pythia-70m
- Paper de la suite Pythia: https://arxiv.org/pdf/2304.01373.pdf
- Paper citado (arxiv:2101.00027): https://arxiv.org/abs/2101.00027
- Paper citado (arxiv:2201.07311): https://arxiv.org/abs/2201.07311
- Repositorio de entrenamiento GPT-NeoX: https://github.com/EleutherAI/gpt-neox
- Repositorio de Pythia: https://github.com/EleutherAI/pythia
- Web de EleutherAI: http://eleuther.ai
- Discord de EleutherAI: https://discord.gg/zBGx3azzUn
- Modelos Pythia v0 (version anterior): https://huggingface.co/models?other=pythia_v0
