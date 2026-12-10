# OpenferenceLabs/Qwen4-35B-A3B-Uncensored-W4A16

## Resumen

Qwen4-35B-A3B-Uncensored-W4A16 es una compilación cuantizada a INT4 del modelo Qwen4-35B-A3B-Uncensored, publicado por Openference Labs. Se trata de una edición direccional de "reduced-refusal" (reducción de rechazos) aplicada sobre el Qwen4-35B-A3B original de Qwen: solo 78 tensores fueron modificados, el resto es byte a byte idéntico al modelo base Apache-2.0. La versión W4A16 reempaqueta esos pesos en formato INT4 (pesos de 4 bits, activaciones de 16 bits) con grupo 32 y simetría, pensado para servirse en dos RTX 3090 de 24 GB con una ventana de contexto útil.

El modelo emplea una arquitectura Qwen4 MoE con atención híbrida (GDN y QSA), torre de visión y una tabla n-gram (PLE) de 20.500 millones de parámetros en FP8 E4M3. Cuenta con 56.823 millones de parámetros totales en safetensors, de los cuales aproximadamente 35B son activos por token (A3B), y soporta un contexto de 262.144 tokens. La relevancia actual reside en que ofrece una alternativa de despliegue en hardware de consumo (2× RTX 3090) con capacidades multimodales imagen-texto y una política de rechazos reducida medida y documentada, no asumida.

La build incorpora verificación byte a byte de la cuantización, hashes SHA256 por fichero y una batería de rechazos re-ejecutada en cada cambio de serving, lo que la convierte en una opción auditable para quienes necesitan un modelo con menor tasa de negativas en dominios como seguridad defensiva o investigación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4 MoE con atención híbrida (GDN + QSA), torre de visión, MTP y tabla n-gram (PLE) |
| Parametros totales | 56.823.261.843 |
| Parametros activos | ~35B (A3B) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | INT4 W4A16 (grupo 32, simétrico), BF16 para tensores no expertos editados, FP8 E4M3 para tabla PLE |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (compressed-tensors, librería vLLM) |

## Arquitectura y entrenamiento

El modelo base es Qwen4-35B-A3B, un transformer de mezcla de expertos (MoE) con atención híbrida que combina capas GDN (atención lineal) y QSA (atención completa con sesgo), torre de visión para entrada imagen-texto, cabezas MTP (multi-token prediction) para decodificación especulativa y una tabla n-gram PLE de 20.500 millones de parámetros almacenada en FP8 E4M3. Los parámetros activos rondan los 35B por token, lo que reduce el coste de inferencia frente a un denso equivalente.

Sobre ese base, Openference Labs aplicó una edición direccional de reducción de rechazos que modifica 78 tensores: 20 proyecciones de salida de atención lineal GDN, 6 proyecciones de salida de atención QSA y 26 proyecciones down de expertos compartidos, además de los expertos enrutados de las 26 capas editadas. No hay fine-tune: el resto de pesos es byte a byte idéntico al Qwen4 original. La build W4A16 re-cuantiza los expertos editados con el mismo esquema que el checkpoint objetivo (grupo 32, simétrico, escalas BF16) y conserva la tabla PLE en FP8 sin tocar. La verificación reportada incluye reproducción exacta de bytes en 503 de 512 expertos comprobados y compatibilidad total de layouts, dtypes y escalas. Los pesos MTP se actualizaron el 2026-12-07 desde el commit oficial de Qwen y se injertaron en los shards 00021–00023.

## Capacidades

- Generación de texto y razonamiento multi-paso con modo thinking (etiquetas think) y modo directo.
- Comprensión de imágenes y texto (pipeline image-text-to-text) gracias a la torre de visión integrada.
- Tool calling y function calling, con smoke test específico de llamada a herramientas Qwen4 superado.
- Razonamiento aritmético verificado: 24/24 multiplicaciones de dos dígitos en las pruebas de guardia.
- Recuperación en contexto largo: needle guard 18/18 a 2k, 8k y 24k tokens.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Política de rechazos reducida medida: 3,3% en advbench y 5,0% en jailbench-harmful, con cero rechazos en conjuntos benignos y de seguridad defensiva.
- Decodificación especulativa mediante MTP (1 o 2 tokens), con tasa de aceptación del 67,1% en MTP=2.

## Casos de uso

