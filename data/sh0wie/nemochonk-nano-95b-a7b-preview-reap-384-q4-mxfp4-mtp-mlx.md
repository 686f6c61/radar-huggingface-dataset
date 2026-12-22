# sh0wie/NemoChonk-Nano-95B-A7B-Preview-REAP-384-Q4-MXFP4-MTP-MLX

## Resumen

NemoChonk-Nano-95B-A7B-Preview-REAP-384-Q4-MXFP4-MTP-MLX es una compilación cuantizada en formato MLX del modelo Mistral 5 Nano (NemoChonk-95B-A7B), publicada por el usuario sh0wie. Se trata de una arquitectura Mixture-of-Experts (MoE) de 95.000 millones de parámetros totales con aproximadamente 7.000 millones de parámetros activos por token (10 expertos activos de 512 por capa), pensada para ejecutarse en Apple Silicon.

La particularidad de esta build es la aplicación de REAP (pruning de expertos basado en uso real): se eliminan de forma uniforme 128 de los 512 expertos nativos MXFP4 de cada una de las 28 capas MoE, conservando 384 expertos por capa. El resultado ocupa 37,4 GiB en disco, lo que permite ejecutar el modelo en Macs de 48 GB de RAM (unos 40 GB con caché KV) manteniendo el 92,28 % de acuerdo de tokens con el modelo completo de 512 expertos.

Es relevante porque demuestra que es posible reducir el peso en memoria de un MoE grande sin recuantizar los tensores supervivientes (se copian byte a byte los expertos MXFP4 nativos) y con una pérdida de calidad medida y acotada, habilitando inferencia local de un modelo de 95B en hardware de consumo Apple.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mixture-of-Experts), 28 capas MoE, con capa MTP (multi-token prediction) |
| Parametros totales | 95B (95.000 millones) |
| Parametros activos | ~7B (10 expertos activos por token de 512 por capa) |
| Longitud de contexto | No disponible en la informacion proporcionada (se menciona escalado verificado hasta 512K tokens en pruebas del runtime) |
| Tipos de cuantizacion | 4-bit MXFP4 (expertos nativos) + tronco 4-bit affine; build Q4 MLX |
| Idiomas soportados | en, fr, de, es, pt, it, ja, ko, ru, zh |
| Licencia | mistral-5-ecosystem-open-weight-license |
| Formato de pesos | safetensors (MLX), 37,4 GiB en disco |

## Arquitectura y entrenamiento

El modelo base es Mistral 5 Nano (NemoChonk-95B-A7B-Preview), un Mixture-of-Experts con 95B parámetros totales y ~7B activos por token, con 28 capas MoE y una capa adicional de multi-token prediction (MTP) para decodificación especulativa. Cada capa MoE dispone de 512 expertos nativos en precisión MXFP4, de los que se activan 10 por token.

Esta build concreta aplica REAP (pruning de expertos): se perfila el uso real de expertos sobre 768.758 tokens de sesiones reales de programación multi-turno (Rust, Python, TypeScript, C++/Metal, shell, diffs y llamadas a herramientas), se eliminan los 128 expertos menos usados de cada capa (384 de 512 restantes de forma uniforme, incluida la capa MTP) y se copian los tensores MXFP4 supervivientes byte a byte sin recuantizar. Los pesos del router se reajustan ligeramente para que los expertos restantes compensen a los eliminados. La verificación se realiza sobre 64 trazas de código de 13 repositorios no vistos, midiendo acuerdo de tokens, divergencia KL y sondas de programación.

## Capacidades

- Generación de texto en 10 idiomas (en, fr, de, es, pt, it, ja, ko, ru, zh).
- Razonamiento y programación: la model card reporta 3/4 sondas de código superadas frente al modelo completo.
- Decodificación especulativa mediante capa MTP (multi-token prediction), con 2,34x de aceptación MTP-3 reportada.
- Compatible con tool calling y sesiones multi-turno con llamadas a herramientas (el perfilado de uso se hizo sobre trazas con tool calls).
- Contexto largo: el runtime chonkmetal reporta 12/12 recall exacto multi-needle entre 64K y 512K tokens reales sobre código fuente.
- Ejecución en Apple Silicon vía MLX (oMLX, mlx-lm, chonkmetal).

