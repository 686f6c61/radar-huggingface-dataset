# TheDrainFlorist/Qwen3.8-Flash-Next-VQ-5.5bpw

## Resumen

Qwen3.8-Flash-Next-VQ-5.5bpw es una compilación cuantizada mediante vector quantization (VQ) del modelo Qwen3.8-Flash-Next de Qwen, publicada por el usuario TheDrainFlorist. El modelo base es un Mixture-of-Experts (MoE) de tipo frontier con 180 000 millones de parámetros totales y 10 de 512 expertos activos, además de un mecanismo de n-gram PLE (per-layer embedding) de 51 200 millones de parámetros y capacidades de visión. Esta versión concreta pesa 59 759 152 787 parámetros almacenados (111,6 GiB) y está pensada para ejecutarse en máquinas Apple Silicon de 128 GB de memoria unificada.

La relevancia de esta ficha radica en que permite ejecutar un modelo MoE de escala frontier en hardware de consumo de gama alta (Mac Studio/MacBook Pro con M4 Max o M3 Ultra), algo que con los pesos originales en bf16 sería inviable. La compilación utiliza cuantización vectorial con codebooks de d=2/K=1024 para los expertos MoE (filas empaquetadas a 10 bits) y d=8/K=4096 para el PLE, con una asignación plana de bits. Incluye el runtime VQ dentro del checkpoint como `model.py`, por lo que no requiere parches sobre `mlx-lm` para la parte de cuantización, aunque sí necesita una versión de `mlx-lm` con la arquitectura `qwen4_exp` (PR #1788, aún sin fusionar en la fecha indicada) o bien el runtime Knurlogic 0.1.3 o superior.

El modelo está licenciado bajo qwen-community-1.0, solo declara inglés como idioma soportado y su pipeline es text-generation con capacidades adicionales de visión. Es una compilación de nicho, orientada a experimentación en Apple Silicon, no a despliegue en producción con GPUs NVIDIA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (arquitectura `qwen4_exp`), con PLE n-gram por capa y visión |
| Parametros totales | 180B en el modelo base; 59 759 152 787 parametros almacenados en esta compilacion cuantizada |
| Parametros activos | 10 de 512 expertos (MoE); PLE de 51,2B n-gram |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Vector quantization (VQ): expertos MoE a d=2/K=1024 (10 bits empaquetados), PLE a d=8/K=4096; etiqueta 8-bit; asignacion plana |
| Idiomas soportados | en (ingles) |
| Licencia | qwen-community-1.0 (etiquetada como "other" en Hugging Face) |
| Formato de pesos | safetensors (libreria mlx), con `model.py` incluido en el checkpoint |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-Flash-Next es un transformer con arquitectura Mixture-of-Experts: 180 000 millones de parámetros totales con 10 expertos activos de un total de 512, lo que reduce el coste computacional por token manteniendo una capacidad de representación muy alta. Incorpora además un mecanismo PLE (per-layer embedding) basado en n-gramas de 51 200 millones de parámetros, que hashea tokens en tablas de embeddings por capa. Esta compilación cuantizada conserva esa arquitectura y sustituye la cuantización afín tradicional por vector quantization con codebooks: d=2/K=1024 para los expertos (filas empaquetadas a 10 bits) y d=8/K=4096 para el PLE.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base. La innovación técnica destacable de esta compilación es el runtime VQ embebido en el propio checkpoint (`model.py`), que se ejecuta sobre `mlx-lm` estándar sin parches, y la inclusión de un cabezal MTP (`mtp-head-q6.safetensors`) para decodificación especulativa en las revisiones que lo incluyen. El autor documenta además optimizaciones de kernels (ocupación de threadgroups, lecturas de activación directas a dispositivo, reducción simd_sum) con verificación de equivalencia bit a bit o a 1 ULP, y una mejora medida de decodificación de 17,4 a 18,8 tok/s (+8%) en M3 Ultra.

## Capacidades

- Generación de texto conversacional y continuaciones de texto de formato largo.
- Razonamiento y matemáticas derivados del modelo base (no se detallan benchmarks específicos).
- Generación de código, aunque no se documenta soporte explícito de tool calling en esta compilación.
- Capacidades de visión, ya que el modelo base las incluye y el bundle carga tanto bajo `mlx-lm` como bajo `mlx_vlm`.
- Decodificación especulativa mediante cabezal MTP en las revisiones que incluyen `mtp-head-q6.safetensors`.
- Ejecución distribuida entre dos o más Macs mediante Knurlogic (cluster mode).
- Soporte multilingüe limitado: la model card solo declara inglés.

## Casos de uso

- Experimentación local con modelos frontier en Apple Silicon: un Mac con 128 GB de memoria unificada puede cargar los 111,6 GiB de pesos y ejecutar inferencia sin GPU dedicada, lo que permite probar un MoE de 180B en un equipo de sobremesa.
- Investigación sobre cuantización vectorial: sirve como referencia práctica para comparar VQ frente a cuantización afín en términos de perplejidad, latencia y uso de memoria en el mismo hardware.
- Desarrollo de pipelines de generación de texto en local para prototipos que requieran privacidad de datos, sin enviar prompts a APIs externas.
- Evaluación de decodificación especulativa: el cabezal MTP permite medir tasas de aceptación y throughput en un entorno controlado, con la advertencia de que exo sirve peticiones secuencialmente cuando MTP está activo.
- Procesamiento de documentos con componente visual: al cargar bajo `mlx_vlm`, puede emplearse para tareas de descripción de imágenes o extracción de información de capturas y PDFs renderizados, siempre que se valide la calidad en inglés.
- Clústeres domésticos de inferencia: con Knurlogic se puede repartir el modelo entre dos o más Macs, útil para laboratorios que ya dispongan de varios equipos Apple y quieran servir un modelo grande sin comprar GPUs NVIDIA.
- Fine-tuning o adaptación ligera sobre la representación cuantizada: aunque no se documenta soporte oficial, el formato safetensors y la compatibilidad con MLX permiten experimentar con LoRA sobre las capas no cuantizadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible. Los únicos datos de rendimiento medidos que aparecen en la model card son de velocidad:

| Metrica | Valor | Contexto |
|---|---|---|
| Throughput de decodificacion | 17,4 -> 18,8 tok/s (+8%) | M3 Ultra, comparativa A-B-A de kernels MoE |
| Throughput con exo (2.1bpw) | 23,7-25,5 tok/s | Rung 2.1bpw, aceptacion 0,82-0,88 |
| Memoria residente extra con MTP | ~2,2 GiB | Decodificacion especulativa activada |
| Aceleracion de prefill | hasta 1,46x | Kernels de codebook grandes en geometrias afectadas |
| Aceleracion de prefill (subvector ragged) | hasta 1,34x | Geometrias afectadas |

## Requisitos de hardware

- VRAM/memoria unificada: aproximadamente 111,6 GiB de pesos, más overhead de runtime; el autor indica que encaja "justo" en máquinas de 128 GB.
- GPU recomendadas: Apple Silicon de gama alta, en concreto M3 Ultra o M4 Max con 128 GB de memoria unificada; no se documenta soporte para CUDA.
- Cabe en GPU de consumo: sí, en Mac con 128 GB de memoria unificada; no en GPUs NVIDIA de consumo por falta de soporte MLX.
- Opciones de despliegue: `mlx-lm` (con la arquitectura `qwen4_exp` del PR #1788), `mlx_vlm`, Knurlogic 0.1.3 o superior, y exo (fork `mtp-stage1`) para clústeres multi-Mac.
- Latencia y throughput: 17,4-18,8 tok/s de decodificación en M3 Ultra según la model card; 23,7-25,5 tok/s con exo en el rung 2.1bpw. No se documenta latencia de prefill absoluta.
- Requisito crítico: Knurlogic 0.1.3 o superior (o un `mlx-lm` con la corrección de hash del PLE) para evitar que el modelo lea filas de embedding incorrectas y degrade la salida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-VQ-5.5bpw (esta ficha) | 180B totales / 10 de 512 activos; 59,7B almacenados | no disponible | qwen-community-1.0 | Hugging Face, 56 descargas | Solo Apple Silicon, requiere runtime especifico |
| Qwen3.8-Flash-Next (base) | 180B totales / 10 de 512 activos | no disponible | qwen-community-1.0 | Hugging Face | Pesos originales, sin cuantizar; requiere mucho mas hardware |
| Compilaciones afines del mismo autor | no disponible | no disponible | qwen-community-1.0 | Hugging Face | Mismo tooling, comparadas en la model card pero sin datos publicos de calidad |

No se dispone de información suficiente para comparar con alternativas de otros fabricantes en la misma categoría (por ejemplo, otros MoE de 100B-200B) con datos verificables.

## Limitaciones y advertencias

- Solo declara soporte de inglés; el rendimiento en castellano no está validado y probablemente sea inferior.
- Riesgo de alucinación inherente a los modelos generativos; no se documentan evaluaciones de fidelidad.
- La licencia qwen-community-1.0 puede imponer restricciones al uso comercial; es necesario revisar el archivo LICENSE antes de desplegar en producción.
- Requiere Knurlogic 0.1.3 o superior, o un `mlx-lm` con la corrección del hash del PLE; con versiones anteriores el modelo carga pero genera salida degradada.
- La arquitectura `qwen4_exp` no está en ninguna versión publicada de `mlx-lm`; hay que instalar el PR #1788 desde Git hasta que se fusione.
- El uso con MTP y exo sirve peticiones secuencialmente, por lo que no es adecuado para cargas concurrentes o multiagente.
- La compilación está pensada para Apple Silicon exclusivamente; no hay soporte CUDA ni ROCm documentado.
- El repositorio tiene solo 56 descargas y 0 likes, por lo que la validación comunitaria es mínima.
- El ajuste en 128 GB es "justo" según el autor; prompts largos pueden provocar picos de memoria si no se limita la caché de buffers de MLX.
- No se documentan sesgos específicos del modelo base ni evaluaciones de seguridad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TheDrainFlorist/Qwen3.8-Flash-Next-VQ-5.5bpw
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Herramienta VQLab: https://github.com/noahzelezny/VQLab
- Runtime Knurlogic: https://github.com/noahzelezny/Knurlogic
- PR de arquitectura `qwen4_exp` en mlx-lm: https://github.com/ml-explore/mlx-lm/pull/1788
- Fork de exo con soporte MTP: https://github.com/noahzelezny/exo
