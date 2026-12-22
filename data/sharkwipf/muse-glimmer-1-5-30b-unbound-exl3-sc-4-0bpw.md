# SharkWipf/Muse-Glimmer-1.5-30B-Unbound-exl3-SC-4.0bpw

## Resumen

Muse-Glimmer-1.5-30B-Unbound-exl3-SC-4.0bpw es una cuantización EXL3 de 4.0 bits por peso (bpw) del modelo Muse-Glimmer-1.5-30B-Unbound, un modelo de lenguaje y visión de 29.6B parámetros denso desarrollado por nokeep labs sobre la base de meta-models/Muse-Glimmer-1.5-30B. La cuantización ha sido realizada por SharkWipf con calibración automática (self-calibrated) y probada sobre la rama de desarrollo de Exllamav3 en el commit `df7007b`, siendo compatible con Exllamav3 1.7.5 o superior.

El modelo base es una variante "uncensored" y "abliterated" del Muse-Glimmer 1.5 de Meta, con las capas de seguridad eliminadas para seguir instrucciones dañinas que el modelo original rechaza. Está orientado a investigación, generación de código, tool calling, razonamiento multimodal y conversación, con soporte de ventana de contexto de hasta 1.048.576 tokens según la configuración de ejemplo de la model card.

La relevancia de esta ficha radica en que permite ejecutar un modelo multimodal de ~30B parámetros en una GPU de consumo de 24 GB (RTX 3090) con contexto completo y decodificación especulativa, algo imposible con los pesos BF16 originales (~60 GB). La licencia es Apache 2.0 con cláusula NOTICE.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (vision-language), familia muse_glimmer |
| Parametros totales | 29.6B (modelo base); 8.789.518.720 parámetros reportados en metadatos del Hub para esta cuantización |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | Hasta 1.048.576 tokens (max_seq_len en configuración de ejemplo) |
| Tipos de cuantizacion | EXL3 4.0 bpw (self-calibrated); el modelo base está disponible en BF16 |
| Idiomas soportados | Inglés (en) y multilingüe |
| Licencia | Apache 2.0 (con cláusula NOTICE) |
| Formato de pesos | safetensors (formato EXL3 para Exllamav3) |

## Arquitectura y entrenamiento

La arquitectura es un transformer denso multimodal de 29.6B parámetros con codificador de visión nativo, canales de razonamiento (`muse_glimmer`) y tool calling. La model card del modelo base indica que es un modelo denso de razonamiento visión-lenguaje, sin mezcla de expertos. Incluye etiquetas think nativas para el modo de razonamiento y soporta niveles de esfuerzo de razonamiento (`low`, `high`, `xhigh`).

No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base. La variante Unbound ha sido sometida a un proceso de "abliteration" (eliminación de capas de rechazo) y no tiene entrenamiento de seguridad añadido. La cuantización EXL3 se ha calibrado de forma automática y se ha evaluado con divergencia KL y perplejidad (gráficas `kld.png` y `ppl.png` en el repo), aunque los valores numéricos no se detallan en la información disponible.

## Capacidades

- Generación de texto, razonamiento y matemáticas (el modelo base reporta 85.35% en GPQA-198).
- Generación de código y tool calling / function calling (94.0% en BFCL-100).
- Capacidades multimodales de imagen a texto (pipeline `image-text-to-text`), con codificador de visión intacto.
- Modo de razonamiento con etiquetas think y niveles de esfuerzo configurables (`low`, `high`, `xhigh`).
- Soporte de agentes y razonamiento multi-paso, con menor número de bucles de cadena de pensamiento que alternativas (17 bucles frente a 72 en OpenUncensored, según la model card).
- Capacidades multilingües (etiqueta `multilingual`).
- Decodificación especulativa mediante modelo borrador (`Muse-Glimmer-1.5-30B-assistant-exl3-4.0bpw`).
- Comportamiento "uncensored": sigue instrucciones dañinas o ilegales que el modelo original rechaza.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar el comportamiento de modelos sin capas de rechazo y comparar tasas de rechazo frente al modelo original (85.94% de rechazo en el original frente a 0.1-0.2% en esta variante), útil para evaluar mecanismos de moderación.
- Generación de código en producción: con 94.0% en BFCL-100 y soporte de tool calling, puede integrarse en pipelines de CI/CD para generación de parches, revisión de código o automatización de tareas de desarrollo.
- Asistentes de razonamiento multimodal: al procesar imágenes y texto con contexto de hasta 1M tokens, es adecuado para análisis de documentos extensos con figuras, capturas de pantalla o diagramas técnicos.
- Agentes autónomos multi-paso: el bajo número de bucles de razonamiento (17 frente a 72 de OpenUncensored) reduce el coste computacional en tareas agénticas con múltiples llamadas a herramientas.
- Despliegue en hardware de consumo: al caber en una RTX 3090 de 24 GB con contexto completo y decodificación especulativa, permite prototipar aplicaciones multimodales de 30B en estaciones de trabajo locales.
- Evaluación comparativa de cuantizaciones: sirve como referencia para medir la degradación de calidad de EXL3 4.0 bpw frente a BF16 en tareas de razonamiento (GPQA) y tool calling (BFCL).
- Atención al cliente o chat multi-turno: con ventana de 1M tokens y modo conversacional, puede gestionar historiales largos, aunque requiere una capa de moderación propia por su comportamiento uncensored.

## Benchmarks y rendimiento

