# Vikrantkhedkar/SmolLM3-3B-SWDE-GRPO

## Resumen

SmolLM3-3B-SWDE-GRPO es un ajuste fino del modelo SmolLM3-3B de HuggingFaceTB, desarrollado por el usuario Vikrantkhedkar, especializado en extraccion de informacion estructurada a partir de texto de paginas web. Dado el texto de una pagina y una lista de campos solicitados, el modelo devuelve un objeto JSON que mapea cada campo a una lista de cadenas copiadas literalmente de la pagina. El modelo resuelve el problema de la extraccion de campos web (web data extraction) sin necesidad de plantillas especificas por sitio.

La relevancia tecnica del checkpoint reside en su metodologia de entrenamiento: una fase de SFT con rechazo de muestras seguida de GRPO (Group Relative Policy Optimization) contra una recompensa verificable estricta. El autor documenta de forma inusualmente detallada los fallos de GRPO sin SFT previo (format hacking con recompensa laxa y colapso a salida vacia con recompensa estricta), lo que convierte el modelo en un caso de estudio sobre RLVR (Reinforcement Learning with Verifiable Rewards).

El modelo tiene 3.075.098.624 parametros y se distribuye en safetensors con licencia Apache 2.0. Esta especializado en ingles y limitado a ocho verticales (automocion, libros, camaras, empleo, cine, jugadores de la NBA, restaurantes y universidades), con texto de pagina de hasta 6.000 caracteres. No es un modelo de proposito general: es una herramienta de extraccion afinada sobre una tarea concreta y un formato de prompt fijo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de SmolLM3-3B; detalles especificos de atencion no disponibles en la informacion proporcionada) |
| Parametros totales | 3.075.098.624 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (el entrenamiento usa paginas de hasta 6.000 caracteres, pero no se especifica la ventana del modelo) |
| Tipos de cuantizacion | no disponible (solo se distribuyen pesos safetensors; no se publican versiones GGUF/AWQ/GPTQ) |
| Idiomas soportados | Ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo parte de SmolLM3-3B y se ajusta en dos fases. La primera es un SFT con LoRA de rango 32 y alpha 64 sobre todas las capas lineales, entrenado con 983 completions obtenidas por rejection sampling (recompensa mayor o igual a 0,9, con un maximo de 160 por vertical), 2 epocas, learning rate 1e-4 y perdida solo sobre los tokens de completion. El adaptador se fusiona en el modelo base. La segunda fase aplica GRPO con un LoRA nuevo de rango 32 y alpha 64 sobre el modelo ya ajustado, usando TRL 1.19, 200 pasos, 8 generaciones por prompt, learning rate 2e-5, beta igual a 0, perdida DAPO a nivel de token, generacion colocada con vLLM y la recompensa estricta. Todo el entrenamiento GRPO se ejecuto en una sola H100 en aproximadamente 66 minutos.

La recompensa estricta se define como un F1 de tokens ponderado por IDF por campo, y un campo puntua cero a menos que su valor sea una lista de cadenas. Los datos de entrenamiento son 4.000 paginas SWDE de 64 sitios y 8 verticales. El estudio del autor documenta tres hallazgos: con recompensa laxa, GRPO abandona el formato de lista en las 3 semillas (puntuacion estricta de 0,007); con recompensa estricta, una semilla de GRPO colapsa a salida todo-cero y, con beta igual a 0, no hay gradiente que la recupere; y el SFT previo evita ambos problemas, manteniendo el 100% del formato de lista en las 3 semillas. El checkpoint publicado es la semilla 2, elegida por validacion (val 0,966, test 0,944).

## Capacidades

- Extraccion de campos estructurados: devuelve JSON con cada campo mapeado a una lista de cadenas copiadas literalmente del texto de la pagina.
- Generacion de texto condicionada a un formato de prompt fijo, con modo sin razonamiento (la model card recomienda `enable_thinking=False`).
- Cumplimiento estricto de formato de salida (listas de cadenas), verificado por la recompensa de entrenamiento.
- Procesamiento de texto visible de paginas web (no HTML) de hasta 6.000 caracteres.
- Cobertura de 8 verticales: auto, book, camera, job, movie, nbaplayer, restaurant y university.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision ni audio.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Extraccion de fichas de producto en comercio electronico: dado el texto de una pagina de camara o libro, el modelo devuelve JSON con precio, marca, especificaciones y disponibilidad, listo para ingesta en un catalogo.
- Agregacion de ofertas de empleo: a partir del texto de portales de empleo, extrae titulo, empresa, ubicacion y requisitos en un esquema fijo, adecuado para pipelines de scraping con post-procesado estructurado.
- Enriquecimiento de bases de datos de cine: extrae reparto, director, ano y genero de paginas de peliculas, con salida JSON directamente insertable en una base relacional.
- Monitorizacion de webs de restaurantes: extrae direccion, horario, telefono y cocina de paginas de restaurantes para mantener directorios actualizados.
- Extraccion de estadisticas de jugadores de la NBA: recupera nombre, equipo y metricas de paginas de jugadores; es la vertical mas debil (0,71-0,81 en validacion), por lo que requiere revision humana.
- Procesamiento por lotes en pipelines ETL: al ser un modelo de 3B con pesos safetensors, se puede desplegar con transformers, vLLM o TGI para extraer campos de miles de paginas en paralelo.
- Generacion de datos de entrenamiento: su salida JSON verificable sirve como etiquetado automatico para construir datasets de extraccion supervisada.

