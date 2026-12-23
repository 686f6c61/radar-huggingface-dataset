# numen-tech/Cadence-9B

## Resumen
Cadence-9B es un ajuste fino del modelo base Qwen/Qwen3.5-9B desarrollado por numen-tech, orientado específicamente a la generación de texto con estilo de escritura humana. El entrenamiento se realizó sobre material escrito por personas antes de noviembre de 2022 (OpenWebText, EnronSent y SHP), depurado para excluir contenido generado por IA, y combina una etapa de SFT con LoRA seguida de DPO contrastivo on-policy. El objetivo declarado es producir texto que no sea identificable como generado por máquina y que mantenga un registro de escritura natural.

El modelo cuenta con 8.953.803.264 parámetros (aproximadamente 9B) y se distribuye en formato safetensors compatible con la librería transformers. La model card recomienda servirlo con vLLM >= 0.17 o transformers >= 5.x con el modo de razonamiento desactivado mediante la etiqueta think deshabilitada. Es relevante ahora como una propuesta especializada en un nicho concreto —escritura humana creíble— frente a los ajustes generalistas de chat e instrucciones.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-9B, familia qwen3_5_text) |
| Parámetros totales | 8.953.803.264 (~9B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos publicados en safetensors; el repo ocupa 17.9 GB) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
Cadence-9B parte del checkpoint Qwen/Qwen3.5-9B, un transformer de aproximadamente 9.000 millones de parámetros. El ajuste se realizó en dos fases: primero un SFT con LoRA y después un DPO contrastivo on-policy. Los datos de entrenamiento proceden de tres fuentes de escritura humana previa a noviembre de 2022 —OpenWebText, EnronSent y SHP— sometidas a un proceso de depuración ("scrubbed"). Según la model card, los detectores de IA se mantuvieron fuera tanto del entrenamiento como del filtrado, lo que evita que el modelo aprenda a evadir detectores concretos y se centre en reproducir distribución de escritura humana.

La model card recomienda explícitamente desactivar el modo de razonamiento (etiqueta think) durante la inferencia, lo que sugiere que el modelo base incluye ese mecanismo y que Cadence-9B está optimizado para generación directa de texto sin cadena de pensamiento visible. No se detallan hiperparámetros de entrenamiento, número de tokens vistos ni composición exacta del dataset más allá de las tres fuentes citadas.

## Capacidades
- Generación de texto conversacional y de escritura creativa con estilo humano.
- Ajuste específico para reescritura y redacción natural (la model card sugiere temperature 1.0 para rewrites).
- Conversación multi-turno (etiqueta "conversational").
- Compatible con endpoints de inferencia estándar de transformers y vLLM.
- Modo de razonamiento disponible en el modelo base, pero desaconsejado por el autor para este ajuste.
- No se documentan capacidades de visión, audio, tool calling ni agentes en la información disponible.

## Casos de uso
- Redacción de contenido editorial: el modelo está entrenado sobre prosa humana previa a 2022 (OpenWebText, SHP), por lo que es adecuado para generar artículos, blogs y newsletters con un registro que evita los patrones típicos de texto generado por IA.
- Reescritura de textos existentes: la model card recomienda temperature 1.0 para tareas de rewrite, lo que lo hace apto para reformular borradores manteniendo naturalidad y variación léxica.
- Generación de correos y comunicaciones profesionales: el entrenamiento incluye EnronSent, un corpus de correos reales, lo que aporta un estilo de correspondencia profesional verosímil.
- Diálogo conversacional en productos de escritura asistida: la etiqueta "conversational" y el ajuste SFT+DPO permiten integrarlo en asistentes de redacción multi-turno.
- Creación de material formativo o divulgativo: su sesgo hacia escritura humana lo hace útil para generar ejemplos de texto que sirvan como referencia de estilo en cursos de redacción.
- Evaluación de detectores de IA: al haberse entrenado sin detectores en el bucle, puede emplearse como referencia para medir la robustez de sistemas de detección de contenido sintético.
- Prototipado de pipelines de generación de texto con vLLM: la model card proporciona parámetros de muestreo concretos (temperature 0.9, top_p 1.0, min_p 0.05, repetition_penalty 1.02) listos para producción.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. La model card remite a newmeasure.ai/research/cadence-9b para el informe completo y resultados de evaluación, pero esos datos no están incluidos en el material proporcionado.

## Requisitos de hardware
- VRAM estimada para inferencia en FP16/BF16: aproximadamente 18 GB de pesos más overhead, en torno a 20-22 GB en total.
- En cuantización de 8 bits: ~9-10 GB de VRAM.
- En cuantización de 4 bits: ~5-6 GB de VRAM (estimación basada en el tamaño de parámetros; no se publican cuantizaciones oficiales).
- GPU recomendadas para FP16: A100 40GB, H100, L40S o RTX 4090 (24 GB) con margen ajustado.
- Cabe en GPU de consumo en cuantización 4 bits (RTX 3060 12GB, RTX 4070, RTX 4090).
- Opciones de despliegue: vLLM >= 0.17 (recomendado por el autor), transformers >= 5.x, y previsiblemente llama.cpp/Ollama si se generan cuantizaciones GGUF (no publicadas oficialmente).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cadence-9B | ~9B | no disponible | Escritura humana (SFT+DPO) | no disponible | Hugging Face (numen-tech) |
| Qwen/Qwen3.5-9B (base) | ~9B | no disponible | Modelo generalista | no disponible | Hugging Face |
| Alternativas de escritura de ~7-9B | no disponible | no disponible | Ajustes de estilo | no disponible | no disponible |

No se dispone de datos suficientes para comparar rendimiento numérico con alternativas concretas. La comparación más directa es con su modelo base Qwen/Qwen3.5-9B, del que hereda arquitectura y tamaño pero del que difiere en el ajuste hacia escritura humana.

## Limitaciones y advertencias
- Licencia no especificada: no se puede confirmar si permite uso comercial; conviene contactar con el autor antes de desplegarlo en producción.
- Idiomas soportados no documentados: el entrenamiento se basa en corpus en inglés (OpenWebText, EnronSent, SHP), por lo que el rendimiento en castellano u otros idiomas es incierto.
- Sesgos de los datos: los corpus previos a 2022 arrastran sesgos de época, de género y de dominio (EnronSent es un corpus corporativo estadounidense).
- Riesgo de alucinación no evaluado en la información disponible.
- Longitud de contexto no documentada; no se puede asumir la del modelo base sin verificación.
- El modo de razonamiento debe desactivarse explícitamente; si se deja activado, el comportamiento puede degradarse respecto a lo esperado.
- El objetivo declarado de "escritura no detectable como IA" plantea consideraciones éticas y de uso responsable en contextos académicos o periodísticos.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta: no hay evidencia comunitaria de uso ni validación externa.

## Enlaces
- Hugging Face: https://huggingface.co/numen-tech/Cadence-9B
- Informe y evaluación: https://newmeasure.ai/research/cadence-9b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
