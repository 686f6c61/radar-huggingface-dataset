# waitoumiu/BioInteract-Qwen3-8B-Agent

## Resumen

BioInteract-Qwen3-8B-Agent es un adaptador LoRA desarrollado por el usuario waitoumiu sobre el modelo base Qwen/Qwen3-8B, orientado a la interaccion biomolecular y, en concreto, a tareas de curacion de literatura cientifica mediante llamadas a herramientas (tool calling). El adaptador se publica como un repositorio PEFT independiente (0,1 GB) que debe cargarse por separado sobre el modelo base; la model card advierte explicitamente de no apilarlo con otros adaptadores del mismo proyecto.

El entrenamiento se realizo con 38 trayectorias reconstruidas en precision BF16, usando LoRA con rango 16, alpha 32 y dropout 0,05 sobre las proyecciones Q/K/V/O, con una tasa de aprendizaje de 0,0001 y seleccion de la epoca 2 de 3 segun rendimiento de validacion. La evaluacion se hizo con decodificacion greedy y el modo de pensamiento desactivado. En 14 tareas procedentes de cuatro articulos no vistos, el adaptador supero todas las comprobaciones en 10 casos frente a cero del modelo base, si bien ninguna de las dos tareas de auditoria combinada supero la validacion.

Su relevancia es acotada: se trata de una copia privada de revision para competicion, sin licencia de redistribucion adicional, con una evaluacion de flujo de trabajo pequena y no un benchmark de extraccion libre de literatura. Resulta util como ejemplo de adaptacion ligera de un LLM de 8B a un dominio cientifico con herramientas externas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer Qwen3 (modelo base Qwen/Qwen3-8B) |
| Parametros totales | No disponible (adaptador LoRA; el modelo base Qwen3-8B tiene 8B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (entrenamiento en BF16; el adaptador se distribuye en safetensors) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible; la model card indica "Private competition review copy. No additional redistribution license is granted here" |
| Formato de pesos | safetensors (PEFT/LoRA), libreria peft |
| Rango LoRA | 16 |
| Alpha LoRA | 32 |
| Dropout LoRA | 0,05 |
| Modulos objetivo | Proyecciones Q, K, V, O |
| Librerias | Transformers 4.57.6, PEFT 0.18.1 |
| SHA-256 del adaptador | 38e28ccf0de4f0ed92097beca3bb65d02935490dad2a90ae44db697b21a90e78 |

## Arquitectura y entrenamiento

El adaptador se aplica mediante LoRA sobre el modelo base Qwen/Qwen3-8B, un transformer denso de 8.000 millones de parametros. El entrenamiento se llevo a cabo en BF16 con rango 16, alpha 32, dropout 0,05 y actualizacion de las proyecciones de atencion Q, K, V y O, con tasa de aprendizaje 0,0001. Se selecciono la epoca 2 de 3 en funcion del rendimiento de validacion, usando Transformers 4.57.6 y PEFT 0.18.1.

El conjunto de entrenamiento consistio en 38 trayectorias reconstruidas para tareas de curacion de literatura con llamadas a herramientas. El adaptador depende de un catalogo offline del proyecto, tarjetas de evidencia y busqueda de metadatos de UniProt, y requiere las mismas definiciones de herramientas y el mismo controlador empleados en la evaluacion. No se especifica el numero de tokens de entrenamiento ni la composicion detallada del dataset. La model card senala que las plantillas se repiten entre particiones y que algunas etiquetas de cribado son supervision debil.

## Capacidades

- Llamada a herramientas (tool calling) para curacion de literatura cientifica, apoyandose en un catalogo offline, tarjetas de evidencia y consulta de metadatos de UniProt.
- Razonamiento multi-paso orientado a flujos de trabajo con herramientas y controlador externo.
- Generacion de texto en el dominio de interacciones biomoleculares, heredada del ajuste fino sobre Qwen3-8B.
- Cumplimiento de comprobaciones de secuencia de herramientas y de citas en la evaluacion reportada (14 de 14 tareas superaron ambas comprobaciones).
- Modo de pensamiento desactivable: la evaluacion se realizo con decodificacion greedy y pensamiento desactivado (etiquetas think desactivadas).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision, audio u otras modalidades: no disponibles.

## Casos de uso

- Curacion de literatura cientifica asistida: el adaptador puede orquestar llamadas a un catalogo offline y a UniProt para localizar y citar evidencia sobre interacciones biomoleculares, siempre que se reproduzcan las definiciones de herramientas y el controlador de la evaluacion.
- Extraccion estructurada de evidencia: en pipelines de revision sistematica, el modelo puede generar tarjetas de evidencia a partir de articulos, aunque la model card advierte de que las etiquetas de cribado incluyen supervision debil.
- Enriquecimiento de registros con metadatos UniProt: consultas automatizadas para anotar entidades proteicas en conjuntos de datos internos.
- Prototipado de agentes cientificos: base para experimentar con flujos multi-paso que combinan busqueda en catalogo local y verificacion de citas.
- Evaluacion comparativa de adaptadores LoRA: util como referencia para medir el efecto de un ajuste ligero (rango 16) frente al modelo base en tareas de tool calling.
- Investigacion academica sobre agentes con herramientas: escenario de estudio para analizar fallos en tareas de auditoria combinada, donde el adaptador no supero la validacion.

## Benchmarks y rendimiento

| Evaluacion | BioInteract-Qwen3-8B-Agent | Qwen3-8B base |
|---|---|---|
| Tareas superadas (todas las comprobaciones) en 14 tareas de 4 articulos no vistos | 10 | 0 |
| Comprobaciones de secuencia de herramientas y citas | 14 de 14 | No disponible |
| Tareas de auditoria combinada | 0 de 2 | No disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La evaluacion reportada es un flujo de trabajo pequeno con decodificacion greedy y pensamiento desactivado, no un benchmark de extraccion libre de literatura.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma especifica; al cargarse sobre Qwen3-8B en BF16 se requieren aproximadamente 16 GB de VRAM solo para pesos, mas overhead de contexto y activaciones.
- GPU recomendadas: no disponibles en la informacion proporcionada; por tamano del modelo base, GPUs con 24 GB o mas (por ejemplo, RTX 4090, A100, H100) permiten inferencia en BF16.
- Cabe en GPU de consumo: si, en GPUs de 24 GB o superiores en BF16; con cuantizacion del modelo base (no documentada para este adaptador) podria caber en GPUs de 12-16 GB.
- Opciones de despliegue: carga mediante PEFT y Transformers (versiones de referencia 0.18.1 y 4.57.6); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BioInteract-Qwen3-8B-Agent | Adaptador LoRA sobre 8B | No disponible | 10/14 tareas superadas | No disponible (copia privada de competicion) | Publico en Hugging Face, 0 descargas |
| Qwen/Qwen3-8B (base) | 8B | No disponible | 0/14 tareas superadas | No disponible en esta ficha | Publico en Hugging Face |
| Otros adaptadores del proyecto | No disponible | No disponible | No disponible | No disponible | No disponible; la model card indica no apilarlos |

No se dispone de datos suficientes para comparar con alternativas de la misma categoria (adaptadores LoRA para tool calling cientifico).

## Limitaciones y advertencias

- Licencia restrictiva: la model card indica que es una copia privada de revision para competicion y que no se concede licencia adicional de redistribucion; no se especifica licencia de uso comercial.
- Dependencia del entorno de evaluacion: requiere el catalogo offline, las tarjetas de evidencia, la busqueda de metadatos UniProt, las mismas definiciones de herramientas y el mismo controlador; fuera de ese entorno el rendimiento no esta garantizado.
- Evaluacion muy limitada: 38 trayectorias de entrenamiento y 14 tareas de prueba de cuatro articulos; no es un benchmark de extraccion libre de literatura.
- Fugas potenciales: las plantillas se repiten entre particiones de entrenamiento y prueba.
- Supervision debil: algunas etiquetas de cribado no estan verificadas manualmente.
- Fallo en tareas de auditoria combinada: 0 de 2 superadas.
- Riesgo de alucinacion: no evaluado de forma especifica; el modelo base Qwen3-8B puede generar citas o metadatos incorrectos si no se validan con las herramientas.
- No se debe apilar con otros adaptadores del proyecto.
- Sesgos conocidos, limitaciones de contexto e idioma: no disponibles en la informacion proporcionada.
- Repositorio sin descargas ni likes y sin pipeline declarado; madurez de produccion no demostrada.

## Enlaces

- Hugging Face: https://huggingface.co/waitoumiu/BioInteract-Qwen3-8B-Agent
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion disponible.
