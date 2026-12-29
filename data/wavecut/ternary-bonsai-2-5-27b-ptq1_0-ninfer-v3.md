# WaveCut/Ternary-Bonsai-2.5-27B-PTQ1_0-NInfer-v3

## Resumen
Ternary Bonsai 2.5 27B PTQ1_0 NInfer-v3 es un artefacto de inferencia cuantizado a pesos ternarios (1,75 bits por peso) derivado de PrismML Ternary Bonsai 2.5 27B, preparado por WaveCut para su fork NInfer-all del motor NInfer v3. Empaqueta en un único fichero `.ninfer` de 6,17 GiB las proyecciones de texto en formato `gguf_ptq1_0` (bloques de 128 valores ternarios en 28 bytes con rotación Hadamard y escala en FP16), los controles GDN en BF16/FP32, la cabeza MTP en Q4_0, una cabeza de propuesta con los 131.072 tokens más frecuentes y la torre de visión en Q4/Q5/Q6/Q8. El modelo resuelve el problema de desplegar un modelo multimodal de 27B con ventana muy larga y baja huella de memoria en tarjetas de consumo: RTX 3090, RTX 4090, RTX 5090 y RTX PRO 6000. Es relevante ahora porque combina cuantización ternaria agresiva (~1,75 bpw), decodificación especulativa MTP sin drafter externo y soporte de imagen, algo poco común en modelos de este tamaño.

