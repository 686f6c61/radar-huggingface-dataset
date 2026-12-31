# reaperdoesntknow/SMOLM2Prover

## Resumen
SMOLM2Prover es un modelo de lenguaje de 361,8 millones de parametros especializado en razonamiento matematico, generacion de demostraciones y cadena de pensamiento (chain-of-thought). Lo desarrolla el usuario reaperdoesntknow como parte del portafolio de Convergent Intelligence LLC, y parte del modelo base prithivMLmods/SmolLM2-CoT-360M, a su vez derivado de la familia SmolLM2 de Hugging Face.

El modelo resuelve el problema de disponer de un generador de pruebas y explicaciones paso a paso en un tamano muy reducido, apto para ejecutarse en hardware modesto. Se ha afinado mediante varias rondas de supervised fine-tuning con la libreria TRL sobre el dataset AI-MO/NuminaMath-1.5 y aproximadamente un millon de tokens adicionales de datos de razonamiento con formato personalizado.

Su relevancia actual radica en que combina licencia Apache 2.0, un peso de solo 1,4 GB en el repositorio y soporte nativo de transformers y text-generation-inference, lo que facilita integrarlo como componente de "pensamiento" en aplicaciones educativas o en pipelines de verificacion matematica sin requerir GPU de gama alta.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only tipo Llama (etiqueta `llama` en el Hub) |
| Parametros totales | 361.821.120 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (la model card solo menciona bfloat16 y float16 para inferencia) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
El modelo es un transformer causal de tipo Llama con 361,8 millones de parametros, heredado directamente de prithivMLmods/SmolLM2-CoT-360M. No se documentan innovaciones arquitectonicas propias; el trabajo del autor se centra en el ajuste fino. La model card no detalla el numero de capas, dimensiones de atencion ni la ventana de contexto efectiva.

El entrenamiento consistio en varias rondas iterativas de supervised fine-tuning (SFT) usando SFTTrainer de TRL 0.22.2 sobre el dataset AI-MO/NuminaMath-1.5, complementado con aproximadamente un millon de tokens adicionales de datos de razonamiento con una estructura de prompt disenada para inducir respuestas paso a paso. Las versiones de referencia empleadas fueron transformers 4.56.0, PyTorch 2.8.0+cu126, datasets 4.0.0 y tokenizers 0.22.0. No se menciona el uso de RLHF, DPO ni decodificacion especulativa.

## Capacidades
- Generacion de texto conversacional en ingles con formato de chat (se recomienda aplicar `apply_chat_template`).
- Generacion de demostraciones matematicas paso a paso y explicaciones de tipo chain-of-thought.
- Razonamiento logico y resolucion de problemas de matematicas superiores, con enfasis en calculo y logica segun las etiquetas del modelo.
- Seguimiento de instrucciones complejas gracias al ajuste SFT con prompt estructurado.
- Generacion de contenido que requiere consistencia logica.
- Uso como componente de "pensamiento" dentro de aplicaciones que necesitan razonamiento profundo.
- No se documenta soporte de tool calling, function calling, capacidades de agente, vision, audio ni modo thinking explicito con etiquetas think.

## Casos de uso
- Herramienta educativa de matematicas superiores: el modelo puede recibir un enunciado y devolver una demostracion paso a paso, util en plataformas de aprendizaje que necesitan explicaciones detalladas en lugar de solo la respuesta final.
- Generacion automatizada de demostraciones para revision humana: en un flujo de trabajo academico o de docencia, el modelo produce borradores de pruebas que un experto valida antes de su publicacion.
- Asistente de resolucion de problemas en linea de comandos o notebooks: con solo 361,8 millones de parametros puede ejecutarse en portatiles y ofrecer ayuda interactiva en sesiones de estudio.
- Componente de razonamiento en pipelines de agentes pequenos: al ser ligero y soportar text-generation-inference, puede actuar como submodulo que descompone problemas antes de delegar en otro modelo.
- Filtrado y enriquecimiento de datasets matematicos: puede anotar problemas con cadenas de razonamiento para construir nuevos conjuntos de entrenamiento.
- Chatbot de soporte con enfasis en consistencia logica: su capacidad conversacional heredada permite atender consultas generales, siempre que el dominio no exija precision critica sin supervision.
- Generacion de material didactico: redaccion de ejercicios resueltos y explicaciones de conceptos de calculo y logica para plataformas de contenido.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: aproximadamente 0,7 GB en float16/bfloat16 para los pesos (361,8 millones de parametros), mas overhead de activaciones y cache KV; por debajo de 1,5 GB en configuraciones tipicas.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es sobrada; tambien funciona en CPU.
- Cabe en GPU consumer: si, incluidas GPUs de 4 GB o menos y aceleradores integrados.
- Opciones de despliegue: transformers (pipeline y AutoModelForCausalLM), text-generation-inference (etiqueta `text-generation-inference` en el Hub), endpoints compatibles; no se menciona soporte explicito de GGUF, llama.cpp, Ollama ni vLLM.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|
| SMOLM2Prover | 361,8 M | no disponible | Pruebas matematicas y CoT | Apache 2.0 |
| prithivMLmods/SmolLM2-CoT-360M (base) | 360 M aprox. | no disponible | CoT general | no disponible en la informacion |
| SmolLM2-360M instruct (familia original) | 360 M aprox. | no disponible | Conversacional general | Apache 2.0 (familia SmolLM2) |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias
- Precision matematica: el propio autor advierte de que el modelo puede cometer errores o alucinar pasos incorrectos en demostraciones complejas; toda salida critica debe verificarse por un experto humano.
- Rendimiento dependiente del dominio: la fiabilidad es mayor en problemas parecidos a los datos de entrenamiento (NuminaMath-1.5); en dominios novedosos o esotericos debe evaluarse con cautela.
- Sesgos heredados: el modelo arrastra los sesgos del modelo base SmolLM2-CoT-360M y de los datasets de entrenamiento.
- Idioma: solo se declara soporte de ingles; el rendimiento en castellano no esta garantizado.
- Contexto: no se documenta la longitud maxima de contexto, lo que dificulta planificar tareas con entradas largas.
- Licencia: Apache 2.0 permite uso comercial, pero no exime de la responsabilidad sobre las salidas generadas.
- Caveat de produccion: al ser un modelo de 361,8 millones de parametros, su capacidad de razonamiento esta acotada; no debe usarse como unica fuente en contextos de alta criticidad.

## Enlaces
- Hugging Face: https://huggingface.co/reaperdoesntknow/SMOLM2Prover
- Modelo base: https://huggingface.co/prithivMLmods/SmolLM2-CoT-360M
- Dataset: https://huggingface.co/datasets/AI-MO/NuminaMath-1.5
- Libreria TRL: https://github.com/huggingface/trl
- Portafolio del autor: https://huggingface.co/reaperdoesntknow
