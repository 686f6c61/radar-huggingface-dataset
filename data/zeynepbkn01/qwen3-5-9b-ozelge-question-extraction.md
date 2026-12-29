# zeynepbkn01/qwen3.5-9b-ozelge-question-extraction

## Resumen

`zeynepbkn01/qwen3.5-9b-ozelge-question-extraction` es un ajuste fino del modelo Qwen3.5-9B en formato MLX y cuantizado a 4 bits, especializado en extraer la pregunta o preguntas originales del solicitante a partir de textos de resoluciones tributarias turcas (vergi özelgeleri). Devuelve un JSON en turco con el esquema `{"soru_sayisi": 1, "sorular": ["..."]}`. Lo publica el usuario zeynepbkn01 y deriva de `mlx-community/Qwen3.5-9B-OptiQ-4bit`.

El modelo resuelve un problema muy concreto de procesamiento documental legal: separar la consulta del solicitante dentro de respuestas administrativas extensas, manteniendo el contexto compartido cuando hay varias preguntas. Su relevancia radica en que ofrece una mejora sustancial frente al modelo base en esa tarea (índice COMPOSITE de 67,80 en zero-shot frente a 94,35 tras el ajuste fino sobre un conjunto de test fijo de 200 documentos) y en que está optimizado para ejecutarse en Apple Silicon mediante MLX.

Se trata de un modelo orientado a un dominio estrecho y a un único idioma de trabajo (turco), con licencia Apache 2.0. Requiere usar exactamente el prompt de sistema incluido en el repositorio; con prompts distintos el rendimiento cae de forma acusada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen3.5-9B (detalles internos de la arquitectura base no disponibles) |
| Parametros totales | No disponible (el nombre indica 9B, pero el recuento no esta verificado) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4 bits (OptiQ en el modelo base; re-cuantizado a 4 bits tras la fusion del adaptador) |
| Idiomas soportados | Turco (idioma objetivo del ajuste fino); resto no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX, libreria `mlx`) |

Otros datos del repositorio: tamano aproximado de 7,1 GB, 371 descargas, 14 likes, creado el 2026-12-12 y actualizado el 2026-12-28. Pipeline declarado: `text-generation`.

## Arquitectura y entrenamiento

El modelo parte de `mlx-community/Qwen3.5-9B-OptiQ-4bit`, una conversion a MLX del Qwen3.5-9B cuantizada a 4 bits con el esquema OptiQ. Sobre esa base se aplico un ajuste fino con LoRA y, posteriormente, se fusiono el adaptador seleccionado (paso 1.500) en los pesos del modelo y se volvio a cuantizar a 4 bits. El resultado es un unico directorio de pesos sin adaptador separado; el adaptador sin fusionar se publica en otro repositorio para reproducir exactamente los resultados evaluados.

El entrenamiento utilizo 2.000 documentos de resoluciones tributarias turcas. El conjunto arranco con 500 ejemplos etiquetados manualmente y crecio en seis lotes secuenciales de 250 documentos cada uno. En cada lote, anotadores humanos y un modelo previo generaron etiquetas, y un flujo de control de calidad con Gemma-4-31B-it como juez (LLM-as-a-judge) marco posibles errores en ambos lados; un revisor humano inspecciono los 250 documentos, corrigio errores confirmados, descarto falsas alarmas y fijo las etiquetas finales. El modelo publicado corresponde al conjunto acumulado de 2.000 documentos (T06). No se indica el numero de tokens de entrenamiento ni la composicion detallada del dataset mas alla de esa descripcion. La precision auditada a nivel de pregunta fue del 81,1 % para las preetiquetas del modelo y del 69,2 % para las etiquetas de anotadores, con una concordancia global del juez Gemma con el revisor humano del 94,9 %.

## Capacidades

