# wallawalla47/Qwen3.8-Flash-Next-NVIDIA-NVFP4-Dense8-Infernix

## Resumen

Qwen3.8-Flash-Next-NVIDIA-NVFP4-Dense8-Infernix es una conversión cuantizada del modelo multimodal Qwen3.8-Flash-Next en formato NVFP4 publicado por NVIDIA, empaquetada por el autor independiente wallawalla47 para el motor de inferencia Infernix, escrito en C++/CUDA. El modelo combina una arquitectura MoE de 48 capas con 512 expertos enrutados por capa (top-10), un cabezal de visión y un drafter MTP, además de una tabla PLE de n-gramas de 320.001.536 filas que se almacena como volumen separado.

El objetivo de esta conversión es ejecutar un modelo MoE de gran tamaño en una única GPU RTX 5090 de 32 GB: los 24.576 expertos enrutados (63 GiB) residen en RAM de host fijada, una caché de VRAM mantiene los expertos calientes, la CPU calcula parte de los fallos de caché de cada capa y la tabla PLE de 52 GB se lee desde una unidad NVMe. Respecto a la conversión bit-exacta del mismo autor, esta variante almacena las proyecciones densas BF16 y el `lm_head` en 8 bits ("Dense8"), lo que reduce la lectura de pesos densos por token de ~8,6 GB a ~5,1 GB y acelera la decodificación entre un 18 % y un 136-160 tok/s frente a 108-131 tok/s en contextos de 8K a 250K tokens.

Es relevante porque demuestra una vía práctica de inferencia de modelos MoE de escala muy grande con cuantización NVFP4 en hardware Blackwell de consumo, a costa de una receta de conversión experimental y de un motor propietario. La propia model card advierte de que el artefacto, la receta y el motor se hicieron con ayuda de IA y de que es trabajo amateur, probablemente incompleto o no del todo exacto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (48 capas, 512 expertos enrutados por capa, top-10) con cabezal de visión, drafter MTP y tabla PLE de n-gramas separada |
| Parametros totales | no disponible (24.576 expertos enrutados, ~63 GiB en FP4/NVFP4) |
| Parametros activos | no disponible (top-10 de 512 expertos por capa) |
| Longitud de contexto | no disponible (se reportan mediciones de rendimiento hasta 250K tokens) |
| Tipos de cuantizacion | NVFP4 para expertos enrutados (bit-exacto respecto a NVIDIA), FP8 para la tabla PLE de n-gramas, BF16 densos y `lm_head` almacenados en 8 bits ("Dense8") |
| Idiomas soportados | no disponible |
| Licencia | NVIDIA Open Model License (license_name: nvidia-open-model-license), con aviso de atribución de NVIDIA y Qwen Community License 1.0 en el repositorio |
| Formato de pesos | `.infernix` (3 partes: 32 GB + 32 GB + 12,87 GB), volumen `.ngram` separado (52,43 GB), `.conversion.json`, sidecar `loop-adapter/` y sidecar opcional de ablación de rechazo |

## Arquitectura y entrenamiento

La arquitectura es un transformer MoE multimodal de 48 capas con 512 expertos enrutados por capa y selección top-10, lo que da 24.576 expertos enrutados en total. Incorpora un drafter MTP (multi-token prediction) para decodificación especulativa, un cabezal de visión para entradas de imagen y texto, y una tabla PLE (probablemente embeddings n-grama) de 320.001.536 filas que no forma parte de los ficheros del modelo, sino que se lee en bloques aleatorios de 4 KiB desde NVMe mediante `--ngram-volume`. El repositorio ofrece cinco volúmenes de esa tabla según formato de fila: FP8 con una escala única de NVIDIA (52,43 GB, recomendado), BF16 sin cuantizar (109,23 GB), BF16 P12 (81,92 GB), NVFP4 de NVIDIA FP4-Local (29,13 GB) y un cuarto formato cuyo tamaño no aparece en la documentación disponible.

Esta conversión conserva los expertos NVFP4 y la tabla de n-gramas FP8 bit a bit respecto al modelo base de NVIDIA (`nvidia/Qwen3.8-Flash-Next-NVFP4`) y recomprime las proyecciones densas BF16 y el `lm_head` a 8 bits. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO: el artefacto es una cuantización del modelo de NVIDIA y no aporta datos de entrenamiento propios. La decodificación especulativa puede además usar el drafter DFlash2 de Inco AI (`Qwen3.8-Flash-Next-DFlash2-Infernix`, 776 MB), que es un 8-11 % más rápido que el drafter MTP propio con `--draft-tokens auto` y hasta un 26 % en código muestreado.

