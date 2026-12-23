# SoraionAI/Sora-Polaris-Mini

## Resumen

Sora-Polaris-Mini es un modelo de lenguaje conversacional publicado por SoraionAI en formato GGUF, derivado de Qwen3-4B-Instruct-2507. El repositorio contiene una única cuantización Q4_K_M (2,5 GB) junto con un Modelfile de Ollama, lo que indica que el objetivo del autor es facilitar el despliegue local mediante llama.cpp y Ollama. El modelo se presenta como un ajuste fino (finetune) del checkpoint base de Qwen, aunque la model card no detalla el dataset ni el procedimiento de entrenamiento empleado.

Con 4.022.468.096 parámetros en los metadatos del Hub, se trata de un modelo denso de aproximadamente 4 mil millones de parámetros, categoría en la que encaja en GPU de consumo (RTX 3060/4060 en adelante con cuantización Q4). La relevancia de esta ficha es limitada: el repositorio tiene 0 descargas y 0 likes, no declara licencia ni idiomas, y la model card es mínima (solo instrucciones de uso y el nombre del archivo GGUF). Cualquier evaluación rigurosa de calidad requiere consultar el modelo base Qwen3-4B-Instruct-2507, del que hereda arquitectura y capacidades.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3-4B-Instruct-2507; detalles no disponibles en la model card) |
| Parametros totales | 4.022.468.096 (según metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card (el modelo base Qwen3-4B-Instruct-2507 declara contexto nativo de 262.144 tokens según documentación de Qwen) |
| Tipos de cuantizacion | Q4_K_M (único archivo publicado: `Qwen3-4B-Instruct-2507.Q4_K_M.gguf`) |
| Idiomas soportados | no disponible (el modelo base Qwen3 soporta más de 100 idiomas según documentación de Qwen) |
| Licencia | no disponible en el repositorio (el modelo base Qwen3 se distribuye bajo Apache 2.0) |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura ni el proceso de entrenamiento. Los tags y el nombre del archivo (`Qwen3-4B-Instruct-2507.Q4_K_M.gguf`) indican que Sora-Polaris-Mini es un ajuste fino sobre Qwen3-4B-Instruct-2507, un transformer denso de la familia Qwen3 con aproximadamente 4.000 millones de parámetros. El autor declara que el modelo fue ajustado y convertido a GGUF con Unsloth, pero no se especifican el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO.

Tampoco se documentan innovaciones técnicas propias del autor. Las capacidades técnicas (atención con RoPE, contexto largo, modo de razonamiento de Qwen3) son las heredadas del modelo base y no están verificadas en este repositorio. La única información operativa es la inclusión de un Modelfile de Ollama y el uso recomendado de `llama-cli --jinja` (o `llama-mtmd-cli --jinja` para modelos multimodales), lo que sugiere que el ajuste conserva la plantilla de chat de Qwen3 con soporte de tool calling vía plantilla Jinja.

## Capacidades

- Generación de texto conversacional en formato chat (pipeline `conversational` en los tags).
- Razonamiento y matemáticas: capacidades heredadas de Qwen3-4B-Instruct-2507, no verificadas en este ajuste.
- Generación de código: heredada del modelo base, no verificada.
- Tool calling / function calling: presumiblemente soportado mediante la plantilla Jinja de Qwen3 (`--jinja`), no documentado explícitamente en la model card.
- Modo de razonamiento (etiquetas think): el modelo base Qwen3 lo incorpora, pero la model card de este ajuste no lo menciona.
- Multilingüe: no disponible (el modelo base declara más de 100 idiomas).
- Visión o audio: no disponible; el repositorio solo publica un GGUF de texto.

## Casos de uso

- Asistente conversacional local: el GGUF Q4_K_M (2,5 GB) cabe en GPU de consumo y permite ejecutar un chatbot con `llama-cli` u Ollama sin conexión a la nube, útil para prototipos y entornos con requisitos de privacidad.
- Integración en aplicaciones de escritorio: el Modelfile de Ollama incluido permite desplegar el modelo con `ollama run` en estaciones de trabajo, ideal para herramientas de productividad que requieran un LLM embebido.
- Pruebas de pipelines con llama.cpp: al ser un único archivo GGUF, sirve para validar integraciones con llama.cpp, llama-server o bindings (Python, Rust) antes de escalar a modelos mayores.
- Generación de texto en entornos sin GPU: la cuantización Q4_K_M permite inferencia en CPU con llama.cpp a velocidades de pocos tokens por segundo, adecuada para tareas por lotes no interactivas.
- Evaluación comparativa de ajustes finos: útil como referencia para medir el efecto de un finetune sobre el modelo base Qwen3-4B-Instruct-2507 en tareas concretas del dominio del autor.
- Educación y experimentación: por su tamaño reducido y formato abierto, es adecuado para talleres sobre cuantización GGUF, plantillas Jinja y despliegue local con Unsloth y Ollama.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3-4 GB con cuantización Q4_K_M (archivo de 2,5 GB más overhead de contexto y KV cache).
- GPU recomendadas: cualquier GPU con 4 GB o más de VRAM; RTX 3060, RTX 4060, RTX 4070, RTX 4090, A100 y H100 son compatibles, aunque las dos últimas son sobredimensionadas para este tamaño.
- Cabe en GPU de consumo: sí, en RTX 3050 (8 GB), RTX 3060 (12 GB), RTX 4060 (8 GB) y superiores; también en GPUs integradas con 4-6 GB de memoria compartida.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`), Ollama (Modelfile incluido), y cualquier runtime compatible con GGUF (koboldcpp, LM Studio, text-generation-webui).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Sora-Polaris-Mini | 4,02 B | no disponible | no disponible | GGUF (Q4_K_M) | Hugging Face (0 descargas) |
| Qwen3-4B-Instruct-2507 | ~4 B | 262.144 tokens (según documentación de Qwen) | Apache 2.0 (según documentación de Qwen) | safetensors, GGUF | Hugging Face (oficial) |
| Llama 3.2 3B Instruct | ~3,2 B | 128.000 tokens | Llama 3.2 Community License | safetensors, GGUF | Hugging Face (oficial) |
| Gemma 2 2B Instruct | ~2,6 B | 8.192 tokens | Gemma Terms of Use | safetensors, GGUF | Hugging Face (oficial) |

La comparativa se basa en datos públicos de los modelos base; las cifras de Sora-Polaris-Mini no están verificadas por el autor en la model card.

## Limitaciones y advertencias

- Licencia no declarada: el repositorio no especifica licencia, lo que impide confirmar si el uso comercial está permitido; conviene asumir la licencia del modelo base (Apache 2.0 para Qwen3) hasta que el autor la declare.
- Model card mínima: no hay información sobre dataset de entrenamiento, evaluación ni sesgos; el riesgo de alucinación y de comportamientos no deseados es desconocido.
- Sin benchmarks: no se puede verificar si el ajuste mejora o degrada el rendimiento del modelo base Qwen3-4B-Instruct-2507.
- Repositorio sin tracción: 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción ni de mantenimiento.
- Contexto no confirmado: aunque el modelo base soporta 262.144 tokens, el ajuste podría haber reducido la ventana efectiva; no hay datos al respecto.
- Idiomas no declarados: no se puede garantizar el rendimiento multilingüe del ajuste.
- Una sola cuantización: solo se publica Q4_K_M; no hay versiones Q8_0, Q5_K_M ni FP16 para comparar calidad.
- Compatibilidad con tool calling: presumible vía plantilla Jinja, pero no documentada explícitamente; conviene validar en pruebas propias.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/SoraionAI/Sora-Polaris-Mini
- Unsloth (herramienta de ajuste y conversión): https://github.com/unslothai/unsloth
- Modelo base de referencia (Qwen3-4B-Instruct-2507, según el nombre del archivo GGUF): https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- llama.cpp (runtime GGUF): https://github.com/ggml-org/llama.cpp
- Ollama (despliegue con Modelfile): https://ollama.com
