# netprojects/Arete-27B-LayerFit-MLX-2bit

## Resumen

Arete-27B LayerFit MLX 2-bit es una cuantización de 2 bits del modelo NousResearch/Arete-27B, un fine-tune de Qwen3.8-27B, publicada por NetProjects y optimizada específicamente para Apple Silicon. El modelo resuelve un problema muy concreto: permitir ejecutar un modelo de 27.320 millones de parámetros en Macs con 16 GB de memoria unificada, algo imposible con cuantizaciones estándar de 4 bits (que ocuparían unos 16,5 GB solo en pesos). El repositorio ocupa 9,4 GB y emplea el formato MLX nativo, por lo que carga directamente en mlx-lm, mlx-vlm y LM Studio sin conversiones adicionales.

La innovación principal es LayerFit, una técnica de búsqueda por capas que asigna distintos números de bits a cada bloque (MLP, atención, atención lineal, embeddings y cabeza de salida) en lugar de aplicar una cuantización uniforme. Según el autor, esto mejora la fidelidad respecto al modelo bf16 original: la concordancia top-1 sube del 68,3 % al 77,2 % y la divergencia KL cae un 47 % (de 0,6553 a 0,3442) manteniendo el mismo presupuesto de tamaño. El modelo conserva la torre de visión en bf16 y empaqueta la cabeza de predicción multi-token (MTP) de Qwen3.8-27B a 4 bits para acelerar la decodificación.

