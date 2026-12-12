# Thisissamayah/meddroid-v9-complex

## Resumen

MedDroid-v9-complex es un ajuste fino LoRA continuado del modelo médico MedGemma-4b-it de Google, publicado por el usuario Thisissamayah en Hugging Face. Se trata de una variante especializada en generar "segundas opiniones" médicas estructuradas en formato JSON, desarrollada para la pista "Sharper Second Opinion" del hackathon MedDroid-v9. El modelo parte del adaptador CryptoGod97/meddroid-v9-lora y continúa su entrenamiento sobre 7.200 pares de casos clínicos construidos a partir del split de entrenamiento de MedCaseReasoning.

La contribución principal del modelo no es una mejora en precisión diagnóstica, sino la consistencia de formato: según el autor, produce salidas conformes al esquema en el 100% de los 20 casos de prueba del hackathon, frente a los 17 de 20 fallos de formato del baseline MedDroid-v9. La salida incluye citas con identificadores de hechos, códigos ICD-10, verificación de anclaje, efectos de preguntas y pruebas diagnósticas con coste asociado.

El modelo se distribuye únicamente en formato GGUF Q4_K_M (2,5 GB de repositorio) y está pensado para ejecutarse con llama.cpp usando el formato de chat de Gemma. Con 3.880.263.168 parámetros, es un modelo de aproximadamente 4B parámetros orientado a asistencia clínica como apoyo a la decisión para profesionales médicos cualificados, no como herramienta de diagnóstico autónomo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de google/medgemma-4b-it) |
| Parámetros totales | 3.880.263.168 (~3,9B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | GGUF Q4_K_M (única versión publicada) |
| Idiomas soportados | no disponible |
| Licencia | other (sujeta a los términos Google Health AI Developer Foundations del modelo base y a los términos del adaptador MedDroid-v9) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del transformer MedGemma-4b-it de Google, sobre el que se aplicó inicialmente el adaptador LoRA CryptoGod97/meddroid-v9-lora. Sobre esa base, este ajuste continuado empleó 7.200 pares en formato JSON de "segunda opinión" construidos a partir del split de entrenamiento de MedCaseReasoning, usando los propios prompts de diferencial y de preguntas/pruebas del harness del hackathon, con cada objetivo validado contra el esquema. El entrenamiento LoRA se detuvo en el checkpoint 1600 de 1800 y se exportó a GGUF Q4_K_M.

No se especifican en la información disponible detalles sobre el número total de tokens de entrenamiento, la composición completa del dataset más allá de los pares de MedCaseReasoning, ni si se aplicaron técnicas de RLHF o DPO. La innovación técnica declarada es la consistencia estructural de la salida (esquema válido, citas, códigos ICD-10, verificación de anclaje), no una mejora de razonamiento clínico.

## Capacidades

- Generación de segundas opiniones médicas estructuradas en JSON con esquema validado.
- Producción de diagnósticos diferenciales con citas mediante identificadores de hechos (fact-id).
- Asignación de códigos ICD-10 en la salida.
- Verificación de anclaje (anchoring check) y evaluación de efectos de preguntas.
- Propuesta de pruebas diagnósticas con coste asociado.
- Conversación multi-turno en formato de chat de Gemma.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente; el flujo de segunda opinión implica varios componentes estructurados.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Segunda opinión clínica estructurada: el modelo genera una salida JSON con diferencial, códigos ICD-10 y pruebas propuestas que un médico cualificado puede revisar como apoyo a la decisión, aprovechando la consistencia de esquema medida (0/20 fallos de formato).
- Integración en pipelines de evaluación clínica: al producir salidas conformes al esquema en todos los casos del hackathon, encaja en harnesses automáticos que validan estructura (por ejemplo, el `meddroid_eval.py` del hackathon) sin necesidad de post-procesado correctivo.
- Sistemas de documentación médica asistida: la inclusión de citas con identificadores de hechos y códigos ICD-10 facilita el trazado de la recomendación a la evidencia del caso, útil en entornos de revisión.
- Prototipado de asistentes de razonamiento diagnóstico: sirve como base para experimentar con flujos de preguntas y pruebas diagnósticas costeadas en entornos de investigación, ejecutándose localmente vía llama.cpp en hardware modesto.
- Despliegue en entornos con recursos limitados: su cuantización Q4_K_M (~2,5 GB) permite ejecución en estaciones de trabajo sin GPU de datacenter, adecuado para demos y pruebas de concepto clínicas.
- Formación y simulación clínica: la estructura de salida (diferencial, anclaje, efectos de preguntas) puede usarse como material de revisión de razonamiento en contextos educativos supervisados.

## Benchmarks y rendimiento

Resultados medidos por el autor sobre los 20 casos incluidos del hackathon, con harness de coincidencia de palabras y temperatura 0,2:

| Métrica | MedDroid-v9-complex | Baseline MedDroid-v9 |
|---|---|---|
| Fallos de formato | 0/20 | 17/20 |
| Top-1 | 30% | 40% |
| Top-3 | 40% | 50% |
| Top-5 | 40% | 55% |

El autor advierte explícitamente que la diferencia en precisión (dos o tres casos) está dentro del ruido de una muestra de 20 casos y no reclama mejora de precisión diagnóstica. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, MedQA u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3-4 GB con la cuantización Q4_K_M publicada (tamaño de pesos ~2,5 GB más overhead de contexto).
- GPU recomendadas: cualquier GPU consumer con 6 GB o más de VRAM (RTX 3060, RTX 4060, RTX 4090); también ejecutable en CPU.
- Cabe en GPU consumer: sí, en la mayoría de tarjetas con 6 GB o más, y en CPU mediante llama.cpp.
- Opciones de despliegue: llama.cpp (formato de chat de Gemma), harness `meddroid_eval.py` del hackathon; otras opciones como vLLM, TGI u Ollama no están documentadas en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MedDroid-v9-complex | ~3,9B | no disponible | Segunda opinión médica estructurada (GGUF) | other (términos Google Health AI + adaptador) | Hugging Face |
| MedDroid-v9 (baseline) | ~3,9B | no disponible | Segunda opinión médica | no disponible | Adaptador LoRA (CryptoGod97/meddroid-v9-lora) |
| google/medgemma-4b-it | ~4B | no disponible | Modelo médico generalista multimodal | Términos Google Health AI | Hugging Face |

No se dispone de datos de benchmarks comparables entre estos modelos más allá de los 20 casos del hackathon reportados por el autor.

## Limitaciones y advertencias

- No es una herramienta de diagnóstico: el propio autor lo define como apoyo a la decisión para un médico cualificado.
- La evaluación se limita a 20 casos del hackathon; la diferencia de precisión frente al baseline está dentro del ruido estadístico de esa muestra.
- Riesgo de alucinación inherente a los modelos de lenguaje, especialmente crítico en contexto clínico.
- Sesgos conocidos: no disponible en la información proporcionada.
- Limitaciones de contexto e idioma: no disponibles; la model card no especifica ventana de contexto ni idiomas soportados.
- Restricciones de licencia: uso sujeto a los términos Google Health AI Developer Foundations aceptados para el modelo base y a los términos del adaptador MedDroid-v9; revisar antes de cualquier uso comercial.
- Solo se publica la cuantización Q4_K_M en GGUF; no hay pesos en safetensors ni otras cuantizaciones disponibles en el repositorio.
- Modelo con 0 descargas y 0 likes en el momento de la consulta; sin validación independiente por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Thisissamayah/meddroid-v9-complex
- Modelo base: https://huggingface.co/google/medgemma-4b-it
- Adaptador previo: https://huggingface.co/CryptoGod97/meddroid-v9-lora
- Dataset de referencia (MedCaseReasoning): no disponible enlace directo en la información proporcionada
- Paper, blog o demo del modelo: no disponible
