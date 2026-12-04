# prithivMLmods/LingSante-3.1-air-VL-NVFP4-GGUF

## Resumen

LingSante-3.1-air-VL-NVFP4-GGUF es la cuantización en formato NVFP4 (FP4 de 4 bits nativo de NVIDIA) del modelo multimodal LingSante-3.1-air-VL, desarrollado por el equipo de salud de Ant Group (inclusionAI). Se trata de un modelo de mezcla de expertos (MoE) nativamente multimodal que procesa texto e imágenes, con 124.000 millones de parámetros totales y 5.500 millones activos por token, construido sobre Ling-3.0-flash-VL y orientado a investigación sanitaria real: informes estructurados de imagen médica, evaluaciones de salud multimodales, búsqueda médica trazable y agentes GUI para flujos clínicos.

La relevancia de esta ficha concreta reside en que el autor (prithivMLmods) ha empaquetado los pesos en un único GGUF de 75,3 GB más un proyector multimodal de 878 MB, lo que permite ejecutar el modelo completo en una sola GPU NVIDIA RTX PRO 6000 Blackwell de 96 GB mediante llama.cpp. Es una de las primeras distribuciones prácticas de un VLM de 124B en FP4 para hardware Blackwell de consumo profesional.

El modelo conserva la ventana de contexto de 256K tokens del original y mantiene capacidades generales multimodales (OCR, comprensión de documentos y gráficos, uso de herramientas) gracias al entrenamiento conjunto con datos generales. La licencia es MIT, lo que facilita su uso comercial, aunque el propio autor advierte que es un modelo de investigación y no un dispositivo médico certificado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) multimodal, familia bailing_moe_v3_vl, basada en Ling-3.0-flash-VL |
| Parametros totales | 124.414.272.992 (124B) |
| Parametros activos | 5.5B por token (A5.5B) |
| Longitud de contexto | 256.000 tokens (modelo base); prueba realizada a 16.384 tokens |
| Tipos de cuantizacion | NVFP4 (4 bits, formato GGUF); KV cache f16 por defecto |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | GGUF (LingSante-3.1-air-VL-NVFP4.gguf, 75.3 GB) + mmproj GGUF (878 MB) |
| Tamano del repo | 76.2 GB |
| Pipeline | image-text-to-text |
| Hardware objetivo | NVIDIA Blackwell (RTX PRO 6000, RTX 50-series, B200, B300, SM120, GB202) |

## Arquitectura y entrenamiento

El modelo base LingSante-3.1-air-VL es un transformer de mezcla de expertos nativamente multimodal: recibe simultáneamente tokens de texto e imágenes a través de un proyector multimodal dedicado (mmproj) y activa 5.500 millones de parámetros por token sobre un total de 124.000 millones. Está construido sobre Ling-3.0-flash-VL y se distribuye con código personalizado (custom_code) en la librería transformers, con soporte declarado para SGLang y vLLM en su forma original.

El entrenamiento combina datos específicos de cuatro áreas clínicas (informes de imagen médica estructurados con razonamiento diferencial multi-imagen, evaluaciones de salud multimodales que cubren más de 120 afecciones cutáneas con preguntas de seguimiento, análisis dietético y nutricional, e interpretación de informes médicos; búsqueda médica trazable y síntesis de evidencia; y agentes GUI médicos para reserva de citas o compra de medicamentos) con datos generales, lo que preserva capacidades de OCR, comprensión de documentos y gráficos y uso de herramientas. La información disponible no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron etapas de RLHF o DPO. Esta distribución concreta es una cuantización NVFP4 realizada con llama.cpp por prithivMLmods, no un reentrenamiento.

## Capacidades

- Generación de texto y razonamiento multimodal sobre entradas de imagen y texto.
- Comprensión de imágenes médicas y generación de informes estructurados con análisis multi-imagen y razonamiento diferencial.
- Evaluación de salud multimodal: más de 120 afecciones cutáneas, preguntas de seguimiento multi-turno, análisis dietético y nutricional e interpretación de informes médicos.
- Búsqueda médica trazable y síntesis de evidencia.
- Agentes GUI para flujos clínicos (reserva de citas, compra de medicamentos).
- OCR, comprensión de documentos y de gráficos.
- Uso de herramientas (tool calling / function calling) y razonamiento multi-paso para agentes.
- Capacidades generales multimodales preservadas por entrenamiento conjunto con datos generales.
- Soporte multilingüe limitado al inglés según la model card.

## Casos de uso

