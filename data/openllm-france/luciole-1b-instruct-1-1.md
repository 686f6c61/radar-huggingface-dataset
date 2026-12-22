# OpenLLM-France/Luciole-1B-Instruct-1.1

## Resumen

Luciole-1B-Instruct-1.1 es un modelo de lenguaje causal multilingue de 1.319.309.312 parametros, desarrollado por LINAGORA y el consorcio OpenLLM-France en el marco del proyecto OpenLLM France, financiado por BPI France a traves del programa France 2030. Se trata de la version afinada y alineada del modelo base Luciole-1B-Base, orientada a generacion de texto conversacional e instrucciones en frances e ingles.

El modelo se entrena en tres fases sobre Jean Zay: un ajuste supervisado (SFT) con trazas de razonamiento (etiquetas think), un segundo SFT sin esas trazas y una fase final de alineacion de preferencias mediante Direct Preference Optimization (DPO). Los datos de post-entrenamiento cubren matematicas, ciencia, codigo, chat general, RAG y traduccion.

Su relevancia actual radica en que es una de las primeras iteraciones publicadas de la familia Luciole, con pesos abiertos bajo licencia Apache 2.0 y receta de entrenamiento disponible, lo que lo convierte en un bloque de construccion para investigacion en modelos pequenos con enfasis en frances. No obstante, el post-entrenamiento se hizo casi enteramente con datos en ingles, y la ventana de contexto efectiva durante el entrenamiento fue de 16.384 tokens, muy inferior a los 131.000 tokens del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (familia Nemotron, segun tags del Hub) |
| Parametros totales | 1.319.309.312 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 16.384 tokens en entrenamiento; el modelo base soporta hasta 131.000 tokens |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones derivadas no documentadas por el autor) |
| Idiomas soportados | frances (fr) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tamano del repo: 2,6 GB) |

## Arquitectura y entrenamiento

Luciole-1B-Instruct-1.1 es un transformer causal decoder-only de aproximadamente 1,32 mil millones de parametros, derivado de Luciole-1B-Base. El modelo base se entreno con aproximadamente un 30 % de datos en frances y su ventana de contexto se extendio hasta 131.000 tokens; sin embargo, el post-entrenamiento de la version Instruct se realizo sobre secuencias de 16.384 tokens, por lo que la longitud de contexto efectiva recomendada es esa.

El entrenamiento se llevo a cabo en tres fases: (i) SFT sobre datos de instrucciones con trazas de razonamiento (etiquetas think), (ii) SFT sobre datos de instrucciones sin trazas de razonamiento y (iii) alineacion de preferencias con DPO. El dataset de post-entrenamiento es OpenLLM-France/Luciole-PostTraining-Dataset-1.1, con temas de matematicas, ciencia, codigo, chat general, RAG y traduccion. La plantilla de chat esta inspirada en Qwen3-1.7B e incluye un system prompt por defecto ("You are a helpful AI assistant named Luciole, trained by LINAGORA and OpenLLM France."). La receta de entrenamiento esta publicada en el repositorio Luciole-Training.

## Capacidades

- Generacion de texto conversacional multi-turno en frances e ingles.
- Seguimiento de instrucciones, con datos de entrenamiento especificos para chat general.
- Razonamiento con modo de trazas de pensamiento (etiquetas think) heredado de la primera fase de SFT; la segunda fase entrena respuestas directas sin trazas.
- Nociones basicas de matematicas, ciencia y programacion, aunque el autor advierte que el entrenamiento se ha centrado en seguimiento de instrucciones y que se necesitaria mas entrenamiento para tareas especificas de codigo o resolucion de problemas matematicos.
- Traduccion entre frances e ingles, segun los temas cubiertos en el dataset de post-entrenamiento.
- Integracion en pipelines de RAG: el propio autor recomienda su uso con recuperacion aumentada para compensar la limitada capacidad de memorizacion de un modelo de 1B.
- No se documenta soporte de tool calling, function calling, agentes multi-paso ni capacidades multimodales (vision o audio) en la informacion disponible.

## Casos de uso

