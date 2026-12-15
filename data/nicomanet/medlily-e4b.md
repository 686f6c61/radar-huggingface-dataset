# nicomanet/medlily-e4b

## Resumen

`nicomanet/medlily-e4b` es un ajuste fino (fine-tuning) del modelo médico `google/medgemma-2-E4B-it`, desarrollado por el usuario `nicomanet` y publicado en Hugging Face. El modelo está orientado a tareas de triaje clínico y evaluación de exposición ("exposure-triage", "clinical-triage"), según las etiquetas del repositorio. Se distribuye como un modelo LoRA fusionado (lora-merged) en formato safetensors, con un total de 7.941.100.874 parámetros según los metadatos del Hub.

El modelo hereda la arquitectura y las capacidades del modelo base de Google (familia Gemma 4 / MedGemma 2), pero no se ha publicado información detallada sobre el proceso de entrenamiento, los datos utilizados ni los resultados de evaluación. La ficha se limita a los datos disponibles en los metadatos del repositorio y en la model card pública.

Su relevancia es limitada: se trata de un experimento de investigación con muy poca tracción (8 descargas, 0 likes), licencia restrictiva y acceso controlado (gated), por lo que debe considerarse un artefacto de investigación y no un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (hereda la del modelo base `google/medgemma-2-E4B-it`, familia Gemma 4) |
| Parametros totales | 7.941.100.874 (según metadatos del Hub) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se publican versiones GGUF ni cuantizadas) |
| Idiomas soportados | No disponibles |
| Licencia | health-ai-developer-foundations (licencia "other" con restricciones) |
| Formato de pesos | safetensors (repo de 15,9 GB) |
| Modelo base | google/medgemma-2-E4B-it |
| Acceso | Restringido (gated): requiere aceptar condiciones en Hugging Face |
| Pipeline | No disponible |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura específica del ajuste. Por los metadatos se sabe que el modelo parte de `google/medgemma-2-E4B-it` y que se ha entrenado mediante LoRA fusionado (lora-merged), lo que implica que los adaptadores de bajo rango se han integrado en los pesos base para producir un checkpoint único en safetensors. El número total de parámetros (≈7,94 mil millones) es coherente con un modelo denso de la familia Gemma de tamaño ~8B.

No hay datos disponibles sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni innovaciones técnicas concretas. Las etiquetas "exposure-triage" y "clinical-triage" sugieren que el ajuste se orientó a tareas de clasificación o priorización de casos clínicos y evaluación de exposición a riesgos, pero no se detalla el procedimiento.

## Capacidades

- Generación de texto en el dominio médico, heredada del modelo base MedGemma 2.
- Triaje clínico y evaluación de exposición (según las etiquetas del repositorio).
- Razonamiento clínico básico y respuesta a preguntas médicas (capacidad esperada del modelo base, no verificada en este ajuste).
- Soporte de tool calling / function calling: no disponible (no se documenta).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles (no se especifican idiomas).
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Triaje clínico preliminar en investigación: el modelo puede usarse para clasificar casos según nivel de urgencia en entornos de estudio, aprovechando su ajuste específico a "clinical-triage". Adecuado solo en contextos de investigación con supervisión humana.
- Evaluación de exposición a riesgos sanitarios: orientado a escenarios de "exposure-triage", como priorización de pacientes expuestos a agentes infecciosos o ambientales en estudios epidemiológicos.
- Análisis de notas clínicas en proyectos de investigación: generación de resúmenes o clasificación de texto médico, siempre que se valide el comportamiento del modelo base subyacente.
- Prototipado de asistentes médicos en entornos controlados: útil como punto de partida para experimentos académicos, no para despliegue clínico real.
- Generación de datos sintéticos médicos para aumentar datasets de investigación: el modelo puede producir texto clínico plausible para entrenar otros sistemas, con revisión experta.
- Evaluación comparativa de ajustes finos: sirve como referencia en estudios que comparan LoRA fusionados sobre MedGemma 2 frente a otros enfoques de adaptación.
- Docencia y formación en IA médica: ejemplo práctico de fine-tuning sobre un modelo base con licencia restrictiva para discutir implicaciones éticas y regulatorias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (fp16/bf16): aproximadamente 16 GB para los pesos (7,94B × 2 bytes), más overhead de activaciones y KV cache; se recomienda al menos 20-24 GB.
- VRAM estimada con cuantización a 8 bits: ~8-10 GB; a 4 bits: ~5-6 GB (no se publican versiones cuantizadas oficiales, habría que generarlas).
- GPU recomendadas: A100 40GB, H100, L40S o RTX 4090 (24 GB) para fp16; RTX 3090/4080 para cuantización 8 bits.
- Cabe en GPU de consumo: sí, en RTX 4090 (fp16 ajustado), RTX 3090 o GPUs con 16-24 GB usando cuantización.
- Opciones de despliegue: vLLM, TGI, llama.cpp (requiere convertir a GGUF), Ollama (previa conversión). No se proporcionan configuraciones oficiales.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Acceso | Notas |
|---|---|---|---|---|---|
| nicomanet/medlily-e4b | 7,94B | No disponible | health-ai-developer-foundations | Gated | Ajuste LoRA fusionado sobre MedGemma 2 E4B-it |
| google/medgemma-2-E4B-it | ~8B (familia E4B) | No disponible | health-ai-developer-foundations | Gated | Modelo base oficial de Google |
| google/gemma-2-9b-it | 9B | 8K (típico en Gemma 2) | Gemma Terms of Use | Abierto con aceptación | Modelo generalista, no médico |
| BioMistral-7B | 7B | 4K-8K | Apache 2.0 (según variante) | Abierto | Modelo médico open source de referencia |

La comparativa se basa en datos públicos conocidos de los modelos citados; no se dispone de métricas de rendimiento específicas de `medlily-e4b` para comparar calidad.

## Limitaciones y advertencias

- Licencia restrictiva `health-ai-developer-foundations`: impone condiciones específicas para uso comercial y clínico; es obligatorio revisar los términos antes de cualquier despliegue.
- Acceso controlado (gated): requiere aceptar condiciones en Hugging Face, lo que limita la reproducibilidad y la distribución.
- Modelo de investigación con muy poca validación: 8 descargas y 0 likes indican ausencia de adopción y de evaluación comunitaria.
- Riesgo de alucinación clínica: al ser un modelo médico ajustado sin benchmarks publicados, no hay garantía de precisión en recomendaciones clínicas; no debe usarse en decisiones sanitarias reales sin validación exhaustiva.
- Idiomas no especificados: no se documenta qué idiomas soporta el ajuste, lo que impide asumir cobertura multilingüe.
- Contexto no documentado: se desconoce la longitud máxima de contexto, lo que dificulta planificar casos de uso con documentos largos.
- Sin versiones cuantizadas oficiales: el despliegue en hardware limitado requiere conversión manual (GGUF, AWQ, GPTQ) y validación posterior.
- Sesgos heredados del modelo base: cualquier sesgo presente en MedGemma 2 E4B-it se mantiene y puede haberse amplificado con el ajuste LoRA.
- No apto para producción clínica: carece de certificación regulatoria (MDR, FDA) y de documentación técnica suficiente para uso sanitario real.

## Enlaces

- Hugging Face: https://huggingface.co/nicomanet/medlily-e4b
- Modelo base: https://huggingface.co/google/medgemma-2-E4B-it
- Licencia health-ai-developer-foundations: https://huggingface.co/google/health-ai-developer-foundations
