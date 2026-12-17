# WaveCut/Ternary-Bonsai-2-27B-NInfer-all

## Resumen

Ternary Bonsai 2 27B NInfer-all es un artefacto de inferencia en formato `.ninfer` (v3) publicado por WaveCut para su fork NInfer-all del motor NInfer. Empaqueta el modelo PrismML Ternary Bonsai 2 27B, una variante ternaria (2 bits por peso con una escala fp16 cada 128 columnas, rotación Hadamard) de un transformer de 64 capas derivado de Qwen3.8-27B, junto con su torre de visión, cabezas de decodificación especulativa (MTP y DFlash2) y una cabeza de propuesta para drafting.

El problema que resuelve es doble: por un lado, comprimir un modelo de 27.000 millones de parámetros en un único archivo de 8,87 GiB (9.520.051.456 bytes) que cabe en GPUs de consumo como la RTX 3090, RTX 4090, RTX 5090 y la RTX PRO 6000 Blackwell; por otro, ofrecer una ruta de despliegue reproducible con decodificación especulativa integrada sobre una ventana de contexto de 262.144 tokens.

Es relevante ahora porque demuestra que la cuantización ternaria con rotaciones Hadamard, combinada con drafters especializados (MTP y DFlash2), permite servir modelos de clase 27B multimodal en hardware de gama alta de consumo, algo que hasta hace poco requería GPUs de centro de datos. La licencia es Apache 2.0 y el repositorio acumula 13.623 descargas y 22 likes en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de 64 capas con bloques GDN (atención lineal) y proyecciones ternarias; derivada de Qwen3.8-27B |
| Parametros totales | 27B (según el nombre del modelo; no se detalla el desglose exacto) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | Ternaria `t2_g128_fp16` (códigos de 2 bits, una escala fp16 por cada 128 columnas, rotación Hadamard) en proyecciones de texto, cabeza de salida y embeddings; BF16/FP32 en controles GDN, normas, convolución, `A_log` y `dt_bias`; Q8 en cabeza MTP y proyección QKV fusionada de DFlash2; Q4 en el adaptador DFlash2; BF16 en la torre de visión (Qwen3.8-27B original) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | `.ninfer` v3 (archivo único de 9.520.051.456 bytes / 8,87 GiB), acompañado de informe de conversión, `SHA256SUMS` y `NOTICE` |

## Arquitectura y entrenamiento

El modelo subyacente es PrismML Ternary Bonsai 2 27B, una variante ternaria de Qwen3.8-27B con 64 capas. Las proyecciones de texto, la cabeza de salida y el embedding de tokens se almacenan en representación `t2_g128_fp16`: filas ternarias importadas sin redondeo (códigos de 2 bits) con una escala fp16 por cada grupo de 128 columnas, y rotación Hadamard aplicada. Cada proyección lleva asociado el vector de signos de su anchura de entrada, y el motor restaura cada fila de token recolectada usando los signos de la anchura oculta. Los controles GDN (`A/B`), normas, convolución, `A_log` y `dt_bias` se mantienen en BF16/FP32, restaurados según las convenciones del exportador de llama.cpp (cabezas de valor agrupadas, `w` en lugar de `1 + w`, `A_log` derivado de `-exp(A_log)`).

El artefacto incorpora dos mecanismos de decodificación especulativa: una cabeza MTP (ProCreations/Ternary-Bonsai-2-27B-MTP, cabeza de Qwen3.8-27B ajustada sobre características congeladas de Bonsai 2, en Q8) y un adaptador DFlash2 (ProCreations/Ternary-Bonsai-2-27B-DFlash2, adaptador de z-lab entrenado contra Bonsai 2, en Q4 con su proyección QKV fusionada en Q8). Además, se incluye una cabeza de propuesta formada por las filas `t2_g128_fp16` de la propia cabeza de salida para los 131.072 tokens más frecuentes del ranking de NInfer. Con el flag `--lm-head-draft`, los drafters puntúan sus candidatos sobre esta cabeza de propuesta en lugar de la completa: MTP decodifica un 4 % más rápido y acepta la misma proporción de borradores, mientras que DFlash2 no gana nada medible y sus perfiles no activan el flag. La torre de visión es la de Qwen3.8-27B original y la plantilla de chat es `qwen3_8.jinja` fijada por NInfer.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento en un modelo de clase 27B con 64 capas y ventana de 262.144 tokens.
- Procesamiento multimodal de imagen y texto (pipeline `image-text-to-text`), con torre de visión de Qwen3.8-27B.
- Decodificación especulativa integrada mediante cabeza MTP y adaptador DFlash2, con cabeza de propuesta opcional para acelerar el drafting.
- Inferencia de un solo flujo sobre la ventana completa de 262.144 tokens, según el perfil "all-round single stream" descrito por el autor.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo de pensamiento (etiquetas think): no disponible en la información proporcionada.

## Casos de uso