Es relevante ahora porque demuestra que la cuantización selectiva por capas permite llevar modelos de escala 27B a hardware de consumo de gama media, un segmento donde las opciones prácticas eran modelos de 7-14B. La licencia Apache-2.0 facilita su uso comercial, aunque conviene verificar las condiciones del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atención lineal (familia Qwen3.5/Qwen3.8), multimodal imagen-texto, con cabeza MTP |
| Parametros totales | 27.320.697.856 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 2 bits mixto (LayerFit), torre de visión en bf16, cabeza MTP en 4 bits |
| Idiomas soportados | no disponible (el harness de evaluación incluye inglés, otros idiomas, código, tool calls y matemáticas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors en formato MLX |

## Arquitectura y entrenamiento

El modelo base NousResearch/Arete-27B es un fine-tune de Qwen3.8-27B, un transformer con bloques de atención estándar y de atención lineal, lo que sugiere una arquitectura híbrida orientada a eficiencia en contextos largos. Incluye una cabeza de predicción multi-token (MTP) que permite decodificación especulativa usando el propio modelo como draft model, y una torre de visión que lo habilita para tareas image-text-to-text. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron etapas de RLHF o DPO en el modelo base.

Esta publicación concreta no entrena el modelo: aplica una cuantización LayerFit. El proceso mide la degradación de cada componente (MLP, atención, atención lineal, embeddings y cabeza de salida) a bajos bits y distribuye el presupuesto de bits donde más ayuda, usando una receta de bits derivada de Qwen3.8-27B y revalidada sobre Arete-27B; la receta exacta está en `layerfit-recipe.json`. La torre de visión se mantiene en bf16 y la cabeza MTP se cuantiza a 4 bits para preservar la velocidad de decodificación especulativa.

## Capacidades

- Generación de texto conversacional multi-turno.
- Razonamiento con modo thinking (el autor reporta 2/2 en pruebas de thinking).
- Matemáticas: 46/50 en GSM8K-50 con thinking desactivado.
- Generación de código: 3/3 en pruebas de coding según el autor.
- Tool calling / function calling: prueba superada según el autor.
- Entrada de imágenes (image-text-to-text) mediante torre de visión en bf16.
- Decodificación especulativa con la cabeza MTP empaquetada a 4 bits.
- Capacidades multilingües: el harness de evaluación incluye pasajes en varios idiomas, aunque no se detalla la lista.

## Casos de uso

- Asistente local en Mac de 16 GB: el modelo cabe en 9,4 GB, dejando margen para macOS y prompts largos; útil para desarrollo offline sin depender de la nube.
- Prototipado de agentes con tool calling: al superar las pruebas de tool call, puede integrarse en flujos de agentes que invocan APIs o funciones locales en entornos de desarrollo sobre Apple Silicon.
- Análisis de imágenes en local: con la torre de visión en bf16, permite describir o extraer información de fotos y capturas sin enviar datos a servidores externos.
- Generación de código en el editor: combinado con LM Studio o mlx-lm, sirve como autocompletado y generación de funciones en un portátil, con la cabeza MTP acelerando la salida de tokens.
- Razonamiento matemático asistido: con GSM8K-50 en 46/50, es adecuado para resolver problemas aritméticos de varios pasos en herramientas educativas o de validación.
- Evaluación e investigación de cuantización: el repositorio incluye la receta LayerFit y métricas de fidelidad (KL, top-1), lo que lo convierte en un caso de estudio reproducible para investigar cuantización mixta.
- Chat multi-turno con contexto moderado: para aplicaciones de atención al cliente o asistentes personales donde el contexto no exija ventanas extremas y el hardware sea un Mac de gama media.

## Benchmarks y rendimiento

| Prueba | Resultado |
|---|---|
| GSM8K-50 (thinking off) | 46/50 |
| Coding | 3/3 |
| Tool call | pass |
| Thinking | 2/2 |
| Concordancia top-1 con bf16 (LayerFit 2-bit) | 77,2 % |
| Concordancia top-1 con bf16 (2-bit estándar) | 68,3 % |
| Divergencia KL (LayerFit 2-bit) | 0,3442 |
| Divergencia KL (2-bit estándar) | 0,6553 |

No se han publicado en la información disponible resultados de benchmarks estándar (MMLU, HumanEval completo, etc.) para este build; el autor remite a la model card de NousResearch/Arete-27B para los resultados del modelo base.

## Requisitos de hardware

- VRAM/memoria unificada: 9,4 GB de pesos; pensado para Macs de 16 GB dejando margen para el sistema y prompts largos.
- GPU recomendadas: Apple Silicon (M-series) con 16 GB o más de memoria unificada; no está pensado para GPU NVIDIA.
- Cabe en GPU de consumo: sí, en Macs de 16 GB; para 24 GB existe el build de 3 bits (13,1 GB), para 32 GB el de 4 bits (16,5 GB) y para 48 GB o más los de 6 y 8 bits.
- Opciones de despliegue: mlx-lm, mlx-vlm, LM Studio; también con decodificación especulativa MTP mediante `--draft-model` y `--draft-kind mtp`.
- Ajuste opcional: `sudo sysctl iogpu.wired_limit_mb=12800` para ampliar el límite de memoria de la GPU (se pierde al reiniciar).
- Latencia y throughput: no disponibles; el autor solo indica que la cabeza MTP acelera la decodificación.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Arete-27B LayerFit MLX 2-bit | 27,3B | no disponible | Apache-2.0 | Hugging Face, 59 descargas | 9,4 GB, solo Apple Silicon |
| Arete-27B LayerFit MLX 4-bit | 27,3B | no disponible | Apache-2.0 | Hugging Face | 16,5 GB, requiere 32 GB |
| NousResearch/Arete-27B (bf16) | 27,3B | no disponible | Apache-2.0 | Hugging Face | Referencia de fidelidad, mucho mayor tamaño |
| Qwen3.8-27B (base) | 27B | no disponible | no disponible | Hugging Face | Modelo del que deriva Arete |

No se dispone de datos de rendimiento comparables entre estos modelos en la información proporcionada, salvo las métricas de fidelidad frente a bf16 del propio autor.

## Limitaciones y advertencias

- La cuantización a 2 bits introduce degradación: la concordancia top-1 con bf16 es del 77,2 %, por lo que uno de cada cuatro tokens de referencia no coincide; no es adecuado para tareas que exijan máxima fidelidad.
- Las métricas de fidelidad provienen del harness del propio autor (solo pesos de lenguaje, textos en varios idiomas, código, tool calls y matemáticas) y no han sido replicadas de forma independiente.
- El modelo está diseñado exclusivamente para Apple Silicon con MLX; no funciona en GPU NVIDIA ni en despliegues con vLLM o TGI.
- En Macs de 16 GB, los prompts deben limitarse a unos pocos miles de tokens; contextos largos pueden provocar presión de memoria.
- No se especifican sesgos conocidos, idiomas soportados ni longitud de contexto; conviene asumir los del modelo base y verificarlos.
- Riesgo de alucinación inherente a los modelos de lenguaje; en un build de 2 bits puede aumentar respecto al original.
- Licencia Apache-2.0, pero debe revisarse el NOTICE y las condiciones del modelo base NousResearch/Arete-27B antes de uso comercial.
- LayerFit es una marca registrada de NetProjects; el autor no está afiliado al publicador del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/netprojects/Arete-27B-LayerFit-MLX-2bit
- Modelo base: https://huggingface.co/NousResearch/Arete-27B
- Build de 2,5 bits: https://huggingface.co/netprojects/Arete-27B-LayerFit-MLX-2.5bit
- Build de 3 bits: https://huggingface.co/netprojects/Arete-27B-LayerFit-MLX-3bit
- Build de 4 bits: https://huggingface.co/netprojects/Arete-27B-LayerFit-MLX-4bit
- Build de 6 bits: https://huggingface.co/netprojects/Arete-27B-MTP-MLX-6bit
- Build de 8 bits: https://huggingface.co/netprojects/Arete-27B-MTP-MLX-8bit
- Otros modelos del autor: https://huggingface.co/netprojects
- Sitio del autor: https://netprojects.com