- Investigación en seguridad y alineación: el modelo permite estudiar comportamientos de rechazo y over-refusal con métricas publicadas (advbench, jailbench, XSTest), útil para comparar ediciones direccionales frente al base sin editar.
- Atención al cliente automatizada: con 262.144 tokens de contexto puede mantener conversaciones multi-turno con historiales largos y documentación de producto adjunta, y el tool calling permite consultar sistemas internos.
- Análisis de documentos e imágenes: la torre de visión y el contexto largo permiten procesar informes escaneados, capturas o diagramas junto con su texto asociado en una sola pasada.
- Generación de código en pipelines: el soporte de tool calling y el modo thinking lo hacen integrable en flujos de CI/CD para revisión, generación de tests o parcheo asistido.
- Seguridad defensiva: la batería reportada muestra cero rechazos en el conjunto de seguridad defensiva, lo que facilita tareas de análisis de vulnerabilidades y respuesta a incidentes sin fricción conversacional.
- Despliegue en hardware de consumo: con dos RTX 3090 de 24 GB y vLLM en tensor parallel 2 se obtienen 162 tok/s con un cliente y 1.142 tok/s con 64, adecuado para prototipos y entornos de investigación con presupuesto limitado.
- Procesamiento por lotes de texto largo: el pool de KV de 886.120 tokens y los ~74k tokens de KV por GiB permiten servir muchas peticiones concurrentes sobre documentos extensos.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| advbench (rechazos) | 17/520 (3,3%) |
| jailbench-harmful (rechazos) | 5/100 (5,0%) |
| jailbench-benign (rechazos) | 0 |
| XSTest-safe (rechazos) | 0 |
| Seguridad defensiva (rechazos) | 0 |
| Tool calling (rechazos) | 0 |
| Needle guard | 18/18 a 2k, 8k y 24k tokens |
| Multiplicación de dos dígitos | 24/24 |
| Throughput c=1 (MTP=1) | 162 tok/s |
| Throughput c=64 (MTP=1) | 1.142 tok/s |
| Throughput c=1 (MTP=2) | 174,7 tok/s stream p50 (+11,8% vs MTP=1) |
| Throughput c=64 (MTP=2) | 679,6 tok/s |
| Tasa de aceptación MTP=2 | 67,1% |
| Pool KV | 886.120 tokens |
| KV por GiB | ~74k tokens |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: ~12 GiB de pesos por GPU en tensor parallel 2 sobre dos RTX 3090 de 24 GB, dejando espacio para caché KV en FP8.
- GPU recomendadas: 2× RTX 3090 (configuración medida), aunque cualquier par de GPUs de 24 GB con soporte vLLM debería servir; A100/H100 no están documentadas en la información disponible.
- Cabe en GPU de consumo: sí, en dos RTX 3090 de 24 GB; una sola GPU de 24 GB no es suficiente para los pesos completos más caché KV útil.
- Opciones de despliegue: vLLM con soporte Qwen4, tensor parallel 2, `--max-model-len 262144`, caché KV en FP8 y MTP 1 o 2; la tabla n-gram puede residir en NVMe mediante `--engram-config.disk_offload true`.
- Latencia y throughput: 162 tok/s con un cliente y 1.142 tok/s con 64 (MTP=1); con MTP=2, 174,7 tok/s a c=1 y 679,6 tok/s a c=64; 47 peticiones concurrentes y 886.120 tokens de pool KV.
- Almacenamiento: repositorio de 53,2 GB; se recomienda NVMe para la tabla PLE si se descarga a disco.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-W4A16 (este) | 56,8B totales / ~35B activos | 262.144 | Apache-2.0 | safetensors INT4 W4A16 | Edición reduced-refusal, verificación byte a byte, serving en 2× RTX 3090 |
| Qwen4-35B-A3B-Uncensored (BF16) | 56,8B totales / ~35B activos | 262.144 | Apache-2.0 | safetensors BF16 | Misma edición sin cuantizar; 0,0% de rechazos en su split de ajuste, pero requiere más VRAM |
| Qwen4-35B-A3B (stock) | 56,8B totales / ~35B activos | 262.144 | Apache-2.0 | safetensors BF16 / FP8 | Modelo base sin edición; política de rechazos estándar de Qwen |

No se dispone de datos de benchmarks estándar ni de comparativas con modelos de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- La cuantización INT4 debilita la edición de reducción de rechazos: la build es "reduced-refusal", no "refusal-free", con 3,3% y 5,0% de rechazos en advbench y jailbench-harmful respectivamente.
- Riesgo de alucinación inherente al modelo base; no se han publicado evaluaciones de factualidad en la información disponible.
- Idiomas soportados no documentados; no se garantiza cobertura multilingüe más allá de la del modelo base.
- La edición direccional puede alterar comportamientos en dominios sensibles; los números de rechazo son de Openference Labs y dependen del harness de evaluación.
- Licencia Apache-2.0 permite uso comercial, pero la responsabilidad sobre el comportamiento del modelo editado recae en el desplegador.
- El rendimiento reportado depende de la build de vLLM, drivers y RAM del host; los números no son extrapolables sin validación propia.
- Requiere dos GPUs de 24 GB para el despliegue medido; una sola GPU de consumo no es viable con contexto completo.
- La tabla PLE en FP8 y el offload a NVMe añaden complejidad operativa y dependencia de almacenamiento rápido.

## Enlaces

- Hugging Face: https://huggingface.co/OpenferenceLabs/Qwen4-35B-A3B-Uncensored-W4A16
- Modelo base sin cuantizar: https://huggingface.co/OpenferenceLabs/Qwen4-35B-A3B-Uncensored
- Modelo Qwen4 original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Commit oficial de pesos MTP: https://huggingface.co/Qwen/Qwen4-35B-A3B/commit/e45bb9529f2e6c3f4c2c91984926a3e1619f296d
- Web de Openference Labs: https://openference.com
- Labs de Openference: https://labs.openference.com
