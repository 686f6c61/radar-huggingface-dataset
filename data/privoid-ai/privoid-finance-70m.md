# Privoid-ai/Privoid-Finance-70M

## Resumen

Privoid-Finance-70M es un modelo de lenguage de 70 millones de parametros (69.975.680 exactamente) desarrollado por Privoid-ai y entrenado completamente desde cero: tokenizador SentencePiece propio, arquitectura transformer de estilo Llama propia y bucle de entrenamiento propio, partiendo de pesos aleatorios. Su dominio es muy concreto: los informes anuales de empresas estadounidenses (Form 10-K), es decir, descripcion del negocio, factores de riesgo y analisis de la direccion (MD&A).

El modelo se construyo sobre el corpus EDGAR (`eloukas/edgar-corpus`), usando documentos de 2015 a 2019, y su proposito es modelar el lenguaje de las presentaciones regulatorias financieras con una vocabulario y una distribucion de tokens mucho mas alineadas con ese dominio que las de un modelo generalista. La relevancia practica esta en el resultado: con un quinto de los parametros de SmolLM2-360M, obtiene un bits per byte de 0.505 frente a 0.725 en 10-K de 2020 de empresas no vistas durante el entrenamiento.

Es un modelo de investigacion muy pequeno, con licencia Apache 2.0, distribuido en formato safetensors compatible con `transformers` y con una conversion GGUF para llama.cpp. No dispone de instrucciones, RLHF ni modo de razonamiento: es un modelo base de dominio, pensado para fine-tuning posterior o para tareas de modelado de lenguaje y autocompletado de texto financiero, no como asistente conversacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de estilo Llama (solo decoder), implementacion propia |
| Parametros totales | 69.975.680 (~70M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF (repositorio separado Privoid-ai/Privoid-Finance-70M-GGUF); no se detallan niveles concretos |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato Llama estandar, compatible con transformers) y GGUF |
| Tokenizador | SentencePiece propio, entrenado para el dominio |
| Pipeline | text-generation |
| Tamano del repo | 0.3 GB |

## Arquitectura y entrenamiento

Privoid-Finance-70M es un transformer solo decoder con disposicion de Llama, entrenado desde pesos aleatorios con codigo de modelo y bucle de entrenamiento propios. El tokenizador es un SentencePiece entrenado especificamente sobre el corpus financiero, lo que reduce la fragmentacion habitual de terminos regulatorios y contables. El checkpoint se serializa en el formato Llama estandar, por lo que se carga con `transformers` sin modulos personalizados.

Los datos provienen exclusivamente de informes 10-K del corpus EDGAR (`eloukas/edgar-corpus`) correspondientes a los anos 2015 a 2019. Para la evaluacion se reservo un 5% de empresas de forma totalmente aislada: ninguna presentacion de esas companias, en ningun ejercicio, entro en el entrenamiento, lo que permite medir generalizacion a entidades nuevas. No se declara el numero total de tokens de entrenamiento ni si hubo fases de ajuste con RLHF o DPO; todo apunta a preentrenamiento puro de modelado de lenguaje. No se indica la ventana de contexto ni el uso de tecnicas como atencion lineal o decodificacion especulativa.

## Capacidades

- Generacion de texto en el registro linguistico de los informes 10-K: descripcion del negocio, factores de riesgo, MD&A y secciones contables.
- Continuacion y autocompletado de pasajes regulatorios, util para analisis de estilo y estructura de presentaciones.
- Modelado de lenguaje de dominio: puntuacion de perplejidad o bits per byte como senal para filtrar, ordenar o detectar anomalias en documentos financieros.
- Especializacion en vocabulario regulatorio y contable estadounidense gracias a un tokenizador propio.
- Base para fine-tuning supervisado en tareas financieras descendentes (clasificacion de secciones, extraccion de estructuras, resumen).
- No soporta tool calling ni function calling.
- No esta disenado para agentes, razonamiento multi-paso ni cadenas de pensamiento; no hay etiquetas think ni modo de razonamiento.
- Sin capacidades de vision, audio ni multimodalidad.
- Multilingue: no; solo ingles.

## Casos de uso

- Segmentacion de informes 10-K: un clasificador construido sobre las representaciones del modelo puede distinguir Business (Item 1), Risk Factors (Item 1A) y MD&A (Item 7), ya que el modelo modela con precision el vocabulario y las transiciones propias de cada seccion.
- Deteccion de anomalias en presentaciones regulatorias: comparar la probabilidad por byte de pasajes frente a la distribucion esperada permite marcar textos atipicos o generados artificialmente a coste muy bajo (70M de parametros).
- Filtrado y deduplicacion de corpus SDC/EDGAR: servir de modelo de referencia para ordenar millones de documentos por calidad o redundancia con inferencia economica en CPU.
- Generacion de plantillas y borradores sinteticos de secciones de riesgo: util para aumento de datos en un fine-tuning posterior, siempre con etiquetado de que el texto es sintetico y no dato real.
- Base para ajuste fino en tareas financieras especificas: gracias a los 70M de parametros, es viable ajustarlo en una sola GPU de consumo para clasificacion de riesgo, extraccion de entidades financieras o resumen de apartados.
- Demostracion educativa de pretraining desde cero: el repositorio y el modelo sirven para explicar tokenizacion SentencePiece, arquitectura Llama y evaluacion en bits per byte sobre un dominio acotado.
- Analisis de estilo de la comunicacion corporativa: estudiar el cambio de registro o de estructura entre ejercicios usando el modelo como referencia probabilistico.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (bits per byte, menor es mejor). Test A: informes 10-K de 2020 de empresas no vistas; Test B: informes de 2020 de empresas vistas en ejercicios anteriores.

