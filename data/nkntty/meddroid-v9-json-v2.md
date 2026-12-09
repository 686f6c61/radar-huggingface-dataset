# nkntty/meddroid-v9-json-v2

## Resumen

MedDroid-v9 (JSON Second Opinion fine-tune) es un ajuste fino mediante LoRA del modelo MedDroid-v9, que a su vez deriva de google/medgemma-4b-it. Lo publica el usuario nkntty en Hugging Face y su propósito es muy concreto: forzar al modelo a producir respuestas en JSON estructurado para un flujo clínico de "segunda opinión", con un diagnóstico diferencial ordenado y codificado en ICD-10, hechos verificables extraídos del caso, banderas rojas y una comprobación del diagnóstico de trabajo del médico. El modelo se distribuye ya cuantizado en GGUF Q4_K_M (unos 2,5 GB) y está pensado para ejecutarse de forma local y offline.

La relevancia de esta ficha radica en su carácter especializado y experimental: no es un modelo médico generalista sino un fine-tune de formato sobre un único par de prompts, entrenado con 1092 ejemplos derivados del split de entrenamiento de MedCaseReasoning. Con 3.880.263.168 parámetros reales en safetensors, se apoya en la arquitectura de MedGemma-4B, pero el repositorio solo ofrece pesos GGUF, lo que limita su uso a runtimes compatibles con ese formato.

Conviene subrayar desde el principio que el propio autor lo define como herramienta de apoyo a la decisión para un médico cualificado y no como diagnóstico, y que la licencia Health AI Developer Foundations de Google impone restricciones específicas de uso. Es, por tanto, un artefacto de investigación y prototipado más que un producto listo para producción clínica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de google/medgemma-4b-it; detalles específicos no disponibles) |
| Parametros totales | 3.880.263.168 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (único formato publicado) |
| Idiomas soportados | en (inglés) |
| Licencia | other / health-ai-developer-foundations (Google Health AI Developer Foundations terms) |
| Formato de pesos | GGUF (repo de 2,5 GB); no se publican safetensors en este repositorio |

## Arquitectura y entrenamiento

El modelo parte de MedGemma-4B-it de Google, un modelo multimodal de la familia Gemma adaptado al dominio sanitario, y sobre él se aplica un ajuste fino LoRA sobre MedDroid-v9. La model card no detalla la arquitectura interna más allá de la herencia de MedGemma, por lo que no se dispone de información sobre el número de capas, dimensión oculta, mecanismo de atención ni longitud de contexto nativa. El resultado se exporta directamente a GGUF Q4_K_M, sin publicar los pesos en safetensors ni los adaptadores LoRA originales.

El entrenamiento se realizó con Unsloth y TRL (SFT) sobre 1092 ejemplos, 2 épocas y una tasa de aprendizaje de 0,0001, calculando la pérdida únicamente sobre las respuestas. Los datos provienen exclusivamente del split de entrenamiento de MedCaseReasoning (zou-lab, licencia MIT, informes de casos de acceso abierto de PMC); el split de test nunca se utilizó. Los objetivos JSON se generaron offline con el propio MedDroid-v9, pasando el diagnóstico publicado como pista solo en el momento de la generación, y después se verificaron y repararon por código: los hechos deben aparecer en el texto del caso, los códigos ICD-10 se validan contra la tabla ICD-10-CM, y las banderas rojas y preguntas se filtran. Cada ejemplo pasa por el arnés del hackathon. No se usaron APIs de IA en la nube ni registros reales de pacientes.

## Capacidades

- Generación de respuestas JSON estructuradas para un flujo de segunda opinión clínica: diagnóstico diferencial ordenado con códigos ICD-10, hechos del caso, banderas rojas y contraste con el diagnóstico de trabajo del médico.
- Generación de preguntas que cambiarían el orden del diferencial y de pruebas diagnósticas recomendadas.
- Verificación y citación de códigos ICD-10-CM dentro de la respuesta.
- Anclaje de los hechos al texto del caso (grounding), por diseño del entrenamiento.
- Producción sistemática de banderas rojas en cada respuesta.
- Ejecución local y offline gracias al formato GGUF Q4_K_M.
- Compatibilidad con endpoints (tag endpoints_compatible) y uso conversacional.
- Capacidades multilingües: solo inglés declarado; no se garantiza cobertura de otros idiomas.
- Tool calling / function calling: no disponible en la información proporcionada.
- Modo thinking, visión o audio: no disponible en la información proporcionada (aunque el modelo base MedGemma es multimodal, este fine-tune no documenta dichas capacidades).

