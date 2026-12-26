# nxtlvltech/NemoChonk-Nano-95B-A7B-B-Line

## Resumen

NemoChonk-Nano-95B-A7B-B-Line es una colección unificada de cuantizaciones y complementos opcionales del modelo base `mistralai/NemoChonk-Nano-95B-A7B-Preview`, publicada por el usuario `nxtlvltech` (Mark Abass) el 23 de diciembre de 2026. El modelo original es un Mixture-of-Experts de 95.000 millones de parámetros totales con 7.000 millones activos por token, orientado a generación de texto e imágenes (pila de visión Pixtral) y con una ventana de contexto declarada de hasta 1 millón de tokens.

La aportación de este repositorio no es el entrenamiento del modelo, sino el empaquetado de pesos cuantizados (MXFP4, Q8_0, IQ3_S, IQ2_S y mezclas) y de artefactos auxiliares (borrador de decodificación especulativa DBlaze-V2, torre de visión cuantizada y un injerto Engram L1) optimizados para GPUs Intel Arc Pro B70 y B60 mediante el motor B-Line, que usa SYCL. El repositorio ocupa 105,7 GB y contiene dos paquetes principales: `MXFP4-Q8` (51,34 GiB) y `2xB60-Mixed` (41,42 GiB).

Es relevante porque documenta una ruta de despliegue de un MoE de 95B en hardware Intel de consumo profesional, con cifras de rendimiento, divergencia KL respecto a BF16 y pruebas de recuperación en contexto largo (NIAH). No obstante, los metadatos del Hub informan de 709.260.544 parámetros en los pesos publicados, lo que no concuerda con el etiquetado de 95B y conviene verificar antes de planificar un despliegue.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido GDP + DSA Sparse Attention, con torre de visión Pixtral opcional; 28 capas, 512 expertos, activación ReLU² |
| Parámetros totales | 95B según la model card; los metadatos del Hub informan de 709.260.544 parámetros en los pesos publicados (discrepancia no resuelta) |
| Parámetros activos | 7B (A7B) |
| Longitud de contexto | Hasta 1M de tokens según las pruebas declaradas (NIAH 4/4 a 2.013 tokens en la variante de 2×B70); ventanas operativas medidas de 4K a 256K y de 4K a 128K en el paquete para B60 |
| Tipos de cuantización | MXFP4, Q8_0, IQ3_S, IQ2_S, mezcla mixta 2xB60-Mixed; acompañantes en BF16, Q8-g128, Q8_0, Q4_K_M |
| Idiomas soportados | en, fr, de, es, pt, it, ja, ko, ru, zh |
| Licencia | mistral-5-ecosystem-open-weight-license (otra, con LICENSE.md propio) |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

El modelo base es un Mixture-of-Experts de 95B totales y 7B activos, con 28 capas y 512 expertos por capa y activación ReLU². La model card cita además "hybrid GDP" y "DSA Sparse Attention", dos componentes de atención de los que no se detalla la implementación. El repositorio añade tres piezas satélite: una torre de visión Pixtral de 30 capas con protección de valores atípicos (Q8-g128, más 9 capas en BF16 y 62 en F32), un borrador de decodificación especulativa DFlash2 (DBlaze-V2) con 0,709B de parámetros entrenado sobre 48.000 trayectorias on-policy con etiquetas think y auditoría de contaminación declarada como superada, y un injerto Engram L1 de 72,05 MiB.

Los datos de entrenamiento del modelo base no están disponibles en la información proporcionada: no se especifican número de tokens, composición del dataset ni si hubo RLHF, DPO u otras etapas de alineamiento. Las cuantizaciones publicadas no implican reentrenamiento; según la model card, los paquetes se validan midiendo divergencia KL media frente a BF16 (0,00467 en MXFP4-Q8 y 0,05681 en 2xB60-Mixed) y pruebas de recuperación en contexto largo.

## Capacidades

- Generación de texto conversacional multilingüe en diez idiomas (en, fr, de, es, pt, it, ja, ko, ru, zh).
- Razonamiento de varios pasos con etiquetas think, explotadas por el borrador DBlaze-V2 entrenado sobre trayectorias con esas etiquetas.
- Visión y respuesta visual a preguntas mediante la torre Pixtral incluida como complemento opcional (la model card declara 3/3 aciertos en preguntas visuales y 0,0 % de regresión en tareas solo de texto).
- Decodificación especulativa con el borrador DFlash2DraftModel de 0,709B, con GGUFs propios para llama.cpp.
- Recuperación en contexto muy largo: la model card informa de NIAH 4/4 a 2.013 tokens y de superación de NIAH a 128K.
- Etiquetas de la model card que apuntan a soporte multimodal y a decodificación especulativa, pero no se documentan de forma explícita el tool calling, el function calling ni el uso como agente.

