# sh0wie/NemoChonk-Nano-95B-A7B-Preview-REAP-384-Q4-MXFP4-MTP-MLX

## Resumen

NemoChonk-Nano-95B-A7B-Preview-REAP-384-Q4-MXFP4-MTP-MLX es una compilación MLX podada por el usuario sh0wie del modelo base Mistral 5 Nano (NemoChonk-95B-A7B), desarrollado por Mistral AI. Se trata de un transformer de mezcla de expertos (MoE) de gran tamaño pero con muy pocos parámetros activos por token, pensado para ejecutarse en Apple Silicon. La variante REAP-384 conserva de forma uniforme 384 de los 512 expertos nativos MXFP4 en cada una de las 28 capas MoE más la capa MTP, lo que reduce el paquete descargable a 37,4 GiB.

El objetivo del proyecto es hacer viable un modelo MoE de 95B en Macs de 48 GB de memoria unificada, donde la versión completa no entra. La poda elimina expertos rara vez usados sin tocar los tensores MXFP4 supervivientes, manteniendo los mismos 10 expertos activos por token que el modelo completo. Según el autor, el resultado consigue un 92,28% de coincidencia de tokens con el modelo de 512 expertos (KL 0,0329) y mantiene 3 de 4 pruebas de código.

Es relevante ahora porque Mistral ha liberado un modelo de pesos abiertos de la familia Mistral 5 con arquitectura MoE y decodificación especulativa (MTP) integrada, y este tipo de cuantizaciones y podas comunitarias son las que determinan si los desarrolladores con hardware de consumo pueden realmente desplegarlo. La licencia es la Mistral 5 Ecosystem Open Weight License, de tipo "other" y con condiciones específicas que conviene revisar antes de uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE) con capa MTP integrada para decodificación especulativa |
| Parámetros totales | 95B en el modelo base (el recuento de parámetros de esta poda no está verificado) |
| Parámetros activos | 7B en el modelo base (A7B); 10 expertos activos por token |
| Longitud de contexto | Hasta 512K tokens verificados en pruebas del autor (523.321 tokens reales con 63,0 GB de RAM) |
| Tipos de cuantización | 4 bits MXFP4 nativos en expertos, tronco con cuantización afín de 4 bits |
| Idiomas soportados | en, fr, de, es, pt, it, ja, ko, ru, zh |
| Licencia | mistral-5-ecosystem-open-weight-license |
| Formato de pesos | safetensors (formato MLX) |
| Expertos por capa | 384 de 512 (poda uniforme REAP) |
| Tamaño de descarga | 37,4 GiB |
| Librería | mlx |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de la familia Mistral 5 Nano con 95B parámetros totales y 7B activos, equipado con una capa de Multi-Token Prediction (MTP) que permite decodificación especulativa. Sobre esa base, sh0wie aplicó una poda REAP consistente en medir el uso real de expertos sobre 768.758 tokens de sesiones de programación multi-turno (Rust, Python, TypeScript, C++/Metal, shell, diffs y llamadas a herramientas), eliminar los expertos menos utilizados y copiar literalmente los tensores MXFP4 supervivientes sin recuantizarlos, además de reajustar ligeramente los routers. El resultado conserva 384 expertos por capa en las 28 capas MoE y en la capa MTP, manteniendo 10 expertos activos por token (unos 3,6 GB de pesos activos por token en Q4 MLX).

No se dispone de detalles sobre el número de tokens de entrenamiento del modelo base, la composición exacta del dataset ni si se aplicaron fases de RLHF o DPO. El autor indica que la poda no altera la cuantización nativa y que el rendimiento de un solo flujo es equivalente al de la compilación completa, porque el cálculo activo por token no cambia.

## Capacidades

