# wang-yang/Qwen4-35B-A3B-UD-Q4_K_M-ple8

## Resumen

Qwen4-35B-A3B-UD-Q4_K_M-ple8 es una distribución comunitaria de cuantizaciones GGUF del modelo Qwen4-35B-A3B, un modelo de mezcla de expertos (MoE) de Qwen con 35 000 millones de parámetros totales y 3 000 millones activos, orientado a tareas conversacionales y de imagen-a-texto. El paquete lo publica el usuario wang-yang y deriva de las cuantizaciones de unsloth y del modelo base oficial Qwen/Qwen4-35B-A3B.

La particularidad de esta publicación es doble. Por un lado, reemplaza la tabla n-gram ("engram", referida como PLE) del cuantizado UD-Q4_K_M original, cuantizada en IQ4_NL, por una versión en Q8_0 con menor error de reconstrucción. Por otro, ofrece cuatro variantes: el modelo original (stock) y tres pasos de "abolición" de rechazos (*abliterated*/*uncensored*) que aplican ediciones de rango 1 y LoRA sobre los tensores ya cuantizados, conservando su tipo ggml.

El conjunto está empaquetado para ejecutarse en Apple silicon con Splash (≥ 1.9.1), con un modelo borrador DFlash2 para decodificación especulativa, proyector de visión BF16 y scripts de lanzamiento. Es relevante para quienes quieren ejecutar localmente un MoE de 35B con visión e contexto declarado de 256K en Mac, con control sobre el nivel de censura del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer con expertos compartidos, tabla PLE/engram de n-gramas y componentes SSM (tensores `ssm_out`) |
| Parametros totales | 35B (según el identificador del modelo; desglose no disponible) |
| Parametros activos | 3B (A3B) |
| Longitud de contexto | 256K (configurado en el lanzador de Splash) |
| Tipos de cuantizacion | GGUF UD-Q4_K_M (atención, router y expertos compartidos en 8 bits); tabla engram en Q8_0; proyector de visión BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF dividido en dos archivos; también safetensors (según etiquetas) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 35B de parámetros totales y 3B activos por token, complementado con expertos compartidos, una tabla PLE (*engram*) de n-gramas y componentes de tipo SSM, según los nombres de tensores citados (`ffn_down_exps`, `ffn_down_shexp`, `ssm_out`, `ple_value`). La cuantización UD-Q4_K_M mantiene atención, router y expertos compartidos en 8 bits, lo que según los mantenedores de Splash reduce los bucles de razonamiento frente a checkpoints MLX de 4 bits.

No se dispone de información sobre datos de entrenamiento (número de tokens, composición, RLHF/DPO) en el material proporcionado. Las ediciones de las variantes *uncensored* consisten en una dirección de rechazo de rango 1 (LoRA de AtomicChat, fuerza 1,8, aplicada sobre 122 tensores), una segunda edición de rango 1 sobre `blk.39.ffn_down_shexp` y un LoRA de reparación de rango 8 sobre `output.weight`. Las ediciones se integran en los tensores cuantizados modificando solo los códigos; la fracción retenida medida tras cuantizar va de 0,956 a 0,986 en los tensores Q5_K/Q6_K/Q8_0, y de 1,000 en `blk.1.ple_value` (BF16). La tabla engram en Q8_0 tiene un RMSE relativo frente a BF16 de 0,0053, frente a 0,0758 de IQ4_NL.

## Capacidades

- Generación de texto conversacional multi-turno.
- Entrada de imagen y texto (pipeline `image-text-to-text`) mediante el proyector `mmproj-BF16.gguf`.
- Razonamiento con modo de pensamiento (el lanzador configura `--thinking-tok`; se refiere a etiquetas think).
- Decodificación especulativa con el modelo borrador DFlash2 (`RadixArk/Qwen4-35B-A3B-Dflash2`).
- Variantes sin rechazos (*abliterated*) para contenido que el modelo base rechazaría.
- Según las etiquetas: *endpoints-compatible* y conversacional.
- Soporte de tool calling y agentes: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.

## Casos de uso

- Asistente conversacional local en Mac: el modelo se ejecuta íntegramente offline con Splash 1.9.1, con contexto configurado de 256K, adecuado para análisis de documentos extensos o conversaciones largas sin conectividad.
- Descripción y análisis de imágenes: al usar `mmproj-BF16.gguf` como proyector de visión, puede procesar capturas, diagramas o fotografías junto con instrucciones de texto.
- Prototipado de aplicaciones con modelo sin restricciones: las variantes `ab18`, `ab18-v6` y `ab18-v6r` permiten probar respuestas sin filtros de rechazo en entornos de investigación.
- Evaluación comparativa de cuantizaciones: las cuatro variantes comparten diseño y permiten medir el efecto de cada edición de abolición sobre el comportamiento del modelo.
- Servidor de inferencia local compatible con endpoints: con la etiqueta `endpoints_compatible`, puede servir como backend HTTP para clientes tipo `pi` o integraciones compatibles con OpenAI, siempre que el runtime lo permita.
- Generación asistida por decodificación especulativa: el borrador DFlash2 acelera la generación en Apple silicon, útil para tareas interactivas de baja latencia.
- Investigación sobre cuantización de tablas n-gram: la sustitución de IQ4_NL por Q8_0 en la tabla PLE sirve de caso de estudio sobre el impacto de la precisión de tablas auxiliares en MoE.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que no midió perplejidad ni puntuaciones en ninguna de las cuatro variantes.

## Requisitos de hardware

- VRAM/RAM estimada: no disponible; el autor no infiere tamaño de pesos ni VRAM a partir del recuento de parámetros. El repositorio completo ocupa 118,1 GB y cada variante aproximadamente 45 GB.
- La tabla engram en Q8_0 ocupa 21,8 GB en disco frente a 11,5 GB en IQ4_NL, pero Splash la transmite desde el SSD en lugar de mantenerla en RAM.
- Hardware objetivo: Apple silicon (Mac), con Splash ≥ 1.9.1. No se documenta soporte en GPU NVIDIA ni en consumer GPUs x86.
- Despliegue: Splash (`brew install incoai/tap/splash`), con el lanzador `splash-qwen4.sh`, `--max-context 256K`, `--kv-format nvfp4` y `--cached-states exact`.
- Modelo borrador DFlash2 incluido para decodificación especulativa.
- Latencia y throughput: no disponible; se incluye una extensión (`splash-pi-speed.ts`) para mostrar la velocidad de decodificación, pero no se publican cifras.
- Otras opciones de despliegue (llama.cpp, Ollama, vLLM, TGI): no disponibles para esta configuración.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| wang-yang/Qwen4-35B-A3B-UD-Q4_K_M-ple8 | 35B totales / 3B activos | 256K (configurado en el lanzador) | Apache-2.0 | Cuantizado GGUF en cuatro variantes, tabla engram Q8_0, empaquetado para Splash |
| unsloth/Qwen4-35B-A3B-GGUF (UD-Q4_K_M) | 35B / 3B activos | No disponible | Apache-2.0 | Cuantización de origen; tabla engram en IQ4_NL |
| Qwen/Qwen4-35B-A3B | 35B / 3B activos | No disponible | Apache-2.0 | Modelo base oficial |
| AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF | 35B / 3B activos | No disponible | No disponible | Origen de los LoRA de abolición y reparación |

No se dispone de datos de rendimiento de ninguna de las alternativas en la información proporcionada.

## Limitaciones y advertencias

- No hay mediciones de perplejidad ni de benchmarks para ninguna variante, por lo que no se conoce el impacto real de las ediciones ni de la tabla engram en Q8_0.
- Solo la variante stock fue comprobada en carga y chat con Splash 1.9.1; las tres variantes editadas no se probaron por separado.
- Las variantes *uncensored* eliminan mecanismos de rechazo y pueden producir contenido no filtrado; no son adecuadas para producción orientada al público sin moderación adicional.
- Riesgo de alucinación y sesgos: no hay estudios publicados; aplican los riesgos generales de los modelos MoE cuantizados.
- Idiomas soportados no documentados; no se garantiza cobertura multilingüe.
- La licencia Apache-2.0 cubre el modelo base, pero las ediciones se aplicaron sobre cuantizaciones de terceros (unsloth, AtomicChat) cuyo cumplimiento debe verificarse.
- El flujo está ligado a un runtime concreto (Splash ≥ 1.9.1) y a Apple silicon; no hay rutas de despliegue documentadas para otro hardware.
- La cuantización introdujo pérdida parcial en las ediciones (retención entre 0,956 y 0,986 en los tensores afectados).
- La disposición de carpetas y el alias del lanzador requieren configuración manual en `~/models`.

## Enlaces

- Hugging Face: https://huggingface.co/wang-yang/Qwen4-35B-A3B-UD-Q4_K_M-ple8
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantización de origen: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Ediciones sin censura: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF
- Runtime Splash: https://github.com/incoai/splash
- Issue sobre liquidación de episodios de pensamiento: https://github.com/incoai/splash/issues/1050
- Modelo borrador DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