## Casos de uso

- Atención al cliente multilingüe: el modelo cubre diez idiomas y mantiene ventanas de hasta 256K tokens, adecuadas para conversaciones multi-turno con historial extenso y documentación adjunta.
- Generación y revisión de código asistida por especulación: con el borrador DBlaze-V2 se alcanzan 238 tok/s en 4×Arc Pro B70 y 176,4 tok/s en 2×B70 con decodificación especulativa, lo que hace viable la autocompletación interactiva y la revisión por lotes.
- Análisis de documentos largos: la ventana declarada de hasta 1M tokens permite resumir y consultar contratos, informes técnicos o expedientes sin fragmentación manual.
- Procesamiento de documentos escaneados e imágenes técnicas: la torre Pixtral opcional añade respuesta visual a preguntas y puede cargarse en GPU (84,1 ms en caliente, 1,71 GiB extra en la tarjeta 0) o descargarse a CPU sin consumo de VRAM adicional.
- Despliegue en infraestructura Intel: el motor B-Line (SYCL, Apache-2.0) permite ejecutar el modelo en 2× o 4× Arc Pro B70 (32 GB) y en 2× Arc Pro B60 (24 GB) con paquetes de 51,34 GiB y 41,42 GiB respectivamente.
- Escenarios de búsqueda y aumento de contexto con el injerto Engram L1: el complemento de 72,05 MiB se integra sobre los pesos existentes para trabajar con memoria de recuperación externa.
- Generación de texto en entornos con presupuesto de memoria estricto: las variantes GGUF (Q8_0, IQ3_S, IQ2_S) permiten ejecutar el modelo cuantizado en llama.cpp o en el motor de referencia del proyecto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible (no hay MMLU, HumanEval, GSM8K ni puntuaciones equivalentes). La model card sí ofrece métricas de sistema y de calidad de cuantización:

| Configuración | Paquete | Tamaño | KL media vs BF16 | VRAM pico por tarjeta | Velocidad declarada | Prefill |
|---|---|---:|---:|---:|---|---:|
| 4× Arc Pro B70 (32 GB), TP4 | MXFP4-Q8 | 51,34 GiB | 0,00467 | 15,21 GiB (DBlaze) / 15,81 GiB (C=8) | 238,0 tok/s (mediana 248,3; plano 184,2; C=8 491,1 wall) | 6.369 → 4.691 tok/s (4K–256K) |
| 2× Arc Pro B70 (32 GB), TP2 | MXFP4-Q8 | 51,34 GiB | 0,00467 | 27,69–27,90 GiB (DBlaze) / 28,84 GiB (1M) | 176,4 tok/s (plano 134,4; C=8 387,6 wall) | 7.128 → 5.075 tok/s (4K–256K); NIAH 1M 4/4 @2.013 |
| 2× Arc Pro B60 (24 GB), TP2 | 2xB60-Mixed | 41,42 GiB | 0,05681 | 21,95–22,03 GiB (4K–128K) | 119,6 tok/s (mediana 123,5) | 4.450 → 3.596 tok/s (4K–128K); NIAH 128K PASS |

## Requisitos de hardware

