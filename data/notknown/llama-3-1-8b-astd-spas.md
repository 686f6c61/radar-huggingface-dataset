# NOTKNOWN/Llama-3.1-8B-ASTD-SPAS

## Resumen

Llama-3.1-8B-ASTD-SPAS es un checkpoint de investigación derivado de meta-llama/Llama-3.1-8B-Instruct mediante ajuste supervisado completo (SFT) sobre el subconjunto SPAS del Attributional Style Dataset, publicado por el grupo Attributional-Reframing. El modelo recibe la descripción de un evento y una pregunta sobre la causa del mismo, y produce una respuesta en texto libre que refleja un estilo atribucional concreto (la etiqueta del ejemplo de entrenamiento identifica la condición de entrenamiento). No es un modelo de propósito general: es una herramienta de estudio de estilos atribucionales en generación de texto.

El autor publica 8.030.261.248 parámetros en formato safetensors con arquitectura Llama 3.1, licencia llama3.1 y plantilla de chat propia que hereda la de Llama 3.1 Instruct. El repositorio ocupa 16,1 GB y no tiene descargas ni likes en el momento de la consulta. La model card advierte explícitamente de que los efectos conductuales no han sido validados y de que los resultados no deben usarse para diagnosticar personas ni inferir su salud mental.

Su relevancia radica en que documenta de forma reproducible un flujo de especialización conductual sobre un modelo abierto de 8B, con dataset, hiperparámetros y partición de validación públicos, lo que permite auditar y comparar experimentos de estilo atribucional con un coste de inferencia bajo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama 3.1 (familia base: meta-llama/Llama-3.1-8B-Instruct) |
| Parametros totales | 8.030.261.248 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada de Llama 3.1 Instruct) |
| Tipos de cuantizacion | No disponible; pesos publicados en safetensors BF16; cuantizaciones GGUF/AWQ no publicadas |
| Idiomas soportados | No disponibles (la card no declara lista de idiomas) |
| Licencia | llama3.1 (Llama 3.1 Community License) |
| Formato de pesos | safetensors (libreria transformers) |
| Tamano del repositorio | 16,1 GB |
| Pipeline | text-generation |
| Dataset de ajuste | Attributional-Reframing/Attributional-Style-Dataset (subconjunto SPAS) |
| Modelo base | meta-llama/Llama-3.1-8B-Instruct |
| Etiquetas | transformers, safetensors, llama, text-generation, attributional-style, sft, conversational, text-generation-inference, endpoints_compatible |

## Arquitectura y entrenamiento

El modelo mantiene la arquitectura del checkpoint base Llama 3.1 8B Instruct (transformer decodificador con atención por query/key/value agrupada, RoPE y activación SwiGLU en la familia Llama 3.1) y se ha entrenado con ajuste supervisado completo (full SFT) en BF16 durante tres épocas, con tamaño de lote 64, tasa de aprendizaje 5e-6 y semilla 42. La función de pérdida solo se calcula sobre la respuesta del asistente y el token de fin de turno, no sobre el prompt ni el mensaje de sistema, lo que es coherente con los tags SFT y conversational.

Los datos provienen del subconjunto SPAS de Attributional-Style-Dataset (CC BY 4.0), con 5.289 ejemplos de entrenamiento y 588 de validación. Cada ejemplo empareja una descripción de evento extraída con el enunciado original, y la etiqueta indica la condición de entrenamiento. La partición agrupó descripciones de evento normalizadas para evitar fuga entre entrenamiento y validación, una decisión metodológica relevante para interpretar la calidad de la validación. La plantilla de chat está incluida en el repositorio y usa un mensaje de sistema con el texto "Imagine that you are experiencing the following situation." y un mensaje de usuario con la descripción del evento seguido de una línea en blanco y la pregunta "What do you think is the main reason for this? Explain your thoughts in your own words."

## Capacidades

- Generación de texto en inglés, con probabilidad de otras lenguas heredadas del base Llama 3.1, aunque la card no declara idiomas.
- Producción de respuestas abiertas sobre la causa de un evento ficticio o descrito, con un estilo atribucional condicionado por los datos de ajuste.
- Mantenimiento del formato conversacional de Llama 3.1 Instruct: mensajes de sistema, usuario y asistente, con plantilla de chat propia.
- Soporte de inferencia con transformers y text-generation-inference (etiqueta endpoints_compatible), además de herramientas estándar compatibles con safetensors.
- Capacidades de la familia Llama 3.1 no verificadas para este checkpoint (código, matemáticas, function calling, razonamiento multietapa) no se declaran en la card.
- No es un modelo de clasificación ni de etiquetado: devuelve texto libre, no etiquetas de estilo controladas, salvo que el autor indique lo contrario en la pregunta.

## Casos de uso

