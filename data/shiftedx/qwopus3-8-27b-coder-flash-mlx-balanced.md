# Shiftedx/Qwopus3.8-27B-Coder-Flash-MLX-Balanced

## Resumen

Qwopus3.8-27B-Coder-Flash-MLX-Balanced es una cuantizacion en precisión mixta para MLX del modelo Jackrong/Qwopus3.8-27B-Coder-Flash, un modelo de 27.356.728.560 parámetros orientado a generación de código y uso de herramientas, con arquitectura derivada de la familia Qwen 3.5 (tag `qwen3_5`). Lo publica el usuario Shiftedx como artefacto experimental para ejecución local en Apple Silicon, y su interés radica en que comprime un modelo de ~27B en 23,8 GB de pesos manteniendo capas críticas en 8 bits y proyecciones recurrentes en BF16, lo que permite servirlo en un Mac con 64 GiB de memoria unificada.

La receta de cuantización es selectiva: MLP en 4 bits con grupo 32, catorce proyecciones de baja sensibilidad en grupo 64, y atención, embeddings, cabeza de salida y ocho capas MLP finales en 8 bits con grupo 64. Además conserva 96 proyecciones de gating recurrentes en BF16, el tokenizador y plantilla del publicador, la torre de visión en BF16 y el mecanismo nativo de multi-token prediction (MTP).

El modelo está pensado para decodificación estructurada y flujos agénticos con contexto largo (hasta 131.072 tokens configurados), y el autor reporta 6 de 8 tareas superadas en un smoke test de código, con fallos en weighted interval scheduling y semántica de caché TTL. La licencia es Apache 2.0, los idiomas declarados son inglés y chino, y el estado del artefacto es explícitamente experimental: la reducción de rechazos, la fidelidad respecto a BF16 y el MTP nativo en contexto largo permanecen sin verificar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen 3.5 (tag `qwen3_5`), con MTP nativo y torre de visión BF16 |
| Parametros totales | 27.356.728.560 |
| Parametros activos | no disponible (no se declara MoE) |
| Longitud de contexto | 131.072 tokens configurados en el ejemplo de servicio (prompt y salida comparten ventana); validado en replay a 64K y 128K |
| Tipos de cuantizacion | MLP 4 bits grupo 32; 14 proyecciones de baja sensibilidad a 4 bits grupo 64; atención, embeddings, cabeza y 8 capas MLP finales a 8 bits grupo 64; 96 proyecciones de gating recurrentes en BF16; visión en BF16 |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería `mlx`), repo de 23,8 GB |

## Arquitectura y entrenamiento

La model card no documenta el entrenamiento del modelo base: no se indica número de tokens, composición del dataset ni si hubo RLHF o DPO. Lo que sí se describe es la transformación aplicada por Shiftedx sobre Jackrong/Qwopus3.8-27B-Coder-Flash: una cuantización de precisión mixta con receta explícita en `quantization_recipe.json`, donde las capas más sensibles (atención, embeddings, cabeza de salida y las ocho capas MLP finales) se mantienen en 8 bits y las proyecciones de gating recurrentes se conservan íntegras en BF16. El resultado son 23,74 GB de pesos.

El artefacto incorpora una edición experimental que aplica una fuerza de 0,5 sobre las salidas de atención en las capas 10 a 17, presumiblemente orientada a modificar el comportamiento de rechazo del modelo; el autor advierte que la reducción de rechazos no está verificada. También se conserva el mecanismo nativo de multi-token prediction (MTP) con profundidad 3, que el autor reporta como superado en 8 de 8 casos de esquema original, aunque su comportamiento en contexto largo sigue sin validar. La inferencia se plantea con el servidor Kapitsa (v0.2.27 o superior) y el draft model incoai/Qwen3.8-27B-DFlash2 para decodificación especulativa.

## Capacidades

- Generación de código y prosa técnica, con decodificación medida a 90,2 tok/s en modo Balanced sobre M4 Max.
- Decodificación estructurada JSON: 128,1 tok/s en Balanced y 165,6 tok/s en la variante Fast; 12 de 12 casos retenidos superados con los esquemas proporcionados.
- Uso de herramientas (tool use) validado en replay de contexto a 64K y 128K.
- Recuperación (retrieval) en contexto largo, validada a ambas longitudes.
- Codificación con caché de contexto: 78,4 tok/s a 64K y 61,9 tok/s a 128K.
- Capacidades de visión heredadas de la torre BF16 del modelo base (no se detalla el alcance).
- Modo thinking desactivable mediante `chat_template_kwargs={"enable_thinking":false}`; el autor recomienda desactivarlo.
- Multilingüe limitado a inglés y chino según los metadatos.
- Decodificación especulativa mediante DFlash2 y MTP nativo de profundidad 3.

## Casos de uso

