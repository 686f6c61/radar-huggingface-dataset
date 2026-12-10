# sanggusti/gsm8k-jv-s01c_language_medium-qwen35-2b-dpo-r7

## Resumen

El modelo `sanggusti/gsm8k-jv-s01c_language_medium-qwen35-2b-dpo-r7` es un ajuste fino derivado de la familia Qwen 3.5, concretamente de una variante de aproximadamente 2.000 millones de parámetros (1.881.825.088 parámetros reales según los pesos en safetensors). Lo publica el usuario sanggusti en Hugging Face y está construido sobre la arquitectura `qwen3_5_text` de Hugging Face Transformers. El nombre del repositorio indica que se ha entrenado con DPO (Direct Preference Optimization) sobre un conjunto de datos orientado a GSM8K en javanés, en el marco de lo que parece un experimento de ajuste por preferencias con identificador `s01c_language_medium` y revisión `r7`.

El problema que aborda es el razonamiento aritmético de nivel escolar en un idioma de bajos recursos como el javanés, un escenario en el que los modelos multilingües generalistas suelen degradar su precisión. Se trata, por tanto, de un modelo de nicho orientado a investigación y experimentación, no de un modelo de propósito general listo para producción. Su relevancia actual es limitada pero ilustrativa: muestra cómo se aplican técnicas de alineación (DPO) sobre modelos pequeños para mejorar tareas concretas en lenguas minoritarias.

La model card es una plantilla automática de Hugging Face sin contenido sustantivo: no declara licencia, idiomas, datos de entrenamiento ni resultados. La mayor parte de los datos técnicos que siguen proceden de los metadatos del repositorio y de la nomenclatura del propio identificador, no de documentación del autor.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only, familia Qwen 3.5 (tipo `qwen3_5_text`) |
| Parametros totales | 1.881.825.088 (aprox. 1,88 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; cuantizaciones GGUF/AWQ no publicadas por el autor) |
| Idiomas soportados | no disponible (el identificador sugiere javanés e inglés para GSM8K, sin confirmación oficial) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Libreria | transformers (compatible con endpoints) |
| Tamano del repo | 3,9 GB |
| Tags | transformers, safetensors, qwen3_5_text, text-generation, trl, dpo, conversational, endpoints_compatible |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only de la familia Qwen 3.5, con unos 1,88 mil millones de parámetros. El tag `qwen3_5_text` confirma que se apoya en la implementación de Transformers para dicha familia, y el tag `conversational` indica que el formato de chat es compatible con plantillas conversacionales. No se dispone de información sobre el número de capas, dimensiones ocultas, cabezas de atención ni longitud de contexto nativa, ya que la model card no los detalla.

En cuanto al entrenamiento, el tag `dpo` y el prefijo `gsm8k-jv` del identificador apuntan a un ajuste por preferencias (Direct Preference Optimization) sobre pares de respuestas para problemas de GSM8K traducidos o adaptados al javanés. La nomenclatura `s01c_language_medium` sugiere una etapa o semilla concreta dentro de una campaña de experimentos, y `r7` una séptima revisión. No hay información publicada sobre el dataset exacto, el número de pasos, la composición de los pares de preferencia, hiperparámetros ni si hubo una etapa previa de SFT. Tampoco se documenta ninguna innovación técnica adicional (decodificación especulativa, atención lineal, etc.).

## Capacidades