## Capacidades

- Generación de texto y conversación multiturno.
- Entrada de imagen y texto (pipeline `image-text-to-text`), es decir, comprensión visual multimodal.
- Razonamiento y generación de código (se menciona un escenario de "sampled code" en las pruebas de decodificación especulativa).
- Decodificación especulativa mediante drafter MTP propio o drafter DFlash2 externo.
- Capacidades multilingues: no disponible.
- Tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Sidecar opcional de ablación de rechazo (`ablation/refusal-cut-v2-q38-flash-next-qad/`, 827 KB) con una puerta activable mediante `--dynamic-ablation on`.
- Adaptador de bucle opcional (`loop-adapter/`, Loop Qwen3.8-Flash-Next loop adapter de Jason Titus, licencia MIT).

## Casos de uso

- Inferencia local de una MoE de escala muy grande en una GPU de consumo: el modelo está empaquetado específicamente para ejecutarse en una RTX 5090 de 32 GB con expertos en RAM fijada y tabla PLE en NVMe, lo que permite acceder a una arquitectura de 512 expertos por capa sin clúster.
- Investigación sobre técnicas de offloading de expertos MoE: la combinación de caché de VRAM, cálculo parcial en CPU y lectura de n-gramas desde NVMe permite experimentar con políticas de caché y medir su efecto en tok/s en contextos de 8K a 250K tokens.
- Procesamiento de documentos con imágenes: al aceptar entrada de imagen y texto, puede usarse para tareas de imagen-a-texto en local, aunque no se detallan capacidades visuales concretas.
- Servicio de chat conversacional local con baja latencia: los datos reportados de 136-160 tok/s en contextos de 8K a 250K tokens son adecuados para atender peticiones interactivas en un único nodo.
- Evaluación de cuantizaciones y fidelidad de pesos: la comparación entre esta conversión Dense8 (perplejidad 4,654) y la bit-exacta (perplejidad 4,666) permite estudiar el impacto de recomprimir pesos densos a 8 bits.
- Pruebas de decodificación especulativa: el soporte de los drafters MTP y DFlash2 lo convierte en un banco de pruebas para medir aceleraciones de 8-26 % en decodificación.
- Ajuste de bucle o experimentos de control de rechazo: los sidecars opcionales de loop-adapter y de ablación de rechazo permiten llevar a cabo estos experimentos sin reentrenar el modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

Los únicos datos cuantitativos medidos son de rendimiento en el motor Infernix sobre la misma máquina y build:

| Metrica | Dense8 (este artefacto) | Bit-exacto (NVIDIA-NVFP4-Infernix) |
|---|---|---|
| Velocidad de decodificación (8K-250K contexto) | 136-160 tok/s | 108-131 tok/s |
| Latencia al primer token a 8K | no disponible (6-8 % antes que el bit-exacto) | referencia |
| Peso denso leído por token | ~5,1 GB | ~8,6 GB |
| Perplejidad | 4,654 | 4,666 |
| Aceleración con drafter DFlash2 vs MTP propio | 8-11 % (26 % en código muestreado) | - |

## Requisitos de hardware

- VRAM: el diseño apunta a una RTX 5090 de 32 GB; no se dispone de estimaciones para otras cuantizaciones. La tabla PLE se lee desde NVMe y los 24.576 expertos (63 GiB) residen en RAM de host fijada, por lo que también se requiere RAM de sistema abundante y almacenamiento NVMe para el volumen `.ngram` (52,43 GB en FP8).
- GPU recomendadas: RTX 5090 (Blackwell, 32 GB), requisito marcado por el tag `blackwell` y las instrucciones NVFP4. No se reportan resultados en A100, H100 ni RTX 4090.
- Cabida en GPU de consumo: sí, en RTX 5090 de 32 GB según la model card; no hay datos para GPUs con menos VRAM.
- Opciones de despliegue: exclusivamente el motor Infernix (`infernix-serve`), escribiendo en C++/CUDA. El repositorio indica `inference: false` en los metadatos estándar, y no hay formato GGUF ni soporte declarado para vLLM, llama.cpp, Ollama o TGI. Se necesita un build de Infernix posterior al 2026-10-31 para detección automática del drafter DFlash2.
- Latencia y throughput estimados: 136-160 tok/s de decodificación entre 8K y 250K tokens de contexto; el primer token llega 6-8 % más tarde en el modelo bit-exacto a 8K, igualándose a partir de 128K. Con DFlash2 se obtienen entre un 8 % y un 11 % más de velocidad (26 % en código muestreado).
- Almacenamiento: tres ficheros `.infernix` de 32 GB + 32 GB + 12,87 GB y un volumen `.ngram` de 52,43 GB (o el volumen alternativo elegido), más un `.conversion.json` de 906 KB.

