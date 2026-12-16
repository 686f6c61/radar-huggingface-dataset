# YuvrajSingh9886/mathy-sft-lora-k3

## Resumen

`mathy-sft-lora-k3` es un adaptador LoRA publicado por el usuario YuvrajSingh9886 sobre el modelo base `HuggingFaceTB/SmolLM2-360M-Instruct`. Su proposito declarado es el ajuste supervisado (SFT) orientado a razonamiento matematico y resolucion de problemas de tipo GSM8K, segun indican las etiquetas del repositorio (`mathy`, `gsm8k`, `sft`, `lora`, `k3`).

El modelo base, SmolLM2-360M-Instruct, es un transformer decoder-only de 360 millones de parametros desarrollado por HuggingFaceTB, pensado para ejecucion en dispositivos con recursos muy limitados. El adaptador hereda esa huella reducida y anade un ajuste especifico para tareas matematicas, con evaluacion declarada sobre el conjunto de test de GSM8K usando tres semillas y `eval-k=3`.

La relevancia de esta ficha es limitada: el repositorio no contiene documentacion tecnica detallada, no reporta resultados numericos de evaluacion y registra cero descargas y cero "likes" en el momento de la consulta. Se trata de un artefacto experimental de investigacion mas que de un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de SmolLM2-360M-Instruct) |
| Parametros totales | 360 millones (modelo base); parametros del adaptador LoRA no disponibles |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador LoRA) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA entrenado mediante SFT sobre `HuggingFaceTB/SmolLM2-360M-Instruct`. La model card indica que se conserva unicamente el estado final del entrenamiento (`final/`, sin checkpoints intermedios) y que la evaluacion se realizo sobre el split de test de GSM8K con tres semillas y `eval-k=3`. No se especifican el rango del LoRA, los modulos objetivo, la tasa de aprendizaje, el numero de pasos, el tamano del dataset ni la composicion de los datos de entrenamiento.

Los artefactos del dataset se referencian en el repositorio `YuvrajSingh9886/Mathy/sft/lora-k3/`, pero no se detalla su contenido ni su procedencia. No hay informacion sobre tecnicas de alineacion adicionales (RLHF, DPO) ni sobre innovaciones tecnicas concretas.

## Capacidades

- Generacion de texto y razonamiento matematico de tipo aritmetico elemental, orientado a problemas de GSM8K.
- Resolucion de problemas verbales de matematicas de nivel escolar (segun la etiqueta `gsm8k`).
- Capacidad de instrucciones heredada del modelo base SmolLM2-360M-Instruct.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles (idiomas no declarados).
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Prototipado academico de ajuste fino: el adaptador sirve como ejemplo reproducible de SFT con LoRA sobre un modelo pequeno para experimentos de investigacion en razonamiento matematico.
- Evaluacion comparativa de tecnicas de SFT: util para medir el efecto de un ajuste LoRA especifico frente al modelo base en GSM8K con `eval-k=3` y multiples semillas.
- Educacion y tutoria basica de aritmetica: en entornos controlados, puede generar explicaciones paso a paso de problemas verbales sencillos, aunque la fiabilidad no esta documentada.
- Generacion de datasets sinteticos de matematicas: puede emplearse como generador de borradores de soluciones para filtrar y revisar posteriormente.
- Investigacion sobre modelos de bolsillo: adecuado para estudiar el comportamiento de modelos de 360M en tareas de razonamiento cuando los recursos computacionales son minimos.
- Pruebas de integracion de adaptadores LoRA: sirve para validar pipelines de carga de adaptadores sobre SmolLM2 en frameworks como PEFT o vLLM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona que la evaluacion se realizo sobre GSM8K test con tres semillas y `eval-k=3`, pero no incluye las metricas obtenidas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; por el tamano del modelo base (360M parametros), la inferencia en fp16 requiere aproximadamente 0,7-1 GB de VRAM, y en cuantizacion de 4 bits alrededor de 0,3-0,5 GB (estimacion orientativa, no confirmada por el autor).
- GPU recomendadas: cualquier GPU consumer con al menos 2 GB de VRAM deberia ser suficiente; tambien es viable en CPU.
- Cabe en GPU consumer: si, practicamente en cualquier GPU moderna (RTX 3060, RTX 4090, etc.).
- Opciones de despliegue: el adaptador LoRA puede cargarse con PEFT sobre el modelo base; el modelo base es compatible con llama.cpp, Ollama y transformers, aunque la compatibilidad del adaptador con cada runtime no esta documentada.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| `mathy-sft-lora-k3` | 360M (base) + LoRA | No disponible | Apache 2.0 | Hugging Face (0 descargas) |
| SmolLM2-360M-Instruct | 360M | No disponible en esta ficha | Apache 2.0 | Hugging Face (modelo base) |
| Qwen2.5-0.5B-Instruct | 500M | No disponible en esta ficha | Apache 2.0 | Hugging Face |
| TinyLlama-1.1B-Chat | 1.1B | No disponible en esta ficha | Apache 2.0 | Hugging Face |

La comparativa se limita a datos de parametros y licencia; no hay datos de rendimiento publicados para `mathy-sft-lora-k3` que permitan una comparacion cuantitativa.

## Limitaciones y advertencias

- No se han publicado metricas de evaluacion; no hay evidencia cuantitativa de mejora sobre el modelo base.
- El repositorio registra cero descargas y cero "likes", lo que sugiere que no ha sido validado por la comunidad.
- Tamano del repo de 0.0 GB: conviene verificar que los pesos del adaptador estan realmente presentes antes de su uso.
- El modelo base de 360M tiene capacidad limitada para razonamiento complejo; es probable que falle en problemas matematicos de varios pasos o con numeros grandes.
- Riesgo de alucinacion elevado en un modelo de este tamano, especialmente en contextos no matematicos.
- Idiomas soportados no declarados; no se garantiza un rendimiento adecuado en castellano.
- No hay informacion sobre sesgos conocidos ni sobre el dataset de entrenamiento.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de documentacion sobre el dataset de SFT impide verificar la procedencia y las condiciones de los datos de entrenamiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/YuvrajSingh9886/mathy-sft-lora-k3
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-360M-Instruct
- Dataset referenciado: https://huggingface.co/YuvrajSingh9886/Mathy/sft/lora-k3/