- Asistente conversacional en frances para atencion al cliente: el modelo gestiona dialogos multi-turno con una ventana de 16.384 tokens, suficiente para hilos de conversacion largos con historial y contexto de producto, aunque conviene validar sesgos y alucinaciones antes de produccion.
- Generacion aumentada por recuperacion (RAG) sobre documentacion interna: el autor recomienda explicitamente esta integracion para compensar el limite de memorizacion de un modelo de 1B; se usaria como generador final sobre fragmentos recuperados en frances o ingles.
- Traduccion frances-ingles en herramientas internas: el dataset de post-entrenamiento incluye traduccion, por lo que puede emplearse en traduccion asistida de textos cortos o como componente de un pipeline de localizacion con revision humana.
- Prototipado rapido de chatbots en entornos con recursos limitados: al caber en GPU de consumo, sirve para validar flujos conversacionales y prompts antes de escalar a modelos mayores.
- Investigacion academica sobre alineacion y post-entrenamiento: al publicarse pesos, dataset y receta (SFT con y sin trazas think, mas DPO), es un caso de estudio reproducible para experimentos de alineacion en modelos pequenos.
- Filtrado y clasificacion de texto en frances/ingles: como generador de respuestas cortas y etiquetas en tareas de moderacion o resumen de mensajes, siempre con validacion posterior.
- Base para fine-tuning especifico de dominio: el autor recomienda entrenar mas el modelo para casos de uso concretos; su tamano de 1,3B hace viable el ajuste en una sola GPU de gama alta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona una seccion de evaluacion y un informe tecnico "coming soon", pero no incluye cifras concretas de MMLU, HumanEval, GSM8K ni de otros conjuntos.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16/FP16: aproximadamente 2,6-3 GB solo para pesos, mas overhead de KV cache y activaciones; en la practica, entre 4 y 6 GB para secuencias moderadas.
- Cuantizacion en 8 bits: alrededor de 1,5-2 GB de pesos; en 4 bits: alrededor de 0,8-1 GB de pesos (cuantizaciones derivadas no publicadas por el autor, pero viables con herramientas estandar).
- GPU recomendadas: cualquier GPU consumer moderna con 8 GB o mas (RTX 3060, RTX 4060, RTX 4090) puede ejecutarlo comodamente; en datacenter, A100, H100 o L40S lo ejecutan con gran holgura y permiten mayor batch y contexto.
- Cabe en GPU consumer: si, incluidas tarjetas de 4-8 GB con cuantizacion.
- Opciones de despliegue: la model card documenta uso con Ollama y con vLLM; al estar en safetensors y ser un transformer estandar, tambien es compatible con TGI, llama.cpp (via conversion a GGUF) y transformers.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Rendimiento |
|---|---|---|---|---|---|
| Luciole-1B-Instruct-1.1 | 1,32B | 16.384 en entrenamiento (base hasta 131.000) | fr, en | Apache 2.0 | Sin benchmarks publicados |
| Qwen3-1.7B | 1,7B | no disponible en la informacion | multilingue | no disponible en la informacion | no disponible |
| Luciole-1B-Base | 1,32B | 131.000 | fr, en | Apache 2.0 | no disponible |

La comparativa se limita a los modelos referenciados en la informacion disponible: el propio modelo base y Qwen3-1.7B, cuya plantilla de chat sirvio de inspiracion. No hay datos de benchmarks para establecer comparaciones cuantitativas con alternativas de la misma categoria.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos, pero el post-entrenamiento se hizo casi enteramente con datos en ingles, lo que puede sesgar el comportamiento en frances pese a que el modelo base se entreno con ~30 % de datos franceses.
- Riesgo de alucinacion: el autor lo advierte explicitamente; el modelo puede producir respuestas falsas, agravado por su limitada capacidad de memorizacion al tener solo 1,3B de parametros.
- Limitacion de contexto: el post-entrenamiento uso secuencias de 16.384 tokens, aunque el modelo base soportaba 131.000; no se recomienda asumir el contexto extendido en la version Instruct.
- Limitaciones de idioma: aunque la etiqueta declara fr y en, el enfasis real del post-entrenamiento es el ingles; el autor anuncia futuras iteraciones con mayor proporcion de frances.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y sin garantias; no hay restricciones adicionales documentadas.
- Caveats para produccion: el modelo es una primera iteracion de post-entrenamiento; el autor recomienda probarlo a fondo en los casos de uso objetivo antes de integrarlo en pipelines industriales, y entrenarlo mas para tareas de codigo o matematicas.
- No se documenta soporte de tool calling ni de agentes, por lo que no deberia asumirse en disenos de sistemas agenticos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OpenLLM-France/Luciole-1B-Instruct-1.1
- Modelo base: https://huggingface.co/OpenLLM-France/Luciole-1B-Base
- Dataset de post-entrenamiento: https://huggingface.co/datasets/OpenLLM-France/Luciole-PostTraining-Dataset-1.1
- Repositorio de entrenamiento: https://github.com/OpenLLM-France/Luciole-Training/tree/main/finetune
- Consorcio OpenLLM-France: https://openllm-france.fr/
- LINAGORA Labs: https://labs.linagora.com/
- BPI France: https://www.bpifrance.fr/
- Programa France 2030: https://www.info.gouv.fr/grand-dossier/france-2030
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Modelo de referencia de la plantilla de chat (Qwen3-1.7B): https://huggingface.co/Qwen/Qwen3-1.7B/