- Despliegue local de un modelo de 27B en GPU de consumo: el archivo único de 8,87 GiB permite cargar el modelo completo en una RTX 3090, RTX 4090, RTX 5090 o RTX PRO 6000 Blackwell usando la imagen Docker `ghcr.io/iamwavecut/ninfer-all`, sin necesidad de infraestructura de centro de datos.
- Análisis de documentos largos: la ventana de 262.144 tokens permite procesar contratos, informes o bases de código extensas en una sola pasada, manteniendo el contexto completo sin troceado.
- Procesamiento de imágenes con descripción textual: la torre de visión de Qwen3.8-27B habilita tareas de image-text-to-text como descripción de capturas, extracción de información de gráficos o moderación visual combinada con razonamiento textual.
- Aceleración de inferencia en producción: los perfiles con MTP y DFlash2 reducen la latencia de decodificación mediante drafting especulativo; el flag `--lm-head-draft` aporta un 4 % adicional en MTP sin pérdida de tasa de aceptación.
- Reproducción de experimentos de cuantización ternaria: el comando de conversión documentado (`python3 -m tools.convert --recipe bonsai2_27b_ternary ...`) permite a investigadores regenerar el artefacto a partir de los GGUF y safetensors originales, con `--device cuda` para codificar las partes Q8 en GPU.
- Investigación en decodificación especulativa: la combinación de MTP, DFlash2 y cabeza de propuesta en un mismo artefacto sirve como banco de pruebas para comparar estrategias de drafting sobre un modelo ternario de 27B.
- Evaluación de modelos ternarios frente a sus equivalentes en BF16/FP16: el artefacto permite medir el impacto de la cuantización `t2_g128_fp16` con rotación Hadamard en calidad y velocidad sobre hardware de consumo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el artefacto ocupa 8,87 GiB en disco; la VRAM necesaria para inferencia completa no se detalla, pero el tamaño del archivo sugiere que cabe en GPUs de 24 GB o más con margen para caché KV y buffers de trabajo.
- GPUs objetivo declaradas por el autor: RTX 3090, RTX 4090, RTX 5090 y RTX PRO 6000 Blackwell.
- Cabe en GPU de consumo: sí, en las cuatro GPUs anteriores según los tags y la documentación del repositorio.
- Opciones de despliegue: exclusivamente NInfer-all (rama `master` de `iamwavecut/ninfer-all`), disponible en releases de GitHub o mediante la imagen Docker `ghcr.io/iamwavecut/ninfer-all`. Las builds estándar de NInfer rechazan este archivo porque `t2_g128_fp16` y el auxiliar `hadamard_signs` Use solo existen en esa línea.
- Build compatible: `2026-12-17.4`.
- Latencia y throughput estimados: no disponibles; el único dato cuantitativo es que MTP decodifica un 4 % más rápido con `--lm-head-draft` manteniendo la tasa de aceptación de borradores.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ternary Bonsai 2 27B NInfer-all (este) | 27B | 262.144 | Ternaria `t2_g128_fp16` + Q8/Q4/BF16 | Apache 2.0 | Hugging Face, formato `.ninfer` v3, solo NInfer-all |
| prism-ml/Ternary-Bonsai-2-27B-gguf | 27B | no disponible | GGUF ternario | no disponible | Hugging Face, formato GGUF |
| ProCreations/Ternary-Bonsai-2-27B-MTP | 27B | no disponible | Q8 (cabeza MTP) | no disponible | Hugging Face, safetensors |
| ProCreations/Ternary-Bonsai-2-27B-DFlash2 | 27B | no disponible | Q4 + Q8 | no disponible | Hugging Face, adaptador |

Los tres modelos comparables son los propios componentes base del artefacto, no alternativas independientes; no se dispone de información sobre otros modelos ternarios de 27B con los que comparar parámetros, contexto, rendimiento y licencia.

## Limitaciones y advertencias

- Dependencia exclusiva de NInfer-all: las builds estándar de NInfer rechazan este archivo porque los tipos `t2_g128_fp16` y el auxiliar `hadamard_signs` Use no existen en el motor original. Es imprescindible usar la rama `master` de `iamwavecut/ninfer-all` o la imagen Docker correspondiente.
- La build compatible documentada es la `2026-12-17.4`; versiones anteriores del motor no cubren este artefacto.
- El autor advierte de que paga las GPU de NInfer-all de su bolsillo (varios cientos de dólares al mes) y busca patrocinadores a largo plazo, lo que introduce un riesgo de continuidad del soporte del motor.
- La cuantización ternaria con rotación Hadamard puede degradar la calidad frente a los pesos originales en BF16/FP16; no se han publicado benchmarks que cuantifiquen esa pérdida.
- No se dispone de información sobre sesgos, riesgo de alucinación, idiomas soportados ni restricciones adicionales de uso comercial más allá de la licencia Apache 2.0.
- El tamaño del repo es de 40,1 GB, muy superior al archivo `.ninfer` de 8,87 GiB, por lo que la descarga completa del repositorio puede ser innecesariamente costosa si solo se necesita el artefacto.
- El flag `--lm-head-draft` solo aporta beneficio medible en MTP (4 % más rápido); en DFlash2 no produce ganancia medible y sus perfiles lo dejan desactivado.
- La cabeza de propuesta cubre únicamente los 131.072 tokens más frecuentes del ranking de NInfer, por lo que los tokens fuera de ese conjunto no se benefician del drafting con `--lm-head-draft`.

## Enlaces

- Hugging Face: https://huggingface.co/WaveCut/Ternary-Bonsai-2-27B-NInfer-all
- Modelo base GGUF: https://huggingface.co/prism-ml/Ternary-Bonsai-2-27B-gguf
- Cabeza MTP: https://huggingface.co/ProCreations/Ternary-Bonsai-2-27B-MTP
- Adaptador DFlash2: https://huggingface.co/ProCreations/Ternary-Bonsai-2-27B-DFlash2
- NInfer (motor original): https://github.com/Neroued/ninfer
- NInfer-all (fork): https://github.com/iamwavecut/ninfer-all
- Release compatible: https://github.com/iamwavecut/ninfer-all/releases/tag/2026-12-17.4
- Commit de referencia: https://github.com/iamwavecut/ninfer-all/commit/2172a598
- Imagen Docker: `ghcr.io/iamwavecut/ninfer-all`
- Contacto para patrocinio: https://selit.ski/#contact
