# tnguyen2002/textcraft-qwen3.5-4b

## Resumen

textcraft-qwen3.5-4b es un ajuste fino completo del modelo Qwen/Qwen3.5-4B, desarrollado por el usuario tnguyen2002, especializado en la generación de programas en un DSL (lenguaje específico de dominio) de Python que, al ejecutarse, construyen estructuras en Minecraft Java 1.20.1 sobre una rejilla de 64×64×64 bloques. El modelo recibe una descripción en lenguaje natural (por ejemplo, "una cabaña medieval acogedora con tejado de paja") y devuelve un programa corto que emplea funciones como `fill`, `walls`, `roof_gable` o `cylinder` para materializar la construcción.

El modelo resuelve un problema muy concreto: traducir intención creativa en texto a geometría ejecutable dentro de un sandbox, evitando que el usuario tenga que escribir el DSL a mano. Es relevante para desarrolladores de herramientas de generación procedural en videojuegos y para quienes investigan ajuste fino con DPO sobre modelos pequeños (4.539 millones de parámetros) con aplicaciones de código.

Arquitectura transformer heredada de Qwen3.5-4B, con 4.539.265.536 parámetros totales, pesos en bf16 (~9 GB) y licencia Apache 2.0. El checkpoint publicado es la ronda 3 de DPO (`dpo_r3`), la mejor de las ejecutadas según el autor. Solo se entrenó con prompts en inglés.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-4B) |
| Parametros totales | 4.539.265.536 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens (valor usado en el ejemplo de vLLM; no se documenta el máximo nativo) |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16; existe versión MLX para Apple Silicon) |
| Idiomas soportados | inglés |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B mediante un ajuste fino completo (full fine-tune) en bf16. El entrenamiento se realizó en dos fases. Primero, SFT sobre 4.942 programas escritos por DeepSeek V4.1 Flash a partir de una taxonomía de 10.000 prompts; cada programa se ejecutó en el sandbox, pasó los filtros de calidad y obtuvo una puntuación de al menos 6/10 del juez GLM-5.3 Flash. Se entrenaron 2 épocas con tasa de aprendizaje 1e-5.

Después se aplicó DPO: el modelo muestreó varios programas por prompt, cada uno se renderizó desde 5 vistas y GLM-5.3 Flash eligió la mejor construcción de cada par. Los pares de preferencia se usaron para entrenar con DPO (tasa 1e-6) mediante la herramienta Halo. El checkpoint publicado corresponde a la ronda 3 de DPO. La innovación principal no está en la arquitectura, sino en el pipeline de datos: generación sintética de programas, validación por ejecución en sandbox y juicio multimodal de las construcciones renderizadas para construir preferencias.

## Capacidades

