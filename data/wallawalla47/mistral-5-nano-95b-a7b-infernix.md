# wallawalla47/Mistral-5-Nano-95B-A7B-Infernix

## Resumen

Mistral-5-Nano-95B-A7B-Infernix es un empaquetado comunitario del modelo multimodal Mistral 5 Nano Preview (NemoChonk Nano 95B-A7B), desarrollado por Mistral AI y convertido por el usuario wallawalla47 para el motor de inferencia Infernix, un runtime C++/CUDA de código abierto. El modelo base es un transformer de mezcla de expertos (MoE) con 95.000 millones de parámetros totales, de los cuales aproximadamente 7.000 millones están activos por token, lo que permite ejecutarlo en una única GPU RTX 5090 de 32 GB manteniendo los expertos en RAM del sistema.

La relevancia de este artefacto reside en que ofrece una vía práctica para ejecutar un modelo de 95B con contexto largo y capacidades multimodales en hardware de consumo de gama alta, gracias a la preservación de los pesos en formato MXFP4 para los expertos enrutados y BF16 para las matrices densas, junto con una capa de decodificación especulativa (MTP) integrada en los propios archivos. El modelo está orientado a conversación multimodal imagen-texto y a razonamiento de múltiples pasos.

Se trata de una conversión no oficial: Mistral AI no ha revisado el artefacto, y la propia model card advierte de que fue construido con ayuda de IA y con fines recreativos, por lo que la fiabilidad de la documentación es limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (texto + visión) con capa MTP para decodificación especulativa |
| Parametros totales | ~95B |
| Parametros activos | ~7B (A7B) |
| Longitud de contexto | 262.144 tokens (configurada vía `--max-context 262144`) |
| Tipos de cuantizacion | MXFP4 (expertos enrutados, pesos nativos de Mistral), BF16 (matrices densas, carga seleccionable por el motor), KV cache int8 opcional |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (license: other) |
| Formato de pesos | .infernix (dos ficheros, 32.000.000.000 y 30.908.175.616 bytes); adapter PEFT en safetensors y gate en safetensors |

## Arquitectura y entrenamiento

El modelo base, mistralai/NemoChonk-Nano-95B-A7B-Preview, es una arquitectura MoE con 95B parámetros totales y ~7B activos por token. Este empaquetado conserva los pesos publicados por Mistral AI sin alterar la precisión de los expertos enrutados (MXFP4 con sus escalas originales) ni de las matrices densas (BF16), y únicamente cuantiza adicionalmente el drafter MTP, lo que afecta a la velocidad de decodificación pero no a la salida final, ya que cada token especulado es verificado por el modelo completo. El motor Infernix permite seleccionar la precisión de las matrices densas en tiempo de carga; por defecto usa 8 bits.

Los datos de entrenamiento (número de tokens, composición del dataset, si hubo RLHF/DPO) no están disponibles en la información proporcionada. Las innovaciones técnicas destacables del empaquetado son la integración de la capa MTP para decodificación especulativa, el soporte de modo de razonamiento con esfuerzo configurable (low, high por defecto, max) y un mecanismo de LoRA dinámico con puerta de detección de rechazo (gate v1) que aplica condicionalmente un adapter rank-2 (Heretic, conversión PEFT de stakeval0, fitted sobre Basalt) que modifica 33 proyecciones. El gate inspecciona el final de cada turno de usuario templado y, si detecta un probable rechazo, reejecuta el prompt con el adapter; las peticiones de tokens brutos saltan el gate.

## Capacidades

- Generación de texto conversacional multi-turno con contexto largo (hasta 262.144 tokens).
- Razonamiento multi-paso con modo de esfuerzo configurable (low, high, max); el modelo raziona siempre.
- Comprensión de imágenes (pipeline image-text-to-text); requiere activar `--vision` en el motor Infernix.
- Decodificación especulativa mediante capa MTP integrada en los archivos, sin cambio en la salida.
- Cuantización y precisión: expertos en MXFP4, matrices densas en BF16 o 8 bits, KV cache en int8.
- Concurrencia de peticiones de 1 a 8 (`--max-concurrency`).
- Soporte de API OpenAI Chat Completions, OpenAI Responses y Anthropic Messages.
- LoRA dinámico con gate de detección de rechazo para aplicar el adapter Heretic rank-2 solo en turnos seleccionados.
- Capacidades de tool calling / function calling y agentes: no disponibles explícitamente en la información proporcionada; la model card no las menciona ni las descarta.
- Idiomas y capacidades multilingües: no disponible.

## Casos de uso

