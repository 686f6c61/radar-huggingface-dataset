# yujl24/SAGE-4B

## Resumen

SAGE-4B es un checkpoint multimodal de tipo image-text-to-text desarrollado por Yuji Wang, Jilin Yu, Xiaoyu Wang y colaboradores (con Yansong Tang como autor de correspondencia), presentado en la AAAI-27 Main Technical Track bajo el título "Skill-Routed Agentic Delegation for Tool-Integrated Visual Reasoning". Se trata de un fine-tuning del modelo base Qwen/Qwen3.5-4B (revision 851bf6e8) que actúa como orquestador: en lugar de responder directamente a preguntas visuales, planifica la inspección, selecciona una skill concreta y delega las imágenes relevantes a un subagente con acceso a herramientas, para luego integrar las observaciones devueltas y decidir el siguiente paso o la respuesta final.

El modelo resuelve el problema del razonamiento visual de múltiples pasos donde un único forward pass no basta: tareas como leer texto rotado en una imagen, ampliar regiones concretas o combinar evidencia de varios recortes. SAGE-4B aprende ese bucle de delegación mediante un fine-tuning LoRA (rank 64, alpha 128) fusionado en 248 proyecciones del backbone lingüístico en BF16, entrenado sobre 8.121 trayectorias del dataset SAGE-SFT-8K.

Con 4.659.865.088 parámetros totales y un repositorio de 9,6 GB en safetensors BF16, es relevante ahora porque propone un patrón de agente visual orquestador de tamaño medio (4B) que puede servirse con SGLang como endpoint compatible con OpenAI y conectarse a un subagente Qwen3.5 congelado y a un verificador, separando planificación, ejecución con herramientas y validación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) derivado de Qwen3.5-4B; orquestador con bucle de delegación a subagente |
| Parametros totales | 4.659.865.088 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repositorio publica pesos BF16; el adapter LoRA se distribuye en safetensors) |
| Idiomas soportados | no disponible |
| Licencia | sage-research-use (solo investigación); el modelo base Qwen se distribuye bajo Apache 2.0 |
| Formato de pesos | safetensors (BF16), mas directorio `adapter/` con pesos LoRA PEFT |

## Arquitectura y entrenamiento

SAGE-4B parte de Qwen/Qwen3.5-4B y conserva su pila multimodal (procesador visual, tokenizador y chat template incluidos en el repositorio). Sobre ese backbone se aplica un fine-tuning PEFT LoRA con rank 64 y alpha 128, fusionado en BF16 en 248 proyecciones del backbone lingüístico. El repositorio incluye tanto el checkpoint fusionado completo como el adapter original en `adapter/`, lo que permite reproducir la inferencia en modo adapter o reanudar el entrenamiento con `is_trainable=True`.

El entrenamiento se realizó sobre SAGE-SFT-8K, un conjunto de 8.121 trayectorias que enseñan al modelo el patrón de delegación: elegir una skill (por ejemplo, `region_crop_read`), enviar las imágenes pertinentes a un subagente con herramientas, recibir las observaciones y planificar el siguiente paso o emitir la respuesta. La innovación técnica destacable no es la arquitectura en sí, sino el esquema de enrutado por skills y la separación orquestador/subagente/verificador, que permite conectar el modelo a un subagente Qwen3.5 congelado mediante un endpoint compatible con OpenAI servido con SGLang. No se detallan en la información disponible el número de tokens de entrenamiento, la composición completa del dataset ni si hubo RLHF o DPO.

## Capacidades