- Generación de código en el DSL de textcraft (10 funciones: `fill`, `walls`, `roof_gable`, `cylinder`, etc.) a partir de descripciones en lenguaje natural.
- Traducción de intención creativa (estilo, materiales, forma) a geometría ejecutable en una rejilla de 64×64×64 bloques.
- Generación de programas largos (~5.000–6.000 caracteres) en un único bloque ```python.
- Ajuste al tamaño solicitado mediante la restricción explícita en el prompt (`small` 16, `medium` 32, `large` 64 bloques de arista).
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso más allá de la generación del programa.
- Capacidad multilingüe limitada al inglés (solo se entrenó con prompts en inglés).
- Modo thinking desactivado en el formato de prompt recomendado.

## Casos de uso

- Generación de construcciones en Minecraft para jugadores: el usuario describe lo que quiere y el modelo produce el programa que el mod ejecuta con el comando `/build`, eliminando la necesidad de aprender el DSL.
- Herramientas de generación procedural en videojuegos: integración del modelo en un pipeline que convierte descripciones de nivel o decorado en geometría de bloques, aprovechando que la salida es código ejecutable y verificable.
- Investigación en ajuste fino con DPO sobre dominios restringidos: el pipeline SFT + DPO con validación por ejecución y juicio multimodal sirve como plantilla reproducible para otros DSL.
- Evaluación de modelos pequeños en tareas de código estructurado: con 4.539 millones de parámetros y una ventana de 8.192 tokens, es un banco de pruebas asequible para estudiar la relación entre tamaño y calidad de código generado.
- Docencia y demostraciones de text-to-3D en entornos sandbox: la rejilla de 64×64×64 y el ejecutor aislado permiten mostrar el ciclo completo texto → programa → geometría sin infraestructura pesada.
- Generación de variantes de una misma construcción: el muestreo de 3 candidatos con temperatura 1.0 y min_p 0.05 permite obtener alternativas de un mismo prompt y seleccionar la que pase los filtros de calidad.
- Integración con la versión MLX en Apple Silicon para prototipado local en portátiles Mac, sin GPU dedicada.

## Benchmarks y rendimiento

Resultados sobre 300 prompts reservados (temperatura 1.0, min_p 0.05, hasta 6.144 tokens):

| Modelo | Ejecuta | Pasa filtros de calidad | Tasa de victoria vs SFT (juez GLM-5.3 Flash) | Tasa de victoria vs SFT (árbitro Qwen3.8-27B) |
|---|---|---|---|---|
| Qwen3.5-4B sin entrenar (100 prompts) | 12% | 6% | – | – |
| SFT | 90% | 81% | – | – |
| textcraft-qwen3.5-4b (DPO r3) | 90% | 81% | 59% | 63% |

El modelo sin entrenar apenas genera programas ejecutables (12%), mientras que el ajuste fino eleva la tasa de ejecución al 90% y la de paso de filtros al 81%. El DPO no mejora estas métricas globales, pero sí la preferencia cualitativa de las construcciones (59% y 63% de victorias frente al checkpoint SFT).

## Requisitos de hardware

- VRAM estimada en bf16: en torno a 9 GB solo para pesos, más memoria para el contexto (hasta 8.192 tokens) y caché KV; se recomienda al menos 16 GB de VRAM para inferencia cómoda.
- GPU recomendadas: A100, H100 o L40S para despliegue con vLLM; una RTX 4090 (24 GB) es suficiente para bf16 con contexto completo.
- Cabe en GPU de consumo: sí, en RTX 4090 y RTX 3090 (24 GB); en GPUs de 16 GB puede requerir cuantización, no documentada oficialmente.
- Opciones de despliegue: vLLM (ejemplo oficial con `max_model_len=8192`), transformers; existe versión MLX para Apple Silicon.
- Latencia y throughput: no disponibles en la información proporcionada. Los programas generados son largos (~5–6k caracteres), por lo que conviene reservar al menos 6.144 tokens nuevos por generación.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| textcraft-qwen3.5-4b | 4.539 M | 8.192 | texto → DSL de Minecraft | Apache 2.0 | Hugging Face, versión MLX |
| Qwen/Qwen3.5-4B (base) | 4.539 M | no disponible | propósito general | Apache 2.0 | Hugging Face |
| checkpoint SFT de textcraft | 4.539 M | 8.192 | texto → DSL de Minecraft | Apache 2.0 | no publicado como checkpoint independiente |

No se dispone de información sobre otros modelos especializados en generación de construcciones de Minecraft con los que comparar directamente.

## Limitaciones y advertencias

- Las construcciones están limitadas a 64×64×64 bloques y a los IDs de bloque de Minecraft Java 1.20.1.
- Aproximadamente 1 de cada 10 programas no se ejecuta y 1 de cada 5 no pasa los filtros de calidad; se recomienda muestrear varios candidatos y quedarse con uno válido.
- Los programas son largos (~5–6k caracteres), por lo que hay que permitir al menos 6.144 tokens nuevos.
- Solo se entrenó con prompts en inglés; el rendimiento en castellano u otros idiomas no está garantizado.
- El modelo está vinculado a la versión del DSL del commit `ac23ff3`; la rama `main` del repositorio usa una API de dos funciones incompatible, por lo que hay que hacer checkout de ese commit para ejecutar los programas.
- Riesgo de alucinación en nombres de funciones del DSL o en IDs de bloque no válidos, mitigado parcialmente por el ejecutor en sandbox.
- No se documentan sesgos específicos ni evaluaciones de seguridad.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Qwen3.5-4B conserva sus propios términos, que conviene revisar.
- Requiere desactivar el modo thinking en la plantilla de chat (`enable_thinking=False`).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tnguyen2002/textcraft-qwen3.5-4b
- Versión MLX para Apple Silicon: https://huggingface.co/tnguyen2002/textcraft-qwen3.5-4b-mlx
- Repositorio del proyecto (commit de referencia): https://github.com/tnguyen2002/textcraft/tree/ac23ff3
- Especificación del DSL: https://github.com/tnguyen2002/textcraft/blob/ac23ff3/dsl/spec.md
- Herramienta Halo para DPO: https://github.com/whitecircle/halo
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
