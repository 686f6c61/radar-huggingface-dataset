# vcruz305/Zero-Cool-Mini-SAGE-REXL3-2.92bpw

## Resumen

Zero-Cool-Mini-SAGE-REXL3-2.92bpw es una cuantización EXL3/REXL3 del modelo Blackfrost-Research/Zero-Cool-Mini, un especialista multimodal de tipo Mixture of Experts (MoE) orientado a seguridad informática, red-team autorizado, programación e ingeniería de ML. Lo publica vcruz305 en colaboración con Blackfrost AI y Blackfrost Research, y reduce el checkpoint original a 2,92 bits por peso, empaquetándolo en 10,00 GiB de huella en dispositivo. El modelo base deriva a su vez de Blackfrost-AI/Inkling-2-Mini-Derisked y thinkingmachines/Inkling-2-Mini.

La arquitectura `Inkling2LoopForConditionalGeneration` combina un MoE de 24 capas con 48 pasadas en bucle, un codificador visual ViT y un sidecar de borrador especulativo (MTP). El modelo original declara 26.400 millones de parámetros totales y 3.400 millones activos, con 5.400 millones activos efectivos a lo largo de tres pasadas de bucle. El contexto nativo es de 262.144 tokens, ampliable hasta 1.048.576 con caché KV cuantizada en Q4 sobre GPUs de 24 GB o más.

La relevancia de esta ficha es doble: por un lado, demuestra que un MoE multimodal de 26B puede servirse en 10 GiB y aprovechar ventanas de contexto de hasta un millón de tokens en hardware de consumo; por otro, introduce SAGE, un método de cuantización de precisión mixta propio del autor cuyo algoritmo no está publicado. La ficha se centra en la versión cuantizada, pero conserva los datos verificables del checkpoint fuente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Inkling2LoopForConditionalGeneration (MoE de 24 capas con 48 pasadas en bucle, ViT y borrador MTP) |
| Parametros totales | 5.250.128.256 en el checkpoint cuantizado; 26.400 millones declarados para el modelo fuente |
| Parametros activos | 3.400 millones (5.400 millones activos efectivos en tres pasadas de bucle) |
| Longitud de contexto | 262.144 tokens nativos; hasta 1.048.576 con caché KV Q4 en 24 GB o más |
| Tipos de cuantizacion | EXL3 con precisión mixta SAGE a 2,92 bits por peso |
| Idiomas soportados | Inglés y multilingüe |
| Licencia | other (licencia personalizada, no estándar) |
| Formato de pesos | safetensors en formato EXL3/REXL3, dos shards de tronco más mtp.safetensors |

## Arquitectura y entrenamiento

El modelo fuente emplea una arquitectura MoE con 24 capas que se ejecutan en 48 pasadas mediante un esquema de bucle (loop), lo que multiplica la profundidad efectiva sin aumentar proporcionalmente el número de parámetros. El checkpoint original declara 26.400 millones de parámetros totales y 3.400 millones activos por token, con 5.400 millones activos efectivos cuando se consideran tres pasadas del bucle. Incorpora un codificador visual ViT para entrada image-text-to-text y un módulo MTP (multi-token prediction) que actúa como borrador especulativo para decodificación acelerada.

La versión aquí descrita no reentrena el modelo: solo modifica la precisión numérica de los tensores. La cuantización EXL3 aplica SAGE, un método de precisión mixta propietario del autor que asigna distintos valores de `K` por tensor; los kernels leen ese parámetro directamente del trellis al cargar. No se han publicado detalles del dataset de entrenamiento, el número de tokens procesados ni si hubo fases de RLHF o DPO en la información disponible. El checkpoint fuente se distribuye como vista previa privada con pesos candidatos a publicación y un arnés de benchmarks reproducible.

## Capacidades

- Generación de texto y razonamiento multi-turno con ventanas de contexto de hasta 262.144 tokens nativos y 1.048.576 con caché Q4.
- Comprensión de imágenes y texto combinados (pipeline image-text-to-text) mediante el codificador ViT integrado.
- Programación y generación de código, con etiquetas de especialización en coding y mlops.
- Seguridad informática y red-team autorizado: el modelo está ajustado para operaciones defensivas y de pruebas de penetración con autorización.
- Tool calling y function calling, según las etiquetas tool-use del repositorio.
- Razonamiento agéntico de varios pasos, apoyado por el bucle de 48 pasadas y el borrador especulativo MTP.
- Capacidades multilingües además del inglés.
- Decodificación especulativa integrada mediante el sidecar mtp.safetensors (DFlash2 en la receta de ejecución).

## Casos de uso

