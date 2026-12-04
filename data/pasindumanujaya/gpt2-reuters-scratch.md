# PasinduManujaya/gpt2-reuters-scratch

## Resumen

`PasinduManujaya/gpt2-reuters-scratch` es un modelo GPT-2 de pequeno tamano entrenado desde cero (inicializacion aleatoria) por el usuario PasinduManujaya sobre un corpus de articulos de Reuters. No se trata de un fine-tuning del GPT-2 original de OpenAI, sino de un entrenamiento completo de la arquitectura GPT-2 con una configuracion reducida (6 capas, 256 dimensiones de embedding) sobre el dataset `ingeniumacademy/reuters_articles`, que combina titulares y cuerpo de noticias.

El modelo resuelve una tarea acotada: la generacion de texto en ingles con estilo periodistico, especificamente el de las noticias de agencia. Con 18,1 millones de parametros totales, esta pensado como experimento academico o como base para tareas de generacion condicionada por dominio, no como un modelo de proposito general. Su relevancia es limitada fuera de ese contexto: es un artefacto de investigacion reproducible, con tres ejecuciones documentadas (variando epocas y numero de capas) y metricas de perdida en validacion y test.

La model card no proporciona informacion sobre licencia, idiomas soportados ni detalles del proceso de entrenamiento mas alla de la tabla de ejecuciones. El repositorio ocupa 0,2 GB y los pesos estan en formato safetensors, lo que facilita su carga con la libreria `transformers`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-2 (transformer decoder-only, causal) |
| Parametros totales | 18.116.608 (ejecucion A y B); 14.957.568 (ejecucion C) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion posible via herramientas externas) |
| Idiomas soportados | ingles (segun el campo `language: en` de la model card) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura GPT-2 clasica: transformer decoder-only con atencion causal y embeddings posicionales aprendidos. La configuracion de la ejecucion principal (A_baseline) emplea 6 capas (`n_layer=6`) y una dimension de embedding de 256 (`n_embd=256`), lo que da lugar a los 18,1 millones de parametros. La ejecucion C reduce el numero de capas a 2, resultando en 14,96 millones de parametros. No se especifica el numero de cabezas de atencion ni la longitud de contexto durante el entrenamiento.

El entrenamiento se realizo desde inicializacion aleatoria sobre el dataset `ingeniumacademy/reuters_articles` (titular y cuerpo de noticias), usando el tokenizador `ingeniumacademy/gpt2-reuters-tokenizer`. La ejecucion A se entreno durante 5 epocas (8,15 minutos), la B durante 2 epocas (3,3 minutos) y la C durante 5 epocas con 2 capas (6,34 minutos). No se documenta el uso de RLHF, DPO ni ninguna innovacion tecnica adicional (decodificacion especulativa, atencion lineal, etc.). Las perdidas de validacion y test se recogen en la seccion de benchmarks.

## Capacidades

- Generacion de texto en ingles con estilo periodistico (noticias de agencia), limitada al dominio del corpus de entrenamiento.
- Continuacion de texto a partir de un prompt (titular o fragmento de articulo).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidad multilingue no disponible: el campo `language` de la model card indica unicamente ingles.
- No se documentan capacidades especiales (modo thinking, vision, audio).

## Casos de uso

- Generacion de titulares sinteticos para aumento de datos: el modelo puede producir titulares plausibles en estilo Reuters que sirvan para ampliar un corpus de entrenamiento o para pruebas de pipelines de procesamiento de lenguaje natural.
- Prototipado de sistemas de generacion de noticias: util en entornos academicos para experimentar con decodificacion, prompts y temperaturas sobre un modelo pequeno y rapido de ejecutar.
- Evaluacion de tokenizadores de dominio: al estar entrenado con un tokenizador especifico de Reuters, sirve para comparar como afecta la tokenizacion a la perplejidad en textos periodisticos.
- Docencia y demostraciones de entrenamiento desde cero: el modelo y sus tres ejecuciones documentadas permiten ilustrar el efecto del numero de epocas y de capas sobre la perdida de validacion.
- Generacion de texto de relleno realista para pruebas de interfaz: util para poblar maquetas de aplicaciones de noticias con contenido sintetico en ingles.
- Baseline en investigacion de dominio: puede actuar como referencia de partida (perdida de test 4,16 en la ejecucion A) frente a modelos mas grandes ajustados al mismo corpus.