- Razonamiento visual de múltiples pasos mediante planificación y delegación a un subagente con herramientas.
- Selección de skills de inspección (por ejemplo, recorte y lectura de regiones) y envío de imágenes concretas al subagente.
- Integración de observaciones devueltas por el subagente para decidir el siguiente paso o la respuesta final.
- Respuesta visual directa a preguntas sencillas (visual question answering) sin delegación, como el ejemplo del cuadrado azul.
- Modo thinking configurable: el chat template admite `enable_thinking=True/False`.
- Soporte de tool calling y flujo agéntico multi-paso a través del bucle orquestador-subagente-verificador.
- Servido como endpoint compatible con OpenAI mediante SGLang para conectarlo a subagentes y verificadores externos.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Inspección documental con ampliación de regiones: el orquestador detecta que la respuesta exige leer texto pequeño o rotado, selecciona la skill `region_crop_read`, delega el recorte al subagente y responde con el contenido leído. Adecuado porque el bucle permite varios recortes sucesivos hasta obtener evidencia suficiente.
- Verificación de detalles en imágenes de producto o catálogo: comprobar colores, etiquetas o serigrafías enviando recortes ampliados al subagente y contrastando la observación devuelta antes de emitir la ficha final.
- Asistencia en tareas de accesibilidad: describir escenas o leer carteles y letreros en imágenes para usuarios con discapacidad visual, apoyándose en la delegación cuando el texto es demasiado pequeño para una lectura directa.
- Automatización de control de calidad visual en pipelines: integrar el endpoint SGLang en un flujo que reciba imágenes de inspección, delegue recortes a un subagente y devuelva observaciones estructuradas para su registro.
- Investigación en agentes multimodales: usar el checkpoint como orquestador de referencia para experimentar con enrutado de skills, composición de subagentes y verificación de respuestas, gracias a la publicación del adapter y del dataset SAGE-SFT-8K.
- Evaluación de razonamiento visual multi-paso: construir bancos de pruebas donde se compare la respuesta directa con la respuesta obtenida tras delegación, aprovechando el modo thinking configurable y el chat template incluido.
- Prototipado de asistentes que combinan visión y herramientas: conectar SAGE-4B a un subagente Qwen3.5 congelado y a un verificador para tareas donde la respuesta requiere consultar varias regiones de la misma imagen.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a la sección de resultados del repositorio de código (https://github.com/VoyageWang/SAGE#paper-results) y al paper arXiv:2612.11154, pero no se incluyen cifras en el material proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 9,3 GB solo para pesos (4.659.865.088 parámetros × 2 bytes), más overhead de activaciones, caché KV y procesador visual; en la práctica, reserve al menos 12-16 GB.
- VRAM estimada con cuantización de 8 bits: en torno a 5 GB de pesos, más overhead; con 4 bits, en torno a 2,5-3 GB de pesos, más overhead. No se publican archivos GGUF ni cuantizaciones oficiales.
- GPU recomendadas: A100 40/80 GB, H100 o L40S para servir con holgura y concurrencia; RTX 4090 (24 GB) suficiente para inferencia BF16 en un solo usuario.
- Cabe en GPU de consumo: sí, en RTX 4090/3090 (24 GB) en BF16 y en tarjetas de 16 GB con cuantización; en 12 GB requeriría cuantización agresiva no publicada oficialmente.
- Opciones de despliegue: Transformers (`AutoModelForImageTextToText` + `AutoProcessor`), SGLang (`python -m sglang.launch_server --model-path yujl24/SAGE-4B --port 8006`), PEFT para el adapter. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada. El flujo completo añade la latencia del subagente y del verificador a la del orquestador.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SAGE-4B | 4,66 B | no disponible | Orquestador multimodal con delegación por skills | sage-research-use (solo investigación) | Hugging Face, safetensors BF16 + adapter |
| Qwen/Qwen3.5-4B | 4 B (aprox.) | no disponible | Multimodal base, sin bucle de delegación | Apache 2.0 | Hugging Face |
| SAGE-9B | no disponible | no disponible | Misma familia SAGE, mayor tamaño | sage-research-use (según repositorio) | Hugging Face |

La comparación con alternativas de la misma categoría (orquestadores multimodales con tool calling) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Licencia `sage-research-use`: la contribución de fine-tuning se libera solo para investigación; el uso comercial requiere revisar los términos en LICENSE.md. El modelo base Qwen sí es Apache 2.0, pero la licencia del derivado es restrictiva.
- El modelo está diseñado como orquestador: su rendimiento real depende de un subagente Qwen3.5 congelado y de un verificador externos, que no se incluyen en el repositorio.
- Riesgo de alucinación en las observaciones integradas: si el subagente devuelve información errónea o incompleta, el orquestador puede propagar el error en la respuesta final.
- Idiomas soportados no documentados; no se garantiza un comportamiento multilingüe homogéneo.
- Longitud de contexto no disponible; no se puede planificar el coste de conversaciones o documentos largos sin medirla empíricamente.
- No se publican cuantizaciones oficiales (GGUF, AWQ, GPTQ) ni resultados de benchmarks; el despliegue en hardware limitado exige cuantizar por cuenta propia y validar la degradación.
- Trazabilidad limitada: 42 descargas y 0 likes en el momento de la consulta, con un único checkpoint publicado; conviene verificar el hash SHA-256 del adapter (`5dd3d6ee7f65b70f4495f804854311b6afe0f96c7a6537815380d967d54b5bdb`) antes de usarlo en producción.
- El ejemplo de la model card usa `enable_thinking=False`; el modo thinking puede alterar la latencia y el formato de salida, por lo que debe probarse en cada pipeline.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yujl24/SAGE-4B
- Paper arXiv: https://arxiv.org/abs/2612.11154
- HF Papers: https://huggingface.co/papers/2612.11154
- Código: https://github.com/VoyageWang/SAGE
- Resultados de benchmarks: https://github.com/VoyageWang/SAGE#paper-results
- Quick start del flujo de delegación: https://github.com/VoyageWang/SAGE#quick-start
- Explicación del funcionamiento de la delegación: https://github.com/VoyageWang/SAGE#how-delegation-works
- Modelo SAGE-9B: https://huggingface.co/yujl24/SAGE-9B
- Dataset de entrenamiento: https://huggingface.co/datasets/yujl24/SAGE-SFT-8K
- Modelo base Qwen3.5-4B (revision 851bf6e8): https://huggingface.co/Qwen/Qwen3.5-4B/tree/851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a
- Términos de licencia: https://huggingface.co/yujl24/SAGE-4B/blob/main/LICENSE.md
- Licencia Qwen: https://huggingface.co/yujl24/SAGE-4B/blob/main/LICENSE-Qwen
- Página del autor: https://voyagewang.github.io/