- Análisis de código en pipelines de CI/CD: el modelo puede revisar diffs, detectar patrones inseguros y sugerir parches dentro de un flujo automatizado, aprovechando su especialización en coding y su soporte de tool calling para consultar el repositorio.
- Red-team autorizado y auditoría de seguridad: sirve para generar hipótesis de ataque, revisar configuraciones y redactar informes de hallazgos en entornos con autorización explícita, gracias a su ajuste específico en security y red-team.
- Asistente de MLOps: puede interpretar logs, proponer cambios en manifiestos de despliegue y responder preguntas sobre infraestructura, con contexto suficiente para arrastrar ficheros de configuración completos.
- Análisis de documentos extensos con imágenes: la combinación de ViT y ventana de 262K tokens permite procesar informes con capturas, diagramas y tablas en una sola pasada.
- Automatización de soporte técnico especializado: conversaciones multi-turno con historial largo en las que el modelo mantiene el contexto de incidencias previas y consulta herramientas internas mediante function calling.
- Evaluación de riesgos en código de terceros: dado un fragmento de código y su documentación, el modelo puede señalar dependencias peligrosas y vectores de ataque, apoyándose en su conocimiento de seguridad.
- Generación de pruebas y fuzzing guiado: el modelo puede proponer casos de prueba y entradas malformadas para bibliotecas, integrable en un pipeline con llamadas a herramientas de ejecución.

## Benchmarks y rendimiento

La model card de la cuantización reporta métricas de fidelidad frente al checkpoint fuente, no benchmarks de tareas:

| Metrica | Valor |
|---|---:|
| Top-1 Agreement (greedy) | 95,00% |
| Mean KLD (float64, vocabulario completo) | 0,0202 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM para pesos: 10,00 GiB en dispositivo (10.737.334.884 bytes), más 10.742.047.240 bytes en disco incluyendo el sidecar mtp.safetensors.
- Caché KV Q4: 8.704 bytes por token para las 8 pasadas de atención completa, 9.792 bytes por token con la capa de borrador especulativo. Añadir aproximadamente 0,17 GiB de estado fijo de ventana deslizante y convolución, más 1,5 GiB de scratch de ejecución.
- GPU de 16 GB (RTX 5080, RTX 4080, RTX 4060 Ti 16GB): contexto máximo estimado de unos 420K tokens con borrador y unos 475K sin él; no cabe el millón completo (requeriría 20,2–21,2 GiB).
- GPU de 24 GB (RTX 4090, RTX 3090): contexto completo de 1M tokens, hasta aproximadamente 1,20M–1,35M; consumo total de 20,2 GiB sin borrador y 21,2 GiB con borrador en Q4.
- 32 GB o más, o una DGX Spark: contexto completo de 1M con caché Q4, Q8 o BF16; 20,2–21,2 GiB en Q4 y 27,7–29,7 GiB en Q8.
- Opciones de despliegue: ExLlamaV3 (librería nativa del checkpoint) con TabbyAPI mediante la receta del autor, que incluye decodificación especulativa MTP/DFlash2 y configuraciones para RTX 4090 y DGX Spark.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo fuente ni de alternativas comparables en la información proporcionada, por lo que la comparación cuantitativa no está disponible. A modo orientativo estructural:

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| Zero-Cool-Mini-SAGE-REXL3 2.92bpw | 26,4B totales / 3,4B activos (5,25B en checkpoint cuantizado) | 262K nativo, 1M con Q4 | other | EXL3 safetensors |
| Modelos MoE de tamaño similar | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El método de cuantización SAGE no está publicado, lo que impide auditar cómo se asignó la precisión mixta y limita la reproducibilidad del proceso.
- La licencia es "other", no estándar; es necesario revisar los términos del modelo fuente antes de cualquier uso comercial.
- El modelo fuente se distribuye como vista previa privada con pesos candidatos a publicación; su estabilidad y soporte a largo plazo no están garantizados.
- El ajuste hacia seguridad y red-team puede producir respuestas sesgadas hacia escenarios ofensivos; debe usarse solo con autorización explícita y supervisión.
- Riesgo de alucinación inherente a los modelos generativos, especialmente en afirmaciones sobre vulnerabilidades o APIs concretas.
- El contexto nativo es de 262.144 tokens; superarlo requiere cuantización de caché KV y hardware específico, con posible degradación de calidad.
- Los idiomas declarados son inglés y multilingüe sin detalle de cobertura; el rendimiento en castellano no está verificado.
- La ficha no aporta benchmarks de tareas, por lo que las afirmaciones de calidad se limitan a la fidelidad frente al checkpoint fuente (95% de acuerdo top-1, KLD 0,0202).
- El repositorio registra cero descargas y cero likes en el momento de la consulta, lo que indica ausencia de validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vcruz305/Zero-Cool-Mini-SAGE-REXL3-2.92bpw
- Modelo fuente: https://huggingface.co/Blackfrost-Research/Zero-Cool-Mini
- Modelo intermedio: https://huggingface.co/Blackfrost-AI/Inkling-2-Mini-Derisked
- Modelo original de thinkingmachines: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Receta de ejecución (ExLlamaV3 + TabbyAPI): https://github.com/vcruz305/Inkling-2-Mini-SAGE-EXL3-recipe
