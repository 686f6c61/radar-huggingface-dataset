# nkntty/meddroid-v9-json-reason

## Resumen

MedDroid-v9-json-reason es un ajuste fino mediante LoRA del modelo MedDroid-v9, que a su vez deriva de MedGemma-4B-it de Google. Lo publica el usuario nkntty en Hugging Face y se distribuye como GGUF cuantizado en Q4_K_M con un tamano aproximado de 2,5 GB, pensado para ejecucion offline. El modelo tiene 3.880.263.168 parametros y esta especializado en generar respuestas estructuradas en JSON para un flujo de "segunda opinion" medica: un diagnostico diferencial ordenado con codigos ICD-10, hechos verificables extraidos del caso, banderas rojas y una comprobacion del diagnostico de trabajo del medico.

El problema que aborda es la falta de formato fiable en la salida de modelos medicos: en lugar de texto libre, el modelo se entrena para devolver siempre dos objetos JSON con estructura fija, codigos ICD-10 verificados y hechos anclados al texto del caso. Esto lo hace adecuado para integrarse en herramientas de soporte a la decision clinica donde se necesita parsear la respuesta de forma programatica.

Es relevante por su enfoque de entrenamiento reproducible y sin datos de pacientes reales: usa exclusivamente el split de entrenamiento de MedCaseReasoning (informes de casos de acceso abierto de PMC, licencia MIT) y genera las etiquetas JSON de forma offline con el propio MedDroid-v9, verificandolas por codigo. La licencia heredada es la de Google Health AI Developer Foundations, lo que restringe el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de MedGemma-4B-it, ajuste LoRA) |
| Parametros totales | 3.880.263.168 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (unica publicada) |
| Idiomas soportados | en (ingles) |
| Licencia | health-ai-developer-foundations (other) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de MedGemma-4B-it, un transformer de aproximadamente 4.000 millones de parametros orientado a tareas medicas, y se ajusta mediante LoRA con Unsloth y TRL SFT, calculando la perdida unicamente sobre las respuestas. El entrenamiento tiene dos etapas. La primera cubre los pares JSON del flujo Second Opinion. La segunda, que corresponde a este modelo, usa 3700 ejemplos durante una epoca con tasa de aprendizaje 5e-05: alrededor de 1500 ejemplos de razonamiento diagnostico publicados en el split de entrenamiento de MedCaseReasoning (casos no usados en la etapa 1) mezclados con una repeticion de los pares JSON para preservar el formato de salida.

Los datos de entrenamiento provienen exclusivamente del split train de MedCaseReasoning (informes de casos de acceso abierto de PMC, licencia MIT); el split de test no se utilizo. Las etiquetas JSON se generaron offline con el propio MedDroid-v9, usando el diagnostico publicado solo como pista en el momento de la generacion, y se verificaron y repararon por codigo: los hechos deben aparecer en el caso, los codigos ICD-10 se validan contra la tabla ICD-10-CM, y las banderas rojas y preguntas se filtran. Cada ejemplo pasa por el arnes del hackathon. No se usaron APIs de IA en la nube ni registros de pacientes reales.

## Capacidades

- Generacion de texto medico estructurado en JSON con esquema fijo de dos objetos.
- Diagnostico diferencial ordenado con codigos ICD-10 verificados.
- Extraccion de hechos anclados al texto del caso (grounding).
- Identificacion de banderas rojas clinicas.
- Comprobacion del diagnostico de trabajo del medico.
- Generacion de preguntas que cambiarian el orden del diferencial y de pruebas diagnosticas recomendadas.
- Razonamiento diagnostico multi-paso sobre casos clinicos.
- Capacidad conversacional (tag conversational en Hugging Face).
- Soporte de tool calling / function calling: no disponible.
- Capacidades de vision o audio: no disponible en esta variante.
- Capacidades multilingues: limitadas al ingles.

## Casos de uso

- Segunda opinion clinica asistida: el modelo recibe el texto de un caso y devuelve un JSON con el diferencial ordenado y codigos ICD-10, que la aplicacion puede parsear y presentar al medico como lista de comprobacion.
- Codificacion diagnostica automatizada: al emitir codigos ICD-10-CM verificados, sirve para prellenar campos de codificacion en sistemas de historia clinica electronica, con revision humana posterior.
- Deteccion de banderas rojas en triaje: el campo de red flags del JSON permite a un sistema de triaje resaltar signos de alarma antes de la consulta.
- Generacion de preguntas clinicas dirigidas: el segundo objeto JSON aporta preguntas que cambiarian el ranking del diferencial, util en anamnesis guiada o en formularios adaptativos.
- Formacion medica y simulacion: con casos de MedCaseReasoning se puede construir un banco de ejercicios donde el estudiante compara su diferencial con el del modelo.
- Despliegue offline en entornos con restricciones de red: el GGUF Q4_K_M de 2,5 GB se ejecuta en local sin llamadas a la nube, lo que facilita prototipos en hospitales con politicas estrictas de datos.
- Investigacion en evaluacion de LLM medicos: el formato JSON fijo facilita metricas automaticas de exactitud de codigos, grounding y cobertura de banderas rojas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3-4 GB con la cuantizacion Q4_K_M publicada, mas overhead de contexto.
- GPU recomendadas: cualquier GPU con 6 GB o mas de VRAM para Q4_K_M; A100, H100 o RTX 4090 para mayor contexto y throughput.
- Cabe en GPU de consumo: si, en tarjetas con al menos 6 GB (por ejemplo RTX 3060, RTX 4060, RTX 4090).
- Opciones de despliegue: llama.cpp, Ollama, y servidores compatibles con GGUF; el tag endpoints_compatible sugiere compatibilidad con endpoints tipo OpenAI, aunque no se detalla en la informacion.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especialidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MedDroid-v9-json-reason | 3.880 M | no disponible | JSON de segunda opinion medica | health-ai-developer-foundations | GGUF en Hugging Face |
| google/medgemma-4b-it | ~4.000 M | no disponible | Modelo medico general | health-ai-developer-foundations | Hugging Face |
| CryptoGod97/meddroid-v9 | no disponible | no disponible | Fine-tune medico base | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Decision support para un medico cualificado; no es un diagnostico y no debe usarse como tal.
- Solo entrenado y evaluado en ingles; el uso en castellano no esta soportado.
- Riesgo de alucinacion en codigos ICD-10 y en hechos clinicos, aunque el entrenamiento filtra codigos y ancla hechos; requiere validacion en produccion.
- Sesgos potenciales derivados de los informes de casos de PMC, que no representan de forma uniforme la poblacion clinica real.
- Licencia health-ai-developer-foundations de Google: impone restricciones de uso, incluido el uso comercial, que deben revisarse en los terminos enlazados.
- Solo se publica la cuantizacion Q4_K_M; no hay pesos en safetensors ni otras precisiones en este repositorio.
- Longitud de contexto no documentada; casos largos pueden truncarse.
- Modelo con cero descargas y cero likes en el momento de la consulta: sin validacion externa de la comunidad.
- No se documentan capacidades de tool calling ni de vision en esta variante.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nkntty/meddroid-v9-json-reason
- Modelo base intermedio: https://huggingface.co/CryptoGod97/meddroid-v9
- Modelo base original: https://huggingface.co/google/medgemma-4b-it
- Terminos de licencia Health AI Developer Foundations: https://developers.google.com/health-ai-developer-foundations/terms
- Dataset MedCaseReasoning (zou-lab, licencia MIT): no disponible enlace directo en la informacion proporcionada
