# ronanlee777/sn92-w3mb

## Resumen

sn92-w3mb es un modelo multimodal de tipo image-text-to-text derivado de la familia Gemma 4, publicado por el usuario ronanlee777 en Hugging Face. Se trata de un merge de dos modelos base (BlessJ/g31-decide y draven123/sn92-gen-r2-k6) orientado a tareas de decisión conversacional, según indican las etiquetas decision-model y conversational. El modelo tiene 31.273.088.876 parámetros totales según los pesos en safetensors, lo que lo sitúa en la franja de los 31B.

El modelo se distribuye bajo licencia Apache 2.0, aunque el acceso al repositorio está restringido y requiere aceptar condiciones en Hugging Face. El repositorio ocupa 62,6 GB, coherente con pesos en precisión de 16 bits para un modelo de este tamaño. No hay información publicada sobre idiomas soportados ni sobre el proceso de entrenamiento.

Su relevancia es limitada y muy específica: se trata de un experimento de merge de modelos de la comunidad, con cero descargas y cero likes en el momento de la consulta, sin model card sustantiva ni benchmarks publicados. Resulta útil únicamente como artefacto de investigación para quienes quieran reproducir o inspeccionar merges de la familia Gemma 4 con capacidades de decisión, no como modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (familia Gemma 4); detalles no disponibles |
| Parametros totales | 31.273.088.876 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La información disponible solo permite afirmar que se trata de un modelo de la familia Gemma 4 con pipeline image-text-to-text, es decir, un transformer multimodal capaz de procesar imágenes y texto. Las etiquetas indican que es un merge de BlessJ/g31-decide y draven123/sn92-gen-r2-k6, ambos listados como base_model y base_model:merge, lo que sugiere una combinación de pesos mediante alguna técnica de model merging (no se especifica si es SLERP, TIES, DARE u otra).

No hay información publicada sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF o DPO, ni sobre innovaciones técnicas como decodificación especulativa o atención lineal. Tampoco se detalla la configuración de la torre visual ni el tokenizador. Todo lo relativo a arquitectura interna, estrategia de entrenamiento y datos debe considerarse no disponible.

## Capacidades

- Generación de texto conversacional multi-turno, según la etiqueta conversational.
- Procesamiento de imágenes junto con texto (image-text-to-text), lo que permite responder preguntas sobre imágenes.
- Orientación a tareas de decisión (etiqueta decision-model), presumiblemente clasificación o selección de opciones en contextos conversacionales.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (thinking mode, audio, visión extendida): solo se confirma visión por el pipeline image-text-to-text; el resto no disponible.

## Casos de uso

- Investigación sobre model merging: el modelo sirve como artefacto para estudiar cómo se comporta un merge de dos modelos Gemma 4 orientados a decisión, comparando sus salidas con las de los modelos base.
- Clasificación de decisiones en conversaciones: dado su tag decision-model, puede emplearse para elegir entre opciones o rutas de acción en diálogos, aunque sin benchmarks que validen su fiabilidad.
- Asistente multimodal experimental: al aceptar imagen y texto, permite prototipar respuestas sobre capturas o documentos escaneados en entornos de laboratorio.
- Evaluación comparativa de merges: útil para medir degradación o mejora frente a BlessJ/g31-decide y draven123/sn92-gen-r2-k6 en tareas concretas.
- Generación de datos sintéticos conversacionales: puede emplearse para producir diálogos de entrenamiento en pipelines internos, siempre con revisión humana.
- Reproducción de experimentos de la comunidad: sirve para replicar configuraciones de merge y documentar resultados en publicaciones o informes técnicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 62 GB solo para pesos, más overhead de activaciones y caché KV; se recomienda al menos 80 GB.
- VRAM estimada en cuantización de 8 bits: en torno a 32-35 GB, viable en una A100 40 GB o H100.
- VRAM estimada en cuantización de 4 bits: en torno a 16-20 GB, potencialmente viable en RTX 4090 (24 GB) o RTX 3090, aunque no hay confirmación de que existan GGUF publicados.
- GPU recomendadas: A100 80 GB, H100 80 GB para precisión completa; A100 40 GB o L40S para 8 bits.
- Cabe en GPU de consumo solo con cuantización agresiva (4 bits) y siempre que se generen los pesos cuantizados, ya que el repo solo publica safetensors.
- Opciones de despliegue: transformers con accelerate para carga con sharding; vLLM y TGI si la arquitectura Gemma 4 está soportada; llama.cpp/Ollama requerirían conversión previa a GGUF, no disponible en el repo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| sn92-w3mb | 31,27B | no disponible | Apache 2.0 | Gated, 0 descargas |
| BlessJ/g31-decide (base) | no disponible | no disponible | no disponible | público |
| draven123/sn92-gen-r2-k6 (base) | no disponible | no disponible | no disponible | público |
| Gemma 4 (familia original) | no disponible | no disponible | no disponible | público |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Ausencia total de model card sustantiva: no hay documentación sobre entrenamiento, datos, sesgos ni evaluación.
- Riesgo elevado de alucinación y comportamiento impredecible al ser un merge no validado con benchmarks.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que puede limitar la reproducibilidad.
- Sin información sobre idiomas soportados; no se puede garantizar un rendimiento correcto en castellano.
- Sin datos sobre longitud de contexto, lo que impide planificar su uso en tareas de contexto largo.
- Cero descargas y cero likes: no hay evidencia de uso en la comunidad ni validación externa.
- Aunque la licencia es Apache 2.0, conviene verificar que los modelos base no impongan restricciones adicionales que condicionen el uso comercial.
- No apto para producción sin una evaluación propia exhaustiva y sin benchmarks reproducibles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ronanlee777/sn92-w3mb
- Modelo base 1: https://huggingface.co/BlessJ/g31-decide
- Modelo base 2: https://huggingface.co/draven123/sn92-gen-r2-k6
