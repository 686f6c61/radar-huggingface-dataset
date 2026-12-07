# unl-reset/tofu-ihl-20ep-llama2-7b-forget01-vila-lr5e-05-s42

## Resumen

El modelo `unl-reset/tofu-ihl-20ep-llama2-7b-forget01-vila-lr5e-05-s42` es un derivado de Llama 2 de 7B publicado por el grupo de investigacion `unl-reset`. Se trata de un modelo al que se le ha aplicado un proceso de *unlearning* (desaprendizaje) sobre el conjunto de datos TOFU (Task of Fictitious Unlearning), una tarea de referencia disenada para evaluar hasta que punto un modelo puede olvidar informacion concreta sin degradar sus capacidades generales.

El nombre del repositorio codifica la configuracion experimental: 20 epocas de entrenamiento, el split `forget01` de TOFU, el metodo `vila` (un algoritmo de unlearning), un learning rate de 5e-05 y la semilla 42. No se trata de un modelo de proposito general, sino de un artefacto de investigacion reproducible para estudiar las propiedades y los limites del unlearning en modelos de lenguaje.

La relevancia de este tipo de modelos radica en el cumplimiento normativo (derecho al olvido, RGPD) y en la investigacion sobre privacidad y seguridad en IA. Su utilidad practica esta acotada al contexto academico de evaluacion de metodos de desaprendizaje, no al despliegue en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Llama 2) |
| Parametros totales | 6.738.415.616 (aproximadamente 6,74 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Llama 2: 4096 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (heredados de Llama 2: principalmente ingles) |
| Licencia | llama2 (Llama 2 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 2 7B: un transformer decoder-only con atencion multi-cabeza, normalizacion RMSNorm, activacion SwiGLU y embeddings rotatorios (RoPE). El modelo parte de los pesos preentrenados de Llama 2 y se somete a un proceso de *unlearning* supervisado sobre el split `forget01` del dataset TOFU.

TOFU es un benchmark de unlearning construido con 200 autores ficticios, cada uno con 20 pares pregunta-respuesta, dividido en splits de *forget* (autores que el modelo debe olvidar) y *retain* (autores que debe conservar). El metodo `vila` hace referencia a la tecnica de desaprendizaje aplicada, aunque la model card no detalla su formulacion interna. Los hiperparametros conocidos son 20 epocas, learning rate 5e-05 y semilla 42. No hay informacion en la model card sobre volumen de datos de ajuste, uso de RLHF/DPO ni innovaciones tecnicas adicionales.

## Capacidades

- Generacion de texto en el estilo de Llama 2 7B, con las capacidades generales heredadas del modelo base.
- Razonamiento basico y respuesta a preguntas, condicionadas por el proceso de unlearning aplicado.
- Capacidad teorica de *olvidar* informacion asociada al split `forget01` de TOFU, que es el objeto del experimento.
- Soporte de tool calling / function calling: no disponible (no documentado).
- Soporte de agentes y razonamiento multi-paso: no disponible (no documentado).
- Capacidades multilingues: no disponibles (no documentadas; Llama 2 esta centrado en ingles).
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Investigacion en unlearning: servir como punto de comparacion reproducible (semilla 42, lr 5e-05, 20 epocas) para evaluar la eficacia del metodo `vila` sobre TOFU frente a otros metodos y configuraciones.
- Evaluacion de privacidad y cumplimiento: analizar si el modelo ha eliminado efectivamente la informacion del split `forget01` y medir la fuga residual mediante pruebas de extraccion.
- Estudio de la degradacion de capacidades: cuantificar el coste en rendimiento general (perplejidad, exactitud en tareas retenidas) que impone el proceso de desaprendizaje.
- Reproducibilidad academica: replicar experimentos publicados sobre TOFU y validar resultados de articulos que usen el metodo `vila`.
- Desarrollo de tecnicas de auditoria: usar el modelo como sujeto de pruebas para herramientas que detecten memorizacion de datos de entrenamiento.
- Base para experimentos derivados: aplicar tecnicas adicionales de unlearning o ajuste sobre este checkpoint para comparar efectos acumulativos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 13,5 GB (2 bytes por parametro para 6,74 mil millones).
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 7 GB; en 4 bits: aproximadamente 4 GB.
- GPU recomendadas: A100 40/80 GB o H100 para FP16 sin cuantizar con contexto completo; RTX 4090 (24 GB) suficiente para FP16; RTX 3090 (24 GB) tambien valida.
- Cabe en GPU de consumo: si, en RTX 4090, RTX 3090, RTX 4080 (16 GB) en cuantizacion 8 bits, y en GPUs de 8 GB con cuantizacion 4 bits.
- Opciones de despliegue: llama.cpp, Ollama, vLLM, TGI y transformers con safetensors.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Proposito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| unl-reset/tofu-ihl-20ep-llama2-7b-forget01-vila-lr5e-05-s42 | 6,74 B | no disponible | Unlearning sobre TOFU | llama2 | Hugging Face |
| meta-llama/Llama-2-7b-hf | 6,74 B | 4096 | Modelo base de proposito general | llama2 | Hugging Face |
| Otros checkpoints TOFU de unl-reset | no disponible | no disponible | Variantes de configuracion de unlearning | llama2 | Hugging Face |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo es un artefacto de investigacion; no se ha validado para uso en produccion ni para tareas generales.
- El proceso de unlearning puede degradar capacidades generales de forma no documentada; no hay metricas publicadas que cuantifiquen esa perdida.
- Riesgo de alucinacion inherente a Llama 2 7B, potencialmente agravado por el ajuste de desaprendizaje.
- No hay garantia de que la informacion del split `forget01` se haya eliminado por completo; el unlearning no es equivalente a borrado seguro.
- Idiomas soportados no documentados; se asume el sesgo hacia el ingles del modelo base.
- La licencia Llama 2 impone restricciones de uso comercial y obligaciones de atribucion; debe revisarse LICENSE.txt y Notice del repositorio.
- Sesgos conocidos del modelo base (genero, raza, religion) no han sido evaluados ni mitigados en este checkpoint.
- El repositorio tiene 0 descargas y 0 likes, sin validacion externa de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/unl-reset/tofu-ihl-20ep-llama2-7b-forget01-vila-lr5e-05-s42
- Paper de TOFU (Task of Fictitious Unlearning): no disponible en la informacion proporcionada
- Metodo `vila`: no disponible en la informacion proporcionada
- Licencia Llama 2: https://ai.meta.com/llama/license/
