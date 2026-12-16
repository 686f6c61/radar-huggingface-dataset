# SLAI-AITP/Deepseek-V4-Flash-socsci-preview

## Resumen

Deepseek-V4-Flash-socsci-preview es un modelo de investigación publicado por SLAI-AITP en Hugging Face, derivado de la familia DeepSeek V4 Flash y especializado en la simulación de respuestas de encuestas en experimentos de ciencias sociales. Dado un perfil de encuestado, una condición experimental y una pregunta de encuesta, el modelo predice cómo respondería esa persona, permitiendo a los investigadores agregar las respuestas simuladas para comparar grupos y explorar cómo intervenciones concretas (por ejemplo, distintas formas de presentar las valoraciones de centros escolares) desplazan las respuestas.

El modelo combina ajuste supervisado fino (SFT) con aprendizaje por refuerzo de recompensa mixta para mejorar tanto la precisión de las predicciones individuales como la variación en la forma de responder de las personas. Según la model card, en una evaluación extraída de SocSci210 obtiene una puntuación de predicción individual de 0,774 (cuanto más alta, mejor) y una distancia de distribución grupal de 0,145 (cuanto más baja, mejor).

Es relevante ahora porque propone una alternativa basada en modelos de lenguaje a los paneles sintéticos tradicionales en investigación social, con métricas explícitas tanto a nivel individual como de distribución de grupo. La información pública disponible es muy limitada: no se detallan arquitectura, tamaño, contexto ni idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (derivado de la familia DeepSeek V4 Flash) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo. Por su nombre y su procedencia, se trata de un derivado de la familia DeepSeek V4 Flash, pero no se especifica si es un transformer denso, un modelo de mezcla de expertos (MoE) u otra variante, ni se indican el número de parámetros ni la longitud de contexto.

En cuanto al entrenamiento, la información disponible indica que el modelo combina ajuste supervisado fino (SFT) con aprendizaje por refuerzo con recompensa mixta. El objetivo declarado es doble: mejorar la precisión de las predicciones individuales de respuesta y capturar la variación en la forma en que responden las personas. No se detallan el número de tokens de entrenamiento, la composición del dataset, ni los detalles del esquema de recompensas.

## Capacidades

- Simulación de respuestas de encuestas a partir de un perfil de encuestado, una condición experimental y una pregunta.
- Predicción a nivel individual: estima la respuesta concreta de un encuestado.
- Captura de variación interindividual: el modelo busca reproducir la dispersión real de respuestas, no solo la media.
- Agregación de respuestas simuladas para comparar grupos y analizar el efecto de intervenciones experimentales.
- Ajuste fino específico para dominios de ciencias sociales (socsci).
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Simulación de encuestas en experimentos de ciencias sociales: dado un perfil de encuestado y una condición experimental, el modelo genera la respuesta esperada, lo que permite estimar efectos de tratamiento sin reclutar una muestra completa en la fase de diseño.
- Estudios de encuadre (framing) de información: explorar cómo distintas formas de presentar un mismo dato, como las valoraciones de centros escolares, desplazan las respuestas de los encuestados antes de lanzar el trabajo de campo.
- Pretest de cuestionarios: generar respuestas simuladas para detectar preguntas ambiguas o categorías problemáticas antes de la recogida real de datos.
- Análisis de subgrupos: agregar las predicciones individuales por perfil demográfico o actitudinal para comparar distribuciones entre grupos y detectar diferencias sistemáticas.
- Investigación metodológica sobre paneles sintéticos: usar el modelo como referencia para estudiar hasta qué punto los modelos de lenguaje reproducen la distribución de respuestas humanas, comparando la distancia de distribución grupal (0,145 en SocSci210) con datos reales.
- Generación de datos sintéticos para entrenamiento o aumento de datos: producir respuestas etiquetadas por perfil y condición para pipelines de análisis estadístico o para entrenar clasificadores auxiliares.
- Docencia y formación en metodología: ilustrar cómo un modelo condicionado por perfil y tratamiento aproxima el comportamiento de encuestados en escenarios controlados.

## Benchmarks y rendimiento

| Metrica | Valor | Direccion |
|---|---|---|
| Puntuacion de prediccion individual (SocSci210) | 0,774 | mayor es mejor |
| Distancia de distribucion grupal (SocSci210) | 0,145 | menor es mejor |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (no se publica el tamaño del modelo).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no disponibles; no se documentan pesos en formatos GGUF, safetensors ni integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de información suficiente para una comparativa cuantitativa con alternativas. La model card no identifica modelos comparables ni publica resultados frente a otros sistemas de simulación de encuestados. Como referencia cualitativa, el modelo se posiciona frente a paneles sintéticos clásicos basados en reglas o modelos estadísticos, pero no se aportan datos de comparación.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Deepseek-V4-Flash-socsci-preview | no disponible | no disponible | 0,774 individual / 0,145 grupal (SocSci210) | Apache 2.0 | Hugging Face |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo de investigación en estado de vista previa (preview): no hay evidencia de validación en producción ni de estabilidad a largo plazo.
- Riesgo de alucinación: al predecir respuestas de encuestas, puede generar respuestas plausibles pero no fieles al comportamiento real de un encuestado concreto.
- Sesgos conocidos: no se documentan, pero un modelo entrenado para simular respuestas humanas puede amplificar sesgos presentes en los datos de entrenamiento o en los perfiles utilizados.
- Limitaciones de idioma: no se especifican los idiomas soportados; la evaluación se realiza sobre SocSci210, sin detalle de cobertura lingüística.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo está orientado a investigación y no se ofrecen garantías de idoneidad para decisiones reales sobre poblaciones.
- Caveat para producción: las métricas publicadas (0,774 y 0,145) provienen de una única evaluación sobre SocSci210 y no se acompañan de intervalos de confianza ni de detalles del protocolo, por lo que su generalización a otros dominios o poblaciones es incierta.
- No se documentan requisitos de hardware, formatos de pesos ni métodos de cuantización, lo que dificulta planificar su despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/SLAI-AITP/Deepseek-V4-Flash-socsci-preview
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.
