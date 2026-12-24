# wallawalla47/Swift-Qwen4-35B-A3B-FP8-Infernix

## Resumen

Swift-Qwen4-35B-A3B-FP8-Infernix es un artefacto de inferencia cuantizado en FP8 del modelo Swift-Qwen4-35B-A3B de UkisAI, un fine-tune de razonamiento eficiente del base Qwen4-35B-A3B de Qwen. Lo publica wallawalla47 en Hugging Face (13 de diciembre de 2026, actualizado el 21 de diciembre) y está empaquetado específicamente para Infernix, un motor de inferencia C++/CUDA de un solo GPU desarrollado por el mismo autor.

El modelo es un MoE multimodal (pipeline `image-text-to-text`) con 35.000 millones de parámetros totales y unos 3.000 millones activos por token, diseñado para ejecutarse en una sola NVIDIA RTX 5090 (32 GB) mediante expert offload: los aproximadamente 30 GiB de expertos enrutados en FP8 no caben junto al resto del modelo, por lo que se mantienen en RAM o SSD detrás de una caché de expertos en VRAM. El artefacto integra en dos ficheros el modelo de texto, el drafter MTP, el drafter DFlash2 de RadixArk, la torre de visión y cabezas auxiliares.

Su relevancia ahora es doble: por un lado, muestra una receta reproducible (y declarada bit-exact para los pesos principales) de cuantización FP8 con decodificación especulativa y offload de expertos; por otro, es un ejemplo de fine-tuning que reduce el número de tokens de razonamiento frente al modelo base, un parámetro cada vez más crítico en despliegues de producción con presupuesto de latencia y coste.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multilateral híbrida: capas de Gated DeltaNet y atención dispersa, más torre de visión; cabezas y embebidos por capa con tabla n-gram PLE |
| Parametros totales | 35.000 millones (MoE) |
| Parametros activos | 3.000 millones por token (denominación A3B) |
| Longitud de contexto | No indicada explícitamente; la configuración de pruebas usa `--max-context 32768` con KV cache en INT8 |
| Tipos de cuantizacion | FP8 para expertos enrutados y pesos principales; cabezas opcionales en 2 bits; KV cache en INT8; drafters re-cuantizados libremente |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.infernix` (formato propietario del motor Infernix), dos ficheros de 32 GB y 8,11 GB, más un JSON de conversión por tensor |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es una mezcla de expertos (MoE) de 35.000 millones de parámetros con 3.000 millones activos, con capas lineales recurrentes tipo Gated DeltaNet combinadas con atención dispersa, y un mecanismo de per-layer embeddings (PLE) que consulta una tabla n-gram de 160.003.584 filas. El fine-tune de UkisAI se centra en la eficiencia del razonamiento: según su model card, el modelo "piensa" con de forma notablemente menos tokens que el base. La conversión de wallawalla47 conserva bit a bit los pesos del modelo principal y de la torre de visión; sólo se re-cuantizan los drafters que proponen tokens para verificación. Los expertos enrutados, router, expertos compartidos, hyper-connections y torre de visión provienen de los bytes de Qwen; las proyecciones de atención (Gated DeltaNet y atención dispersa) son los valores BF16 propios de Swift.

El artefacto incluye además un drafter MTP (multi-token prediction) y el DFlash2 de RadixArk, habilitando decodificación especulativa con el motor Infernix. La tabla PLE n-gram no está incluida en el repositorio y debe descargarse aparte (volumen Qwen FP8 de 20,48 GB recomendado; existe un volumen BF16 P12 de 34,49 GB y una variante FP8 de RadixArk). El motor lee la tabla desde NVMe con `--ngram-volume` y opcionalmente la mantiene en RAM con `--ngram-residency`.

## Capacidades

- Generación de texto y razonamiento multi-paso con menos tokens de "pensamiento" que el modelo base.
- Modalidad imagen-texto: la conversión incluye la torre de visión del modelo.
- Decodificación especulativa integrada (drafters MTP y DFlash2), lo que acelera la generación en hardware Blackwell.
- Soporte de expert offload: expertos enrutados residentes en RAM o SSD tras una caché en VRAM.
- Compatibilidad con head drafting mediante `--lm-head-draft` (cabeza de propuestas incluida en el artefacto).
- Sidecar de "refusal-cut" opcional (ablation/refusal-cut-v1-qwen4-35b-a3b) para modificar la tasa de rechazos del modelo.
- Loop adapter opcional (Looped Qwen4-35B-A3B de Jason Titus, MIT): permite ejecutar capas intermedias repetidamente para aumentar razonamiento en tiempo de inferencia.
- Capacidades de atención con ventana efectiva de hasta 32.768 tokens en las pruebas documentadas.

## Casos de uso

- Despliegue local de alto rendimiento en una única RTX 5090: el offload de expertos permite ejecutar un MoE de 35B (activos 3B) en 32 GB de VRAM con el resto de pesos en RAM, útil para consulta y desarrollo en una estación de trabajo.
- Razonamiento con presupuesto de tokens reducido: el fine-tune de Swift piensa con menos tokens que el base, lo que reduce latencia y coste en tareas de análisis y clasificación razonada.
- Procesamiento de documentos con imagen: la torre de visión integrada permite extraer información de imágenes y PDFs escaneados en un flujo imagen-texto.
- Automatización de atención al cliente en multi-turno: ventanas de hasta 32.768 tokens con KV cache en INT8 para mantener conversaciones largas con contexto extenso.
- Investigación en decodificación especulativa: los drafters MTP y DFlash2 permiten medir ganancias de latencia en condiciones controladas con el motor Infernix.
- Evaluación de fine-tunes de razonamiento eficiente: el sidecar refusal-cut permite experimentar con tasas de rechazo sin reentrenar el modelo.
- Inferencia en entornos con presupuesto de VRAM ajustado mediante cuantización FP8 de expertos y cabezas en 2 bits, útil para prototipos en GPU consumer de gama alta (Blackwell).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a la card de UkisAI (Swift-Qwen4-35B-A3B) para método y benchmarks, pero no incluye números concretos.

## Requisitos de hardware

- VRAM estimada: 32 GB de VRAM en NVIDIA RTX 5090 (Blackwell, `sm_120a`); con `--max-context 32768` y KV cache INT8, la caché de expertos alberga 8.543 de los expertos enrutados, el resto reside en RAM o SSD.
- GPU recomendadas: NVIDIA RTX 5090; otras tarjetas no han sido probadas según el autor.
- No cabe en GPUs consumer de gama media o inferior: el artefacto ocupa 40,2 GB en disco y los expertos en FP8 suman aproximadamente 30 GiB, requiriendo offload.
- Opciones de despliegue: motor Infernix (release windows-2026.12.11, `main` en `3c059182d`), build C++/CUDA específico y no portable a otros motores habituales.
- Almacenamiento: se recomienda NVMe para el volumen n-gram (20,48 GB) y el artefacto principal (40,2 GB).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato de despliegue |
|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-FP8-Infernix | 35B (3B activos) | 32.768 (en configuración de pruebas) | Apache 2.0 | Motor Infernix, offload de expertos |
| Qwen4-35B-A3B-FP8-Infernix (base, de wallawalla47) | 35B (3B activos) | 32.768 (probable, no confirmado) | Apache 2.0 | Motor Infernix |
| Qwen4-35B-A3B-NVFP4-Infernix | 35B (3B activos) | no disponible | Apache 2.0 | Motor Infernix, NVFP4 |
| Swift-Qwen4-35B-A3B-FP8 (UkisAI, base del fine-tune) | 35B (3B activos) | no disponible | Apache 2.0 | Formato original del base (no especificado) |

Las diferencias entre estas variantes son de cuantización y de la conversión al formato Infernix; el modelo de referencia original es el Qwen4-35B-A3B de Qwen.

## Limitaciones y advertencias

- El propio autor advierte que el artefacto y su receta se hicieron con IA (mayoritariamente Claude Opus 5.5) y que es trabajo de aficionado, potencialmente incompleto o inexacto.
- `inference: false` en la metadata: el modelo no es ejecutable con herramientas estándar de Hugging Face; requiere el motor Infernix y su versión exacta.
- La tabla PLE n-gram no está incluida en el repositorio y debe descargarse por separado (20,48 GB adicionales, o 34,49 GB en BF16); sin ella el modelo no funciona correctamente.
- El autor sólo ha verificado el artefacto con el volumen n-gram Qwen FP8; otros volúmenes no se han probado con este checkpoint en particular.
- Sólo probado en RTX 5090; no hay garantía de funcionamiento en otras arquitecturas.
- Los idiomas soportados no están documentados; la composición del dataset de entrenamiento del fine-tune no se detalla.
- Posible alucinación y sesgos típicos de los modelos de lenguaje base, no cuantificados en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero el artefacto depende de un motor no estándar y de volúmenes operativos de terceros.
- La conversión re-cuantiza los drafters; las propuestas especulativas pueden no coincidir exactamente con el modelo sin cuantizar.
- La longitud de contexto no está declarada oficialmente; 32.768 es la configuración usada en las pruebas y no un límite conocido del modelo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/wallawalla47/Swift-Qwen4-35B-A3B-FP8-Infernix
- Motor Infernix (GitHub): https://github.com/Wallawalla47/Infernix
- Modelo base del fine-tune (UkisAI): https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Versión FP8 de UkisAI: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B-FP8
- Modelo Qwen4-35B-A3B original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Artefacto de referencia de wallawalla47: https://huggingface.co/Wallawalla47/Qwen4-35B-A3B-FP8-Infernix
- Volumen n-gram Qwen FP8: https://huggingface.co/Wallawalla47/Qwen4-35B-A3B-FP8-Infernix/blob/main/Qwen4-35B-A3B-FP8-Infernix.ngram
- Volumen n-gram BF16 P12: https://huggingface.co/Wallawalla47/Qwen4-35B-A3B-NVFP4-Infernix/blob/main/Qwen4-35B-A3B-BF16-P12.ngram
- Volumen n-gram RadixArk FP8: https://huggingface.co/Wallawalla47/Qwen4-35B-A3B-NVFP4-Dense8-Infernix/blob/main/Qwen4-35B-A3B-NVFP4-Infernix.ngram
- Drafter DFlash2 de RadixArk: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