- Generación de texto en 10 idiomas (en, fr, de, es, pt, it, ja, ko, ru, zh).
- Razonamiento y modo de pensamiento, dado que la model card menciona `reasoning_effort` como parámetro de ejecución y etiquetas think.
- Generación y edición de código: el autor reporta pruebas de programación y edición de código (3 de 4 en esta variante).
- Decodificación especulativa mediante MTP-3 y soporte de DFlash2-Code para mayor velocidad.
- Llamadas a herramientas y sesiones de varios turnos, ya que el perfilado de expertos se hizo sobre sesiones con tool calls.
- Contexto largo: recuperación exacta multi-needle verificada de 64K a 512K tokens.
- Ejecución con caché de prefijo multi-turno (hits del 99,4% al 99,7% reportados con chonkmetal).
- Capacidad multi-carril (batching) con latencias reportadas de 4 y 8 carriles.

## Casos de uso

- Asistente de código local en un Mac de 48 GB: el modelo cabe con unos 40 GB de RAM incluyendo KV cache, permitiendo generación y edición de código sin enviar datos a la nube; la coincidencia del 92,3% con el modelo completo lo hace adecuado para tareas de programación comunes.
- Revisión de repositorios con contexto largo: con hasta 512K tokens de contexto, puede analizar bases de código extensas, recuperar referencias cruzadas y mantener conversaciones sobre archivos completos en sesiones multi-turno.
- Automatización de agentes de codificación: soporta tool calling y flujos multi-paso, integrándose en pipelines que requieren editar archivos, ejecutar tests y recibir realimentación.
- Chat multilingüe de atención al cliente técnica: cubre 10 idiomas con capacidad de razonamiento y contexto amplio, apta para consultas complejas de soporte.
- Despliegue con batching en servidores Mac: los benchmarks del autor muestran 290,4 tokens/s en 8 carriles con chonkmetal, útil para servir a varios usuarios concurrentes desde una sola máquina.
- Prototipado y evaluación de modelos MoE podados: el proyecto compara variantes REAP-384, REAP-448 y REAP-384-Flex, lo que permite estudiar el compromiso entre tamaño y calidad sin la necesidad de reentrenar.
- Procesamiento de documentos largos y recuperación de información: la verificación de 12/12 de recall exacto en contextos de hasta 512K tokens lo hace adecuado para extracción y resumen de documentación extensa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Los datos de rendimiento reportados por el autor son:

| Métrica | Valor |
|---|---|
| Coincidencia de tokens con el modelo completo (512 expertos) | 92,28% |
| Divergencia KL | 0,0329 |
| Pruebas de código superadas | 3 de 4 |
| Aceptación de MTP-3 | 2,34x |
| Recall multi-needle (64K–512K tokens) | 12/12 exactos |
| Hits de caché de prefijo multi-turno | 99,4%–99,7% |

Rendimiento en Apple M4 Max (128 GB, 546 GB/s):

| Runtime | Solo código | Edición de código | 4 carriles | 8 carriles | Prefill en frío (5K–31K) |
|---|---:|---:|---:|---:|---:|
| chonkmetal + DFlash2-Code | 151,5–181,7 tok/s | 205,9 tok/s | 173,5 tok/s | 290,4 tok/s | 1.075–1.201 tok/s |
| chonkmetal (exacto lossless) | 122,6 tok/s (pico 135,6) | 205,9 tok/s | 259,3 tok/s | 290,4 tok/s | 1.075–1.201 tok/s |
| oMLX v0.8.8 | 100,7 tok/s | 129,7 tok/s | 118,6 tok/s | 171,2 tok/s | 622–683 tok/s |
| llama.cpp (Q8_0 GGUF) | 57,4 tok/s | no disponible | 76,8 tok/s | 100,4 tok/s | ~310 tok/s |

## Requisitos de hardware

