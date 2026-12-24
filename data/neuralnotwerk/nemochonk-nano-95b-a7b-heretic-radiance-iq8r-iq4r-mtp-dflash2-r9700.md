# NeuralNotwerk/NemoChonk-Nano-95B-A7B-Heretic-Radiance-IQ8R-IQ4R-MTP-DFlash2-R9700

## Resumen
NemoChonk-Nano-95B-A7B-Heretic-Radiance-IQ8R-IQ4R-MTP-DFlash2-R9700 es una compilación de pesos cuantizados en formato propietario Radiance (`.rad`) del modelo `synthetic0x/NemoChonk-Nano-95B-A7B-Heretic`, a su vez la versión "abliterated" (sin el condicionado de rechazo habitual) del `mistralai/NemoChonk-Nano-95B-A7B-Preview`. Lo publica el usuario NeuralNotwerk y está pensado específicamente para ejecutarse en la GPU AMD Radeon AI PRO R9700 (arquitectura RDNA4, 32 GB de VRAM) mediante la librería Radiance en ROCm.

El modelo es un transformer de tipo MoE (Mixture of Experts) de 95.000 millones de parámetros totales con 7.000 millones activos por token, lo que lo sitúa en una relación tamaño/eficiencia muy favorable para servidores de inferencia. Cada archivo `.rad` incluye dos drafters de decodificación especulativa seleccionables por configuración: la cabeza MTP propia de Mistral y el drafter DFlash2 de `tlwu`. Además, es multimodal (etiqueta de pipeline `image-text-to-text`) y admite cuantización híbrida: expertos en MXFP4 originales o remuestreados a IQ4R-V4 GPTQ, y capas densas/atención en int8 GPTQ.

Su interés radica en que demuestra que un MoE de casi 100.000 millones de parámetros puede servirse con dos GPUs de 32 GB cada una con latencias de primera ficha del orden de 0,9 s y caudales superiores a 2.200 tok/s agregados en carga concurrente, todo con licencia Mistral de pesos abiertos y una precisión calibrada (KL media de 0,0095 en el archivo de 8 bits).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mixture of Experts), multimodal imagen-texto |
| Parámetros totales | 95B |
| Parámetros activos | 7B por token |
| Longitud de contexto | Hasta ~600.000 tokens en dos R9700 con el archivo de 4 bits; ~445.000 en 8 bits (con las configuraciones incluidas) |
| Tipos de cuantización | IQ8R (8-bit GPTQ, experts MXFP4), IQ4R-V4 (4-bit trellis GPTQ), MXFP4 e int8 GPTQ en capas densas; 3-bit experts "próximamente" |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (licencia "other") |
| Formato de pesos | `.rad` (formato propietario de Radiance) |

## Arquitectura y entrenamiento

El modelo subyacente es `NemoChonk-Nano-95B-A7B-Preview` de Mistral, un transformer MoE con 95B parámetros totales y 7B activos por token, seguido de un tuneado de tipo "abliteration" (`Heretic`) por `synthetic0x` que elimina mecanismos de rechazo de contenido. NeuralNotwerk toma ese checkpoint y lo cuantiza con calibración real por capa (no redondeo directo) para la R9700. Los expertos enrutados se mantienen en los pesos MXFP4 originales de Mistral (en el fichero de 8 bits) o se re-cuantizan a IQ4R-V4 GPTQ (en el de 4 bits), mientras que atención, capas densas, expertos compartidos, proyecciones latentes y `lm_head` pasan a int8 GPTQ. Embeddings y torre de visión permanecen en BF16. La cabeza MTP propia se cuantiza también (draft head en 2 bits GPTQ) y se añade el drafter DFlash2 de `tlwu` dentro del mismo archivo, seleccionable mediante una línea de configuración.

La innovación clave es doble: por un lado, el empaquetado dual de drafters especulativos (MTP y DFlash2) dentro de un único `.rad`, y por otro, la cuantización híbrida que aprovecha que Mistral ya distribuye los expertos en 4 bits, de modo que el fichero "8-bit" solo cuantiza a 8 bits las capas que no estaban ya en baja precisión. El motor de ejecución es Radiance 2.12.0 sin modificar más un plugin adicional incluido en el repositorio (`plugin/`) que es imprescindible para cargar el archivo con doble drafter. No se han publicado datos sobre el número de tokens de entrenamiento ni sobre el dataset de calibración o alineación (RLHF/DPO) en la información disponible.

## Capacidades
- Generación de texto y razonamiento en modo de pensamiento ("thinking"), con etiquetas think internas.
- Generación de código y asistencia técnica; los benchmarks se hicieron con documentación y código fuente como entrada y la generación de un informe técnico como salida.
- Razonamiento matemático y científico (hay métricas separadas de drift para respuestas de matemáticas y ciencia).
- Capacidad multimodal imagen-texto: pipeline declarado `image-text-to-text` con torre de visión en BF16.
- Decodificación especulativa con dos drafters intercambiables (MTP y DFlash2), pensada para alta concurrencia.
- Modo "uncensored" / abliterated: el checkpoint Heretic ha eliminado condicionantes de rechazo, lo que amplía el espacio de respuestas posibles.
- Extracción de JSON con gramática restringida (DFlash2 rindió 350 tok/s frente a 318 con MTP en 8 streams en una prueba concreta).
- No se documenta explícitamente soporte de tool calling ni de agentes multi-paso en la información disponible, aunque la base Mistral general suele soportarlo.