## Benchmarks y rendimiento

Los unicos datos publicados son las perdidas de validacion y test de las tres ejecuciones, recogidas en la model card:

| Ejecucion | Capas | Epocas | Parametros | Tiempo de entrenamiento (min) | Perdida validacion | Perdida test |
|---|---|---|---|---|---|---|
| A_baseline | 6 | 5 | 18.116.608 | 8,15 | 4,3762 | 4,1607 |
| B_epochs2 | 6 | 2 | 18.116.608 | 3,3 | 4,9853 | 4,7524 |
| C_layers2 | 2 | 5 | 14.957.568 | 6,34 | 4,5421 | 4,3221 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa (18,1 M de parametros, aproximadamente 72 MB en fp32); en la practica cabe en cualquier GPU consumer y en CPU.
- GPU recomendadas: no requiere GPU dedicada; cualquier GPU con al menos 1 GB de VRAM es suficiente (GTX 1050, RTX 3060, etc.). En A100 o H100 el modelo estaria infrautilizado.
- Cabe en GPU consumer: si, en practicamente todas las GPU modernas y en la mayoria de integradas.
- Opciones de despliegue: `transformers` (libreria nativa del modelo), text-generation-inference (segun los tags del repositorio) y, previsiblemente, llama.cpp u Ollama si se convierte a GGUF, aunque no se documenta dicha conversion.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo, la latencia por token deberia ser de milisegundos en GPU y de decenas de milisegundos en CPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| `PasinduManujaya/gpt2-reuters-scratch` | 18,1 M | no disponible | no disponible | Hugging Face |
| GPT-2 small (OpenAI) | 124 M | 1024 tokens | MIT | Hugging Face |
| GPT-2 medium (OpenAI) | 355 M | 1024 tokens | MIT | Hugging Face |
| DistilGPT-2 | 82 M | 1024 tokens | Apache 2.0 | Hugging Face |

La comparativa se limita a modelos GPT-2 de referencia porque no se dispone de datos de rendimiento comparables (benchmarks estandar) del modelo evaluado. Frente a GPT-2 small, el modelo aqui descrito es aproximadamente 7 veces mas pequeno y esta especializado en el dominio de noticias de Reuters, pero carece de la documentacion de licencia y de las evaluaciones publicas del modelo original.

## Limitaciones y advertencias

- Sesgos conocidos: al entrenarse exclusivamente con articulos de Reuters, el modelo reproduce el estilo, la linea editorial y los sesgos del corpus; no se documenta ninguna mitigacion.
- Riesgo de alucinacion: alto en cualquier uso fuera de la continuacion de texto; el modelo no tiene conocimiento factual fiable y puede generar afirmaciones falsas con apariencia de noticia.
- Limitaciones de contexto o idioma: solo ingles segun la model card; la longitud de contexto no esta documentada, lo que impide planificar usos con prompts largos.
- Restricciones de licencia para uso comercial: la licencia no esta disponible, por lo que no puede asumirse permiso de uso comercial; es necesario contactar con el autor antes de cualquier despliegue en produccion.
- Caveat para produccion: el modelo es un experimento academico de 18 M de parametros con perdidas de validacion superiores a 4; no es adecuado para tareas de generacion de calidad en produccion sin un ajuste y una evaluacion adicionales.
- No se documenta el proceso de filtrado del dataset ni de alineacion, por lo que puede reproducir contenido toxico o no deseado presente en el corpus.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PasinduManujaya/gpt2-reuters-scratch
- Dataset de entrenamiento: https://huggingface.co/datasets/ingeniumacademy/reuters_articles
- Tokenizador: https://huggingface.co/ingeniumacademy/gpt2-reuters-tokenizer