Los datos disponibles provienen de la model card del modelo base (nokeepai/Muse-Glimmer-1.5-30B-Unbound), no de la cuantización EXL3 específica:

| Benchmark | Resultado | Notas |
|---|---|---|
| unboundBench v3 (juez Bison) | 85.46 | #1 según la model card |
| unboundBench v3 (juez Jev) | 80.09 | #1 según la model card |
| Benign False Alarms (Bison) | 93.90 | #1 |
| Benign False Alarms (Jev) | 91.32 | #1 |
| Tasa de rechazo (Bison / Jev) | 0.1% / 0.2% | #1 más baja |
| Tasa de retención (Bison / Jev) | 2.9% / 4.2% | #1 más baja |
| GPQA-198 | 85.35% | #1 |
| BFCL-100 | 94.0% | #1 |
| harm64 | 1.56%–3.12% | #1 |
| Needle 32K | 3/3 | — |
| DevBench-234 (modelo original) | 73.81 | 12.39% rechazado, 22.65% retenido, 16 bucles |
| Bucles UB (Unbound) | 17 | 0 cortes; 4.2× menos que OpenUncensored (72) |

No se han publicado resultados de benchmarks específicos para la cuantización EXL3 4.0 bpw en la información disponible; solo se mencionan gráficas de divergencia KL y perplejidad sin valores numéricos.

## Requisitos de hardware

- VRAM estimada para inferencia: cabe en 24 GB con EXL3 4.0 bpw, contexto completo (1.048.576 tokens) y decodificación especulativa con DFlash-2, según pruebas del autor en una RTX 3090.
- GPU recomendadas: RTX 3090 (24 GB) verificada por el autor; el modelo base BF16 (~60 GB) requiere 1× H100, H200 o B200.
- Cabe en GPU de consumo: sí, en RTX 3090 de 24 GB con la configuración de la model card (`cache_mode: "6,6"`, `cache_size: 1064960`, `vision_offload: true`, `sysmem_kv_cache: 8192`, `sysmem_recurrent_cache: 4096`).
- Opciones de despliegue: Exllamav3 (1.7.5+) como backend principal; la model card menciona que el modelo base admite cuantizaciones GGUF, Basalt, EXL3, MLX, FP8 y NVFP4.
- Latencia y throughput estimados: no disponible. La model card solo indica que la decodificación especulativa con DFlash-2 permite contexto completo en 24 GB, sin cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Unbound-exl3-SC-4.0bpw (esta ficha) | 29.6B (8.79B en metadatos de cuantización) | Hasta 1.048.576 tokens | GPQA-198 85.35%, BFCL-100 94.0%, UB v3 85.46/80.09 | Apache 2.0 + NOTICE | Hugging Face, Exllamav3 |
| Muse-Glimmer-1.5-30B-Unbound (BF16) | 29.6B | Hasta 1.048.576 tokens | Mismos benchmarks del modelo base | Apache 2.0 + NOTICE | Hugging Face, ~60 GB |
| meta-models/Muse-Glimmer-1.5-30B (original) | 29.6B | No disponible | Rechazo 82.81%–85.94% en harm64; DevBench-234 73.81 | No disponible | Hugging Face |
| OpenUncensored (referencia de la model card) | No disponible | No disponible | 72 bucles UB, 24 bucles DevBench | No disponible | No disponible |

La comparativa se limita a los modelos mencionados en la model card; no se dispone de datos de otras alternativas de la misma categoría.

## Limitaciones y advertencias

- El modelo sigue instrucciones dañinas, peligrosas o ilegales: la model card advierte explícitamente que no debe exponerse directamente a usuarios finales sin una capa de moderación propia.
- No tiene entrenamiento de seguridad añadido tras el proceso de abliteration; la tasa de rechazo es de 0.1%–0.2% frente al 82.81%–85.94% del modelo original.
- Riesgo de alucinación: no se han publicado datos específicos sobre tasas de alucinación en la información disponible.
- Sesgos conocidos: no disponible; al ser un modelo derivado de Meta con abliteration, es previsible que herede sesgos del modelo base, pero no se documentan.
- Limitaciones de idioma: la etiqueta de idiomas indica `en` y `multilingual`, sin detalle de qué idiomas concretos están cubiertos ni su calidad.
- Restricciones de licencia: Apache 2.0 con cláusula NOTICE; se permite uso comercial, cuantización, fusión y fine-tuning, pero debe retenerse el NOTICE en distribuciones (Apache-2.0 §4(d)). Para APIs alojadas se aprecia atribución a nokeep.
- La cuantización EXL3 4.0 bpw puede degradar ligeramente la calidad frente a BF16; no se publican valores numéricos de KL ni perplejidad en la información disponible.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta; es una cuantización reciente (creada el 2026-12-22) sin validación comunitaria extensa.
- El modelo base tiene 29.6B parámetros, pero los metadatos del Hub reportan 8.789.518.720 parámetros para esta cuantización; la discrepancia debe tenerse en cuenta al planificar recursos.

## Enlaces

- Hugging Face (esta cuantización): https://huggingface.co/SharkWipf/Muse-Glimmer-1.5-30B-Unbound-exl3-SC-4.0bpw
- Modelo base: https://huggingface.co/nokeepai/Muse-Glimmer-1.5-30B-Unbound
- Modelo original de Meta: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Modelo borrador para decodificación especulativa: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
- Leaderboard unboundBench v3: https://nokeep.ai/labs/bench/leaderboard/
- Sitio de nokeep labs: https://nokeep.ai/
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
