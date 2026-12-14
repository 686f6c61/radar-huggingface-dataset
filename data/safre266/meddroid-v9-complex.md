# safre266/meddroid-v9-complex

## Resumen

MedDroid-v9 Complex es un ajuste fino del modelo médico MedGemma-4B-it de Google, distribuido en formato GGUF con cuantización Q4_K_M por el usuario safre266. Está desarrollado en el contexto del hackathon "MedDroid-v9 Hackathon: Offline AI for Complex Cases" y su objetivo es ofrecer soporte a la decisión clínica en entornos sin conectividad, de modo que los datos de pacientes no salgan del dispositivo local. Con 3.880.263.168 parámetros y un tamaño de repositorio de 2,5 GB, está pensado para ejecutarse en hardware modesto mediante llama.cpp u Ollama.

El modelo parte de la familia MedGemma de Google, orientada a tareas de salud, y ha sido afinado con informes de casos abiertos del split de entrenamiento del conjunto MedCaseReasoning (licencia MIT), excluyendo explícitamente el split de test. La propuesta encaja en el nicho creciente de modelos médicos pequeños, cuantizados y desplegables en local, donde la privacidad y la ausencia de dependencia de la nube son requisitos de primer orden.

La relevancia actual del modelo radica en su enfoque de despliegue offline para casos clínicos complejos, aunque se trata de una publicación muy reciente (creada el 14 de diciembre de 2026), sin descargas ni valoraciones, y con licencia restrictiva que limita el uso comercial sin autorización expresa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de google/medgemma-4b-it); detalles internos no disponibles |
| Parametros totales | 3.880.263.168 |
| Parametros activos | no disponible (no es MoE según los metadatos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF); otras cuantizaciones no disponibles |
| Idiomas soportados | no disponible |
| Licencia | other (términos Health AI Developer Foundations de Google; uso comercial con permiso de MedDroid) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del transformer MedGemma-4B-it de Google, si bien la model card no detalla la configuración interna (número de capas, dimensiones ocultas, mecanismo de atención o tipo de tokenizador). El ajuste fino se realizó sobre el split de entrenamiento del conjunto MedCaseReasoning, compuesto por informes de casos clínicos con licencia abierta MIT, y se excluyó estrictamente el archivo `test.parquet` para evitar contaminación de la evaluación. La model card declara que no se emplearon registros de pacientes reales ni identificables.

No se especifica el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de alineación como RLHF o DPO. Tampoco se documentan innovaciones técnicas adicionales (decodificación especulativa, atención lineal o modos de razonamiento explícito). La contribución principal del autor es la cuantización Q4_K_M y el empaquetado para inferencia offline.

## Capacidades

- Generación de texto conversacional orientada a soporte a la decisión clínica.
- Razonamiento sobre casos clínicos complejos, derivado del ajuste con informes de casos de MedCaseReasoning.
- Despliegue offline: funciona sin enviar datos a APIs externas, lo que permite su uso en entornos con requisitos de privacidad.
- Compatibilidad con endpoints (según la etiqueta `endpoints_compatible` del Hub).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible; la model card está redactada en inglés y no declara idiomas.
- Capacidades especiales (visión, audio, modo thinking): no disponible; la model card no las menciona.

## Casos de uso

- Soporte a la decisión clínica en entornos rurales o sin conectividad: el modelo puede ejecutarse en un portátil con llama.cpp u Ollama y ofrecer orientación a profesionales sanitarios sobre casos complejos sin exponer datos de pacientes a la nube.
- Triaje y resumen de informes de casos: gracias a su ajuste sobre MedCaseReasoning, puede resumir y estructurar la información de un caso clínico para facilitar la revisión por parte del clínico.
- Formación médica y simulación: útil para generar discusiones de casos docentes a partir de viñetas clínicas, siempre con supervisión de un tutor cualificado.
- Asistencia en entornos con requisitos estrictos de privacidad (hospitales, clínicas): al ser un GGUF local, cumple con políticas que prohíben el envío de datos clínicos a servicios externos.
- Prototipado de asistentes clínicos en investigación: su tamaño de 4B y cuantización Q4_K_M permiten iterar rápidamente en estaciones de trabajo con GPU de consumo.
- Evaluación comparativa de modelos médicos pequeños: sirve como referencia para estudiar el efecto del ajuste fino sobre casos complejos frente al MedGemma base.
- Despliegue en dispositivos con recursos limitados: el tamaño de 2,5 GB del repositorio facilita su distribución en equipos con poca VRAM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 2,5-3 GB con la cuantización Q4_K_M (el repositorio ocupa 2,5 GB); el cálculo exacto depende del contexto configurado.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; RTX 3060, RTX 4060, RTX 4090, A100 o H100 son válidas, aunque el modelo está claramente orientado a GPU de consumo.
- Cabe en GPU de consumo: sí, en modelos con 4 GB o más de VRAM (por ejemplo, GTX 1650, RTX 3050, RTX 4060).
- Opciones de despliegue: llama.cpp y Ollama son las vías indicadas en la model card; también es compatible con endpoints según la etiqueta del Hub. vLLM y TGI no están confirmados para este GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| MedDroid-v9 Complex | 3,88B | no disponible | GGUF Q4_K_M | other (uso comercial con permiso) | Ajuste fino médico offline |
| google/medgemma-4b-it | 4B | no disponible en esta ficha | safetensors | términos Health AI Developer Foundations | Modelo base de Google |
| MedGemma-27B-it | 27B | no disponible en esta ficha | safetensors | términos Health AI Developer Foundations | Variante mayor de la misma familia |

La comparación con alternativas fuera de la familia MedGemma no está disponible en la información proporcionada.

## Limitaciones y advertencias

- No es un dispositivo médico ni sustituye el juicio clínico de un profesional cualificado; la propia model card lo declara como soporte a la decisión.
- Riesgo de alucinación inherente a los modelos de lenguaje, especialmente crítico en contexto clínico.
- Sesgos conocidos: no documentados en la información disponible.
- Idiomas soportados no declarados; no se garantiza un rendimiento adecuado en castellano.
- Licencia restrictiva: los términos de Health AI Developer Foundations de Google se aplican, y el uso comercial requiere permiso expreso de MedDroid (support@medicalandroid.com).
- Modelo sin descargas ni validación comunitaria (0 descargas, 0 likes en el momento de la consulta); no hay evidencia independiente de su calidad.
- Entrenado únicamente con informes de casos abiertos de MedCaseReasoning; su generalización a otras poblaciones o especialidades no está demostrada.
- Longitud de contexto no especificada, lo que dificulta planificar su uso con historiales clínicos largos.
- No se han publicado benchmarks, por lo que no es posible comparar su rendimiento con el modelo base ni con alternativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/safre266/meddroid-v9-complex
- Modelo base: https://huggingface.co/google/medgemma-4b-it
- Términos de Health AI Developer Foundations: https://developers.google.com/health-ai-developer-foundations/terms
- Conjunto de datos MedCaseReasoning: no disponible en la información proporcionada
- Repositorio de llama.cpp: no disponible en la información proporcionada
- Ollama: no disponible en la información proporcionada