## Benchmarks y rendimiento

Resultados en el split de test de `swde-extraction` (1.984 paginas de 8 sitios no vistos en entrenamiento ni validacion), con recompensa estricta (F1 de tokens ponderado por IDF, cero si el valor no es lista de cadenas). Media de 3 semillas por metodo:

| Metodo | Test estricto | Validacion laxa |
|---|---|---|
| SmolLM3-3B sin entrenamiento | 0,698 | 0,686 |
| DPO (APO-zero) | 0,831 | 0,871 |
| SFT | 0,892 | 0,954 |
| GRPO con recompensa laxa | 0,007 | 0,922 |
| GRPO con recompensa estricta | 0,599 | 0,638 |
| SFT → GRPO con recompensa estricta | 0,919 | 0,962 |
| Checkpoint publicado (semilla 2 de SFT → GRPO) | 0,944 | 0,966 |

Bootstrap pareado a nivel de sitio en test (8 sitios, 95%): SFT → GRPO supera a DPO en +0,088 (+0,013 a +0,214) y al base en +0,222. Frente a SFT la ventaja es +0,027 (-0,011 a +0,073), descrita por el autor como consistente pero no demostrada estadisticamente.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16/FP16: aproximadamente 6,2 GB de pesos, mas overhead de activaciones y cache KV; en la practica unos 8-10 GB.
- En cuantizacion de 8 bits: unos 3,5-4 GB de pesos; en 4 bits, unos 2 GB (no se publican versiones cuantizadas oficiales, habria que generarlas).
- GPU recomendadas: H100 o A100 para entrenamiento o inferencia de alto throughput; RTX 4090, RTX 3090 o A10G para inferencia en BF16 sin problema.
- Cabe en GPU de consumo: si, en cualquier GPU con 8 GB o mas en BF16; en 4 bits puede caber en GPUs de 4-6 GB.
- Opciones de despliegue: transformers (metodo documentado por el autor), vLLM (usado en el entrenamiento para generacion colocada), TGI. No se documentan versiones GGUF para llama.cpp u Ollama.
- Latencia y throughput: no disponibles. El autor solo reporta que el entrenamiento GRPO (200 pasos, 8 generaciones por prompt) tardo unos 66 minutos en una H100.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SmolLM3-3B-SWDE-GRPO (este) | 3,08B | no disponible | Test estricto 0,944 (checkpoint publicado) | Apache 2.0 | Hugging Face |
| SmolLM3-3B base | 3,08B | no disponible | Test estricto 0,698 | Apache 2.0 | Hugging Face |
| SmolLM3-3B + DPO | 3,08B | no disponible | Test estricto 0,831 | Apache 2.0 | no disponible como checkpoint publico |
| SmolLM3-3B + SFT | 3,08B | no disponible | Test estricto 0,892 | Apache 2.0 | no disponible como checkpoint publico |

No se dispone de comparaciones con otros modelos de extraccion web de tamano similar en la informacion proporcionada.

## Limitaciones y advertencias

- Solo procesa paginas en ingles y solo cubre 8 verticales; fuera de ese dominio el rendimiento no esta caracterizado.
- Entrenado sobre texto visible, no sobre HTML; no maneja estructura de marcado ni atributos.
- Limite de 6.000 caracteres de texto de pagina; paginas mas largas requieren truncado o segmentacion.
- El formato de prompt es fijo y debe replicarse exactamente; desviarse de el degrada la salida.
- La vertical de jugadores de la NBA es debil (0,71-0,81 en validacion para todos los metodos, incluido el base), por lo que el ajuste apenas la mejora.
- Riesgo de alucinacion: aunque la recompensa incentiva copiar cadenas literales, no garantiza que cada valor exista en la pagina; conviene validar la presencia de las cadenas en el texto fuente.
- El autor documenta inestabilidad de GRPO sin SFT previo (colapso a salida vacia en una semilla con beta igual a 0); el checkpoint publicado es una unica semilla, no un ensemble.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base SmolLM3-3B debe verificarse por separado para cumplir sus propios terminos.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: no hay validacion externa independiente de los resultados reportados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Vikrantkhedkar/SmolLM3-3B-SWDE-GRPO
- Dataset de entrenamiento y evaluacion: https://huggingface.co/datasets/Vikrantkhedkar/swde-extraction
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM3-3B
- Repositorio TRL (usado para GRPO): https://github.com/huggingface/trl
- vLLM (generacion colocada en entrenamiento): https://github.com/vllm-project/vllm