- Extraccion estructurada: devuelve JSON en turco con `soru_sayisi` y la lista `sorular` a partir de un texto de resolucion tributaria.
- Recuento de preguntas: identifica cuantas preguntas contiene el documento.
- Repeticion del contexto compartido: segun el prompt de sistema oficial, replica el contexto comun en cada pregunta extraida.
- Generacion de texto en turco dentro del dominio fiscal y legal.
- Ejecucion local en Apple Silicon mediante la libreria MLX.
- No se documentan capacidades de tool calling, function calling, agentes multi-paso, vision, audio ni modo de razonamiento extendido (etiquetas think) en la informacion disponible.

## Casos de uso

- Extraccion de preguntas en bases de datos de consultas tributarias: procesar lotes de resoluciones turcas y almacenar el JSON resultante en una base documental estructurada para busqueda posterior.
- Indexacion y recuperacion semantica: generar un campo de preguntas limpias que alimente un indice de busqueda sobre resoluciones tributarias, mejorando la recuperacion frente a indexar el texto completo.
- Triaje y clasificacion de expedientes: detectar automaticamente cuantas preguntas plantea cada solicitud para asignar el documento a una cola u otro segun complejidad.
- Anotacion asistida: servir como preetiquetador para anotadores humanos en proyectos de etiquetado de documentos fiscales, con revision posterior obligatoria.
- Revision de colecciones legales existentes: auditar metadatos de preguntas ya extraidas y señalar posible duplicidad o perdida de contexto.
- Prototipado local en equipos de investigacion: ejecutar el modelo en un Mac con Apple Silicon sin dependencias de nube para experimentos de extraccion documental.
- Construccion de asistentes de consulta fiscal: como componente de un pipeline mayor que separa preguntas y respuestas antes de alimentar un buscador o un modelo generativo final.

## Benchmarks y rendimiento

Evaluacion sobre un conjunto de test fijo de 200 documentos con licencia de retencion, sin solapamiento con entrenamiento. La metrica COMPOSITE es una ponderacion propia del proyecto: M1 (ratio de numero de preguntas) 10 %, M2 (token F1) 15 %, M3 (ROUGE-L) 25 % y M4 (similitud semantica) 50 %. Un JSON invalido puntua cero.

| Modelo / ronda | Documentos de entrenamiento | COMPOSITE | Cambio vs. base |
|---|---:|---:|---:|
| Qwen3.5-9B-OptiQ-4bit (zero-shot) | 0 | 67,80 | — |
| T00 | 500 | 92,73 | +24,93 |
| T01 | 750 | 93,87 | +26,07 |
| T02 | 1.000 | 92,55 | +24,75 |
| T03 | 1.250 | 93,70 | +25,90 |
| T04 | 1.500 | 93,86 | +26,06 |
| T05 | 1.750 | 94,10 | +26,30 |
| T06 (modelo publicado) | 2.000 | 94,35 | +26,55 |

Notas importantes: el 94,35 se midio con el modelo base mas el adaptador LoRA del paso 1.500; los pesos de este repositorio son ese adaptador fusionado y re-cuantizado a 4 bits, por lo que el resultado puede ser algo inferior. COMPOSITE es una metrica definida por el proyecto, no un benchmark estandar comparable entre modelos. No hay datos de MMLU, HumanEval, GSM8K ni de otros benchmarks generales.

## Requisitos de hardware