| Modelo | Parametros | Test A (no vistas) | Test B (vistas antes) |
|---|---|---|---|
| Privoid-Finance-70M | 70,0M | 0,505 | 0,520 |
| SmolLM2-360M | 361,8M | 0,725 | 0,730 |
| GPT-2 Medium | 354,8M | 0,725 | 0,731 |
| SmolLM2-135M | 134,5M | 0,801 | 0,807 |
| GPT-2 (124M) | 124,4M | 0,815 | 0,820 |
| Pythia-160M | 162,3M | 0,828 | 0,838 |

Desglose por seccion en Test A:

| Modelo | Business (Item 1) | Risk factors (Item 1A) | MD&A (Item 7) | Otras secciones |
|---|---|---|---|---|
| Privoid-Finance-70M | 0,685 | 0,448 | 0,582 | 0,434 |
| SmolLM2-360M | 0,742 | 0,675 | 0,736 | 0,744 |
| GPT-2 Medium | 0,794 | 0,678 | 0,738 | 0,721 |
| SmolLM2-135M | 0,810 | 0,741 | 0,815 | 0,831 |
| GPT-2 (124M) | 0,871 | 0,759 | 0,825 | 0,825 |
| Pythia-160M | 0,856 | 0,775 | 0,845 | 0,844 |

Notas de lectura publicadas por el autor: la evaluacion puntua 2.594 pasajes en Test A y 3.000 en Test B, identicos para todos los modelos; la ganancia frente a SmolLM2-360M es de en torno al 30% en Test A y al 29% en Test B; el autor advierte que la comparacion es frente a modelos generalistas entrenados con texto web y de libros, por lo que no implica superioridad en lenguaje general, y que parte de sus datos podrian incluir presentaciones SEC presentes en la web.

## Requisitos de hardware

- Inferencia en FP32/FP16: el checkpoint ronda los 0,3 GB, por debajo de 1 GB de VRAM en float32 y claramente inferior en float16/bf16.
- Cabe con holgura en cualquier GPU de consumo, incluida una GTX 1060 6 GB o una RTX 3060; tambien es viable en CPU.
- GPU dedicadas: no las requiere; para lotes grandes o procesado masivo de corpus puede ejecutarse en A100/H100, pero el modelo queda infrautilizado.
- Despliegue: compatible con `transformers` y text-generation-inference por su licencia y formato; ofrece GGUF para llama.cpp y Ollama; vLLM es posible al ser formato Llama estandar, aunque no se ha validado oficialmente.
- Latencia y throughput: no disponibles; por tamano, se espera un rendimiento muy alto en CPU y GPU de consumo, pero no hay cifras publicadas.
- La longitud de contexto no esta documentada, por lo que no se puede garantizar el manejo de ventanas superiores a las usadas en la configuracion por defecto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en 10-K (bpb, Test A) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Privoid-Finance-70M | 70,0M | No disponible | 0,505 | Apache 2.0 | Hugging Face (safetensors y GGUF) |
| SmolLM2-360M | 361,8M | No disponible en la informacion | 0,725 | Apache 2.0 (modelo general) | Hugging Face |
| SmolLM2-135M | 134,5M | No disponible en la informacion | 0,801 | Apache 2.0 (modelo general) | Hugging Face |
| GPT-2 (124M) | 124,4M | 1024 tokens (referencia general) | 0,815 | MIT (weights liberados, uso amplio) | Hugging Face |
| Pythia-160M | 162,3M | No disponible en la informacion | 0,828 | Apache 2.0 | Hugging Face |

La comparativa no es homogenea en proposito: todos los rivales son modelos generalistas y el dato de bits per byte en 10-K solo refleja la ventaja de la especializacion, no la calidad en lenguaje general, donde Privoid-Finance-70M no ha sido evaluado.

## Limitaciones y advertencias

- Alucinacion inherente: es un modelo base de 70M sin ajuste por instrucciones; genera cifras y hechos plausibles que no son reales, como el propio autor advierte en los ejemplos de la model card. No debe usarse como fuente de datos financieros.
- Solo ingles y solo dominio SEC 10-K; fuera de ese registro su calidad se degrada y no hay evaluacion de lenguaje general.
- No hay datos de longitud de contexto, por lo que no conviene asumir ventanas largas en produccion.
- No soporta instrucciones, tool calling ni agentes; cualquier uso conversacional requiere fine-tuning previo.
- Sesgos del corpus: refleja el lenguaje de empresas estadounidenses que presentan 10-K, con la distribucion sectorial y temporal de 2015-2019; puede heredar sesgos de representacion de sectores y de formulaciones corporativas.
- Posible contaminacion metodologica: el autor senala que parte de los datos de los modelos comparados podrian incluir presentaciones SEC de la web, lo que afectaria a la magnitud de la ventaja reportada.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin restricciones adicionales, pero no hay garantias ni soporte del autor.
- Modelo experimental con bajo numero de descargas (212) y creado en noviembre de 2026: no existe aun evidencia comunitaria amplia de estabilidad o del comportamiento en despliegues reales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Privoid-ai/Privoid-Finance-70M
- Version GGUF: https://huggingface.co/Privoid-ai/Privoid-Finance-70M-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/eloukas/edgar-corpus
- Repositorio EDGAR (SEC): https://www.sec.gov/edgar
