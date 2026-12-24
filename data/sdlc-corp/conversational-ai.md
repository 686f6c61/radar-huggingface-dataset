# SDLC-Corp/Conversational-AI

## Resumen
Conversational-AI es un adaptador LoRA de tipo PEFT publicado por SDLC-Corp (usuario de Hugging Face shreeyyaa) sobre el modelo base Qwen/Qwen3-4B-Instruct-2507. Se trata de un proyecto de aprendizaje y demostracion de chat multilingue en ingles, hindi y marati, entrenado con QLoRA (base cuantizada en 4 bits NF4 mas adaptadores LoRA de rango 16). No es un modelo completo: el repositorio distribuye unicamente el adaptador, que ocupa unos 126 MB y se entrega como ZIP en la release v1.0.0 de GitHub.

El proyecto incluye un dataset propio de 200 conversaciones cortas (180 de entrenamiento y 20 de validacion), scripts de entrenamiento con TRL SFTTrainer para Kaggle, una interfaz de chat en terminal y una interfaz web con Gradio. El entrenamiento se completo en una unica GPU Tesla T4 con 2 epocas y 90 pasos de optimizador, con una perdida final de 0,3545 en entrenamiento y 0,6411 en validacion.

Su relevancia es limitada: se trata de una demostracion tecnica de fine-tuning eficiente en hardware de consumo, publicada el 18 de diciembre de 2026 y sin descargas ni likes registrados. Resulta util como referencia reproducible de un pipeline QLoRA multilingue, pero no como modelo listo para produccion, tal y como advierte el propio autor.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso de la familia Qwen3, con adaptadores LoRA acoplados sobre el modelo base cuantizado |
| Parametros totales | Modelo base Qwen3-4B (4.000 millones, dato oficial del modelo base); parametros del adaptador LoRA no disponibles |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible como valor propio del adaptador; durante el entrenamiento se uso una longitud maxima de secuencia de 1024 tokens |
| Tipos de cuantizacion | QLoRA con cuantizacion 4-bit NF4 y doble cuantizacion para el entrenamiento; tipos de cuantizacion disponibles para inferencia no disponibles |
| Idiomas soportados | Ingles (en), hindi (hi) y marati (mr) |
| Licencia | No disponible en la model card ni en los metadatos de Hugging Face (el modelo base Qwen/Qwen3-4B-Instruct-2507 se declara Apache-2.0 segun su model card oficial) |
| Formato de pesos | Adaptador PEFT/LoRA en safetensors, distribuido como ZIP en GitHub Releases (unos 126 MB); sin pesos del modelo base en el repositorio |

## Arquitectura y entrenamiento
El modelo base es Qwen/Qwen3-4B-Instruct-2507, un transformer denso ya ajustado por instrucciones. Sobre el se aplico QLoRA: el modelo base se cargó en 4 bits NF4 con doble cuantizacion y calculo en fp16, y se entrenaron adaptadores LoRA en todas las capas lineales con rango 16, alpha 32 y dropout 0,05. El ajuste fino se realizo con el SFTTrainer de TRL, con 2 epocas, tasa de aprendizaje 2e-4, tamano de lote efectivo de 4 (lote 1 por dispositivo con acumulacion de gradientes 4), precision FP16 (la Tesla T4 no soporta BF16), longitud maxima de 1024 tokens y funcion de perdida restringida a los tokens del asistente (assistant_only_loss). Se guardaron checkpoints cada 15 pasos conservando los 2 ultimos. Las versiones fijadas del entorno son transformers 5.25.0, PEFT 0.22.0, TRL 1.19.0, Accelerate 1.16.0, bitsandbytes 0.50.2, datasets 5.2.0, tokenizers 0.23.3 y gradio 6.33.0.

El dataset consta de 200 conversaciones breves en formato chat messages (system, user, assistant): 70 en ingles (63 de entrenamiento y 7 de validacion), 70 en hindi (63 y 7) y 60 en marati (54 y 6). El contenido cubre saludos, conversacion cotidiana, preguntas de conocimiento general, seguimiento de instrucciones y conversaciones multiturno (40 de las 200). Todos los ejemplos emplean el mismo system prompt y evitan afirmaciones especificas de empresas. El autor declara explicitamente que los ejemplos fueron redactados por IA y no han sido revisados por hablantes nativos de hindi ni de marati. No se aplicaron tecnicas de RLHF ni DPO, ni innovaciones tecnicas adicionales sobre el modelo base.

## Capacidades
- Generacion de texto conversacional y multiturno en ingles, hindi y marati.
- Seguimiento de instrucciones y respuesta a preguntas de conocimiento general (entrenado sobre ese tipo de ejemplos).
- Saludos y conversacion cotidiana con un system prompt fijo.
- Conversaciones multiturno dentro del dominio del dataset (40 de 200 ejemplos).
- Soporte de tool calling o function calling: no disponible (no se documenta entrenamiento especifico).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas a ingles, hindi y marati, con calidad no evaluada por hablantes nativos.
- Modo de razonamiento extendido, vision, audio u otras capacidades especiales: no disponibles.