## Comparativa con modelos similares

| Modelo | Cuantizacion | Velocidad decodificacion | Perplejidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este artefacto (Dense8, Infernix) | NVFP4 expertos + FP8 n-gram + densos 8 bits | 136-160 tok/s | 4,654 | NVIDIA Open Model License | Hugging Face, Infernix |
| Qwen3.8-Flash-Next-NVIDIA-NVFP4-Infernix (bit-exacto) | NVFP4 expertos + FP8 n-gram + BF16 densos | 108-131 tok/s | 4,666 | NVIDIA Open Model License | Hugging Face, Infernix |
| nvidia/Qwen3.8-Flash-Next-NVFP4 (base) | NVFP4 | no disponible | no disponible | NVIDIA Open Model License | Hugging Face |
| Qwen3.8-Flash-Next-DFlash2-Infernix | drafter especulativo (776 MB) | acelera 8-26 % al anterior | no aplica | no disponible | Hugging Face |

## Limitaciones y advertencias

- Trabajo amateur: la model card advierte explícitamente de que el artefacto, la receta de conversión, el motor y gran parte de la documentación se hicieron con IA y probablemente no estén completos ni sean del todo exactos.
- Riesgo de alucinación: inherente a modelos generativos; no se han publicado evaluaciones de seguridad, veracidad ni tasas de alucinación.
- Sesgos: no se dispone de información sobre sesgos conocidos.
- Idiomas: no disponibles; no se puede garantizar calidad multilingüe.
- Licencia: NVIDIA Open Model License, con atribución de NVIDIA y aviso de Qwen Community License 1.0 en el repositorio. Uso comercial permitido según los términos de la licencia, pero no se recogen las condiciones completas en la información disponible; conviene revisar el enlace oficial.
- No inventar ni asumir soporte de tool calling, agentes o funciones multimodales concretas: la información proporcionada no lo acredita.
- Dependencia total de Infernix: no hay formato GGUF ni soporte declarado en vLLM, llama.cpp o TGI, lo que reduce la portabilidad.
- Requisitos de infraestructura estrictos: RAM de host para 63 GiB de expertos, una unidad NVMe dedicada a la tabla PLE de 52,43 GB y, para usar DFlash2, un build concreto del motor (posterior al 2026-10-31).
- Los sidecars `loop-adapter/` y de ablación de rechazo son opcionales; se usan bajo responsabilidad de quien los activa y no se documentan en detalle.
- El volumen `.ngram` debe colocarse en NVMe y pasarse con `--ngram-volume`; el rendimiento depende de la latencia de lecturas aleatorias de 4 KiB.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/wallawalla47/Qwen3.8-Flash-Next-NVIDIA-NVFP4-Dense8-Infernix
- Modelo base: https://huggingface.co/nvidia/Qwen3.8-Flash-Next-NVFP4
- Motor Infernix: https://github.com/Wallawalla47/Infernix
- Conversión bit-exacta alternativa: https://huggingface.co/Wallawalla47/Qwen3.8-Flash-Next-NVIDIA-NVFP4-Infernix
- Table PLE FP8 (copia idéntica): https://huggingface.co/Wallawalla47/Qwen3.8-Flash-Next-NVIDIA-NVFP4-Infernix/blob/main/Qwen3.8-Flash-Next-NVIDIA-NVFP4-Infernix.ngram
- Tabla PLE BF16 y BF16 P12: https://huggingface.co/Wallawalla47/Qwen3.8-Flash-Next-FP8-Infernix
- Tabla PLE NVFP4 FP4-Local: https://huggingface.co/Wallawalla47/Qwen3.8-Flash-Next-NVIDIA-FP4-Local-Infernix
- Drafter DFlash2 para Infernix: https://huggingface.co/Wallawalla47/Qwen3.8-Flash-Next-DFlash2-Infernix
- Drafter DFlash2 original de Inco AI: https://huggingface.co/incoai/Qwen3.8-Flash-Next-DFlash2
- Licencia NVIDIA Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