## Casos de uso
- Servidores de inferencia concurrente en GPUs AMD: con dos R9700 y Radiance se alcanzan 2.230–2.441 tok/s agregados con 32–64 peticiones simultáneas, adecuado para plataformas de chat o backends de desarrollo.
- Atención al cliente multi-turno con contexto muy largo: con ~600.000 tokens de ventana en el archivo de 4 bits, el modelo puede mantener historiales extensos y documentación de producto sin recortar; la latencia de primera ficha medida es de 0,9 s en una petición y ~24 s con 32 concurrentes.
- Extracción estructurada con gramática JSON: escenarios de extracción de campos desde documentos técnicos o formularios, aprovechando DFlash2 con gramática restringida (350 tok/s en 8 streams con el archivo de 8 bits).
- Análisis de documentación y código a gran escala: con prompt de 500.000 tokens y primera ficha en ~70 s, sirve para auditoría de repositorios, generación de informes técnicos y resumen de corpus completos.
- Asistencia técnica multimodal: al soportar entrada imagen-texto, puede atender tareas de descripción o interpretación de capturas y diagramas técnicos junto con preguntas textuales.
- Investigación en seguridad de LLM: al tratarse de un modelo abliterated, es útil para estudiar mechansmos de rechazo, evaluar riesgos de contenido y medir el impacto de la abliteración en el rendimiento.
- Despliegue en estaciones de trabajo con GPU AMD de consumo profesional: la existencia de builds calibrados para RDNA4 (R9700) reduce la fricción de adoptar ROCm en producción frente a NVIDIA.

## Benchmarks y rendimiento
El autor no publica métricas de benchmarks estándar (MMLU, HumanEval, GSM8K). En su lugar, publica métricas de deriva frente al checkpoint BF16 de referencia y curvas de velocidad. Se reproducen aquí los datos disponibles.

Deriva respecto al checkpoint Heretic sin cuantizar:

| Categoría | Posiciones | KL media 8b / 4b | KL mediana 8b / 4b | Top-1 acuerdo 8b / 4b | Perplejidad 8b / 4b |
|---|---:|---:|---:|---:|---:|
| Respuestas y texto plano | 19.564 | 0,0095 / 0,0114 | 0,0006 / 0,0009 | 97,9% / 97,5% | x0,998 / x1,005 |
| Respuestas de matemáticas | 9.449 | 0,0165 / 0,0186 | 0,0003 / 0,0005 | 98,0% / 97,5% | x0,997 / x1,010 |
| Respuestas de ciencia | 5.225 | 0,0028 / 0,0039 | 0,0001 / 0,0002 | 98,3% / 97,9% | x0,999 / x1,002 |
| Respuestas de chat | 4.523 | 0,0033 / 0,0055 | 0,0017 / 0,0030 | 97,5% / 96,8% | x0,999 / x0,999 |
| Todo (incl. lado usuario) | 28.848 | 0,0666 / 0,0... (dato truncado) | no disponible | no disponible | no disponible |

Rendimiento de una sola petición con 1.024 tokens de salida (dos R9700 a 210 W, tensor parallel 2):

| Prompt (tokens) | 8-bit MTP | 4-bit MTP | 8-bit DFlash2 | 4-bit DFlash2 | Prompt tok/s (8b/4b) |
|---:|---:|---:|---:|---:|---:|
| 5k | 215 | 230 | 188 | 175 | 10.900 / 10.700 |
| 25k | 228 | 199 | 151 | 158 | 11.300 / 10.800 |
| 100k | 191 | 186 | 153 | 140 | 10.800 / 10.400 |
| 500k | 169 | 154 | 145 | 124 | 7.200 / 7.000 |

Rendimiento agregado con concurrencia (10k tokens de entrada, 2.048 de salida por petición, MTP):

| Peticiones | 8-bit tok/s | 4-bit tok/s | TTFT medio (8-bit MTP) |
|---:|---:|---:|---:|
| 1 | 189 | 216 | 0,9 s |
| 8 | 543 | 541 | 7,4 s |
| 16 | 670 | 672 | 13,6 s |
| 32 | 859 | 831 | 24,5 s |

Una vez todos los lotes están escribiendo simultáneamente, el modelo alcanza 1.606 / 1.538 tok/s con 16 peticiones (8b/4b) y 2.230 / 2.153 con 32; con 64 peticiones de una línea alcanza 2.272–2.441 tok/s.

