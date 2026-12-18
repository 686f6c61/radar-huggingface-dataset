# THUSI-Lab/GameDojo-4B

## Resumen

GameDojo-4B es un modelo multimodal de tipo image-text-to-text desarrollado por THUSI-Lab, un grupo de investigacion vinculado a la Universidad de Tsinghua, la Universidad de la Academia China de Ciencias, la Universidad Nacional de Singapur, la Universidad de Hong Kong y la Universidad de Macao. Se trata de un finetune de Qwen/Qwen3.5-4B orientado a agentes interactivos en videojuegos y a tareas de computer-use, entrenado sobre el dataset y benchmark GameDojo.

El modelo resuelve el problema de la toma de decisiones en tiempo real a partir de observaciones visuales del juego: recibe capturas de pantalla y texto, y produce acciones o respuestas conversacionales. Su relevancia actual radica en que el benchmark GameDojo (arXiv:2611.30771) propone evaluar agentes interactivos en videojuegos, un dominio donde los modelos generalistas suelen fallar por la necesidad de razonamiento visoespacial rapido y consistente entre turnos.

Con aproximadamente 4.539 millones de parametros (4,54 B) y un tamano de repositorio de 9,1 GB en formato safetensors, GameDojo-4B se posiciona como un modelo de tamano medio que puede desplegarse en GPU de consumo con cuantizacion, lo que facilita la experimentacion en investigacion de agentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal image-text-to-text (base Qwen3.5-4B, tipo qwen3_5) |
| Parametros totales | 4.539.265.536 (aprox. 4,54 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se especifican variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria transformers) |
| Pipeline | image-text-to-text |
| Modelo base | Qwen/Qwen3.5-4B (finetune) |
| Dataset de entrenamiento | THUSI-Lab/GameDojo |
| Tamano del repositorio | 9,1 GB |
| Descargas / likes | 478 descargas, 8 likes |

## Arquitectura y entrenamiento

GameDojo-4B es un finetune del modelo Qwen/Qwen3.5-4B, por lo que hereda la arquitectura transformer multimodal de la familia Qwen3.5, con capacidad de procesar entradas de imagen y texto y generar respuestas textuales (incluidas acciones de agente). El pipeline declarado es image-text-to-text y la libreria de referencia es transformers.

El entrenamiento se realizo sobre el dataset THUSI-Lab/GameDojo, asociado al benchmark GameDojo para agentes interactivos en videojuegos. La model card referencia cuatro articulos (arXiv:2611.30771, arXiv:2605.09965, arXiv:2610.28698 y arXiv:2611.18397), aunque no se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se documentan innovaciones tecnicas especificas como decodificacion especulativa o atencion lineal.

## Capacidades

- Procesamiento conjunto de imagen y texto (image-text-to-text): interpreta capturas de pantalla de videojuegos y las combina con instrucciones textuales.
- Generacion de texto conversacional en el contexto de interaccion con agentes.
- Toma de decisiones secuenciales orientada a computer-use y control de agentes en entornos de juego.
- Capacidad de agente interactivo en tiempo real, segun el proposito declarado del benchmark GameDojo.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles (idiomas no especificados).
- Modo de razonamiento extendido (etiquetas think): no disponible en la informacion proporcionada.
- Capacidades de vision mas alla de la interpretacion de pantallas de juego: no disponibles.

## Casos de uso

