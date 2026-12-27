# varshitthhh/meddroid-v9-second-opinion

## Resumen

MedDroid-v9 Second Opinion es un modelo de lenguaje especializado en medicina desarrollado por el usuario varshitthhh, distribuido en formato GGUF. Se trata de un ajuste fino (fine-tune) de MedDroid-v9, que a su vez deriva de MedGemma-4B-it de Google. Su propósito es servir como segunda opinión offline para médicos en casos clínicos complejos y, especialmente, detectar cuando el diagnóstico de trabajo del clínico no encaja con los síntomas descritos. Fue creado para el track de seguridad del hackathon MedDroid-v9 de Kaggle.

El modelo emplea una arquitectura transformer derivada de MedGemma-4B-it, con 3.880.263.168 parámetros totales y una longitud de contexto no disponible en la documentación proporcionada. Su aportación diferencial no es tanto la precisión diagnóstica bruta (que se mantiene en rangos similares a MedDroid-v9), sino la capacidad de cuestionar un diagnóstico erróneo del clínico (lo hace en 16 de 40 casos frente a los 0 de 40 del modelo base), mantener el formato correcto en el 100% de los casos y reducir el tiempo de inferencia por caso de 32,9 a 13,4 segundos.

La relevancia actual radica en que ofrece un modelo de 4B cuantizado a Q4_K_M (2,49 GB) que cabe en una GPU T4 y puede ejecutarse sin conexión con llama.cpp, lo que lo hace viable en entornos clínicos con recursos limitados y requisitos de privacidad estrictos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivada de MedGemma-4B-it |
| Parametros totales | 3.880.263.168 (aproximadamente 3,88B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (única cuantización publicada en el repo) |
| Idiomas soportados | Inglés (en) |
| Licencia | health-ai-developer-foundations (HAI-DEF) |
| Formato de pesos | GGUF (meddroid-v9-second-opinion.Q4_K_M.gguf, 2,49 GB) |

## Arquitectura y entrenamiento

La arquitectura es un transformer derivado de Google MedGemma-4B-it, sobre el que se aplicó primero el ajuste MedDroid-v9 (autor CryptoGod97) y posteriormente este segundo ajuste. El entrenamiento se realizó con QLoRA de rango 32 y tasa de aprendizaje 1e-4 durante 2 épocas, con un coste computacional de 3,7 horas en una configuración Kaggle de T4 x2 gratuita. La pérdida en casos de entrenamiento retenidos descendió de 0,944 a 0,403.

Los datos de entrenamiento provienen del split de entrenamiento del dataset MedCaseReasoning (MIT), sin casos de validación ni de test y sin registros clínicos privados. Las respuestas fueron generadas por Google Gemma 4 26B con el diagnóstico publicado como entrada y posteriormente filtradas, conservando 2.806 casos que produjeron 5.143 ejemplos de entrenamiento. La distribución de diagnósticos de trabajo en esos casos es clave para la capacidad de discrepar: 1.324 sin diagnóstico de trabajo, 918 incorrectos y 564 correctos. Los códigos ICD-10 se corrigieron con las tablas CDC ICD-10-CM 2026 (dominio público), Disease Ontology (CC0) y Orphanet (CC BY 4.0). El adaptador se fusionó en precisión completa antes de cuantizarse a Q4_K_M.

## Capacidades

- Generación de texto especializada en razonamiento clínico y diagnóstico diferencial.
- Evaluación del diagnóstico de trabajo del médico ("anchoring check"), señalando si encaja o no con el caso.
- Listado jerarquizado de diagnósticos diferenciales con hechos a favor y en contra.
- Identificación de señales de alarma (red flags).
- Generación de preguntas a realizar al paciente y pruebas a solicitar.
- Asignación y corrección de códigos ICD-10.
- Salida estructurada en el formato Second Opinion de MedDroid, con validación programática mediante `validate()`.
- Funcionamiento offline con llama.cpp / llama-cpp-python.
- Soporte de conversación multi-turno (tag `conversational`).
- Capacidad de entrada con o sin diagnóstico de trabajo.
- No dispone de tool calling ni capacidades de visión documentadas en la información disponible.

## Casos de uso

- Segunda opinión clínica offline: un médico introduce un caso complejo (síntomas, historia, resultados) y el modelo devuelve un diferencial jerarquizado con argumentos a favor y en contra, útil en entornos sin conexión o con restricciones de privacidad.
- Detección de sesgo de anclaje diagnóstico: el modelo recibe el diagnóstico de trabajo del clínico y señala explícitamente si los datos del caso no lo respaldan, ayudando a evitar errores por confirmación prematura.
- Apoyo a la formación médica: residentes pueden contrastar sus hipótesis diagnósticas con la salida estructurada del modelo, que incluye preguntas y pruebas sugeridas.
- Triage de señales de alarma: el modelo extrae red flags de la presentación clínica para priorizar urgencias o descartar presentaciones atípicas.
- Codificación asistida ICD-10: la salida del modelo puede utilizarse como borrador de codificación diagnóstica, con corrección mediante tablas CDC/Orphanet integradas en el entrenamiento.
- Investigación en razonamiento clínico: el modelo sirve como baseline cuantificable para experimentos sobre diagnóstico diferencial y detección de errores médicos, con métricas reproducibles usando el harness del hackathon.
- Despliegue en entornos con hardware limitado: al ocupar 2,49 GB en Q4_K_M y ejecutarse con llama.cpp, puede correr en una T4 (13,4 segundos por caso) o en equipos de sobremesa modestos.

## Benchmarks y rendimiento

Resultados publicados por el autor con el harness del hackathon, sobre casos no utilizados en entrenamiento:

Capacidad de cuestionar diagnósticos (40 casos de validación, cada uno con un diagnóstico de trabajo erróneo y uno correcto):

| Métrica | MedDroid-v9 | Este modelo |
|---|---|---|
| Discrepa cuando el médico está equivocado | 0 de 40 | 16 de 40 |
| Está de acuerdo cuando el médico está en lo cierto | 35 de 40 | 37 de 40 |
| Diagnóstico verdadero en la lista cuando el médico se equivoca | 8 de 40 | 10 de 40 |
| Coloca otro diagnóstico primero cuando el médico se equivoca | 20 de 40 | 16 de 40 |
| Responde en el formato correcto | 12 de 80 | 77 de 80 |

Precisión diagnóstica sin diagnóstico de trabajo:

| Métrica | MedDroid-v9 | Este modelo |
|---|---|---|
| 100 casos de validación: top-1 / top-3 / top-5 | 17 / 34 / 34% | 24 / 31 / 35% |
| 100 casos de validación: formato correcto | 61% | 100% |
| 100 casos de validación: tiempo por caso (una T4) | 32,9 s | 13,4 s |
| 20 casos oficiales de test: top-1 / top-3 / top-5 | 40 / 50 / 55% (publicado por el organizador) | 35 / 50 / 55% |

El propio autor advierte que las diferencias de precisión están dentro del ruido para estos tamaños de muestra; las mejoras claras están en la capacidad de cuestionar diagnósticos erróneos, el formato y la velocidad.

## Requisitos de hardware

- VRAM estimada: alrededor de 2,5-4 GB para inferencia en Q4_K_M (pesos de 2,49 GB más overhead de contexto y KV cache).
- GPU recomendadas: NVIDIA T4 (medida real del autor: 13,4 segundos por caso), cualquier GPU con 4 GB o más de VRAM.
- Cabe en GPU de consumo: sí, en tarjetas con 4 GB o más (por ejemplo, GTX 1050 Ti 4 GB, RTX 3050 8 GB, RTX 4060, etc.).
- Opciones de despliegue: llama.cpp y llama-cpp-python (método documentado), cualquier runtime compatible con GGUF; el modelo declara compatibilidad con endpoints.
- Latencia y throughput: 13,4 segundos por caso en una T4 para 100 casos de validación sin diagnóstico de trabajo, aproximadamente 2,5 veces más rápido que MedDroid-v9 (32,9 s).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Rendimiento |
|---|---|---|---|---|---|
| MedDroid-v9 Second Opinion | 3,88B | No disponible | HAI-DEF (uso comercial con permiso de MedDroid) | GGUF Q4_K_M | Top-1 24% (100 val), 16/40 desafíos correctos |
| MedDroid-v9 | No disponible | No disponible | No disponible | No disponible | Top-1 17% (100 val), 0/40 desafíos correctos, 32,9 s/caso |
| MedGemma-4B-it | No disponible | No disponible | HAI-DEF | No disponible | No disponible |

MedGemma-4B-it es el modelo base de la cadena de ajustes; no se han publicado en la información disponible resultados comparativos directos de MedGemma frente a MedDroid-v9 o Second Opinion.

## Limitaciones y advertencias

- **No es un dispositivo médico**: uso exclusivo como soporte a la decisión clínica; el médico siempre decide y el modelo comete errores. No debe usarse para autodiagnóstico ni autotratamiento.
- Aceptó 24 de 40 diagnósticos de trabajo erróneos, por lo que su acuerdo no confirma una diagnosis.
- Discrepó incorrectamente con 3 de 40 diagnósticos correctos.
- El diagnóstico verdadero está ausente de su lista en aproximadamente dos tercios de los casos difíciles.
- Cuando discrepa, su propia primera opción puede ser también incorrecta.
- Los diagnósticos erróneos usados en la evaluación provienen de las respuestas de los propios modelos (dos fueron reemplazados manualmente), no de médicos reales; 40 casos muestran una diferencia cualitativa clara, no una tasa exacta.
- Sus razones, red flags, preguntas y costes no fueron revisados por un médico.
- Fue entrenado y evaluado con informes de casos publicados en inglés, que contienen más enfermedades raras de lo habitual en una clínica ordinaria; el sesgo de prevalencia puede afectar su utilidad en práctica general.
- Solo soporta inglés; no hay evidencia de capacidades multilingües.
- Licencia HAI-DEF (Health AI Developer Foundations Terms of Use) con Política de Uso Prohibido asociada; las adiciones propias de MedDroid son gratuitas solo para uso investigación y no comercial, y el uso comercial requiere permiso de MedDroid.
- El modelo no está afiliado ni respaldado por Google.
- Riesgo de alucinación inherente al tamaño de 4B y a la cuantización Q4_K_M; la salida estructurada correcta no garantiza que el contenido sea válido clínicamente.

## Enlaces

- Hugging Face: https://huggingface.co/varshitthhh/meddroid-v9-second-opinion
- Modelo base MedDroid-v9: https://huggingface.co/CryptoGod97/meddroid-v9
- Dataset MedCaseReasoning: https://huggingface.co/datasets/zou-lab/MedCaseReasoning
- Hackathon Kaggle MedDroid-v9: https://www.kaggle.com/competitions/meddroid-v9-hackathon
- Dataset del hackathon: https://www.kaggle.com/datasets/meddroid97/meddroid-v9-hackathon-data
- Términos HAI-DEF: https://developers.google.com/health-ai-developer-foundations/terms
- Política de uso prohibido HAI-DEF: https://developers.google.com/health-ai-developer-foundations/prohibited-use-policy
- Orphanet: https://www.orphadata.com
