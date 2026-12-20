# WaveCut/Ternary-Bonsai-2-27B-NInfer-all

## Resumen

Ternary Bonsai 2 27B NInfer-all es un artefacto de inferencia en formato `.ninfer` (v3) publicado por WaveCut, derivado del modelo PrismML Ternary Bonsai 2 27B. El modelo combina pesos ternarios (codificación de 2 bits con una escala fp16 por cada 128 columnas) con rotaciones de Hadamard, lo que reduce el peso del fichero a 8,87 GiB y permite ejecutar un modelo de 27B en GPU de consumo como la RTX 3090, RTX 4090, RTX 5090 o RTX PRO 6000 Blackwell. La arquitectura subyacente es Qwen3.8-27B (64 capas), con torre de visión heredada de Qwen3.8-27B y soporte de entrada imagen-texto.

El artefacto es un merge que integra el modelo ternario base de PrismML, una cabeza MTP (multi-token prediction) de ProCreations y un adaptador DFlash2 para decodificación especulativa. Incluye además una cabeza de propuesta derivada de la propia output head para acelerar el borrador de tokens. El punto crítico es que solo funciona con NInfer-all, el fork de WaveCut del motor NInfer, ya que las builds estándar de NInfer rechazan el formato `t2_g128_fp16` y el uso auxiliar `hadamard_signs`.

