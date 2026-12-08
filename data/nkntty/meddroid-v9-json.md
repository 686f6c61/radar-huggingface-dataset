# nkntty/meddroid-v9-json

## Resumen

MedDroid-v9-json es un ajuste fino mediante LoRA del modelo MedDroid-v9, que a su vez deriva de google/medgemma-4b-it. Lo publica el usuario nkntty en Hugging Face como un checkpoint en formato GGUF con cuantización Q4_K_M de aproximadamente 2,5 GB, pensado para ejecución local y sin conexión. El objetivo declarado es especializar al modelo en un flujo concreto de "segunda opinión médica": generar dos respuestas JSON estructuradas que incluyan un diagnóstico diferencial ordenado con códigos ICD-10, hechos verificables anclados al texto del caso, banderas rojas y una comprobación del diagnóstico de trabajo del clínico, seguidas de las preguntas que cambiarían el orden del diferencial y las pruebas que convendría solicitar.

El modelo conserva la arquitectura y el tamaño de MedGemma-4B-it (3.880.263.168 parámetros según los pesos safetensors del repositorio base), por lo que es un transformer denso de aproximadamente 4.000 millones de parámetros. Su relevancia actual reside en que demuestra un patrón de especialización muy acotado sobre un modelo médico abierto: en lugar de un ajuste generalista, se entrena exclusivamente sobre dos prompts de formato fijo, lo que permite obtener salidas estructuradas y verificables por código, algo útil para integrar en sistemas de apoyo a la decisión clínica.