- Generación de texto conversacional en formato chat, según el tag `conversational`.
- Razonamiento aritmético de nivel escolar, presumiblemente orientado a GSM8K en javanés por el nombre del repositorio.
- Ajuste por preferencias (DPO) que, en principio, alinea las respuestas hacia formatos más deseables, aunque no se documenta el criterio de preferencia.
- Compatibilidad con endpoints de Hugging Face (`endpoints_compatible`), lo que facilita su despliegue mediante la Inference API.
- Soporte multilingüe: no confirmado; el identificador sugiere javanés, pero la model card no lo declara.
- Tool calling / function calling: no disponible.
- Capacidades de agente o razonamiento multi-paso: no documentadas.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Investigación sobre alineación en lenguas minoritarias: el modelo sirve como punto de partida para estudiar cómo DPO afecta al razonamiento aritmético en javanés, comparando la versión base de Qwen 3.5 con esta revisión `r7`.
- Evaluación de pipelines de DPO: al ser un experimento con identificador de etapa (`s01c`) y revisión (`r7`), es útil para reproducir y comparar configuraciones de entrenamiento por preferencias en modelos pequeños.
- Prototipado de tutores de matemáticas en javanés: con 1,88 mil millones de parámetros cabe en GPUs de consumo y permite desplegar un asistente de problemas de primaria en entornos con recursos limitados.
- Generación de datos sintéticos para aumento de corpus: el modelo puede producir pares problema-solución en javanés que luego se filtren y se usen para entrenar modelos mayores.
- Pruebas de integración con la Inference API de Hugging Face: al estar marcado como `endpoints_compatible`, sirve para validar flujos de despliegue serverless con modelos pequeños.
- Benchmarking de robustez multilingüe: útil para medir la degradación de precisión al pasar de inglés a javanés en tareas GSM8K dentro de una misma familia de modelos.
- Docencia y demostraciones: por su tamaño reducido, es adecuado para talleres donde se explica el ciclo completo de ajuste fino con TRL y DPO.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de GSM8K, MMLU, HumanEval ni ninguna otra evaluación, y el autor no aporta comparaciones con la versión base de Qwen 3.5.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 3,8 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, entre 5 y 7 GB según longitud de contexto.
- VRAM estimada en cuantización de 8 bits: en torno a 2 GB para pesos, con un total práctico de 3 a 4 GB.
- VRAM estimada en cuantización de 4 bits: en torno a 1 GB para pesos, con un total práctico de 2 a 3 GB (requiere generar la cuantización, ya que el autor no publica GGUF).
- GPU recomendadas: cualquier GPU de consumo con 8 GB o más (RTX 3060 Ti, RTX 4060 Ti, RTX 4070, RTX 4090) puede ejecutarlo en fp16; para cuantizaciones de 4 bits basta con 4 GB (GTX 1650, RTX 3050).
- GPU de datacenter: A100, H100 o L40S no son necesarias para inferencia, pero pueden usarse para reentrenar o hacer DPO sobre el modelo.
- Opciones de despliegue: `transformers` con `pipeline("text-generation")`, vLLM (soporte para arquitecturas Qwen 3.5 sujeto a la versión), TGI y llama.cpp/Ollama previa conversión a GGUF. La compatibilidad con endpoints de Hugging Face está marcada en los tags.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| sanggusti/gsm8k-jv-s01c_language_medium-qwen35-2b-dpo-r7 | 1,88 B | no disponible | no disponible | Hugging Face | Ajuste DPO sobre Qwen 3.5 para GSM8K en javanés |
| Qwen 2.5 1.5B Instruct | 1,54 B | 32.768 tokens (versión base) | Apache 2.0 (versión oficial) | Hugging Face, Ollama, vLLM | Modelo generalista pequeño con licencia permisiva |
| Qwen 2.5 3B Instruct | 3,09 B | 32.768 tokens (versión base) | Apache 2.0 (versión oficial) | Hugging Face, Ollama, vLLM | Alternativa algo mayor con mejor razonamiento general |
| SmolLM2 1.7B Instruct | 1,71 B | 8.192 tokens | Apache 2.0 | Hugging Face | Modelo pequeño de Hugging Face optimizado para eficiencia |

La comparación es aproximada: no se dispone de datos de rendimiento del modelo evaluado, y las cifras de contexto y licencia de las alternativas corresponden a sus versiones oficiales, no a este repositorio. El modelo de sanggusti no declara licencia, lo que limita su uso comercial frente a las alternativas Apache 2.0.

## Limitaciones y advertencias

- Licencia no declarada: sin licencia explícita, no se puede asumir permiso para uso comercial; hay que contactar con el autor o tratar el modelo como no licenciado.
- Model card vacía: la práctica totalidad de los campos están sin rellenar (`[More Information Needed]`), por lo que no hay garantías documentadas sobre datos, sesgos ni evaluación.
- Riesgo de alucinación: como todo modelo generativo pequeño, puede producir cadenas de razonamiento plausibles pero incorrectas, especialmente en problemas aritméticos de varios pasos.
- Sesgos desconocidos: al no documentarse la composición del dataset de preferencias, no se pueden evaluar sesgos de género, culturales o lingüísticos.
- Cobertura idiomática incierta: el identificador sugiere javanés, pero no se confirma el nivel de competencia ni si conserva capacidades en inglés u otros idiomas.
- Contexto no documentado: se desconoce la longitud máxima de contexto, lo que impide planificar su uso en conversaciones largas.
- Es un experimento de investigación: la nomenclatura `s01c` y `r7` indica una campaña iterativa; no hay garantía de estabilidad ni de que sea la revisión final.
- Sin benchmarks: no se puede comparar su calidad objetivamente con la versión base de Qwen 3.5 ni con alternativas.
- Despliegue: al no publicarse cuantizaciones GGUF, el usuario debe generarlas por su cuenta si quiere ejecutarlo en CPU o GPUs muy limitadas.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-jv-s01c_language_medium-qwen35-2b-dpo-r7
- Paper de DPO (referencia habitual en ajustes por preferencias): https://arxiv.org/abs/2305.18290
- TRL (librería usada para el entrenamiento, según tags): https://github.com/huggingface/trl
- Documentación de Transformers sobre Qwen: https://huggingface.co/docs/transformers/model_doc/qwen2
- Calculadora de impacto medioambiental citada en la model card: https://mlco2.github.io/impact
- Paper de Lacoste et al. (2019) citado en la model card: https://arxiv.org/abs/1910.09700
