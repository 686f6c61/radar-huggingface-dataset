# SocialLocalMobile/Muse-Glimmer-30B-ExecuTorch-PTE

## Resumen

Muse Glimmer 30B ExecuTorch PTE es una colección de checkpoints exportados al formato ExecuTorch (`.pte`) del modelo multimodal Muse Glimmer 30B, desarrollado originalmente por Meta. El repositorio lo mantiene el usuario SocialLocalMobile y su valor no reside en el modelo en sí, sino en el trabajo de empaquetado: ofrece exportaciones listas para ejecutar en Apple Silicon (MLX/Metal) y en GPUs NVIDIA (CUDA 13.2), con perfiles de cuantización KQuant fijos (17G, equivalente a Q4_K_M) y dinámicos (Q4_K_XL), además de variantes de decodificación especulativa DFlash y DFlash2.

El modelo base es un image-text-to-text de 30 000 millones de parámetros con una ventana de contexto de 131 072 tokens, según los límites de exportación declarados. Cada checkpoint incluye los ficheros de runtime necesarios (PTE, más PTD en CUDA y POS para entradas con imagen) y un manifiesto de procedencia que documenta las validaciones realizadas.

Es relevante ahora porque permite desplegar un modelo multimodal de 30B en hardware de consumo y estaciones de trabajo sin depender de frameworks de servido tradicionales, usando el runtime de ExecuTorch con caché KV fuera del grafo, lo que evita reexportar el checkpoint al reducir el contexto de sesión. La licencia Apache 2.0 del export facilita su integración comercial, aunque las condiciones del modelo base deben verificarse por separado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base multimodal image-text-to-text; exportado a ExecuTorch) |
| Parametros totales | 30B (según nombre del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 131 072 tokens (131 056 en variantes CUDA con DFlash2, que reserva 16 tokens para el draft) |
| Tipos de cuantizacion | KQuant-17GB-Q4_K_M (perfil "17G") y KQuant-Dynamic-Q4_K_XL (perfil "Dynamic") |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | ExecuTorch PTE, con sidecars PTD (CUDA) y POS (embedding posicional para imágenes) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo base Muse Glimmer 30B en la documentación proporcionada: no se detalla si es un transformer denso, un MoE o una arquitectura híbrida, ni el número de tokens de entrenamiento, la composición del dataset o si hubo fases de RLHF o DPO. Lo que sí documenta el repositorio es la capa de exportación: los checkpoints usan caché KV fuera del grafo (off-graph KV caching), de modo que el runtime es propietario de la caché y un contexto de sesión menor no exige reexportar el modelo.

La innovación técnica destacable es la integración de decodificación especulativa mediante los drafts DFlash y DFlash2. La variante DFlash incorpora el draft original y DFlash2 utiliza un draft Q4_K_M procedente de un repositorio GGUF separado. En CUDA, DFlash2 reserva un bloque de 16 tokens del contexto total para el draft. Las exportaciones Metal usan activaciones FP16 y las de CUDA texto usan BF16, con código nativo SM80 y PTX compute_80, compiladas con un límite de memoria compartida Triton de 101 376 bytes por bloque.

## Capacidades

- Generación de texto y conversación multi-turno con contexto de hasta 131 072 tokens.
- Procesamiento de imagen y texto combinados (pipeline image-text-to-text), aceptando un PNG o JPEG por conversación en las exportaciones habilitadas para imagen.
- Decodificación especulativa opcional mediante drafts DFlash y DFlash2 para acelerar la generación.
- Soporte de tool calling validado en las exportaciones CUDA de solo texto.
- Ejecución con caché KV gestionada por el runtime, con reutilización de prefijos entre sesiones (probada en los manifiestos de imagen en Metal).
- Concurrencia: validación con cuatro sesiones concurrentes en Metal y ocho peticiones cortas concurrentes en CUDA.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Asistente conversacional local en Apple Silicon: los checkpoints Metal con perfil 17G (17,95 GB en Solo) permiten ejecutar un modelo de 30B en un Mac con memoria unificada suficiente, gestionando conversaciones largas gracias a los 131 072 tokens de contexto.
- Servicio de inferencia en estaciones de trabajo con A100: las exportaciones CUDA texto han sido validadas en una GPU SM80 de 80 GiB con ocho peticiones concurrentes, lo que las hace adecuadas para servir varios usuarios simultáneos con tool calling.
- Aceleración de generación con decodificación especulativa: en escenarios donde la latencia de decodificación es crítica, las variantes DFlash2 añaden un draft Q4_K_M que propone tokens candidatos, con configuraciones validadas de 3, 7 y 15 propuestas.
- Procesamiento de documentos con imagen: la variante text+image acepta una imagen por conversación, útil para tareas de descripción, extracción o respuesta sobre capturas y fotografías en entornos de escritorio.
- Integración en aplicaciones de escritorio y móviles: al usar el runtime ExecuTorch, el modelo puede embeberse en aplicaciones nativas sin un servidor Python intermedio, simplificando el despliegue en productos finales.
- Experimentación con cuantización: los perfiles 17G y Dynamic permiten comparar el compromiso entre tamaño de descarga (17,93 GB frente a 20,75 GB en CUDA Solo) y calidad, útil para investigadores que evalúan esquemas de cuantización KQuant.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Los manifiestos de procedencia documentan validaciones funcionales (concurrencia, tool calls, anchos estáticos de 1 a 64 y anchos dinámicos de 65 y 512, pruebas de caché de prefijo), pero no incluyen métricas de calidad como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM/memoria: los tamaños de descarga indicados (17,93 GB a 23,94 GB según variante) no son estimaciones de RAM o VRAM; el runtime necesita además memoria para la caché KV, que crece con el contexto de sesión configurado.
- Apple Silicon: exportaciones MLX/Metal con activaciones FP16; validadas en un M2 Ultra con sesión de 4 096 tokens y cuatro sesiones concurrentes.
- NVIDIA: exportaciones CUDA 13.2 con activaciones BF16, validadas en una GPU SM80 de 80 GiB (clase A100). La compatibilidad con RTX 5090 no fue verificada.
- GPU de consumo: no hay confirmación de funcionamiento en GPUs consumer; la validación CUDA se realizó únicamente en hardware SM80 de 80 GiB.
- Despliegue: runtime ExecuTorch con el paquete muse-glimmer (instalación, servido y ejemplos de cliente en el README del proyecto en GitHub).
- Latencia y throughput: no disponibles; los manifiestos registran configuraciones de prueba, no cifras de rendimiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Muse Glimmer 30B ExecuTorch PTE (este) | 30B | 131 072 | ExecuTorch PTE | Apache 2.0 | Exportación con decodificación especulativa y validación en Metal y CUDA SM80 |
| Muse Glimmer 30B GGUF (meta-models) | 30B | no disponible | GGUF | no disponible | Pesos objetivo usados para generar estos checkpoints |
| Muse Glimmer 30B DFlash2 GGUF (incoai) | 30B | no disponible | GGUF | no disponible | Repositorio del draft Q4_K_M empleado por DFlash2 |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- El repositorio es una exportación, no el modelo original: los datos de arquitectura, entrenamiento e idiomas del modelo base no están documentados aquí.
- Las exportaciones text+image aceptan una sola imagen por conversación y el manifiesto de la variante CUDA 17G DFlash2 verifica el ensamblado y los bindings de los sidecars, pero no la inferencia de imagen de extremo a extremo.
- Las pruebas en Metal se realizaron con sesión de 4 096 tokens y no cubren el contexto completo de 131 072 tokens.
- La compatibilidad con GPUs consumer (por ejemplo, RTX 5090) no está verificada; el soporte CUDA se limita a SM80 validado.
- DFlash2 en CUDA reduce el contexto efectivo a 131 056 tokens por la reserva del bloque de draft.
- Los tamaños de descarga no equivalen a requisitos de memoria; la caché KV añade consumo adicional según la longitud de sesión.
- Riesgo de alucinación y sesgos: no documentados en la información disponible, pero aplicables a cualquier modelo generativo de este tipo.
- La licencia Apache 2.0 cubre el export, pero deben revisarse las condiciones del modelo base Muse Glimmer 30B para uso comercial.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/SocialLocalMobile/Muse-Glimmer-30B-ExecuTorch-PTE
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-30B
- GGUFs objetivo: https://huggingface.co/meta-models/Muse-Glimmer-30B-GGUF
- Repositorio del draft DFlash2: https://huggingface.co/incoai/Muse-Glimmer-30B-DFlash2-GGUF
- Paquete muse-glimmer (instalación y ejemplos): https://github.com/mergennachin/muse-glimmer#readme
