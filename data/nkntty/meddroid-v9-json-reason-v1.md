# nkntty/meddroid-v9-json-reason-v1

## Resumen

MedDroid-v9 JSON Reason v1 es un ajuste fino mediante LoRA de MedDroid-v9, que a su vez deriva de google/medgemma-4b-it. Lo publica el usuario nkntty en Hugging Face como un GGUF cuantizado en Q4_K_M de unos 2,5 GB, pensado para ejecutarse en local sin conexión. El modelo resuelve un problema muy concreto: producir respuestas estructuradas en JSON para un flujo de "segunda opinión" médica, con un diagnóstico diferencial ordenado, códigos ICD-10 verificables, banderas rojas y preguntas o pruebas que cambiarían el ranking.

La relevancia actual radica en que aplica un formato estricto y verificable a un modelo médico pequeño (3.880 millones de parámetros), lo que permite desplegarlo en hardware modesto y auditar cada salida contra la tabla ICD-10-CM. El entrenamiento se hizo únicamente con casos del split de entrenamiento de MedCaseReasoning (informes de casos PMC de acceso abierto, licencia MIT), sin usar el split de test ni registros reales de pacientes.

Al estar construido sobre MedGemma, hereda las condiciones de Health AI Developer Foundations de Google, lo que condiciona su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base google/medgemma-4b-it, ajuste fino LoRA) |
| Parametros totales | 3.880.263.168 (aproximadamente 3,88 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (distribucion publicada); otras cuantizaciones no disponibles |
| Idiomas soportados | ingles (en) |
| Licencia | other / health-ai-developer-foundations (terminos de Google Health AI Developer Foundations) |
| Formato de pesos | GGUF (tamano del repo: 2,5 GB) |
| Modelo base | CryptoGod97/meddroid-v9, google/medgemma-4b-it |
| Pipeline | no disponible |
| Etiquetas | gguf, medical, medgemma, meddroid, second-opinion, conversational, endpoints_compatible |

## Arquitectura y entrenamiento

El modelo parte de MedGemma-4B-it de Google, un transformer decoder-only de aproximadamente 3,88 mil millones de parámetros, y se ajusta en dos etapas mediante LoRA con Unsloth y TRL SFT, calculando la pérdida únicamente sobre las respuestas. La etapa 1 entrena los pares JSON de "segunda opinión": un diferencial ordenado con códigos ICD-10, hechos extraídos del caso, banderas rojas y una comprobación del diagnóstico de trabajo del médico; después, las preguntas que cambiarían el ranking y las pruebas recomendadas. La etapa 2, que corresponde a esta versión, usa 3700 ejemplos durante una época con tasa de aprendizaje 5e-05, mezclando unos 1500 ejemplos de razonamiento diagnóstico publicados de MedCaseReasoning (casos no usados en la etapa 1) con una repetición de los pares JSON para preservar el formato de salida.

Los datos de entrenamiento provienen exclusivamente del split de entrenamiento de MedCaseReasoning (zou-lab, licencia MIT, informes de casos PMC de acceso abierto); el split de test nunca se utilizó. Los objetivos JSON se generaron sin conexión con el propio MedDroid-v9, usando el diagnóstico publicado como pista solo en el momento de la generación, y después se validaron y repararon por código: los hechos deben aparecer en el texto del caso, los códigos ICD-10 se verifican contra la tabla ICD-10-CM, las banderas rojas y las preguntas se filtran, y cada ejemplo pasa por el arnés del hackathon. No se usaron API de IA en la nube ni registros reales de pacientes.

## Capacidades

- Generación de texto en inglés con razonamiento diagnóstico estructurado.
- Salida en JSON para un flujo de segunda opinión médica: diferencial ordenado, códigos ICD-10 verificables, hechos anclados al caso y banderas rojas.
- Generación de preguntas que cambiarían el ranking del diferencial y de pruebas diagnósticas recomendadas.
- Comprobación del diagnóstico de trabajo aportado por el médico.
- Formato conversacional (etiqueta conversational en el Hub).
- Compatibilidad con endpoints (etiqueta endpoints_compatible).
- Ejecución offline mediante GGUF cuantizado.
- No consta soporte de tool calling, agentes, visión, audio ni modo de razonamiento extendido; no disponible.

## Casos de uso

- Segunda opinión diagnóstica en consulta: el médico introduce el resumen del caso y su diagnóstico de trabajo, y el modelo devuelve un diferencial ordenado con códigos ICD-10 y banderas rojas; el formato JSON fijo facilita integrarlo en la historia clínica electrónica.
- Triage de banderas rojas: al exigir siempre banderas rojas en la salida, el modelo sirve para señalar signos de alarma en casos complejos antes de una revisión humana.
- Planificación de pruebas: la segunda salida del JSON enumera las pruebas que cambiarían el ranking, útil como lista de comprobación para el clínico.
- Formación médica: los casos de MedCaseReasoning permiten comparar el diferencial del modelo con el diagnóstico publicado en sesiones docentes.
- Investigación reproducible: al ser un GGUF offline de 2,5 GB, se puede ejecutar en portátiles para experimentos de evaluación sin enviar datos a la nube.
- Evaluación de calidad de salidas: los códigos ICD-10 verificables y los hechos anclados al caso permiten auditar automáticamente cada respuesta con código.
- Prototipos de soporte a la decisión: el formato JSON estable lo hace apto para pipelines que validen esquemas antes de mostrar la salida al médico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,5 GB de pesos en Q4_K_M más la caché KV; se estima un uso total de entre 3 y 4 GB según la longitud de contexto (no disponible dato oficial).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; funciona en RTX 3060, RTX 4060, RTX 4090, A100 o H100, aunque en estas últimas el modelo queda muy sobredimensionado.
- Cabe en GPU de consumo: sí, en tarjetas con 4 GB o más de VRAM; también en CPU mediante llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y servidores compatibles con GGUF; la etiqueta endpoints_compatible sugiere compatibilidad con endpoints tipo Hugging Face. vLLM y TGI no están confirmados para este GGUF.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nkntty/meddroid-v9-json-reason-v1 | 3,88 mil millones | no disponible | Segunda opinión médica en JSON | Health AI Developer Foundations | GGUF Q4_K_M en Hugging Face |
| google/medgemma-4b-it | aproximadamente 4 mil millones | no disponible | Modelo médico base multimodal de Google | Health AI Developer Foundations | Hugging Face |
| CryptoGod97/meddroid-v9 | no disponible | no disponible | Ajuste fino médico de MedGemma | no disponible | Hugging Face |

El modelo comparado más directo es su base MedGemma-4B-it: comparten tamaño y licencia, pero este ajuste añade el formato JSON de segunda opinión con ICD-10 verificados y banderas rojas obligatorias. Frente a MedDroid-v9, la versión JSON Reason v1 se especializa en las dos consultas de segunda opinión y en el razonamiento diagnóstico.

## Limitaciones y advertencias

- Es una ayuda a la decisión para un médico cualificado; no constituye un diagnóstico y no debe usarse de forma autónoma.
- Solo soporta inglés; no hay datos de rendimiento en otros idiomas.
- Riesgo de alucinación en códigos ICD-10 y hechos clínicos, aunque el entrenamiento filtra y verifica contra ICD-10-CM; conviene validar cada salida.
- La licencia Health AI Developer Foundations de Google impone restricciones específicas para uso comercial y clínico; es obligatorio revisar los términos antes de desplegar.
- El modelo se distribuye únicamente como GGUF Q4_K_M, lo que introduce pérdida de precisión frente a los pesos originales.
- No se han publicado benchmarks, por lo que el rendimiento clínico real no está cuantificado.
- Entrenado solo con casos de MedCaseReasoning (informes PMC), lo que puede sesgar hacia ese estilo de caso y patologías.
- Sin datos sobre la longitud de contexto efectiva, lo que limita el diseño de flujos con casos muy largos.
- No consta soporte de tool calling ni de visión, pese a que el modelo base MedGemma es multimodal.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nkntty/meddroid-v9-json-reason-v1
- Modelo base MedDroid-v9: https://huggingface.co/CryptoGod97/meddroid-v9
- Modelo base MedGemma-4B-it: https://huggingface.co/google/medgemma-4b-it
- Términos de Health AI Developer Foundations: https://developers.google.com/health-ai-developer-foundations/terms
- MedCaseReasoning (zou-lab): no disponible URL en la información proporcionada
