# sh0wie/NemoChonk-Nano-95B-A7B-Preview-Q6-MXFP4-MTP-MLX

## Resumen
NemoChonk-Nano-95B-A7B-Preview-Q6-MXFP4-MTP-MLX es una build MLX pre-cuantizada del modelo mistralai/NemoChonk-Nano-95B-A7B-Preview, un modelo de lenguaje Mixture-of-Experts (MoE) de 95.200 millones de parámetros totales con 6.700 millones activos por token, 512 expertos enrutados y 10 activos por token. La cuantización la firma el usuario sh0wie y está orientada a Apple Silicon mediante runtimes como chonkmetal, oMLX o mlx-lm.

La particularidad de esta build es que mantiene intactos al 100 % los expertos MoE nativos en MXFP4 (las 28 capas MoE del tronco y la capa MTP nativa `mtp.layer`) y los routers MoE en precisión completa, cuantizando únicamente el tronco denso a 6 bits afines con `group_size=64`. El resultado es un checkpoint de 50,12 GiB en disco que reduce el ancho de banda activo de decodificación un 53 % frente a BF16, con decodificación especulativa MTP integrada.

Es relevante porque demuestra una estrategia de cuantización selectiva: los expertos MoE ya están en 4 bits y solo representan el 17 % del ancho de banda activo, mientras que el tronco denso, con solo el 10 % del tamaño del fichero, supone el 80 % de los bytes leídos en cada paso de decodificación. El modelo soporta diez idiomas (en, fr, de, es, pt, it, ja, ko, ru y zh) y se distribuye bajo la licencia mistral-5-ecosystem-open-weight-license.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) sobre transformer híbrido: 31 capas recurrentes GDP, 9 capas de atención DSA, 4 capas FFN densas, expertos compartidos y capa MTP nativa |
| Parametros totales | 95.200 millones (95,2B) |
| Parametros activos | 6.700 millones (6,7B); 512 expertos enrutados, 10 activos por token |
| Longitud de contexto | Hasta 512K tokens verificados en pruebas de recall multi-needle (64K a 512K); ventana nativa no disponible de forma explícita |
| Tipos de cuantizacion | Tronco denso en 6 bits afines (`group_size=64`); expertos MoE en MXFP4 nativo sin recuantizar; routers MoE en precisión completa; existen builds Q8 y Q4 en la misma colección |
| Idiomas soportados | en, fr, de, es, pt, it, ja, ko, ru, zh |
| Licencia | mistral-5-ecosystem-open-weight-license (etiquetada como `other`) |
| Formato de pesos | MLX safetensors (11 shards, 50,12 GiB en disco); existen builds GGUF complementarias en la misma colección |

## Arquitectura y entrenamiento
El modelo base combina capas recurrentes GDP con capas de atención DSA y un bloque MoE con 512 expertos enrutados, de los que se activan 10 por token. Incluye además expertos compartidos y cuatro capas FFN densas. La build añade una capa MTP (multi-token prediction) nativa que habilita decodificación especulativa, con `mtp=3` como configuración medida en los benchmarks del autor.

La cuantización se diseñó para no degradar los expertos: el 90 % del tamaño del fichero (47,92 GB) corresponde a los 512 expertos enrutados, que ya estaban en MXFP4 y solo consumen 0,94 GB/token de ancho de banda activo. El tronco denso, que ocupa el 10 % del fichero, representa el 80 % de los bytes leídos por paso de decodificación; cuantizarlo a 6 bits afines reduce el ancho de banda activo hasta un 63 %. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base.

## Capacidades
- Generación de texto en diez idiomas (inglés, francés, alemán, español, portugués, italiano, japonés, coreano, ruso y chino).
- Razonamiento de múltiples pasos con modo de esfuerzo de razonamiento configurable (`reasoning_effort`).
- Generación y edición de código, con pruebas de coding canary superadas en 4 de 5 sondas.
- Decodificación especulativa mediante MTP (multi-token prediction) con profundidad configurable (`mtp=3`).
- Recuperación de información en contexto largo: 12 de 12 aciertos exactos en pruebas multi-needle de 64K a 512K tokens reales.
- Soporte de caché de prefijo multi-turno con tasas de acierto del 99,4 % al 99,7 %.
- Capacidad de bifurcación de prefijo en GPU sin copia (0,32 ms) para cuatro carriles paralelos.
- Servido multi-carril (4 y 8 carriles concurrentes) mediante runtimes compatibles.
- Tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponibles en la información proporcionada.