La relevancia actual reside en que demuestra una ruta práctica para servir modelos de 27B con ventana de 262.144 tokens en hardware de consumo mediante cuantización ternaria agresiva más decodificación especulativa, algo inusual en el ecosistema open source. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3.8-27B (64 capas) con proyecciones ternarias, GDN y torre de visión |
| Parametros totales | 27B (modelo base Qwen3.8-27B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | Ternaria `t2_g128_fp16` (2 bits, escala fp16 por 128 columnas), BF16/FP32 en controles, Q8 en cabeza MTP y proyección QKV de DFlash2, Q4 en adaptador DFlash2 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.ninfer` v3 (fichero único de 9.520.051.456 bytes / 8,87 GiB); base en GGUF y safetensors |

## Arquitectura y entrenamiento

El modelo es un merge de tres componentes: el modelo ternario base `prism-ml/Ternary-Bonsai-2-27B-gguf`, la cabeza MTP `ProCreations/Ternary-Bonsai-2-27B-MTP` (cabeza de Qwen3.8-27B afinada sobre características congeladas de Bonsai 2, en Q8) y el adaptador `ProCreations/Ternary-Bonsai-2-27B-DFlash2` (adaptador de decodificación especulativa de z-lab, en Q4 con su proyección QKV fusionada en Q8). Las proyecciones de texto, la output head y el token embedding usan representación ternaria `t2_g128_fp16` importada sin redondeo desde PrismML y rotada con Hadamard; cada proyección conserva el vector de signos de su ancho de entrada y el motor restaura cada fila de token con los signos de ancho oculto. Los controles GDN A/B, normas, convolución, `A_log` y `dt_bias` se mantienen en BF16/FP32 siguiendo las convenciones del exportador de llama.cpp (cabezas de valor agrupadas, `w` en lugar de `1 + w`, `A_log` a partir de `-exp(A_log)`).

La torre de visión es la vanilla de Qwen3.8-27B (el mmproj de PrismML contiene los mismos pesos) y la plantilla de chat es `qwen3_8.jinja` fijada por NInfer. El artefacto incluye una cabeza de propuesta formada por las filas `t2_g128_fp16` de la output head para los 131.072 tokens más frecuentes del ranking de NInfer, copiadas byte a byte con la rotación de la cabeza. Con el flag `--lm-head-draft`, los borradores puntúan candidatos sobre esa cabeza de propuesta en lugar de la completa: MTP decodifica un 4% más rápido y acepta la misma proporción de borradores, mientras que DFlash2 no gana nada medible y deja el flag desactivado. No se detallan en la información disponible el volumen de tokens de entrenamiento ni el uso de RLHF o DPO del modelo base.

## Capacidades

- Generación de texto y razonamiento sobre ventanas de hasta 262.144 tokens.
- Entrada multimodal imagen-texto mediante la torre de visión de Qwen3.8-27B.
- Decodificación especulativa con MTP y DFlash2 para reducir latencia en generación autoregresiva.
- Cabeza de propuesta optimizada para los 131.072 tokens más frecuentes, con ganancia del 4% en MTP.
- Soporte de cuantización ternaria con rotación de Hadamard para reducir huella de memoria.
- No se documentan en la información disponible capacidades específicas de tool calling, function calling, agentes o modo de razonamiento extendido.

## Casos de uso

- Despliegue de un modelo de 27B en GPU de consumo: con 8,87 GiB de pesos, cabe en una RTX 3090, RTX 4090, RTX 5090 o RTX PRO 6000 Blackwell, permitiendo inferencia local de un modelo de 27B sin recurrir a GPUs de centro de datos.
- Procesamiento de documentos largos: la ventana de 262.144 tokens permite resumir, extraer información o responder preguntas sobre libros completos, contratos extensos o bases de código en una sola pasada.
- Análisis de imágenes con texto asociado: la torre de visión de Qwen3.8-27B habilita tareas de image-text-to-text como descripción de capturas, extracción de datos de formularios escaneados o preguntas sobre diagramas.
- Generación acelerada en tiempo real: el uso de MTP con `--lm-head-draft` (4% más rápido) y DFlash2 reduce la latencia en aplicaciones interactivas de chat o autocompletado.
- Evaluación de cuantización ternaria: sirve como banco de pruebas para investigadores que comparan la calidad de pesos ternarios `t2_g128_fp16` con rotación de Hadamard frente a cuantizaciones de 4 y 8 bits.
- Investigación en decodificación especulativa: la combinación de MTP y DFlash2 con una cabeza de propuesta parcial permite estudiar el compromiso entre tasa de aceptación de borradores y velocidad de decodificación.
- Servicio local con Docker: la imagen `ghcr.io/iamwavecut/ninfer-all` facilita el despliegue reproducible en entornos con GPU NVIDIA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 8,87 GiB de pesos en disco; la VRAM real depende del contexto activo y de las cachés KV, no cuantificadas en la información disponible.
- GPU recomendadas: RTX 3090, RTX 4090, RTX 5090 y RTX PRO 6000 Blackwell, según los tags y la documentación del artefacto.
- Cabe en GPU de consumo: sí, en las cuatro GPU anteriores.
- Opciones de despliegue: exclusivamente NInfer-all (fork de `iamwavecut/ninfer`, rama `master`), mediante build compatible `2026-12-18.13` o imagen Docker `ghcr.io/iamwavecut/ninfer-all`. Las builds estándar de NInfer rechazan el fichero.
- Latencia y throughput: no disponibles; solo se indica una mejora del 4% en decodificación MTP con `--lm-head-draft` y ninguna mejora medible para DFlash2.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ternary Bonsai 2 27B NInfer-all | 27B | 262.144 | Ternaria `t2_g128_fp16` + Q4/Q8 | Apache 2.0 | Solo NInfer-all |
| PrismML Ternary Bonsai 2 27B (GGUF) | 27B | no disponible | Ternaria (GGUF) | no disponible | llama.cpp y ecosistema GGUF |
| Qwen3.8-27B (vanilla) | 27B | no disponible | BF16 y cuantizaciones estándar | no disponible | Amplia (safetensors, GGUF) |

El artefacto de WaveCut se distingue por integrar MTP y DFlash2 en un único fichero y por su ventana de 262.144 tokens, pero pierde portabilidad al requerir un fork concreto del motor. El GGUF de PrismML es la alternativa más cercana en cuantización ternaria; Qwen3.8-27B vanilla es la referencia en precisión completa.

## Limitaciones y advertencias

- Dependencia estricta de NInfer-all: las builds estándar de NInfer rechazan el formato `t2_g128_fp16` y el uso auxiliar `hadamard_signs`; sin el fork no hay inferencia.
- La cuantización ternaria de 2 bits introduce pérdida de precisión frente al modelo base en BF16; no hay benchmarks publicados que cuantifiquen esa degradación.
- Riesgo de alucinación inherente a modelos de lenguaje de 27B, no evaluado en la información disponible.
- Idiomas soportados no documentados; no se puede garantizar cobertura multilingüe más allá de la del modelo base.
- La cabeza de propuesta solo cubre los 131.072 tokens más frecuentes del ranking de NInfer; tokens fuera de ese conjunto no se benefician del borrador.
- El proyecto depende de financiación personal del autor para alquiler de GPU; el soporte a largo plazo del fork no está garantizado.
- Licencia Apache 2.0 permite uso comercial, pero el despliegue requiere compilar o ejecutar el fork NInfer-all, con la carga operativa que implica.
- No se documentan capacidades de tool calling ni de agentes; no asumir su disponibilidad en producción.

## Enlaces

- Hugging Face: https://huggingface.co/WaveCut/Ternary-Bonsai-2-27B-NInfer-all
- Modelo base GGUF: https://huggingface.co/prism-ml/Ternary-Bonsai-2-27B-gguf
- Cabeza MTP: https://huggingface.co/ProCreations/Ternary-Bonsai-2-27B-MTP
- Adaptador DFlash2: https://huggingface.co/ProCreations/Ternary-Bonsai-2-27B-DFlash2
- NInfer-all en GitHub: https://github.com/iamwavecut/ninfer-all
- Build compatible: https://github.com/iamwavecut/ninfer-all/releases/tag/2026-12-18.13
- Commit de referencia: https://github.com/iamwavecut/ninfer-all/commit/2172a598
- NInfer upstream: https://github.com/Neroued/ninfer
- Contacto del autor: https://selit.ski/#contact