- Asistente de código en local sobre Apple Silicon: el modelo cabe en 23,8 GB y permite autocompletado y generación de funciones en un Mac Studio o MacBook Pro con 64 GiB, sin depender de la nube.
- Generación de JSON estructurado en pipelines: con los esquemas proporcionados y decodificación a 128 tok/s, encaja en extracción de datos, clasificación y formateo de respuestas para APIs internas.
- Agentes con tool calling en contexto largo: la validación a 64K y 128K con uso de herramientas permite mantener conversaciones multi-turno con documentos extensos y llamadas a funciones.
- Análisis de repositorios completos: la ventana de 131.072 tokens admite volcar varios ficheros y mantener el contexto en caché durante sesiones de refactorización, con decodificación sostenida de 61,9 tok/s a 128K.
- Prototipado de asistentes bilingües inglés-chino: para equipos que trabajan con documentación en ambos idiomas y necesitan un modelo local sin coste por token.
- Evaluación de técnicas de cuantización: la receta explícita y los manifiestos de hashes lo convierten en un banco de pruebas para estudiar el impacto de precisión mixta en modelos de ~27B.
- Servicio privado de inferencia: el comando de ejemplo usa `kapitsa serve --private --local`, adecuado para entornos con requisitos de confidencialidad.

## Benchmarks y rendimiento

Los datos publicados son de rendimiento de decodificación y validación funcional, no de benchmarks académicos estándar.

| Metrica | Balanced | Fast |
|---|---:|---:|
| Decodificación JSON estructurado (tok/s) | 128,1 | 165,6 |
| Decodificación código/prosa (tok/s) | 90,2 | 108,0 |
| Casos de salida estructurada superados | 12/12 | no disponible |
| Smoke test de código | 6/8 | no disponible |

Mediciones sobre M4 Max con 64 GiB, mediana de tres repeticiones, con Kapitsa 0.2.31 y DFlash2.

| Replay de contexto | 64K | 128K |
|---|---:|---:|
| Tokens de prompt | 61.441 | 126.976 |
| Turno en frío (s) | 192,87 | 579,09 |
| Decodificación con caché (tok/s) | 78,4 | 61,9 |

No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM o memoria unificada: 23,74 GB de pesos más overhead de contexto y caché KV; en la práctica se validó con 64 GiB en M4 Max.
- GPU recomendadas: Apple Silicon con memoria unificada amplia (M4 Max 64 GiB es la referencia medida); no hay datos publicados para A100, H100 ni RTX 4090, y el formato MLX no es compatible con CUDA.
- Cabe en GPU de consumo: solo en el ecosistema Apple Silicon; en GPUs NVIDIA no es desplegable directamente por el formato.
- Opciones de despliegue: servidor Kapitsa (v0.2.27 o superior) con DFlash2 como draft model; la librería declarada es `mlx`.
- Latencia: turno en frío de 192,87 s a 64K y 579,09 s a 128K; decodificación de 61,9 a 128 tok/s según modo y longitud de contexto.
- Configuración recomendada: `temperature=0`, `top_p=1`, `top_k=0`, thinking desactivado, un solo slot y caché de disco desactivada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwopus3.8-27B-Coder-Flash-MLX-Balanced | 27,36B | 131.072 | MLX safetensors, precision mixta | Apache 2.0 | 23,74 GB, validado en M4 Max |
| Qwopus3.8-27B-Coder-Flash-MLX-Fast | 27,36B | no disponible | MLX safetensors | Apache 2.0 | Variante del mismo autor, mayor throughput (165,6 tok/s en JSON) |
| Jackrong/Qwopus3.8-27B-Coder-Flash | 27,36B | no disponible | safetensors (BF16 presumiblemente) | Apache 2.0 | Modelo base sin cuantizar; requiere más memoria |

No se dispone de datos de benchmarks comparativos con otras familias (Qwen Coder, DeepSeek Coder, Codestral) en la información proporcionada.

## Limitaciones y advertencias

- Artefacto marcado como experimental por el propio autor; no apto para producción sin validación propia.
- El smoke test de código falla en 2 de 8 tareas: weighted interval scheduling y semántica de caché TTL.
- La reducción de rechazos mediante la edición en capas 10-17 no está verificada, y sus efectos secundarios sobre la calidad son desconocidos.
- La fidelidad respecto al modelo en BF16 no está comprobada.
- El MTP nativo en contexto largo permanece sin verificar.
- Solo inglés y chino declarados; el rendimiento en castellano no está evaluado.
- Riesgo de alucinación inherente a modelos de ~27B sin datos de evaluación publicados.
- El formato MLX limita el despliegue a hardware Apple; no hay soporte CUDA, vLLM ni llama.cpp documentado.
- El turno en frío a 128K supera los 9 minutos, lo que condiciona su uso interactivo con contextos muy largos.
- Sesgos conocidos: no documentados en la información disponible.
- Licencia Apache 2.0 permite uso comercial, pero al ser una cuantización de un modelo de terceros conviene revisar las condiciones del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/Shiftedx/Qwopus3.8-27B-Coder-Flash-MLX-Balanced
- Modelo base: https://huggingface.co/Jackrong/Qwopus3.8-27B-Coder-Flash/tree/c7d46e5dadf43ab838f2d594839805b2c2f6ccd3
- Variante Fast: https://huggingface.co/Shiftedx/Qwopus3.8-27B-Coder-Flash-MLX-Fast
- Draft model DFlash2: https://huggingface.co/incoai/Qwen3.8-27B-DFlash2
- Servidor Kapitsa v0.2.27: https://github.com/nace-ai/kapitsa/tree/v0.2.27
- Receta de cuantización: `quantization_recipe.json` (en el repo)
- Perfiles de salida estructurada: `structured_output_profiles.json` (en el repo)
- Validación de salida estructurada: `structured_output_validation.json` (en el repo)
- Contrato de evaluación: `evaluation_summary.json` (en el repo)
- Manifiesto de hashes: `weights_manifest.json` (en el repo)