## Casos de uso
- Asistente de código local en Mac con Apple Silicon: con 50,13 GiB de pesos activos y decodificación de 76,8 a 79,0 tok/s en un M4 Max de 128 GB, el modelo permite autocompletado y edición de código en local sin depender de la nube.
- Edición de código sobre repositorios grandes: la ventana verificada de hasta 512K tokens reales permite pasar ficheros y contextos de proyecto completos en una sola petición, con recall exacto 12/12 en pruebas multi-needle.
- Servido concurrente de varios agentes o usuarios: el soporte de 4 y 8 carriles con caché de prefijo al 99,4-99,7 % y bifurcación de prefijo en 0,32 ms hace viable atender varias sesiones simultáneas sobre el mismo modelo cargado.
- Atención al cliente multilingüe: el soporte de diez idiomas y el contexto largo permiten conversaciones multi-turno con historial extenso y respuestas en el idioma del usuario.
- Procesamiento de documentos largos en local: la combinación de contexto de 512K tokens y 50,12 GiB en disco permite analizar contratos, informes o bases de código extensas en un único Mac de 96 o 128 GB.
- Pipelines de CI/CD con verificación de código: el modelo puede integrarse como paso de revisión o generación de parches en flujos automatizados, aprovechando el throughput de 205,9 tok/s en edición de código medido con chonkmetal.
- Investigación sobre cuantización selectiva de MoE: la build sirve como referencia reproducible para estudiar el impacto de cuantizar solo el tronco denso dejando los expertos MXFP4 intactos.

## Benchmarks y rendimiento
El autor publica mediciones de rendimiento en Apple M4 Max (128 GB, 546 GB/s) para esta build Q6 frente a BF16 y otras cuantizaciones del tronco:

| Configuracion del tronco | RAM activa | Mediana de decodificacion | Pico de decodificacion | Coding canary |
|---|---:|---:|---:|---|
| bf16 (safetensors original) | 55,68 GiB | 49,27 tok/s | 56,07 tok/s | 4/5 |
| Q8 MLX | 51,25 GiB | 68,27 tok/s | 77,14 tok/s | 3/4 (conjunto de 4 sondas) |
| Q6 MLX (esta build) | 50,13 GiB | 76,8 a 79,0 tok/s (en caliente) | 85,44 tok/s | 4/5 (supera `utf8`) |
| Q4 MLX | 48,96 GiB | 81,44 tok/s | 96,23 tok/s | 4/5 (supera `utf8`) |
| Hibrido Q4/Q6 (descartado) | 49,67 GiB | 63,47 tok/s | 68,78 tok/s | 3/5 (falla `utf8`) |

Comparativa de runtimes sobre el mismo checkpoint Q4 MLX de 49,0 GiB (temperatura 0, `reasoning_effort=low`, prefill en frío sin caché):

| Runtime | Coding en solitario (mediana) | Edicion de codigo | 4 carriles | 8 carriles | Prefill en frio (3,6K a 28K) |
|---|---:|---:|---:|---:|---:|
| chonkmetal (lossless exacto) | 122,6 tok/s (pico 135,6) | 205,9 tok/s (4,17 s) | 259,3 tok/s (65,8/carril) | 290,4 tok/s (36,3/carril) | 1.038 a 1.087 tok/s (28,2 s a 30,7K) |
| chonkmetal `--turbo` | 138,8 tok/s (pico 153,8) | 210,9 tok/s (8,46 s) | 246,7 tok/s (62,4/carril) | 308,4 tok/s (38,6/carril) | 1.038 a 1.087 tok/s |
| oMLX v0.8.8 | 100,7 tok/s | 129,7 tok/s (9,46 s) | 118,6 tok/s (32,1/carril) | 171,2 tok/s (23,5/carril) | 622 a 683 tok/s (45,3 s a 30,4K) |
| llama.cpp (Q8_0 GGUF + MTP-3) | 57,4 tok/s | no disponible | 76,8 tok/s | 100,4 tok/s | ~310 tok/s |

