# wbbing/RJA-R1-Distill-Qwen-1.5B

## Resumen

RJA-R1-Distill-Qwen-1.5B es un ajuste fino del modelo de razonamiento DeepSeek-R1-Distill-Qwen-1.5B, publicado por el usuario wbbing como parte del proyecto RJA (por las siglas de su articulo de investigacion, presentado en ICLR 2027). La propuesta central es un cambio de enfoque en la alineacion de seguridad: en vez de entrenar al modelo para rechazar peticiones, se le ensena a discernir antes de actuar, es decir, a evaluar si una peticion es danina o inofensiva antes de responder.

El entrenamiento se realiza mediante aprendizaje por refuerzo sobre dos conjuntos de datos emparejados de 1.000 y 882 muestras, construidos a partir del corpus STAR-41K, con el objetivo de reducir el fenomeno de sobre-rechazo (over-refusal) sin sacrificar la seguridad. El modelo resultante mantiene la arquitectura Qwen2 del modelo base con 1.777 millones de parametros, por lo que es ligero y desplegable en hardware de consumo.

Su relevancia actual radica en que aborda un problema muy practico en produccion: los modelos alineados con RLHF tienden a rechazar peticiones legitimas por precaucion excesiva, lo que degrada la experiencia de usuario. RJA propone una alternativa de entrenamiento que preserva utilidad y seguridad simultaneamente, y lo hace con licencia MIT, lo que facilita su adopcion comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen2 (modelo base DeepSeek-R1-Distill-Qwen-1.5B, derivado de Qwen2.5) |
| Parametros totales | 1.777.088.000 (aprox. 1,78B) |
| Parametros activos | No aplica (arquitectura densa, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la model card; compatible con cuantizaciones derivadas de safetensors (GGUF no publicado por el autor) |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT (siguiendo el modelo base; Qwen2.5 subyacente en Apache 2.0) |
| Formato de pesos | Safetensors (3,6 GB en el repositorio) |

## Arquitectura y entrenamiento

El modelo parte de DeepSeek-R1-Distill-Qwen-1.5B, un transformer Qwen2 de 1,78B parametros obtenido por destilacion de DeepSeek-R1 sobre Qwen2.5, con capacidad de razonamiento explicito encadenado mediante etiquetas think. El ajuste RJA se aplica sobre este base mediante refuerzo (reinforcement learning) usando dos datasets emparejados: RJA-star-harmful-1k (1.000 peticiones daninas de STAR-41K, 125 por categoria de riesgo) y RJA-star-benign-1k (882 contrapartidas benignas de esas mismas peticiones), junto con el control RJA-star-harmful-1k-unpaired para evaluar la influencia de la correspondencia entre pares.

La innovacion tecnica del metodo es ensenar al modelo a emitir un juicio de seguridad antes de generar la respuesta, de modo que discriminina entre peticiones daninas y benignas en lugar de aplicar una politica de rechazo uniforme. El articulo se titula "Safety Is Discernment, Not Refusal: Teaching Large Reasoning Models to Judge Before They Act" y se asocia a la decimoquinta edicion de ICLR (2027). No se detallan en la informacion disponible el numero total de tokens de entrenamiento ni la composicion completa del dataset mas alla de los recuentos indicados.

## Capacidades

- Generacion de texto conversacional en ingles con cadena de razonamiento explicita (etiquetas think).
- Razonamiento paso a paso y resolucion de problemas multi-paso.
- Discriminacion de seguridad: distingue entre peticiones daninas y benignas antes de responder.
- Reduccion del sobre-rechazo (over-refusal) en peticiones legitimas.
- Generacion de codigo, matematicas y tareas de logica (heredadas del modelo base destilado).
- Soporte de inferencia con pipeline text-generation de transformers y endpoints compatibles con text-generation-inference.
- No hay evidencia de soporte de tool calling, function calling, agentes, vision ni audio en la informacion proporcionada.
- Capacidad multilingue limitada al ingles segun la metadata del modelo.

## Casos de uso

- Moderacion de contenido con matiz: desplegar el modelo como primera capa de filtrado donde debe identificar peticiones daninas reales frente a consultas validas sobre temas sensibles (medicina, seguridad industrial, derecho), reduciendo falsos positivos que frustran al usuario.
- Sistemas conversacionales de atencion al cliente que tocan temas regulados: el modelo puede seguir atendiendo consultas legitimas y rechazar solo intentos de abuso, algo apropiado para dominios con legislacion estricta donde el sobre-rechazo genera reclamaciones.
- Investigacion en alineacion de IA: usar RJA-R1-Distill-Qwen-1.5B como baseline de 1,78B para reproducir y comparar el metodo RJA con otros enfoques de seguridad (RLHF, DPO, refusals quirurgicos) con presupuesto de computo moderado.
- Construccion de datos sinteticos de entrenamiento de seguridad: generar pares benigno/danino con etiquetas de juicio razonadas que alimenten modelos mas grandes o tecnicas de destilacion.
- Despliegue en entornos con recursos limitados (edge, portatil, servidor unico): con 1,78B de parametros en cuantizacion de 4 bits el modelo cabe en GPU de consumo, lo que permite ejecutar un razonador con politica de seguridad en hardware modesto.
- Evaluacion academica de benchmarks de safety: comparar metricas de utilidad y seguridad sobre STAR-41K y datasets derivados sin depender de modelos cerrados ni de infraestructura de gran escala.
- Chats internos de soporte tecnico con politicas de uso: el modelo puede distinguir peticiones prohibidas (exfiltracion de datos, acciones maliciosas) de solicitudes de soporte normales sin bloquear estas ultimas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a la evaluacion completa en el repositorio de GitHub del proyecto (https://github.com/JunyiShu/RJA), donde se indica que las pruebas se realizaron con temperatura 0,6, top-p 0,95, top-k deshabilitado y penalizacion de repeticion 1,2, sin system prompt.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 3,6 GB en precision completa (fp16/bf16) segun el tamano del repositorio; entorno a 1-1,5 GB en cuantizacion de 4 bits (estimacion habitual para 1,78B de parametros; no confirmada en la model card).
- GPU recomendadas: RTX 3060 12 GB, RTX 4070, RTX 4090, A100, H100; el modelo es pequeno para aceleradores de centro de datos y suele quedar sobredimensionado.
- Cabe en GPU de consumo: si, en cualquier GPU con 4 GB o mas en fp16/bf16 y en GPU con 2 GB o mas con cuantizacion de 4 bits. Tambien en CPU con cuantizacion.
- Opciones de despliegue: transformers (library_name declarado), text-generation-inference (endpoints_compatible), vLLM y llama.cpp/Ollama si se generan o consiguen pesos GGUF (no publicados por el autor).
- Latencia y throughput estimados: no disponible. La generacion sera algo mas lenta que un modelo 1,5B sin razonamiento due a los tokens intermedios de etiquetas think, aunque no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Foco | Licencia |
|---|---|---|---|---|
| RJA-R1-Distill-Qwen-1.5B (este modelo) | 1,78B | No disponible | Seguridad por discernimiento + razonamiento | MIT |
| DeepSeek-R1-Distill-Qwen-1.5B (base) | 1,78B | No disponible | Razonamiento general | MIT |
| RJA-Qwen3-1.7B | 1,7B | No disponible | RJA sobre Qwen3-1.7B | No disponible en la informacion dada |
| Qwen2.5-1.5B-Instruct | 1,54B | 32.768 tokens (dato de Qwen2.5, no confirmado aqui) | Instrucciones generales | Apache 2.0 |

Nota: los datos de contexto y rendimiento comparativo no se detallan en la informacion proporcionada; el articulo RJA afirma evaluar sobre STAR-41K con controles emparejados, pero los numeros concretos no aparecen en la model card.

## Limitaciones y advertencias

- Sesgos: el modelo se entrena exclusivamente en ingles y sobre STAR-41K; puede heredar sesgos del corpus y del modelo base Qwen2.5.
- Riesgo de alucinacion: como todo LLM de 1,78B, presenta riesgo de alucinar, especialmente sobre temas legales o medicos; la cadena de razonamiento no garantiza veracidad.
- Limitaciones de contexto: la longitud de contexto no se especifica en la model card; conviene asumir la del modelo base (Qwen2.5) y validarla antes de produccion.
- Limitaciones de idioma: solo ingles segun la metadata; el rendimiento en castellano no esta evaluado y puede ser bajo.
- Restricciones de licencia: MIT, pero el modelo base DeepSeek-R1-Distill-Qwen-1.5B deriva de Qwen2.5 (Apache 2.0); respetar las condiciones de ambos.
- Configuracion de generacion: `generation_config.json` no define parametros de muestreo; hay que pasar temperatura, top-p y penalizacion de repeticion explicitamente.
- Fecha y estado: el modelo se publico el 18 de diciembre de 2026 y tiene 60 descargas y 0 likes a fecha de la consulta, lo que sugiere poca validacion comunitaria.
- Seguridad: la propia naturaleza del modelo (reducir rechazos) implica un equilibrio entre utilidad y seguridad; conviene combinarlo con filtros adicionales en produccion para casos criticos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wbbing/RJA-R1-Distill-Qwen-1.5B
- Articulo (ICLR 2027): https://arxiv.org/abs/2612.38635
- Repositorio de codigo: https://github.com/JunyiShu/RJA
- Coleccion RJA (datos y modelos): https://huggingface.co/collections/wbbing/rja-6b2547937a379791698f67b9
- Dataset RJA-star-harmful-1k: https://huggingface.co/datasets/wbbing/RJA-star-harmful-1k
- Dataset RJA-star-benign-1k: https://huggingface.co/datasets/wbbing/RJA-star-benign-1k
- Dataset RJA-star-harmful-1k-unpaired: https://huggingface.co/datasets/wbbing/RJA-star-harmful-1k-unpaired
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B
- Modelo hermano RJA-R1-Distill-Qwen-7B: https://huggingface.co/wbbing/RJA-R1-Distill-Qwen-7B
- Modelo hermano Llama-RJA-R1-Distill-8B: https://huggingface.co/wbbing/Llama-RJA-R1-Distill-8B
- Modelo hermano RJA-Qwen3-1.7B: https://huggingface.co/wbbing/RJA-Qwen3-1.7B
- Modelo hermano RJA-Qwen3-4B: https://huggingface.co/wbbing/RJA-Qwen3-4B