- Agentes de juego automatizados: el modelo recibe capturas de pantalla del juego y genera acciones o decisiones de control, adecuado por su entrenamiento especifico en el dataset GameDojo para entornos interactivos.
- Evaluacion de agentes en benchmark: sirve como modelo de referencia para reproducir resultados del benchmark GameDojo y comparar agentes interactivos en videojuegos.
- Computer-use en entornos de escritorio: al estar orientado a computer-use, puede emplearse para interpretar interfaces graficas y proponer acciones sobre ellas.
- Investigacion en razonamiento visoespacial: permite estudiar como un modelo de 4,54 B procesa observaciones visuales secuenciales en tareas de decision en tiempo real.
- Prototipado de asistentes conversacionales con entrada visual: su pipeline image-text-to-text permite construir demos conversacionales que responden a imagenes del usuario.
- Fine-tuning adicional para dominios de juego concretos: al ser un finetune de Qwen3.5-4B con pesos safetensors y libreria transformers, es una base manejable para adaptar a generos o titulos especificos.
- Despliegue en entornos con recursos limitados: con 4,54 B de parametros, puede ejecutarse en GPU de consumo tras cuantizacion, facilitando pruebas de concepto de agentes interactivos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card referencia el benchmark GameDojo (arXiv:2611.30771) como marco de evaluacion, pero no incluye tablas numericas de resultados para este modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 4,54 B de parametros en safetensors (9,1 GB de repositorio), la inferencia en precision completa requeriria aproximadamente 9-10 GB de VRAM, y con cuantizacion de 8 bits o 4 bits se reduciria a rangos aproximados de 5-6 GB y 3-4 GB respectivamente (estimacion orientativa, no confirmada por el autor).
- GPU recomendadas: no especificadas por el autor. Por tamano, cabria en GPU de consumo como RTX 4090 (24 GB) en precision completa y en GPU de gama media con cuantizacion.
- Cabe en consumer GPU: previsiblemente si, en tarjetas con 8 GB o mas tras cuantizacion; no confirmado en la informacion disponible.
- Opciones de despliegue: transformers (libreria declarada). No se mencionan vLLM, llama.cpp, Ollama ni TGI; la disponibilidad de formatos GGUF no esta confirmada.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GameDojo-4B | 4,54 B | no disponible | Agente de juego / computer-use multimodal (finetune de Qwen3.5-4B) | no disponible | Hugging Face (THUSI-Lab/GameDojo-4B) |
| Qwen/Qwen3.5-4B | 4 B (aprox.) | no disponible | Modelo base multimodal generalista | no disponible | Hugging Face |
| Alternativas de agentes de juego | no disponible | no disponible | no disponible | no disponible | no disponible |

La informacion proporcionada solo permite comparar con el modelo base Qwen/Qwen3.5-4B, del que GameDojo-4B es un finetune. No se dispone de datos de rendimiento ni de especificaciones detalladas de alternativas comparables en la misma categoria.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; debe consultarse la model card original o contactar con el autor antes de usarlo en produccion.
- Idiomas no especificados: se desconoce el soporte multilingue real, especialmente en castellano.
- Longitud de contexto no documentada: limita la planificacion de conversaciones o secuencias de juego largas.
- Riesgo de alucinacion: como modelo generativo multimodal, puede producir acciones o descripciones incorrectas sobre el estado del juego; no hay datos publicados sobre tasas de error.
- Especializacion estrecha: al ser un finetune sobre GameDojo, su rendimiento fuera de dominios de juego o computer-use puede degradarse respecto al modelo base.
- Sin resultados de benchmarks publicados: no es posible verificar cuantitativamente su rendimiento frente a alternativas.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Restricciones de uso en produccion: no documentadas; la ausencia de licencia explicita es un caveat importante.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/THUSI-Lab/GameDojo-4B
- Dataset y benchmark: https://huggingface.co/datasets/THUSI-Lab/GameDojo
- Articulo principal (arXiv): https://arxiv.org/abs/2611.30771
- Pagina del paper en Hugging Face: https://huggingface.co/papers/2611.30771
- Pagina del proyecto: https://gamedojo-benchmark.github.io/
- Repositorio GitHub: https://github.com/THUSI-Lab/GameDojo
- Articulos adicionales referenciados: https://arxiv.org/abs/2605.09965, https://arxiv.org/abs/2610.28698, https://arxiv.org/abs/2611.18397
