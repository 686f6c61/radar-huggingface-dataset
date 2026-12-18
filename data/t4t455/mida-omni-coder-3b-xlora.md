# t4t455/mida-omni-coder-3b-xlora

## Resumen

MIDA Omni-Coder 3B (X-LoRA) es un paquete de adaptadores PEFT publicado por el usuario t4t455 sobre el modelo base Qwen/Qwen2.5-3B. No es un modelo completo, sino una combinación de dos LoRA expertos —uno derivado de Qwen2.5-3B-Instruct para conversación en ruso e inglés, y otro derivado de Qwen2.5-Coder-3B-Instruct para generación de código— unificados mediante un router X-LoRA entrenable que asigna pesos dinámicamente a cada experto según los estados ocultos.

La arquitectura sigue el esquema Mixture of LoRA Experts (X-LoRA): el router, con profundidad 4 y activación softmax, es el único componente entrenado, mientras que los dos expertos actúan como deltas sobre el mismo backbone Qwen2.5-3B. El paquete pesa aproximadamente 0,4-0,5 GB y requiere el modelo base en bf16 (unos 6,2 GB) para funcionar, lo que sitúa el consumo total en torno a 7 GB de VRAM.

Su relevancia es limitada pero ilustrativa: muestra cómo especializar un modelo compacto de 3.000 millones de parámetros en dos dominios (chat y código) sin duplicar pesos, y cómo el enrutado dinámico de LoRA puede aplicarse a modelos pequeños. El repositorio cuenta con 0 descargas y 0 likes en el momento de la consulta, y no incluye licencia declarada ni idiomas oficiales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) con X-LoRA / Mixture of LoRA Experts sobre Qwen/Qwen2.5-3B |
| Parametros totales | Base Qwen2.5-3B (~3.090 millones) mas adaptadores LoRA y router X-LoRA (~0,4-0,5 GB en disco, bf16) |
| Parametros activos | No es MoE de pesos completos; el router X-LoRA (depth 4, softmax) pondera dinámicamente dos expertos LoRA |
| Longitud de contexto | No disponible en la model card (heredada de Qwen2.5-3B, no confirmada) |
| Tipos de cuantizacion | El paquete X-LoRA no se convierte a GGUF; la model card propone fusiones estáticas de cada experto por separado (~2 GB Q4_K_M por archivo) |
| Idiomas soportados | Ruso e inglés (según la model card); no se declaran más idiomas |
| Licencia | No disponible |
| Formato de pesos | Safetensors (adapter_model.safetensors para el router, subcarpetas 0/ y 1/ con los adaptadores); librería PEFT |

## Arquitectura y entrenamiento

El modelo se apoya en Qwen/Qwen2.5-3B como backbone congelado y añade dos adaptadores LoRA: el experto 0 (adapter_voice_chat), delta sobre Qwen2.5-3B-Instruct orientado a conversación en ruso e inglés, y el experto 1 (adapter_coder), delta sobre Qwen2.5-Coder-3B-Instruct orientado a código. Sobre ambos se sitúa un router X-LoRA configurado con profundidad 4 y activación softmax, que es el único componente entrenado y que produce, para cada estado oculto, una combinación lineal de los dos expertos.

La model card no documenta el volumen de tokens de entrenamiento, la composición del dataset, ni si se empleó RLHF, DPO u otra técnica de alineación. Tampoco se detallan hiperparámetros del entrenamiento del router más allá de la profundidad 4 y la activación softmax. La innovación técnica principal es precisamente el esquema X-LoRA: en lugar de fusionar los expertos en un único conjunto de pesos, el router decide en tiempo de inferencia cuánto peso dar a cada uno según el contexto, lo que permite alternar entre comportamiento conversacional y de programación dentro de una misma generación.

Un detalle operativo relevante: la model card indica que el router dinámico X-LoRA no se convierte a llama.cpp, por lo que para despliegue en GGUF hay que fusionar estáticamente cada experto por separado (celdas 8a-8b del notebook mida_xlora_build.ipynb), generando aproximadamente 2 GB en Q4_K_M por archivo.

## Capacidades

- Generación de texto conversacional en ruso e inglés mediante el experto voice_chat.
- Generación de código mediante el experto coder, heredado de Qwen2.5-Coder-3B-Instruct.
- Enrutado dinámico entre ambos dominios a través del router X-LoRA, sin necesidad de cambiar de modelo.
- Plantilla de chat compatible con el formato de Qwen2.5 (apply_chat_template con mensajes system/user/assistant).
- Soporte de inferencia en GPU (bf16, ~7 GB de VRAM) y en CPU (bf16 ~7 GB de RAM, fp32 ~13 GB).
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento explícito (etiquetas think).

## Casos de uso