La licencia no es abierta en sentido estricto: se rige por los términos Health AI Developer Foundations de Google, heredados de MedGemma, y el autor restringe explícitamente el uso a apoyo a la decisión para personal médico cualificado, no como diagnóstico. El idioma declarado es únicamente inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (hereda la de google/medgemma-4b-it; detalles internos de capas y atención no disponibles en la información proporcionada) |
| Parametros totales | 3.880.263.168 (3,88 B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (única publicada en este repositorio) |
| Idiomas soportados | Inglés (en) |
| Licencia | Health AI Developer Foundations (Google), etiquetada como "other"; enlace a los términos de Google |
| Formato de pesos | GGUF (repo de 2,5 GB); el modelo base original en safetensors |
| Modelo base | CryptoGod97/meddroid-v9, que a su vez deriva de google/medgemma-4b-it |
| Tamaño del repositorio | 2,5 GB |
| Pipeline | No disponible |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de MedGemma-4B-it, un transformer denso de unos 3,88 mil millones de parámetros. La información proporcionada no detalla el número de capas, la configuración de atención ni la ventana de contexto efectiva, por lo que esos datos quedan como no disponibles. El ajuste se realiza mediante LoRA sobre el checkpoint MedDroid-v9, no sobre el modelo original de Google.

El entrenamiento usa Unsloth junto con TRL en modo SFT, sobre 1422 ejemplos, 2 épocas y una tasa de aprendizaje de 0,0001, calculando la pérdida únicamente sobre las respuestas. Los datos provienen exclusivamente del split de entrenamiento de MedCaseReasoning (zou-lab, licencia MIT, informes de casos de acceso abierto de PMC); el split de test no se utilizó. Los objetivos JSON se generaron sin conexión con el propio MedDroid-v9, pasando el diagnóstico publicado como pista solo en el momento de la generación, y después se comprobaron y repararon por código: los hechos deben aparecer en el texto del caso, los códigos ICD-10 se validan contra la tabla ICD-10-CM, y las banderas rojas y preguntas se filtran. Cada ejemplo pasa por el harness del hackathon. No se emplearon API de IA en la nube ni registros de pacientes reales.

## Capacidades

- Generación de texto clínico estructurado en JSON con un esquema fijo de dos respuestas (diferencial ordenado y preguntas/pruebas).
- Diagnóstico diferencial ordenado con asignación de códigos ICD-10 verificables contra la tabla ICD-10-CM.
- Anclaje de hechos al texto del caso: el modelo está entrenado para que cada hecho declarado aparezca en el caso proporcionado.
- Detección y declaración de banderas rojas clínicas de forma sistemática.
- Comprobación del diagnóstico de trabajo del médico, contrastándolo con el diferencial propuesto.
- Generación de preguntas que cambiarían el orden del diferencial y de pruebas diagnósticas recomendadas.
- Conversación multi-turno (etiqueta conversational en Hugging Face).
- Compatibilidad con endpoints (etiqueta endpoints_compatible).
- Capacidades multimodales: no disponibles en esta ficha; aunque MedGemma-4B-it es un modelo médico multimodal, la información proporcionada no confirma que este ajuste conserve la entrada de imagen.
- Tool calling / function calling: no disponible en la información proporcionada.
- Modo de razonamiento explícito (thinking mode): no disponible en la información proporcionada.

## Casos de uso

- Segunda opinión estructurada en consulta: el clínico introduce el caso y el modelo devuelve un diferencial ordenado con códigos ICD-10 y banderas rojas, lo que facilita la revisión rápida antes de cerrar el diagnóstico de trabajo.
- Verificación de codificación clínica: al validar los códigos ICD-10 contra la tabla ICD-10-CM, las salidas sirven como borrador de codificación que el codificador profesional puede revisar y corregir.
- Triaje de banderas rojas: el modelo está entrenado para declarar siempre banderas rojas, de modo que puede usarse como capa de comprobación que señale signos de alarma que el clínico no haya considerado.
- Generación de preguntas de anamnesis: dado un caso incompleto, produce la lista de preguntas cuyo resultado cambiaría el orden del diferencial, útil como guion de entrevista clínica.
- Planificación de pruebas diagnósticas: propone las pruebas que convendría solicitar según el diferencial, como apoyo a la solicitud de estudios.
- Integración en herramientas de apoyo a la decisión: al emitir JSON con esquema fijo, la salida se puede parsear y renderizar en un panel clínico sin postprocesado complejo.
- Evaluación y docencia: permite comparar el diferencial del modelo con el diagnóstico publicado en casos de MedCaseReasoning para formación de residentes.
- Despliegue local en entornos con restricciones de privacidad: al ser GGUF Q4_K_M de 2,5 GB, puede ejecutarse sin conexión y sin enviar datos a la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 3 a 4 GB con la cuantización Q4_K_M publicada (2,5 GB de pesos más overhead de contexto y caché KV); la cifra exacta depende de la longitud de contexto configurada, que no está documentada.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para Q4_K_M con contexto moderado; una RTX 3060 de 12 GB o superior ofrece margen holgado. Para FP16 del modelo base de 3,88 B se necesitarían aproximadamente 8 GB de VRAM.
- Cabe en GPU de consumo: sí, en la mayoría de tarjetas con 8 GB o más en Q4_K_M; en GPUs de 4-6 GB puede requerir contexto reducido u offloading parcial a CPU.
- Opciones de despliegue: llama.cpp, Ollama, y servidores compatibles con GGUF; la etiqueta endpoints_compatible sugiere compatibilidad con endpoints tipo TGI o similares, aunque no se detalla la configuración.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| MedDroid-v9-json (este) | 3,88 B | No disponible | GGUF Q4_K_M | Health AI Developer Foundations | Ajuste LoRA especializado en JSON de segunda opinión médica |
| google/medgemma-4b-it | ~4 B | No disponible en esta ficha | Safetensors | Health AI Developer Foundations | Modelo médico base multimodal de Google; sin el formato JSON especializado |
| CryptoGod97/meddroid-v9 | No disponible | No disponible | No disponible | No disponible | Modelo intermedio sobre el que se aplica el LoRA; genera las respuestas de referencia del entrenamiento |

La comparación con alternativas de la misma categoría (por ejemplo, otros ajustes médicos abiertos de tamaño similar) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Uso previsto exclusivamente como apoyo a la decisión para un médico cualificado; no es un sistema de diagnóstico y no debe usarse de forma autónoma.
- Licencia Health AI Developer Foundations de Google: impone restricciones de uso que deben revisarse antes de cualquier despliegue comercial; no es una licencia de código abierto permisiva.
- Idioma limitado al inglés; no se ha documentado soporte para castellano ni otros idiomas.
- Longitud de contexto no documentada, lo que dificulta planificar casos largos o conversaciones multi-turno extensas.
- Riesgo de alucinación inherente a los modelos de lenguaje: aunque el entrenamiento ancla hechos al texto y valida códigos ICD-10, la validación se hizo en el conjunto de entrenamiento, no se garantiza en inferencia.
- Los datos de entrenamiento provienen solo de informes de casos de PMC, lo que puede introducir sesgos de selección y de población hacia los casos publicados.
- El modelo se entrenó sobre dos prompts concretos; fuera de ese formato de entrada puede degradarse el cumplimiento del esquema JSON.
- No se han publicado benchmarks que permitan cuantificar su precisión clínica frente a alternativas.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia de uso en producción ni validación externa independiente.
- No se confirma que conserve las capacidades multimodales del MedGemma original.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nkntty/meddroid-v9-json
- Modelo base intermedio: https://huggingface.co/CryptoGod97/meddroid-v9
- Modelo original de Google: https://huggingface.co/google/medgemma-4b-it
- Términos de licencia Health AI Developer Foundations: https://developers.google.com/health-ai-developer-foundations/terms
- Dataset MedCaseReasoning (zou-lab): no disponible el enlace directo en la información proporcionada