- Interpretación de informes de imagen médica: el modelo recibe una o varias imágenes de estudios y genera un informe estructurado con hallazgos y razonamiento diferencial, aprovechando su entrenamiento específico en imagen médica y su ventana de 256K tokens para múltiples estudios en una misma sesión.
- Triaje dermatológico asistido: con más de 120 afecciones cutáneas cubiertas, puede sostener un cuestionario multi-turno sobre una lesión cutánea y sugerir preguntas de seguimiento, siempre como apoyo a la revisión por personal cualificado.
- Análisis nutricional y dietético: a partir de fotografías de platos o etiquetas, estima composición y aporta comentarios dietéticos, integrándose en aplicaciones de seguimiento nutricional.
- Búsqueda médica y síntesis de evidencia: dado que la búsqueda es trazable, puede usarse en herramientas internas de revisión bibliográfica que requieran citar fuentes y sintetizar hallazgos.
- Agente GUI para tareas administrativas sanitarias: reserva de citas o compra de medicamentos mediante interacción con interfaces, usando tool calling y razonamiento multi-paso.
- Procesamiento de documentación clínica escaneada: OCR y comprensión de documentos e informes en PDF o imagen, con extracción de campos estructurados para pipelines de digitalización.
- Despliegue en estación de trabajo única: al caber en una RTX PRO 6000 de 96 GB (pico de 71,63 GiB en la prueba), es viable para prototipos y auditorías internas sin infraestructura de clúster.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible. La model card solo aporta métricas de inferencia medidas en hardware concreto:

| Metrica | Valor |
|---|---|
| Velocidad media de procesamiento de prompt | 999,03 tokens/s |
| Velocidad media de generación | 113,93 tokens/s |
| Tiempo total de ejecución | 204,2 s |
| Longitud de contexto en la prueba | 16.384 tokens |
| KV cache | off (f16 por defecto) |
| GPU | NVIDIA RTX PRO 6000 Blackwell Server Edition, 96 GB |
| VRAM pico | 71,63 GiB |
| Utilización de GPU pico | 96% |
| Capas en GPU | 99 (-ngl 99) |
| Semilla | 42 |
| Repeticiones | 3 |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 71,63 GiB en pico con contexto de 16.384 tokens y KV cache f16, medido en la prueba del autor.
- GPU recomendadas: NVIDIA RTX PRO 6000 Blackwell (96 GB), B200, B300 y GPUs Blackwell de la serie RTX 50. El formato NVFP4 requiere aceleración FP4 por hardware (SM120/GB202) para rendir según lo previsto.
- Cabe en GPU de consumo profesional: sí, en una RTX PRO 6000 de 96 GB. No cabe en GPUs de consumo de 24 GB (RTX 4090) ni de 32 GB por el tamaño de 75,3 GB de pesos.
- Opciones de despliegue: llama.cpp (llama-cli, con -ngl 99 y --mmproj para visión); el modelo base admite SGLang y vLLM, pero esta cuantización GGUF está pensada para llama.cpp. Ollama y TGI no están confirmados para este GGUF.
- Latencia y throughput: 999,03 tokens/s de prefill y 113,93 tokens/s de generación en la configuración probada; el rendimiento variará con la resolución de imagen, el prompt y los ajustes de runtime.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Formato |
|---|---|---|---|---|---|
| LingSante-3.1-air-VL-NVFP4-GGUF (esta ficha) | 124B totales / 5.5B activos | 256K | Texto + imagen | MIT | GGUF NVFP4 |
| LingSante-3.1-air-VL (base) | 124B totales / 5.5B activos | 256K | Texto + imagen | MIT | safetensors (transformers) |
| Ling-3.0-flash-VL (modelo de partida) | no disponible | no disponible | Texto + imagen | no disponible | no disponible |

No se dispone de datos de benchmarks que permitan comparar el rendimiento cualitativo con alternativas de la misma categoría; la comparación se limita a parámetros, contexto, licencia y formato.

## Limitaciones y advertencias

- Es un modelo de investigación, no un dispositivo médico certificado: sus salidas requieren verificación por personal cualificado y no sustituyen el consejo, diagnóstico o tratamiento profesional.
- Riesgo de alucinación relevante en un dominio clínico; cualquier uso en producción sanitaria debe incluir supervisión humana y validación clínica.
- Sesgos no documentados en la información disponible; el entrenamiento en datos médicos puede heredar sesgos de población, idioma y origen de los datos.
- Soporte de idiomas limitado al inglés según la model card, lo que restringe su uso directo en castellano.
- La cuantización NVFP4 puede degradar ligeramente la calidad frente a los pesos originales en safetensors; no se han publicado evaluaciones comparativas.
- Dependencia de hardware Blackwell: en GPUs sin aceleración FP4 el rendimiento será notablemente inferior.
- La licencia MIT permite uso comercial, pero la advertencia médica del autor debe respetarse; conviene revisar las condiciones del modelo base inclusionAI/LingSante-3.1-air-VL.
- El GGUF está pensado para llama.cpp; el soporte en SGLang y vLLM corresponde al modelo base, no necesariamente a esta cuantización.

## Enlaces

- Hugging Face (esta cuantización): https://huggingface.co/prithivMLmods/LingSante-3.1-air-VL-NVFP4-GGUF
- Modelo base: https://huggingface.co/inclusionAI/LingSante-3.1-air-VL
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- Perfil del autor de la cuantización: https://huggingface.co/prithivMLmods