## Casos de uso

- Segunda opinión estructurada en consulta: el médico introduce un resumen del caso y el modelo devuelve un JSON con diferencial ordenado y códigos ICD-10, útil como checklist rápida antes de cerrar la valoración.
- Revisión de banderas rojas: el modelo está entrenado para emitir siempre red flags, lo que permite usarlo como capa de seguridad que señala signos de alarma que el clínico podría haber pasado por alto.
- Contraste de diagnóstico de trabajo: dado un diagnóstico provisional, el modelo genera preguntas que podrían cambiar el orden del diferencial, apoyando la anamnesis dirigida.
- Planificación de pruebas: la segunda salida JSON enumera pruebas diagnósticas razonables para el caso, lo que ayuda a priorizar recursos en entornos con acceso limitado a pruebas.
- Docencia y simulación clínica: al ejecutarse offline y no usar datos reales de pacientes, sirve para entrenar residentes con casos sintéticos o publicados, mostrando el razonamiento estructurado esperado.
- Prototipado de pipelines clínicos: su salida JSON validable por código (ICD-10-CM, hechos anclados) facilita integrarlo en sistemas de historia clínica electrónica o en herramientas de apoyo a la codificación.
- Evaluación de robustez de modelos médicos: como fine-tune de formato sobre MedGemma, resulta útil para comparar hasta qué punto el ajuste de formato degrada o preserva el razonamiento clínico del modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 2,5-3,5 GB con la cuantización Q4_K_M publicada, más el overhead del runtime y del contexto.
- GPU recomendadas: cualquier GPU consumer con 6 GB o más de VRAM (RTX 3060, RTX 4060, RTX 4070, RTX 4090); en entornos profesionales, A100 o H100 no aportan ventaja significativa por el tamaño reducido del modelo, aunque permiten mayor paralelismo.
- Cabe en GPU consumer: sí, en la mayoría de tarjetas con 6-8 GB de VRAM; también puede ejecutarse en CPU con llama.cpp, a menor velocidad.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y otros runtimes compatibles con GGUF; vLLM y TGI no soportan GGUF de forma nativa en todas sus versiones, por lo que requerirían conversión a otro formato no publicado.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Enfoque |
|---|---|---|---|---|---|
| MedDroid-v9 JSON Second Opinion (este) | 3,88 B | no disponible | GGUF Q4_K_M | Health AI Developer Foundations | Segunda opinión clínica en JSON |
| google/medgemma-4b-it | ~4 B | no disponible | safetensors | Health AI Developer Foundations | Modelo médico multimodal base |
| CryptoGod97/meddroid-v9 | no disponible | no disponible | no disponible | no disponible | Fine-tune médico previo del que deriva este modelo |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- No es un dispositivo médico ni un diagnóstico: el autor lo define explícitamente como apoyo a la decisión para un médico cualificado.
- Riesgo de alucinación: aunque el entrenamiento ancla hechos al caso y valida códigos ICD-10, el modelo puede generar códigos o afirmaciones incorrectas; toda salida debe verificarse.
- Entrenado sobre un único par de prompts y 1092 ejemplos: su comportamiento fuera de ese formato JSON específico puede degradarse notablemente.
- Solo inglés declarado; el uso en castellano u otros idiomas no está soportado ni evaluado.
- Longitud de contexto no documentada, lo que impide garantizar el manejo de casos largos.
- Licencia Health AI Developer Foundations: impone términos específicos de Google que restringen el uso comercial y exigen cumplir las condiciones publicadas; revisar antes de cualquier despliegue.
- Solo se publican pesos GGUF Q4_K_M; no hay safetensors ni adaptadores LoRA, lo que limita el ajuste posterior y la integración con stacks que requieran otros formatos.
- Repositorio con cero descargas y cero likes en el momento de la consulta: sin validación externa ni evidencia de uso en producción.
- Datos de entrenamiento derivados de informes de casos de acceso abierto (PMC) y generados por el propio modelo, con posible propagación de sesgos del modelo base y del proceso de generación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nkntty/meddroid-v9-json-v2
- Modelo base intermedio: https://huggingface.co/CryptoGod97/meddroid-v9
- Modelo base original: https://huggingface.co/google/medgemma-4b-it
- Términos de licencia Health AI Developer Foundations: https://developers.google.com/health-ai-developer-foundations/terms