- VRAM estimada: el paquete MXFP4-Q8 requiere 51,34 GiB de almacenamiento y 27,69–28,84 GiB por tarjeta en configuración TP2 de 2×Arc Pro B70, o 15,21–15,81 GiB por tarjeta en TP4 de 4×B70. El paquete 2xB60-Mixed ocupa 41,42 GiB y consume 21,95–22,03 GiB por tarjeta en 2×Arc Pro B60.
- GPUs objetivos: Intel Arc Pro B70 (32 GB) y Arc Pro B60 (24 GB). La model card no menciona pruebas en A100, H100 ni RTX 4090.
- GPU de consumo: no se documenta compatibilidad con tarjetas de consumo domésticas; las variantes GGUF (Q8_0, IQ3_S, IQ2_S) y los GGUFs del borrador (BF16, Q8_0, Q4_K_M) abren la vía a llama.cpp, pero sin cifras de rendimiento en ese backend.
- Opciones de despliegue: motor B-Line (v1.4.4 o superior, licencia Apache-2.0, backend SYCL) para los paquetes MXFP4-Q8 y 2xB60-Mixed; llama.cpp para los GGUF; descarga mediante `hf download` seleccionando subcarpetas.
- Latencia y saneamiento: latencia de la torre de visión de 84,1 ms en caliente en GPU; throughput de decodificación de 119,6 a 238,0 tok/s según configuración; prefill de 3.596 a 7.128 tok/s en ventanas de 4K.
- Complementos: el injerto Engram L1 ocupa 72,05 MiB; la torre de visión añade 1,71 GiB en reposo y 1,78 GiB en pico en la tarjeta 0, o bien 0 GiB de VRAM si se descarga a CPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Formato / disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-B-Line (esta ficha) | 95B (metadatos del Hub: 709,3M) | 7B | Hasta 1M declarado, 256K/128K medidos | Mistral 5 Ecosystem Open-Weight | safetensors y GGUF, 105,7 GB, 408 descargas |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95B | 7B | No disponible | Mistral 5 Ecosystem Open-Weight | safetensors; modelo base, sin cuantizar |
| nxtlvltech/NemoChonk-Nano-95B-A7B-B-Line-DBlaze-V2 | 0,709B (borrador) | No aplica | No disponible | Apache-2.0 | safetensors y GGUF; complemento, no modelo completo |
| Otras alternativas de la misma categoría | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks ni de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Discrepancia de parámetros: los metadatos del Hub indican 709.260.544 parámetros frente al etiquetado de 95B totales y 7B activos de la model card. Verificar el contenido real de los safetensors antes de asumir capacidades o requisitos de memoria.
- Licencia restrictiva: la licencia Mistral 5 Ecosystem Open-Weight no es una licencia abierta estándar; es necesario revisar `LICENSE.md` para uso comercial, redistribución y condiciones de atribución.
- Descargas muy bajas (408) y un solo "like": el repositorio tiene validación externa mínima pese a las cifras declaradas por el autor.
- Métricas de rendimiento y de calidad proceden del propio autor y se refieren a un motor concreto (B-Line) y a un hardware concreto (Intel Arc Pro); no hay reproducción independiente documentada.
- La cuantización 2xB60-Mixed presenta una divergencia KL de 0,05681 frente a BF16, más de diez veces superior a la de MXFP4-Q8 (0,00467), por lo que puede degradar la calidad en tareas sensibles.
- Riesgo de alucinación: no se publican evaluaciones de fidelidad ni de tasas de alucinación; en un MoE de 95B cuantizado a baja precisión el riesgo es relevante en uso de producción.
- Cobertura de idiomas declarada para diez idiomas, pero sin evaluación por idioma; el rendimiento en es, ja, ko o ru no está medido.
- La torre de visión y el injerto Engram son complementos opcionales con licencias propias (Apache-2.0 en el caso del injerto) y su integración no está validada fuera del motor B-Line.
- La ventana de 1M tokens solo se ha probado con una prueba NIAH de 4/4 a 2.013 tokens en contexto; no hay evidencia de calidad mantenida en tareas complejas a esa longitud.
- No se documenta tool calling ni comportamiento de agente, aspecto relevante si se pretende integrar en un pipeline automatizado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nxtlvltech/NemoChonk-Nano-95B-A7B-B-Line
- Explorador de carpetas del repositorio: https://huggingface.co/nxtlvltech/NemoChonk-Nano-95B-A7B-B-Line/tree/main
- Paquete MXFP4-Q8: https://huggingface.co/nxtlvltech/NemoChonk-Nano-95B-A7B-B-Line/tree/main/MXFP4-Q8
- Paquete 2xB60-Mixed: https://huggingface.co/nxtlvltech/NemoChonk-Nano-95B-A7B-B-Line/tree/main/2xB60-Mixed
- Complemento DBlaze-V2: https://huggingface.co/nxtlvltech/NemoChonk-Nano-95B-A7B-B-Line/tree/main/DBlaze-V2
- Complemento Vision-Q8: https://huggingface.co/nxtlvltech/NemoChonk-Nano-95B-A7B-B-Line/tree/main/Vision-Q8
- Complemento Engram-L1-Graft-V3: https://huggingface.co/nxtlvltech/NemoChonk-Nano-95B-A7B-B-Line/tree/main/Engram-L1-Graft-V3
- Repositorio independiente del borrador: https://huggingface.co/nxtlvltech/NemoChonk-Nano-95B-A7B-B-Line-DBlaze-V2
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Motor B-Line (GitHub): https://github.com/nxtlvlyt/b-line
- Publicación v1.4.4 de B-Line: https://github.com/nxtlvlyt/b-line/releases/tag/v1.4.4
