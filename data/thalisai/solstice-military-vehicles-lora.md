# ThalisAI/solstice-military-vehicles-lora

## Resumen

Solstice Military Vehicles LoRA es un adaptador de bajo rango (LoRA) para generacion de imagen texto-a-imagen, publicado por ThalisAI, que especializa el modelo base Solstice 62M en la representacion de vehiculos militares en estilo pixel art de 32x32. El adaptador se activa mediante el prefijo "military vehicle" en el prompt y cubre tanques, camiones, jeeps, semiorugas, artilleria, aviones, helicopteros, barcos, submarinos y embarcaciones de epoca de las guerras mundiales hasta la actualidad.

El modelo base tiene 62 millones de parametros y el adaptador es de rango 8, lo que lo hace muy ligero y apto para ejecucion en hardware modesto. Es relevante porque ejemplifica una tendencia de especializacion mediante adaptadores sobre modelos generativos pequenos: permite obtener una estetica coherente y detallada sin reentrenar el modelo completo, y puede permanecer cargado sin afectar a prompts que no incluyan el disparador.

La version actual es d62-1224, reentrenada el 30 de diciembre de 2026, compatible con los codificadores de texto Prism 60M, Prism 140M y T5Gemma 2B, y distribuida bajo licencia Apache 2.0 con pesos en formato safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango, rango 8) sobre difusion texto-a-imagen Solstice 62M |
| Parametros totales | Modelo base: 62M; adaptador: no disponible de forma explicita (rango 8) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible; pesos en fp32 y bf16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (fp32 y bf16) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 8 en fp32 sobre el modelo base Solstice 62M (release d62-1224, version 1.0, variante Regular), con variante adicional en bf16. Es compatible con los codificadores de texto Prism 60M, Prism 140M y T5Gemma 2B, y el autor indica que ha sido entrenado con los tres. Tambien funciona sobre las variantes Turbo, donde el efecto puede ser mas intenso y conviene reducir la fuerza del LoRA.

Los datos de entrenamiento proceden del dataset ThalisAI/solstice-military-vehicles-lora-dataset: mas de mil sprites de un solo vehiculo generados con Krea 2 y el LoRA de pixel art del mismo autor a partir de prompts escritos, releidos como imagenes de 32x32, revisados visualmente y etiquetados manualmente. Los sprites señalados por una comprobacion de calidad automatica como recortados por el borde se regeneraron con prompts ajustados para mantener el vehiculo dentro del marco. Una pequena proporcion de prompts se reservo para validacion. El proceso de entrenamiento concreto (epocas, tasa de aprendizaje, si hubo RLHF o DPO) no esta disponible en la informacion proporcionada.

## Capacidades

- Generacion de sprites pixel art de 32x32 de vehiculos militares: tanques, camiones, jeeps, semiorugas, artilleria, aviones de hélice, helicopteros, portaaviones, submarinos y embarcaciones.
- Control mediante prompt del sujeto, colores, marcas y pose, con vistas lateral, frontal y tres cuartos (no se incluyeron vistas cenitales).
- Activacion condicionada por el prefijo "military vehicle": los prompts sin el disparador quedan practicamente inalterados, por lo que el LoRA puede permanecer cargado junto a otros sprites.
- Ajuste fino de la intensidad de estilo (0,75 a 1,0 para el efecto completo; 0,5 produce un cambio menor).
- Integracion con el nodo LoRA de ComfyUI (Pixel Art Nodes) y con el script `generate.py` del modelo base.
- Sin capacidades de texto, codigo, tool calling, agentes ni vision en el sentido de comprension de imagenes.
- Modo "thinking" y razonamiento multi-paso: no disponibles.

## Casos de uso

- Generacion de assets para videojuegos de estrategia o accion: el LoRA produce sprites coherentes de tanques, camiones y artilleria en 32x32 con contorno limpio y sombreado oscuro, listos para integrar en hojas de sprites.
- Prototipado rapido de juegos indie: permite iterar sobre variaciones de vehiculos (colores, marcas, orientacion) con el mismo estilo sin artistas dedicados.
- Documentacion visual de proyectos de historia militar: generate ilustraciones estilizadas de vehiculos de epoca con prompts descriptivos.
- Creacion de contenido para narrativa belica o educativa: ilustraciones de epoca de las guerras mundiales con marcas y rondeos especificados en el prompt.
- Composicion de escenas retro con activacion selectiva: el LoRA permanece cargado mientras se generan otros sprites (manzanas, espadas, gatos) sin contaminar sus resultados.
- Experimentacion en investigacion de adaptadores: caso de estudio de LoRA de rango 8 sobre modelo de 62M con datos sinteticos revisados manualmente y control de activacion por disparador.
- Generacion en entornos de recursos limitados: el tamano reducido del modelo base y del adaptador permite ejecucion local en GPU de consumo o incluso en CPU (rendimiento estimado no disponible).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; un modelo base de 62M en fp32 y un LoRA de rango 8 ocupan una huella muy reducida, apta para GPU de consumo.
- GPU recomendadas: cualquier GPU moderna de consumo (por ejemplo, RTX 3060 o superior), ademas de hardware integrado o CPU para inferencia lenta.
- Cabe en GPU de consumo: si; el modelo base y el adaptador son extremadamente ligeros. El codificador de texto T5Gemma 2B (1.0) anade unos gigabytes de huella, pero Prism 60M es mucho mas pequeno.
- Opciones de despliegue: scripts `generate.py` del repositorio base, ComfyUI con Pixel Art Nodes; otras opciones (vLLM, llama.cpp, Ollama, TGI) no disponibles para modelos de difusion texto-a-imagen.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible: no se dispone de datos de modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Riesgo de alucinacion visual moderado: las marcas blancas (estrellas, cruces) pueden aparecer como trazos o manchas poco definidas, y los rondeos de aviones pequenos como unos pocos pixeles de color.
- En fuerza 1,0 los submarinos tienden a volverse largos y planos; se recomienda bajar a 0,75 para conservar mas fidelidad al prompt.
- No se entrenaron vistas cenitales; los prompts que las soliciten pueden dar resultados inconsistentes.
- El efecto puede ser mas intenso en las variantes Turbo del modelo base; se recomienda reducir la fuerza del LoRA en ese caso.
- Los sprites de entrenamiento se generaron con Krea 2, por lo que pueden heredar sesgos de ese generador en la representacion de vehiculos y epocas.
- El modelo no tiene capacidad de comprension textual ni multilingue; los idiomas soportados no estan determinados mas alla del prompt en ingles de la documentacion.
- Licencia Apache 2.0 permite uso comercial, pero la documentacion no especifica restricciones adicionales para los datos de entrenamiento derivados de Krea 2.
- El contenido militar puede requerir revision editorial segun el contexto de uso.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ThalisAI/solstice-military-vehicles-lora
- Modelo base: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Dataset de entrenamiento: https://huggingface.co/datasets/ThalisAI/solstice-military-vehicles-lora-dataset
- Codificador de texto Prism 60M (Vinculado): https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- LoRA de pixel art para Krea 2: https://huggingface.co/ThalisAI/Krea-2-Pixel-Art-LoRAs
- Pixel Art Nodes para ComfyUI: https://github.com/thalismind/comfyui-pixel-art-nodes
- Perfil del autor (GitHub): https://github.com/thalismind
- Listado de LoRAs para Solstice 62M: https://huggingface.co/models?other=base_model:adapter:ThalisAI/solstice-62m-pixel-art
- Licencia: https://huggingface.co/ThalisAI/solstice-military-vehicles-lora/blob/main/LICENSE