- Asistente conversacional bilingüe ruso/inglés en entornos con recursos limitados: el experto voice_chat permite mantener diálogos multi-turno con plantilla de chat estándar de Qwen2.5, y el consumo de ~7 GB de VRAM en bf16 lo hace viable en GPUs de gama media.
- Autocompletado y generación de código en IDE o pipelines locales: el experto coder, derivado de Qwen2.5-Coder-3B-Instruct, puede integrarse en herramientas de edición asistida donde no se dispone de GPUs de gran memoria.
- Enrutado automático de consultas mixtas: al combinar chat y código en un mismo paquete, el router X-LoRA permite atender en una sola sesión preguntas conversacionales y peticiones de código sin cargar dos modelos.
- Experimentación académica con Mixture of LoRA Experts: el repositorio sirve como referencia reproducible (peft 0.22) para estudiar el enrutado dinámico de adaptadores sobre un backbone de 3.000 millones de parámetros.
- Prototipado de asistentes en ruso: el experto voice_chat está específicamente orientado a conversación en ruso e inglés, útil para demos y pruebas de concepto en esos idiomas.
- Despliegue en CPU para entornos sin GPU: con ~7 GB de RAM en bf16 (aunque lento) o ~13 GB en fp32, puede ejecutarse en servidores sin acelerador para tareas de baja concurrencia.
- Generación de código en pipelines de CI/CD con requisitos de memoria estrictos: fusionando estáticamente el experto coder en Q4_K_M (~2 GB) se obtiene un modelo de código desplegable en llama.cpp.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia X-LoRA en bf16: ~7 GB (base Qwen2.5-3B ~6,2 GB más adaptadores y router ~0,4-0,5 GB).
- GPU recomendadas: cualquier GPU con 8 GB o más de VRAM; la model card indica "GPU desde 8 GB", lo que incluye RTX 3060 Ti/3070/4060 Ti de 8 GB, RTX 4070/4080/4090, A10, L4, A100 y H100.
- Cabe en GPU de consumo: sí, en modelos con 8 GB o más de VRAM en bf16.
- Modo CPU: ~7 GB de RAM en bf16 (lento) y ~13 GB en fp32.
- Opciones de despliegue: transformers + peft (probado con peft 0.22) para el paquete X-LoRA; para llama.cpp/Ollama es necesario fusionar estáticamente cada experto por separado y convertir a GGUF (Q4_K_M ~2 GB por archivo). No se documenta compatibilidad directa con vLLM ni TGI para el router X-LoRA.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MIDA Omni-Coder 3B (X-LoRA) | Base 3B + adaptadores LoRA | No disponible | X-LoRA con 2 expertos (chat ru/en + código) | No disponible | Hugging Face (0 descargas) |
| Qwen/Qwen2.5-3B | ~3,09B | 32K (según documentación de Qwen2.5, no confirmado en esta ficha) | Modelo base generalista | Qwen Research License / Apache 2.0 según variante (no confirmado aquí) | Hugging Face, ampliamente usado |
| Qwen/Qwen2.5-Coder-3B-Instruct | ~3,09B | 32K (según documentación de Qwen2.5, no confirmado en esta ficha) | Especializado en código | Qwen Research License / Apache 2.0 según variante (no confirmado aquí) | Hugging Face |
| Qwen/Qwen2.5-3B-Instruct | ~3,09B | 32K (según documentación de Qwen2.5, no confirmado en esta ficha) | Instrucciones generales | Qwen Research License / Apache 2.0 según variante (no confirmado aquí) | Hugging Face |

La comparativa directa con alternativas del mismo tamaño es limitada porque el paquete X-LoRA no es un modelo autónomo: depende de Qwen2.5-3B y añade enrutado dinámico entre dos especializaciones. Frente a usar Qwen2.5-3B-Instruct o Qwen2.5-Coder-3B-Instruct por separado, la ventaja es disponer de ambos comportamientos en un solo artefacto; la desventaja es la dependencia de peft, la ausencia de licencia declarada y la imposibilidad de convertir el router a GGUF.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; debe verificarse antes de cualquier despliegue productivo.
- Idiomas declarados únicamente ruso e inglés; el rendimiento en castellano u otros idiomas no está documentado ni garantizado.
- Riesgo de alucinación inherente a un modelo de 3.000 millones de parámetros, agravado por la ausencia de benchmarks publicados.
- El router X-LoRA no se convierte a llama.cpp; para GGUF hay que fusionar estáticamente cada experto, perdiendo el enrutado dinámico.
- La longitud de contexto no está confirmada en la model card; aunque el backbone Qwen2.5-3B soporta ventanas amplias, el comportamiento del router en contextos largos no está documentado.
- El repositorio tiene 0 descargas y 0 likes, sin señales de validación comunitaria ni mantenimiento.
- La model card no documenta datos de entrenamiento, composición del dataset ni técnicas de alineación, lo que dificulta evaluar sesgos.
- El paquete requiere el modelo base Qwen2.5-3B en bf16 (~6,2 GB adicionales), por lo que no es autocontenido.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso, lo que limita su uso en pipelines de agentes.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/t4t455/mida-omni-coder-3b-xlora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B
- Modelo de referencia para el experto de chat: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Modelo de referencia para el experto de código: https://huggingface.co/Qwen/Qwen2.5-Coder-3B-Instruct
- Librería PEFT: https://github.com/huggingface/peft