## Requisitos de hardware
- Dos Radeon AI PRO R9700 de 32 GB son el objetivo de diseño; los archivos pesan 59,9 GB (8-bit) y 59,4 GB (4-bit), lo que cabe justo en dos tarjetas con margen para KV cache.
- Cada R9700 puede alimentarse a 210 W o a los 300 W por defecto; el autor estima un 10–25% más de rendimiento con la tarjeta sin limitar, aunque no lo midió.
- Se ha usado tensor parallel 2 sobre PCIe 5.0 x16 con KV cache en `fp8`/clase int8.
- Con el archivo de 8 bits y las configuraciones incluidas, la ventana útil llega a ~445.000 tokens; con el de 4 bits, ~600.000. El 3-bit (en preparación, ~47,6 GB) liberará más memoria.
- Motor de ejecución: Radiance 2.12.0 con plugin `plugin/` incluido en el repo; requiere ROCm/RDNA4. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, ya que el formato `.rad` es propietario.
- Latencia de primera ficha: 0,9 s con una petición de 10k tokens; ~70 s con un prompt de 500.000 tokens.
- No cabe en GPUs de consumo estándar de 24 GB ni en una sola tarjeta de 32 GB con KV cache de trabajo; el autor solo valida el par de R9700.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Heretic (base) | 95B totales / 7B activos | según base Mistral | safetensors / MXFP4 | mistral-5-ecosystem-open-weight-license | Checkpoint original sin cuantizar; requiere ~200 GB en BF16 |
| NemoChonk-Nano-95B-A7B-Preview (Mistral) | 95B / 7B | según base Mistral | safetensors / MXFP4 | mistral-5-ecosystem-open-weight-license | Versión oficial de Mistral; no abliterada |
| NemoChonk-Nano-95B-A7B-DFlash2 (tlwu) | 95B / 7B | según base Mistral | safetensors / MXFP4 | según base | Solo drafter DFlash2 |
| Esta build Radiance | 95B / 7B | ~445k–600k tokens en 2×R9700 | `.rad` propietario | mistral-5-ecosystem-open-weight-license | Doble drafter (MTP y DFlash2) + cuantización calibrada |

No se dispone de comparativas numéricas de MMLU, HumanEval o GSM8K entre estas variantes en la información disponible, por lo que la comparación se limita a parámetros, contexto, formato y licencia.

## Limitaciones y advertencias
- Licencia "other" (mistral-5-ecosystem-open-weight-license): conviene revisar el fichero `LICENSE.md` del repo antes de cualquier uso comercial, especialmente porque el modelo es un derivado abliterated editado por terceros.
- Modelo "uncensored" / abliterated: no aplica el filtrado de contenido estándar de Mistral y puede generar respuestas sensibles o inapropiadas; es responsabilidad del despliegue añadir salvaguardas.
- Riesgo de alucinación no evaluado en la información disponible; no hay benchmarks de verdad factual ni de seguridad.
- El archivo `.rad` requiere el plugin incluido en `plugin/`: el plugin propio de Radiance 2.12.0 no reconoce el formato con doble drafter, por lo que el despliegue puede fallar si se carga en una instalación sin el plugin.
- Idiomas soportados: no disponible.
- Longitud de contexto efectiva depende de la configuración de KV cache y del número de tarjetas; con una sola R9700 no se garantiza el contexto máximo.
- El fichero de 4 bits solo reduce ~1% el tamaño en disco respecto al de 8 bits, con menor precisión; la elección debe basarse en necesidad de contexto, no en ahorro de memoria.
- Los rendimientos publicados están medidos con tarjetas limitadas a 210 W; no se miden con la potencia de fábrica, por lo que los valores no son comparables directamente con despliegues a 300 W.
- Solo se valida en GPUs AMD RDNA4 (R9700); no es portable sin recompilar ni re-cuantizar a otro formato.
- En la tabla de deriva del README falta el dato de KL media para el conjunto completo "Todo (incl. lado usuario)", que aparece truncado en la información disponible.
- DFlash2 rinde mejor solo en un caso concreto (extracción JSON con gramática) pero MTP gana en el resto de pruebas.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/NeuralNotwerk/NemoChonk-Nano-95B-A7B-Heretic-Radiance-IQ8R-IQ4R-MTP-DFlash2-R9700
- Modelo base Heretic: https://huggingface.co/synthetic0x/NemoChonk-Nano-95B-A7B-Heretic
- Drafter DFlash2: https://huggingface.co/tlwu/NemoChonk-Nano-95B-A7B-DFlash2
- Modelo Mistral original: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Librería Radiance: https://codeberg.org/StillDeadcode/radiance
- Resultados crudos de benchmarks: https://huggingface.co/NeuralNotwerk/NemoChonk-Nano-95B-A7B-Heretic-Radiance-IQ8R-IQ4R-MTP-DFlash2-R9700/blob/main/eval/bench.jsonl
- Plugin necesario: https://huggingface.co/NeuralNotwerk/NemoChonk-Nano-95B-A7B-Heretic-Radiance-IQ8R-IQ4R-MTP-DFlash2-R9700/tree/main/plugin
- Licencia: https://huggingface.co/NeuralNotwerk/NemoChonk-Nano-95B-A7B-Heretic-Radiance-IQ8R-IQ4R-MTP-DFlash2-R9700/blob/main/LICENSE.md