- Asistente conversacional multimodal en local: con una RTX 5090, el modelo gestiona conversaciones con imágenes activando `--vision` y contexto de hasta 262k tokens, útil para análisis de capturas, documentos escaneados o diagramas sin depender de APIs en la nube.
- Análisis de documentos largos: su ventana de 262.144 tokens permite procesar informes extensos, expedientes o código de un solo archivo manteniendo coherencia global y razonamiento multi-paso para resumir o extraer datos.
- Investigación sobre inferencia MoE en hardware de consumo: sirve como referencia práctica para medir el rendimiento de un MoE 95B-A7B con expertos en RAM del sistema en una GPU Blackwell de 32 GB, y para evaluar el efecto de la cuantización de matrices densas y la decodificación especulativa.
- Despliegue de una API local compatible con OpenAI y Anthropic: el servidor expone Chat Completions, Responses y Messages, lo que permite integrar el modelo como backend en clientes y herramientas existentes sin modificaciones.
- Evaluación de mitigación de rechazos: el LoRA dinámico con gate (adapter Heretic) permite estudiar experimentalmente cómo un adapter rank-2 aplicado condicionalmente afecta a la tasa de rechazo sin modificar el modelo base.
- Procesamiento por lotes en entornos con varias peticiones simultáneas: con `--max-concurrency` hasta 8, es adecuado para servir a varios usuarios o tareas en paralelo desde un único equipo.
- Prototipado de agentes de larga duración: el razonamiento con esfuerzo configurable y el contexto largo permiten mantener sesiones extensas de resolución de problemas paso a paso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: ~32 GB para el empaquetado completo, con los expertos enrutados en RAM del sistema; la model card indica explícitamente el funcionamiento en una sola RTX 5090 (32 GB).
- GPU recomendadas: RTX 5090 (Blackwell, 32 GB) como objetivo principal; otras GPU Blackwell de gama alta podrían ser compatibles según la arquitectura, pero no se especifican.
- GPU de consumo: sí, específicamente RTX 5090; no se documenta soporte en gamas inferiores.
- Tamaño en disco: 62,9 GB totales del repositorio, repartidos en dos ficheros .infernix (~32 GB y ~30,9 GB) más archivos opcionales del adapter y el gate.
- Opciones de despliegue: exclusivamente Infernix (C++/CUDA, compilado desde GitHub `main` del 20 de diciembre de 2026 o release Windows posterior a 2026.12.15). Los lanzadores `infernix-serve.exe` e `infernix.exe` ofrecen servidor (APIs OpenAI y Anthropic) y CLI, con `--kv-dtype int8`, `--vision`, `--max-concurrency`, `--dynamic-lora` y `--ablation-gate`. No hay soporte documentado en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles. La model card advierte de que el LoRA dinámico con gate puede retrasar el primer token cuando se activa.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mistral-5-Nano-95B-A7B-Infernix | 95B totales / 7B activos | 262.144 tokens | Sin benchmarks publicados | mistral-5-ecosystem-open-weight-license | Hugging Face, motor Infernix |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (modelo base) | 95B totales / 7B activos | no disponible | Sin benchmarks en la información | mistral-5-ecosystem-open-weight-license (según la base) | Hugging Face, pesos originales |
| stakeval0/Mistral-5-Nano-Basalt-Heretic-LoRA-r2 | Adapter LoRA rank-2 sobre el base | no disponible | No aplica (adapter) | no disponible | Hugging Face, adapter PEFT |

El único comparable directo documentado es el propio modelo base de Mistral AI, del que este artefacto es una cuantización/empaquetado. No se dispone de datos de rendimiento para comparar con modelos de categoría similar (otros MoE de ~95B con ~7B activos).

## Limitaciones y advertencias

- Conversión no oficial: Mistral AI no ha revisado el artefacto; la model card declara que se construyó con ayuda de IA y que es trabajo recreativo, probablemente incompleto o inexacto.
- Sin benchmarks: no hay resultados publicados de MMLU, HumanEval u similares, por lo que no se puede verificar el rendimiento frente a versiones oficiales.
- Riesgo de alucinación: inherente a modelos de lenguaje; el modo de razonamiento forzado puede aumentar el coste computacional por respuesta.
- Dependencia de un motor específico: solo funciona con Infernix (builds desde diciembre de 2026); no es portable a vLLM, llama.cpp, Ollama ni TGI.
- Precisión reducida en expertos (MXFP4) y opcionalmente en matrices densas (8 bits) y KV cache (int8), que pueden degradar la calidad respecto a pesos BF16 puros.
- El LoRA dinámico con gate puede provocar retrasos en el primer token y solo actúa sobre prompts templados (los prompts de tokens brutos lo omiten).
- Licencia "other" (mistral-5-ecosystem-open-weight-license): hay que revisar LICENSE.md para términos de uso comercial, redistribución y atribución.
- Idiomas soportados no disponibles: no se puede asegurar cobertura multilingüe.
- Requiere hardware Blackwell de gama alta (RTX 5090) y RAM del sistema suficiente para los expertos, lo que limita el despliegue a equipos concretos.
- La capa MTP se cuantiza adicionalmente; aunque la salida no cambia, la velocidad de generación especulativa puede verse afectada frente a pesos originales.

## Enlaces

- Hugging Face (artefacto): https://huggingface.co/wallawalla47/Mistral-5-Nano-95B-A7B-Infernix
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Motor Infernix (GitHub): https://github.com/Wallawalla47/Infernix
- Guía de Mistral 5 Nano en Infernix: https://github.com/Wallawalla47/Infernix/blob/main/docs/mistral5-nano.md
- Adapter Heretic rank-2 (en la ruta del repo): https://huggingface.co/wallawalla47/Mistral-5-Nano-95B-A7B-Infernix/tree/main/ablation/Mistral-5-Nano-Heretic-r2-004
- Gate v1 (en la ruta del repo): https://huggingface.co/wallawalla47/Mistral-5-Nano-95B-A7B-Infernix/tree/main/ablation/gate-v1
- LoRA original de stakeval0: https://huggingface.co/stakeval0/Mistral-5-Nano-Basalt-Heretic-LoRA-r2
- Licencia: LICENSE.md en el repositorio del modelo