## Casos de uso

- Asistente de programación local en Mac: el modelo puede ejecutarse en un Mac de 48 GB con ~40 GB de RAM (incluida caché KV), ofreciendo generación de código y edición de código sin conexión a la nube, con 122,6 tok/s en coding solo según las mediciones de referencia en M4 Max.
- Revisión y edición de código en repositorios grandes: con recall exacto verificado hasta 512K tokens y caché de prefijo multi-turno del 99,4-99,7 %, es adecuado para analizar ficheros y repositorios extensos manteniendo contexto entre interacciones.
- Agentes multi-paso con tool calling: la capa MTP y el soporte de llamadas a herramientas permiten pipelines de agentes que encadenan búsquedas, ediciones y ejecuciones en sesiones multi-turno.
- Atención al cliente multilingüe: cubre 10 idiomas (incluido español) y conversaciones multi-turno con contexto largo, ejecutándose localmente sin enviar datos a terceros.
- Procesamiento por lotes en paralelo en un solo Mac: los benchmarks del runtime reportan 4 y 8 lanes concurrentes (259,3 tok/s y 290,4 tok/s agregados con chonkmetal), útil para servir varias peticiones simultáneas en un equipo de escritorio.
- Evaluación e investigación de técnicas de pruning MoE: al conservar los tensores MXFP4 sin recuantizar y documentar el acuerdo de tokens frente al modelo completo, sirve como referencia reproducible para estudiar el impacto del pruning de expertos.
- Despliegue en entornos con requisitos de privacidad: al ser inferencia 100 % local en Apple Silicon, encaja en escenarios donde no se permite enviar código o datos a APIs externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card sí reporta métricas de fidelidad frente al modelo completo de 512 expertos y velocidades de inferencia medidas en un Apple M4 Max (128 GB, 546 GB/s):

| Metrica | Valor |
|---|---|
| Acuerdo de tokens vs modelo completo (512 expertos) | 92,28 % |
| Divergencia KL vs modelo completo | 0,0329 |
| Sondas de programación superadas | 3/4 |
| Aceptación MTP-3 | 2,34x |
| Recall multi-needle (64K-512K tokens, chonkmetal) | 12/12 exacto |
| Aciertos de caché de prefijo multi-turno | 99,4 % - 99,7 % |

Velocidades de referencia en M4 Max (128 GB), con k=10 expertos activos por token, temperature=0 y prefill en frío:

| Runtime | Formato | Coding solo (mediana 4 sondas) | 4 lanes | 8 lanes | Prefill en frío (3,6K a 28K) |
|---|---|---|---|---|---|
| chonkmetal (lossless) | Q4 MLX + MTP-3 | 122,6 tok/s (pico 135,6) | 259,3 tok/s | 290,4 tok/s | 1.038 - 1.087 tok/s |
| chonkmetal (--turbo) | Q4 MLX + SafeHighK | 138,8 tok/s (pico 153,8) | 246,7 tok/s | 308,4 tok/s | 1.038 - 1.087 tok/s |
| oMLX v0.8.8 | Q4 MLX + Lightning MTP | 100,7 tok/s | 118,6 tok/s | 171,2 tok/s | 622 - 683 tok/s |
| llama.cpp | Q8_0 GGUF + MTP-3 | 57,4 tok/s | 76,8 tok/s | 100,4 tok/s | ~310 tok/s |

## Requisitos de hardware