- VRAM/unified memory estimada: el repositorio ocupa 7,1 GB en pesos safetensors en cuantizacion de 4 bits; se requiere memoria unificada suficiente para el modelo mas el contexto de inferencia en MLX (no se publica una cifra oficial de requisitos).
- Plataforma objetivo: Apple Silicon (requisito de la libreria MLX). No se documenta soporte para GPUs NVIDIA ni para otros backends en el repositorio.
- GPU recomendadas: no disponibles para este formato; en la practica se ejecuta en Mac con memoria unificada de al menos aproximadamente 8 a 16 GB, cifra orientativa no confirmada por el autor.
- Opciones de despliegue: libreria `mlx` / `mlx-lm` para Python. No se mencionan vLLM, llama.cpp, Ollama ni TGI; al ser un modelo MLX cuantizado a 4 bits, la via documentada es la ejecucion con MLX.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Prompt de sistema obligatorio: el rendimiento depende de usar exactamente el archivo `system_prompt.txt` del repositorio; con prompts mas cortos o distintos el modelo pierde el contexto compartido y las puntuaciones caen de forma marcada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Formato |
|---|---|---|---|---|---|
| zeynepbkn01/qwen3.5-9b-ozelge-question-extraction (este) | 9B (nombre, no verificado) | No disponible | COMPOSITE 94,35 (test propio, 200 docs) | Apache 2.0 | safetensors MLX 4-bit |
| mlx-community/Qwen3.5-9B-OptiQ-4bit (base) | 9B (nombre, no verificado) | No disponible | COMPOSITE 67,80 (mismo test, zero-shot) | Apache 2.0 | safetensors MLX 4-bit |
| zeynepbkn01/qwen3.5-9b-turkish-tax-ruling-question-extractor-mlx-lora (adaptador) | Base 9B + LoRA | No disponible | COMPOSITE 94,35 (pesos sin fusionar, referencia evaluada) | Apache 2.0 | adaptador LoRA MLX |

No se conocen alternativas publicas especificamente ajustadas para extraccion de preguntas en resoluciones tributarias turcas en la informacion disponible; los unicos modelos comparables son el base y el adaptador de la misma autora.

## Limitaciones y advertencias

- Dominio estrecho: solo se ha entrenado y evaluado para resolver un esquema JSON concreto en turco sobre resoluciones tributarias; su uso fuera de ese dominio no esta respaldado por datos.
- Sensibilidad extrema al prompt: es obligatorio usar `system_prompt.txt` del repositorio. Prompt distinto implica perdida de contexto compartido y caida de puntuacion.
- Version fusionada y re-cuantizada: la re-cuantizacion a 4 bits tras fusionar el adaptador altera ligeramente los pesos; los resultados pueden ser inferiores al 94,35 reportado, que corresponde al adaptador sin fusionar.
- El indice COMPOSITE es una metrica definida por el proyecto, no un benchmark estandar, por lo que no permite comparar directamente con resultados publicados de otros modelos.
- Calidad de etiquetas: la precision auditada a nivel de pregunta fue del 81,1 % en preetiquetas del modelo y del 69,2 % en etiquetas de anotadores; hay margen de error conocido.
- Riesgo de alucinacion: al ser un modelo generativo con salida JSON, puede producir JSON invalido (que puntua cero en su propia metrica) o inventar preguntas ausentes en el texto; no se documentan mecanismos de validacion previstos salvo el parsing del JSON.
- No es asesoramiento legal ni fiscal: la propia model card advierte de que la salida es una extraccion automatica y requiere revision humana en contextos legales.
- Cobertura linguistica: solo turco; idiomas soportados formalmente no disponibles.
- Sin datos sobre longitud de contexto ni despliegue fuera de Apple Silicon, lo que limita su uso en infraestructura con GPUs NVIDIA.
- Licencia Apache 2.0: permite uso comercial y modificacion, pero conviene respetar las condiciones de atribucion y las del modelo base.
- El datacard no documenta sesgos especificos ni evaluacion de seguridad.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/zeynepbkn01/qwen3.5-9b-ozelge-question-extraction
- Modelo base: https://huggingface.co/mlx-community/Qwen3.5-9B-OptiQ-4bit
- Adaptador LoRA de la autora: https://huggingface.co/zeynepbkn01/qwen3.5-9b-turkish-tax-ruling-question-extractor-mlx-lora
- Prompt de sistema del repositorio: `system_prompt.txt` dentro del propio repositorio de Hugging Face