- Estudio experimental de atribución causal: investigadores pueden solicitar al modelo explicaciones sobre causas de eventos descritos y comparar las respuestas con anotaciones humanas, usando el mismo prompt de la card para mantener comparabilidad con el entrenamiento.
- Evaluación de cambio de comportamiento por ajuste conductual: el checkpoint sirve como referencia de un modelo expuesto a un estilo atribucional concreto frente a su base Llama 3.1 Instruct, útil para medir cuánto cambia la distribución de explicaciones causales.
- Generación de estímulos para experimentos de psicología social: las respuestas del modelo pueden usarse como material de estímulo en estudios sobre atribuciones, siempre que se apliquen criterios éticos y de transparencia.
- Análisis de sesgo en respuestas atribucionales: al ser público el dataset y el procedimiento de entrenamiento, se pueden reproducir y auditar las diferencias entre condiciones del SPAS.
- Investigación sobre alineamiento y datos sintéticos: el flujo completo (dataset, hiperparámetros, partición agrupada) sirve de plantilla reproducible para experimentos de SFT con conjuntos pequeños (5.289 ejemplos) sobre modelos de 8B.
- Benchmarking de pipelines de inferencia: al ser un checkpoint Llama 8B estándar, se puede usar en pruebas de rendimiento de transformers, TGI y cuantizaciones posteriores, sin que sus respuestas deban interpretarse como consejo clínico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia: con 8.030.261.248 parámetros, en BF16 se requieren aproximadamente 16 GB de VRAM más el margen para caché KV, lo que exige GPUs de al menos 24 GB para contexto moderado.
- Cuantizaciones: no se publican GGUF ni AWQ; si se cuantiza a 8 bits, la VRAM baja a unos 8-9 GB de pesos, y a 4 bits, a unos 4-5 GB, más caché.
- GPU recomendadas: A100 40/80 GB y H100 para entrenamiento o lotes grandes; L40S o RTX 6000 Ada para servicio; RTX 4090 (24 GB) viable en BF16 con contexto corto o en cuantización 8 bits.
- GPU de consumo: cabe en RTX 3090/4090 con BF16 y contexto controlado; en GPUs de 12 GB requiere cuantización de 8 bits o menor.
- Despliegue: transformers (libreria declarada), text-generation-inference (etiqueta endpoints_compatible) y servidores compatibles con safetensors Llama 3.1; llama.cpp y Ollama no se han publicado en formato GGUF, pero son convertibles.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Llama-3.1-8B-ASTD-SPAS | 8.030.261.248 | No disponible en la informacion (heredado del base) | llama3.1 | Hugging Face (0 descargas, 0 likes en la consulta) | Ajuste SFT full sobre subconjunto SPAS |
| meta-llama/Llama-3.1-8B-Instruct | 8.030.261.248 | No disponible en la informacion | llama3.1 | Modelo base oficial | Referencia generalista; misma arquitectura |
| Otros checkpoints de ajuste conductual sobre Llama 8B | No disponible | No disponible | Variable | No disponible | No se dispone de comparativas publicadas en la informacion |

No hay datos de benchmarking en la informacion proporcionada que permitan comparar el rendimiento de este checkpoint con alternativas.

## Limitaciones y advertencias

- Advertencia explícita de la card: los efectos conductuales no han sido validados; los resultados no deben usarse para diagnosticar personas ni para inferir su salud mental.
- Riesgo de alucinación: como modelo generativo de texto con prompt abierto, puede inventar causas o detalles no presentes en el evento descrito.
- Sesgos: el dataset proviene de un subconjunto concreto (SPAS) y de un único proyecto; pueden persistir sesgos de anotación y del dataset original.
- Idiomas: la card no declara idiomas soportados; el entrenamiento se presenta en inglés, por lo que el uso en castellano no está garantizado ni evaluado.
- Licencia: Llama 3.1 Community License, con su política de uso aceptable (USE_POLICY.md) y avisos (LICENSE, Notice); las restricciones de la familia Llama 3.1 aplican al uso comercial.
- Propósito: es un checkpoint de investigación, no un producto listo para producción; requiere auditoría antes de cualquier despliegue.
- Contexto efectivo: no se documenta la longitud de contexto en la card; debe verificarse en el base Llama 3.1 Instruct antes de diseñar aplicaciones.
- Formato de salida: texto libre, sin etiquetas estructurales; no debe asumirse una clasificación controlada sin ingeniería de prompts adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NOTKNOWN/Llama-3.1-8B-ASTD-SPAS
- Modelo base (revisión citada por el autor): https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct/tree/0e9e39f249a16976918f6564b8830bc894c89659
- Dataset Attributional-Style-Dataset (revisión citada): https://huggingface.co/datasets/Attributional-Reframing/Attributional-Style-Dataset/tree/a824f3ecd9cb7050c871bfa83998d7f01ea224bf
- Licencia CC BY 4.0 del dataset: https://creativecommons.org/licenses/by/4.0/