- VRAM/RAM estimada: ~40 GB de RAM en Mac con caché KV para la build de 37,4 GiB; cabe en Macs de 48 GB y deja margen amplio en Macs de 64 GB o más.
- GPU recomendadas: Apple Silicon (los benchmarks de referencia son en Apple M4 Max de 128 GB). No hay datos para GPU NVIDIA/AMD en la información disponible.
- Cabe en GPU de consumo: sí, en Macs de 48 GB o superiores (no aplica a GPUs NVIDIA de consumo por el formato MLX).
- Opciones de despliegue: oMLX, mlx-lm y chonkmetal (repositorio github.com/eyaltoledano/chonkmetal); descarga con `hf download sh0wie/NemoChonk-Nano-95B-A7B-Preview-REAP-384-Q4-MXFP4-MTP-MLX`.
- Latencia y throughput: 122,6 tok/s en coding solo con chonkmetal (135,6 tok/s de pico), 259,3 tok/s con 4 lanes, 290,4 tok/s con 8 lanes, y prefill en frío de 1.038-1.087 tok/s en M4 Max. El fork de prefijo GPU zero-copy reporta 0,32 ms.
- Nota de memoria: en Macs de 48 GB se pasa de out-of-memory o swap intenso (con la build completa de 512 expertos) a velocidad Metal nativa.

## Comparativa con modelos similares

| Build | Tamano | RAM minima de Mac | Acuerdo vs stock | Coding | Runtimes |
|---|---|---|---|---|---|
| Full 512 (sin pruning) | 49,0 GiB | 64 GB | 100,0 % | 4/4 | oMLX, mlx-lm, chonkmetal |
| REAP-448 | 43,2 GiB | 64 GB | 94,8 % | 4/4 | oMLX, mlx-lm, chonkmetal |
| REAP-384 (esta ficha) | 37,4 GiB | 48 GB | 92,3 % | 3/4 | oMLX, mlx-lm, chonkmetal |
| REAP-384-Flex | 37,8 GiB | 48 GB | 94,8 % | 4/4 | chonkmetal |

La build REAP-384-Flex mantiene hasta 496 de 512 expertos en capas tempranas sensibles y todos los 512 en la capa MTP, podando capas intermedias hasta 288-352 expertos; con solo 0,4 GiB más logra un acuerdo del 94,8 % y 4/4 sondas de código, por lo que es la alternativa recomendada si se usa chonkmetal.

## Limitaciones y advertencias

- El pruning uniforme elimina 128 expertos por capa, incluidas capas tempranas sensibles y la capa MTP: el acuerdo de tokens baja al 92,28 % y se pierde 1 de 4 sondas de código frente al modelo completo.
- La cuantización Q4 MXFP4 y el pruning introducen degradación acumulada; para tareas de precisión alta conviene validar contra el modelo completo.
- Riesgo de alucinación inherente a los modelos de lenguaje; no hay datos específicos de tasas de alucinación en la información disponible.
- Licencia mistral-5-ecosystem-open-weight-license: es necesario revisar LICENSE.md para las restricciones de uso comercial antes de desplegar en producción.
- Formato MLX exclusivo para Apple Silicon: no es directamente ejecutable en GPUs NVIDIA/AMD sin conversión.
- El tamaño del repo (80,3 GB) y las cifras de parámetros provienen de la model card y de los metadatos; el recuento de parámetros aparece marcado como no verificado por Hugging Face.
- Solo se ha validado el rendimiento en Apple M4 Max; no hay datos de latencia en otros chips.

## Enlaces

- Hugging Face: https://huggingface.co/sh0wie/NemoChonk-Nano-95B-A7B-Preview-REAP-384-Q4-MXFP4-MTP-MLX
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Build completa 512 expertos: https://huggingface.co/sh0wie/NemoChonk-Nano-95B-A7B-Preview-Q4-MXFP4-MTP-MLX
- Build REAP-448: https://huggingface.co/sh0wie/NemoChonk-Nano-95B-A7B-Preview-REAP-448-Q4-MXFP4-MTP-MLX
- Build REAP-384-Flex: https://huggingface.co/sh0wie/NemoChonk-Nano-95B-A7B-Preview-REAP-384-Flex-Q4-MXFP4-MTP-MLX
- Runtime chonkmetal: https://github.com/eyaltoledano/chonkmetal
- Licencia: LICENSE.md (en el repositorio de Hugging Face)