El modelo hereda la arquitectura de Qwen3.8-27B (64 capas, capas GDN con estado recurrente, torre de visión Qwen3.8-27B) y la cuantización ternaria de Bonsai 2.5. La licencia Apache 2.0 facilita el uso comercial, mientras que la dependencia estricta del fork de NInfer-all limita su portabilidad a otros motores.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer de 64 capas con capas GDN (Gated DeltaNet) y torre de visión Qwen3.8-27B, más cabeza MTP de una capa |
| Parámetros totales | 27B (sin recuento desglosado de parámetros no reperturbados en la model card) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible (los tags mencionan "longest windows", sin cifra explícita) |
| Tipos de cuantización | Ternaria PTQ1_0 (1,75 bpw) en proyecciones y embedding; BF16/FP32 en controles GDN; Q4_0 en cabeza MTP; Q4/Q5/Q6/Q8 en torre de visión |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.ninfer` (fichero único de 6.625.487.872 bytes, 6,17 GiB; basado en `gguf_ptq1_0`), con `SHA256SUMS` y `NOTICE` |
| Motores compatibles | NInfer-all (fork `iamwavecut/ninfer-all`, rama master). NInfer upstream rechaza el fichero |
| Repositorio | WaveCut/Ternary-Bonsai-2.5-27B-PTQ1_0-NInfer-v3 |
| Base | prism-ml/Ternary-Bonsai-2.5-27B-GGUF (quantizado) |
| Descargas / likes | 19.230 descargas; 3 likes |
| Fecha creación / actualización | 2026-11-24 / 2026-12-28 |

## Arquitectura y entrenamiento
El modelo parte de Ternary Bonsai 2.5 27B de PrismML, a su vez basado en Qwen3.8-27B, con proyecciones cuantizadas a valores ternarios mediante PTQ1_0 (bloques de 128 valores en 28 bytes, cinco dígitos en base 3 por byte más una escala binary16). Cada proyección aplica rotación Hadamard: la Use correspondiente guarda el vector de signos del ancho de entrada y el motor reconstruye cada fila de token con los signos del ancho oculto. Los controles del bloque GDN (normas, convolución, `A_log`, `dt_bias`) se conservan en BF16 (los controles F32 originales que BF16 representa de forma exacta) y FP32, siguiendo las convenciones del exportador de llama.cpp: cabezas de valor agrupadas, `w` en lugar de `1 + w` y `A_log` derivado de `-exp(A_log)`. La cabeza MTP es la del bloque 64 del GGUF `-mtp` de la release, con matrices en Q4_0 copiadas byte a byte y afinada por PrismML a partir de la cabeza de Bonsai 2. La cabeza de propuesta reutiliza las filas de la cabeza de salida para los 131.072 tokens más frecuentes del ranking de NInfer. La torre de visión es la de Qwen3.8-27B en formatos Q4/Q5/Q6/Q8. No hay datos en la model card sobre corpus de entrenamiento, número de tokens, RLHF/DPO ni proceso de cuantización paso a paso más allá de la conversión descrita.

## Capacidades
- Generación de texto y razonamiento dentro del contexto disponible (cifra no publicada).
- Procesamiento multimodal imagen-texto: pipeline `image-text-to-text` con torre de visión Qwen3.8-27B incluida.
- Decodificación especulativa mediante cabeza MTP integrada, sin drafter externo; opción `--full-draft-head` para usar la cabeza de salida completa en lugar de la cabeza de propuesta de 131.072 tokens.
- Modo "thinking" no documentado en la model card; el template fijado es `qwen3_8.jinja`.
- Llamada a herramientas y agentes: no documentado explícitamente en la model card.
- Multilingüe: no disponible.
- Ejecución optimizada para GPU de consumo con perfiles de ruta por dispositivo integrados en el motor.

## Casos de uso
- Asistentes multimodales en estación de trabajo: el modelo acepta imagen y texto con la torre de visión Qwen3.8-27B y cabe en 6,17 GiB de pesos, lo que permite imágenes y cadenas largas en una RTX 4090 o RTX PRO 6000 sin offload.
- Generación de código con latencia baja: la cabeza MTP permite decodificación especulativa integrada; en una solicitud de código se midieron 276, 293, 435 y 488 tok/s sobre RTX 3090, 4090, 5090 y PRO 6000 respectivamente (mediciones del 28 de diciembre de 2026, sesión única).
- Procesamiento de documentos extensos: la PTQ1_0 deja el mayor espacio libre entre las dos variantes ternarias de la release, lo que permite las ventanas más largas del motor, útil para resúmenes de informes legales o técnicos largos.
- Despliegue local en un solo usuario: el parque de tarjetas soportadas (3090, 4090, 5090, PRO 6000) cubre estaciones con una única GPU y perfil de ruta predefinido, sin requisitos de clúster.
- Investigación en cuantización extrema: al ser reproducible a partir de la receta `bonsai2_27b_ternary` con `tools.convert`, sirve como referencia para evaluar calidad de PTQ1_0 frente a PQ2_0 (perplejidad 6,667 frente a 6,665 en la release, con Bonsai 2 27B en 5,631).
- Evaluación comparativa de motores de inferencia: la ficha documenta diferencias entre NInfer upstream (que rechaza el fichero) y el fork `ninfer-all`, útil para pruebas de soporte de formatos cuantizados ternarios en artefactos reales.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card documento únicamente perplejidad y rendimiento de decodificación:

| Métrica | Valor |
|---|---|
| Perplejidad PTQ1_0 | 6,667 |
| Perplejidad PQ2_0 | 6,665 |
| Perplejidad Bonsai 2 27B (referencia) | 5,631 |
| Throughput (solicitud de código, RTX 3090) | 276 tok/s |
| Throughput (solicitud de código, RTX 4090) | 293 tok/s |
| Throughput (solicitud de código, RTX 5090) | 435 tok/s |
| Throughput (solicitud de código, RTX PRO 6000) | 488 tok/s |

Las cifras de throughput corresponden al estado de `master` en el commit `312a964da6` (noviembre de 2026) y al perfil de ruta por dispositivo del motor. No hay datos de MMLU, HumanEval, GSM8K ni comparativas contra modelos de referencia estándar.

## Requisitos de hardware
- VRAM estimada: ~6,17 GiB de pesos más los buffers de la torre de visión y del estado GDN; para ventanas largas hay que añadir la caché de contexto y preasignar espacio para las matrices temporales del motor. La model card no publica cifras de VRAM total.
- GPU recomendadas: RTX 3090, RTX 4090, RTX 5090 y RTX PRO 6000 (todas ellas con perfil de ruta integrado). Para arquitecturas Pascal y Volta se ofrece la imagen Docker `ghcr.io/iamwavecut/ninfer-all:cuda12.9`; el resto de tarjetas usa `cuda13.4`.
- Cabe en GPU de consumo: sí, en las tarjetas soportadas (24 GiB o más de serie); las RTX 3090 de 24 GiB son el mínimo mencionado.
- Opciones de despliegue: solo NInfer-all (rama master), binarios de GitHub Releases o imagen Docker `ghcr.io/iamwavecut/ninfer-all`. NInfer upstream no soporta el formato `gguf_ptq1_0` ni el auxiliar `hadamard_signs`. No hay indicios de soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: 276–488 tok/s de decodificación en un solo request de código según tarjeta (medido el 28 de diciembre de 2026). No se publica TTFT ni throughput con varios requests simultáneos.
- Nota de la model card: la variante PQ2_0 es más rápida con MTP, con varios requests concurrentes y en prompts; la PTQ1_0 es más rápida con un solo request sin drafter y admite ventanas más largas.

## Comparativa con modelos similares

| Modelo | Parámetros | Cuantización | Contexto | Licencia | Motor | Disponibilidad |
|---|---|---|---|---|---|---|
| Ternary Bonsai 2.5 27B PTQ1_0 (este) | 27B | Ternaria 1,75 bpw | no disponible | Apache 2.0 | NInfer-all | HF + releases del fork |
| Ternary Bonsai 2.5 27B PQ2_0 NInfer-all | 27B | Ternaria 2 bpw | no disponible | Apache 2.0 | NInfer-all | HF |
| Ternary Bonsai 2 27B NInfer-all | 27B | Ternaria (8,87 GiB) | no disponible | Apache 2.0 | NInfer-all | HF, con drafter DFlash2 |
| PrismML Ternary Bonsai 2.5 27B (GGUF base) | 27B | Ternaria PTQ | no disponible | Apache 2.0 | llama.cpp / NInfer upstream | HF (prism-ml) |

La diferencia más relevante frente a la variante original de PrismML es el formato `.ninfer` y el uso de `hadamard_signs`, que restringe el motor. La variante PQ2_0 difiere en bpw y en el compromiso throughput/contexto. Bonsai 2 27B ofrece menor perplejidad (5,631) y un drafter DFlash2 (276–488 tok/s en las mismas tarjetas), pero Bonsai 2.5 carece de adaptador DFlash2 y su cabeza MTP es la única opción de decodificación especulativa.

## Limitaciones y advertencias
- Compatibilidad restringida: el fichero solo funciona con NInfer-all; NInfer upstream lo rechaza por el formato `gguf_ptq1_0` y el auxiliar `hadamard_signs`. Los pipelines que ya usen NInfer estándar, llama.cpp, vLLM o TGI no podrán cargarlo sin conversión adicional.
- Reproducibilidad: el resultado de la conversión depende de una receta (`bonsai2_27b_ternary`) y de un commit concreto (`312a964da6`); las mediciones no garantizan el comportamiento en versiones futuras del motor.
- Riesgo de alucinación: no documentado por el autor; la cuantización a 1,75 bpw suele degradar precisión frente a pesos de mayor bit depth, y la perplejidad 6,667 frente a 5,631 de Bonsai 2 27B es una señal indirecta.
- Idiomas: no disponible; no hay información sobre cobertura multilingüe.
- Contexto: la model card menciona "longest windows" pero no cifra la longitud máxima efectiva ni si depende de la tarjeta.
- Desajuste de template: la release original trae el template de Qwen3.8-27B, mientras que este artefacto fija `qwen3_8.jinja`; conviene comprobar que las instrucciones de sistema se formatean como espera el modelo.
- Decodificación especulativa: la cabeza de propuesta usa solo los 131.072 tokens más frecuentes; si la distribución de salida cae fuera de ese conjunto, el rendimiento puede degradarse o requerir `--full-draft-head` con hasta 32 GiB de VRAM en tarjetas de consumo.
- Licencia: Apache 2.0 heredada del base; el fork NInfer-all y su hoja de ruta dependen de financiación personal, lo que puede afectar al mantenimiento a largo plazo.
- Sobre el benchmark: las cifras de throughput son de una única solicitud de código; no representan cargas concurrentes ni TTFT.

## Enlaces
- Ficha de Hugging Face: https://huggingface.co/WaveCut/Ternary-Bonsai-2.5-27B-PTQ1_0-NInfer-v3
- Modelo base (PrismML, GGUF): https://huggingface.co/prism-ml/Ternary-Bonsai-2.5-27B-GGUF
- Variante PQ2_0 de la misma release: https://huggingface.co/WaveCut/Ternary-Bonsai-2.5-27B-PQ2_0-NInfer-all
- Variante Bonsai 2 27B con drafter DFlash2: https://huggingface.co/WaveCut/Ternary-Bonsai-2-27B-NInfer-all
- Fork NInfer-all (GitHub): https://github.com/iamwavecut/ninfer-all
- Releases de NInfer-all: https://github.com/iamwavecut/ninfer-all/releases/latest
- Commit de referencia (`master`, noviembre de 2026): https://github.com/iamwavecut/ninfer-all/commit/312a964da666fbc9b4ea9c5fbdcb488116c4fe3e
- NInfer upstream: https://github.com/Neroued/ninfer
- Contacto del mantenedor (financiación): https://selit.ski/#contact
- Imagen Docker: `ghcr.io/iamwavecut/ninfer-all:cuda13.4` (y `cuda12.9` para Pascal y Volta)
- Pipeline en Hugging Face: `image-text-to-text` (librería `ninfer`)