## Casos de uso
- Demostracion educativa de fine-tuning QLoRA: el repositorio incluye scripts de entrenamiento (train_qlora.py), comprobacion previa de entorno (kaggle_preflight.py) y un notebook pensado para Kaggle con una Tesla T4, lo que permite reproducir el flujo completo de un ajuste fino en 4 bits con cuantizacion NF4 y LoRA de rango 16.
- Pruebas de chat multilingue en terminal: el script inference/chat.py carga el modelo base y el adaptador entrenado para mantener conversaciones en ingles, hindi y marati, util como banco de pruebas de prompts y temperatura.
- Prototipo de interfaz web de chatbot: app/app.py usa Gradio con una interfaz de burbujas de chat, barra lateral y estilos propios, reutilizando el codigo de generacion de inference/chat.py; sirve para validar experiencias de usuario antes de invertir en un modelo de produccion.
- Evaluacion rapida de adaptadores LoRA: al ser un adaptador de unos 126 MB, permite probar distintos checkpoints (guardados cada 15 pasos) sin cargar pesos nuevos del modelo base, comparando perdida y precision de tokens.
- Base para ampliar a mas idiomas indios: el dataset de 200 conversaciones en tres idiomas puede servir como plantilla para anadir telugu, bengali u otros idiomas, manteniendo el formato messages y el mismo pipeline SFTTrainer.
- Generacion de material didactico sobre calidad de datos: el caso muestra como un dataset pequeno y redactado por IA (200 conversaciones, sin revision de hablantes nativos) produce medidas de validacion optimistas, util como ejemplo de buenas practicas de evaluacion.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Las unicas metricas publicadas corresponden al entrenamiento del adaptador:

| Metrica | Entrenamiento | Evaluacion |
|---|---|---|
| Perdida | 0,3545 | 0,6411 |
| Precision de tokens | 89,96 % | 82,46 % |

El autor advierte que el conjunto de evaluacion tiene solo 20 conversaciones, que la perdida de evaluacion es superior a la de entrenamiento y que no se ha realizado comparacion antes/despues frente al modelo base ni evaluacion humana de la calidad en hindi y marati. Estas cifras son una indicacion aproximada, no un benchmark.

## Requisitos de hardware
- Entrenamiento: completado en una unica GPU Tesla T4 (16 GB de VRAM) en Kaggle, con base en 4 bits NF4 y precision FP16; 2 epocas, 90 pasos de optimizador.
- Inferencia: no se publican estimaciones de VRAM. Como referencia del modelo base Qwen3-4B, la carga en FP16 ronda los 8 GB de VRAM y en cuantizacion 4 bits unos 2,5-3 GB, cifras no verificadas en la documentacion del proyecto.
- GPU recomendadas: la T4 es la unica documentada para entrenamiento. Para inferencia no hay recomendaciones oficiales.
- GPU de consumo: al tratarse de un modelo base de 4.000 millones de parametros con adaptador ligero, es probable que quepa en tarjetas de consumo con 8 GB o mas en cuantizacion 4 bits, aunque el autor no lo confirma.
- Opciones de despliegue: chat en terminal (inference/chat.py) e interfaz web Gradio (app/app.py). No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Formato | Licencia | Estado |
|---|---|---|---|---|---|
| SDLC-Corp/Conversational-AI | Base de 4.000 millones + adaptador LoRA (126 MB) | 1024 tokens durante entrenamiento; contexto propio no disponible | Adaptador PEFT en safetensors | No disponible | Demostracion, 0 descargas |
| Qwen/Qwen3-4B-Instruct-2507 | 4.000 millones | No disponible en esta ficha; es el modelo base | Pesos completos | Apache-2.0 segun su model card | Modelo oficial, usado como base |
| Alternativas multilingues comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

Frente a su modelo base, Conversational-AI no aporta mejoras documentadas en contexto, licencia ni rendimiento medido con benchmarks; su valor diferencial es el ajuste de estilo conversacional en hindi y marati con un dataset muy pequeno. No se dispone de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias
- Proyecto de aprendizaje y demostracion: el propio autor indica que no es un modelo de produccion ni comercial.
- Licencia no declarada: la model card y los metadatos de Hugging Face no especifican licencia para el adaptador; el modelo base se declara Apache-2.0, pero las condiciones de uso comercial del adaptador no estan claras.
- Dataset no validado: los 200 ejemplos fueron redactados por IA y no han sido revisados por hablantes nativos de hindi ni marati, por lo que la formulacion y los hechos pueden contener errores.
- Evaluacion debil: solo 20 conversaciones de validacion, perdida de evaluacion casi el doble que la de entrenamiento y ninguna comparacion antes/despues ni evaluacion humana.
- Riesgo de alucinacion: con 2 epocas sobre 180 ejemplos de entrenamiento, el ajuste puede sobreajustar estilos y no corrige las alucinaciones del modelo base.
- Contexto limitado en entrenamiento: secuencias de 1024 tokens como maximo y system prompt fijo, lo que restringe la personalizacion de instrucciones de sistema.
- Idiomas: solo ingles, hindi y marati; el espanol no esta soportado ni evaluado.
- Adopcion nula: 0 descargas y 0 likes en el momento de redactar la ficha; ausencia de pruebas de terceros.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/SDLC-Corp/Conversational-AI
- Modelo base en Hugging Face: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Codigo en GitHub: https://github.com/shreeyyaa/ConversationalAI
- Release con el adaptador (ZIP): https://github.com/shreeyyaa/ConversationalAI/releases/tag/v1.0.0
- Guia de formato del dataset: https://github.com/shreeyyaa/ConversationalAI/blob/main/data/README.md
- Imagen miniatura del modelo: https://huggingface.co/SDLC-Corp/Conversational-AI/resolve/main/docs/images/thumbnail.png
