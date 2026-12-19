# Topurrra/Qwen3.5-0.8B-VKLM

## Resumen

Qwen3.5-0.8B-VKLM es una conversion comunitaria a 8 bits (Q8) del modelo base Qwen/Qwen3.5-0.8B, empaquetada en formato `.vklm` para vkllm, un motor de inferencia escrito en C11 sobre Vulkan. El modelo original pertenece a la familia Qwen3.5 de Alibaba y esta pensado para ejecucion local en equipos con recursos limitados: el archivo pesa 1,03 GB e incluye 24 capas con pesos en Q8, F16 y F32, ademas de pesos de vision y de prediccion multi-token (MTP).

La relevancia de esta ficha radica en el runtime, no en el modelo en si: vkllm funciona sobre CPU y sobre GPU compatibles con Vulkan de NVIDIA, AMD e Intel, incluidas graficas integradas, lo que permite desplegar un modelo de 0,8 mil millones de parametros en portatiles sin CUDA ni ROCm. La conversion conserva la licencia Apache 2.0 del modelo base.

El autor de la conversion es el usuario Topurrra, tambien responsable del repositorio vkllm. El modelo se publico el 19 de diciembre de 2026 y, en el momento de redactar esta ficha, no registra descargas ni valoraciones en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5; incluye pesos MTP y de vision) |
| Parametros totales | 0,8 mil millones (segun el nombre del modelo base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8 (8 bits), F16 y F32 en el mismo archivo |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.vklm` (cabecera interna `QWEN4PC1` v2), 1,03 GB |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen3.5-0.8B es un transformer de 0,8 mil millones de parametros de la familia Qwen3.5. Esta conversion conserva 24 capas y los pesos auxiliares de prediccion multi-token (MTP) y de vision, lo que sugiere que el modelo base es multimodal y que la decodificacion especulativa con cabezas MTP forma parte del diseno. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO, ya que la model card de la conversion no los detalla.

La innovacion tecnica relevante esta en el formato y el runtime. El archivo `.vklm` mezcla precisamente Q8 para la mayoria de pesos con F16 y F32 para capas sensibles, y se ejecuta mediante vkllm, un motor en C11 que usa Vulkan como capa de aceleracion. Esto permite inferencia en CPU y en GPU NVIDIA, AMD e Intel, incluidas graficas integradas, sin depender de CUDA. La conversion mantiene la cabecera original `QWEN4PC1` v2 bajo la extension `.vklm`, y el autor indica que no registro la revision exacta del modelo base utilizada.

## Capacidades

- Generacion de texto autoregresiva en modo chat, con ejecucion local en CPU o GPU Vulkan.
- Capacidades de vision: el archivo incluye pesos de vision, aunque la model card no detalla tareas concretas.
- Prediccion multi-token (MTP): pesos presentes en el archivo, orientados a decodificacion especulativa.
- Razonamiento y codigo: no disponible en la informacion proporcionada.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (no se declaran idiomas).
- Modo de pensamiento (etiquetas think): no disponible.

## Casos de uso

- Asistente local en portatil sin GPU dedicada: vkllm permite ejecutar el modelo en CPU con `--gpu 0`, usando 1,03 GB de disco y RAM adicional para el contexto, lo que lo hace adecuado para entornos sin CUDA.
- Prototipado de chat en graficas integradas Intel o AMD: al usar Vulkan como backend, el modelo puede ejecutarse en equipos donde llama.cpp con CUDA no es viable.
- Generacion de texto en aplicaciones de escritorio: el binario de vkllm para Windows x64 y Linux x64 se distribuye como ejecutable unico, lo que simplifica la integracion en herramientas de escritorio.
- Experimentacion con decodificacion especulativa: la inclusion de pesos MTP permite investigar tecnicas de aceleracion de inferencia sobre un modelo pequeno.
- Pruebas de pipelines multimodales ligeras: los pesos de vision incluidos permiten evaluar tareas de imagen a texto en entornos de bajos recursos, aunque la model card no especifica el soporte.
- Evaluacion de motores de inferencia alternativos: util para comparar vkllm frente a llama.cpp, Ollama o vLLM en el mismo modelo base.
- Educacion y formacion: el tamano reducido (0,8B) y el formato abierto permiten estudiar el funcionamiento interno de un LLM cuantizado en un aula o laboratorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el archivo pesa 1,03 GB y el autor indica que se necesita RAM adicional para contextos largos.
- GPU recomendadas: cualquier GPU compatible con Vulkan de NVIDIA, AMD o Intel, incluidas graficas integradas.
- CPU: ejecucion en CPU disponible mediante `--gpu 0`, pensada para portatiles.
- Cabe en GPU de consumo: si, al tratarse de un modelo de 0,8B en Q8 (1,03 GB), es apto para practicamente cualquier GPU de consumo con soporte Vulkan.
- Opciones de despliegue: vkllm (Windows x64, Linux x64 y builds ARM64 en GitHub Releases). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Runtime |
|---|---|---|---|---|---|
| Qwen3.5-0.8B-VKLM | 0,8B | no disponible | `.vklm` (Q8/F16/F32) | Apache 2.0 | vkllm (Vulkan/CPU) |
| Qwen/Qwen3.5-0.8B (base) | 0,8B | no disponible | safetensors | Apache 2.0 | transformers, vLLM, llama.cpp |
| Alternativas de 0,8B en GGUF | ~0,8B | no disponible | GGUF | variable | llama.cpp, Ollama |

La comparativa se limita al modelo base y a formatos GGUF genericos, ya que no se dispone de datos de benchmarks ni de otros modelos de la misma familia en la informacion proporcionada.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos ni riesgos de alucinacion; al ser un modelo de 0,8B, es previsible una capacidad limitada de razonamiento y mayor propension a errores factuales.
- No se declaran idiomas soportados, por lo que el rendimiento multilingue es incierto.
- La longitud de contexto no esta documentada; el autor advierte que los chats largos requieren RAM adicional.
- La revision exacta del modelo base no fue registrada por el autor, lo que dificulta la trazabilidad de la conversion.
- La licencia Apache 2.0 permite uso comercial, pero la conversion es comunitaria y no cuenta con soporte oficial de Alibaba.
- El runtime vkllm es un proyecto pequeno (version 1.9.0-rc.1, release candidate) y no se ha validado en produccion a gran escala.
- No hay evidencia de soporte de tool calling, agentes ni modo de pensamiento en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Topurrra/Qwen3.5-0.8B-VKLM
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Repositorio vkllm: https://github.com/Topurrra/vkllm
- Release vkllm v1.9.0-rc.1: https://github.com/Topurrra/vkllm/releases/tag/v1.9.0-rc.1
- Binario Windows x64: https://github.com/Topurrra/vkllm/releases/download/v1.9.0-rc.1/vkllm-windows-x64.exe
- Binario Linux x64: https://github.com/Topurrra/vkllm/releases/download/v1.9.0-rc.1/vkllm-linux-x64