No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware
- VRAM/RAM estimada: 50,12 GiB de pesos en disco y 50,13 GiB de pesos activos en RAM; pico de memoria MLX medido de 53,3 a 54,1 GiB con `mtp=3`.
- GPU recomendadas: Apple Silicon de 96 GB o 128 GB (punto dulce de alta precisión); un Mac de 64 GB es viable pero ajustado.
- No cabe en GPU de consumo tipo RTX 4090 (24 GB) ni en GPUs de datacenter con menos de 80 GB en esta configuración; para CUDA existen builds GGUF complementarias en la misma colección.
- Opciones de despliegue: chonkmetal (recomendado por el autor para Apple Silicon, con carga MLX sin copia y prefill en ANE), oMLX v0.8.8, mlx-lm y llama.cpp (GGUF con MTP-3 y parche adaptativo).
- Latencia y throughput: 76,8 a 79,0 tok/s de mediana en decodificación de un solo flujo y pico de 85,44 tok/s con `mtp=3` en M4 Max de 128 GB; prefill en frío de 1.038 a 1.087 tok/s con chonkmetal; 290,4 tok/s agregados en 8 carriles (36,3 tok/s por carril).
- Memoria total en contexto largo: 63,0 GB de RAM total para 523.321 tokens reales en pruebas de chonkmetal.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento medido | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview Q6 MLX (esta build) | 95,2B totales / 6,7B activos | Hasta 512K verificados | 76,8-79,0 tok/s (mediana), pico 85,44 tok/s en M4 Max | mistral-5-ecosystem-open-weight-license | Hugging Face (303 descargas) |
| NemoChonk-Nano-95B-A7B-Preview Q8 MLX | 95,2B / 6,7B | No disponible | 68,27 tok/s (mediana), pico 77,14 tok/s | mistral-5-ecosystem-open-weight-license | Hugging Face |
| NemoChonk-Nano-95B-A7B-Preview Q4 MLX | 95,2B / 6,7B | No disponible | 81,44 tok/s (mediana), pico 96,23 tok/s | mistral-5-ecosystem-open-weight-license | Hugging Face |
| NemoChonk-Nano-95B-A7B-Preview BF16 (original) | 95,2B / 6,7B | No disponible | 49,27 tok/s (mediana), pico 56,07 tok/s | mistral-5-ecosystem-open-weight-license | Hugging Face (mistralai) |

No se dispone de datos de modelos de otros proveedores de categoría similar en la información proporcionada.

## Limitaciones y advertencias
- La cuantización del tronco a 6 bits puede introducir degradaciones menores de precisión; el autor reporta 4 de 5 sondas de coding canary superadas frente a 4 de 5 en BF16, pero no hay evaluación exhaustiva de calidad.
- La build está optimizada exclusivamente para Apple Silicon (MLX y chonkmetal); no es directamente desplegable en CUDA sin usar las builds GGUF complementarias.
- La licencia mistral-5-ecosystem-open-weight-license impone condiciones específicas de uso comercial que deben revisarse en el fichero LICENSE.md antes de producción.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad factual en la información disponible.
- El modo `--turbo` de chonkmetal sacrifica exactitud en el borrador especulativo a cambio de mayor throughput en solitario; el modo por defecto es lossless exacto.
- El pico de memoria de 53,3 a 54,1 GiB deja poco margen en Macs de 64 GB, especialmente con contextos largos (63,0 GB totales para 523K tokens).
- El recuento de parámetros no está verificado por la plataforma y no debe usarse para inferir tamaño de pesos o VRAM.
- No hay información sobre sesgos conocidos ni sobre el proceso de entrenamiento del modelo base.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/sh0wie/NemoChonk-Nano-95B-A7B-Preview-Q6-MXFP4-MTP-MLX
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Build Q8 MLX: https://huggingface.co/sh0wie/NemoChonk-Nano-95B-A7B-Preview-Q8-MXFP4-MTP-MLX
- Build Q4 MLX: https://huggingface.co/sh0wie/NemoChonk-Nano-95B-A7B-Preview-Q4-MXFP4-MTP-MLX
- Runtime chonkmetal: https://github.com/eyaltoledano/chonkmetal