- Memoria unificada: el paquete de 37,4 GiB está diseñado para Macs de 48 GB (aproximadamente 40 GB de RAM con KV cache). En Macs de 64 GB o más queda más margen para contexto largo y carriles paralelos.
- Equipos recomendados: Apple Silicon de 48 GB o superior (M4 Max como referencia del autor). No es ejecutable en GPUs CUDA sin recuantización y conversión de formato, ya que los pesos están en formato MLX.
- GPUs de consumo: no aplica directamente; el proyecto está orientado a Apple Silicon. Para NVIDIA habría que recurrir a la versión GGUF del modelo base.
- Opciones de despliegue: chonkmetal (con DFlash2-Code o MTP-3), oMLX v0.8.8, mlx-lm y llama.cpp (mediante GGUF Q8_0).
- Latencia y throughput: según la tabla anterior; por ejemplo, 122,6 tok/s en un flujo con chonkmetal lossless y prefill en frío de 1.075–1.201 tok/s en contextos de 5K a 31K tokens. La restauración de prefijo L2 desde disco tarda entre 75 y 100 ms y el fork de prefijo GPU tiene latencia de 0,32 ms.
- Disco: al menos 37,4 GiB libres para los pesos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk REAP-384 (esta ficha) | 95B/7B activos, 384/512 expertos | hasta 512K | 92,3% coincidencia, 3/4 código | mistral-5-ecosystem-open-weight | HF, 620 descargas |
| NemoChonk Full 512 (unpruned) | 95B/7B activos, 512 expertos | hasta 512K | 100% coincidencia, 4/4 código | mistral-5-ecosystem-open-weight | HF, 49,0 GiB |
| NemoChonk REAP-448 | 95B/7B activos, 448/512 expertos | hasta 512K | 94,8% coincidencia, 4/4 código | mistral-5-ecosystem-open-weight | HF, 43,2 GiB |
| NemoChonk REAP-384-Flex | 95B/7B activos, expertos variables | hasta 512K | 94,8% coincidencia, 4/4 código | mistral-5-ecosystem-open-weight | HF, 37,8 GiB, solo chonkmetal |

## Limitaciones y advertencias

- Es una poda: hay una pérdida de fidelidad respecto al modelo completo del 7,72% de coincidencia de tokens, lo que puede afectar tareas sensibles a la precisión.
- Tantos pesos podados son nativos MXFP4 de 4 bits: no hay versión de mayor precisión en esta compilación, lo que puede degradar la calidad en tareas que requieran precisión numérica fina.
- La licencia "mistral-5-ecosystem-open-weight-license" es de tipo "other" y no es una licencia abierta estándar; es imprescindible leer el archivo LICENSE.md antes de uso comercial o redistribución.
- Formato MLX exclusivo: no se ejecuta en CUDA ni con herramientas estándar de NVIDIA sin conversión previa, y los datos de velocidad corresponden a Apple Silicon.
- El uso óptimo de la decodificación especulativa depende de la capa MTP y de runtimes específicos (chonkmetal), por lo que en otros motores el rendimiento puede ser notablemente inferior.
- No hay benchmarks estándar publicados por el autor; los datos de calidad se limitan a coincidencia de tokens y pruebas internas de código, no comparables con MMLU o HumanEval.
- Los datos de rendimiento con el modo `--turbo` implican una aproximación del draft que puede afectar a la exactitud, frente al modo por defecto que es exacto y sin pérdida.
- Riesgo de alucinación y sesgos: no se dispone de análisis de sesgos del modelo base ni de tasas de alucinación.
- El proyecto tiene 1 like y 620 descargas; es una compilación comunitaria no oficial, sin garantías de mantenimiento y con actualizaciones recientes.

## Enlaces

- Ficha en Hugging Face: https://huggingface.co/sh0wie/NemoChonk-Nano-95B-A7B-Preview-REAP-384-Q4-MXFP4-MTP-MLX
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Compilación completa sin podar (512 expertos): https://huggingface.co/sh0wie/NemoChonk-Nano-95B-A7B-Preview-Q4-MXFP4-MTP-MLX
- Variante REAP-448: https://huggingface.co/sh0wie/NemoChonk-Nano-95B-A7B-Preview-REAP-448-Q4-MXFP4-MTP-MLX
- Variante REAP-384-Flex: https://huggingface.co/sh0wie/NemoChonk-Nano-95B-A7B-Preview-REAP-384-Flex-Q4-MXFP4-MTP-MLX
- DFlash2-Code: https://huggingface.co/sh0wie/NemoChonk-Nano-95B-A7B-DFlash2-Code
- Runtime chonkmetal: https://github.com/eyaltoledano/chonkmetal
- Licencia ( LICENSE.md en el repositorio): https://huggingface.co/sh0wie/NemoChonk-Nano-95B-A7B-Preview-REAP-384-Q4-MXFP4-MTP-MLX/blob/main/LICENSE.md
