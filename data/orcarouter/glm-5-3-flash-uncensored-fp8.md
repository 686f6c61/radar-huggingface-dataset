# orcarouter/GLM-5.3-Flash-Uncensored-FP8

## Resumen

GLM-5.3-Flash-Uncensored-FP8 es una versión "abliterated" (sin censura) del modelo multimodal GLM-5.3-Flash, desarrollado originalmente por zai-org (Zhipu AI) y publicado en Hugging Face por el usuario orcarouter. El modelo parte de una arquitectura MoE (Mixture of Experts) de tipo vision-language con capacidad de razonamiento, function calling y decodificación multi-token (MTP), con un total de 321.323.031.390 parámetros según los pesos en safetensors. El proceso de abliteration elimina las direcciones de rechazo en el espacio de activaciones, lo que reduce las negativas del modelo a responder peticiones sensibles.

La relevancia de esta ficha radica en dos factores: por un lado, se trata de un modelo de gran escala (321B parámetros totales) en formato FP8, lo que reduce el peso del repositorio a 328,4 GB y facilita su despliegue en infraestructura con GPUs de 80 GB o superiores. Por otro lado, la versión "uncensored" está orientada explícitamente a red-teaming y pruebas de seguridad de IA, según los tags del repositorio (`ai-red-team`, `red-teaming`, `abliterated`).

El modelo es multimodal (image-text-to-text), soporta inglés y chino, y se distribuye bajo licencia MIT, aunque el acceso está restringido (gated) y requiere aceptar condiciones en Hugging Face. Está pensado para investigadores y equipos de seguridad que necesiten evaluar comportamientos del modelo sin las restricciones habituales de alineamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer multimodal (vision-language), tag `glm5_next`, con decodificacion multi-token (MTP) |
| Parametros totales | 321.323.031.390 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (pesos publicados en FP8) |
| Idiomas soportados | en, zh |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Tamano del repositorio | 328,4 GB |
| Modalidades | texto e imagen (image-text-to-text) |
| Modelo base | zai-org/GLM-5.3-Flash |
| Acceso | restringido (gated) |
| Descargas / likes | 3.206 / 328 |

## Arquitectura y entrenamiento

La arquitectura es un transformer de tipo Mixture of Experts (MoE), etiquetado en el repositorio como `glm5_next` y con soporte multimodal image-text-to-text. Los tags indican la presencia de decodificación multi-token (MTP, `mtp`), una técnica que predice varios tokens por paso para acelerar la generación. El modelo incorpora además capacidades de razonamiento y function calling, lo que sugiere un post-entrenamiento orientado a tareas agénticas y de tool use.

No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset ni la pipeline exacta de RLHF/DPO en la información proporcionada. El modelo deriva de zai-org/GLM-5.3-Flash mediante fine-tuning (tag `base_model:finetune`), y la modificación principal es la abliteration, que elimina las direcciones de activación asociadas al rechazo de peticiones, dando lugar a la variante "uncensored". Los pesos se publican en FP8, lo que reduce el tamaño del repositorio a 328,4 GB.

## Capacidades

- Generación de texto conversacional multi-turno en inglés y chino.
- Razonamiento (tag `reasoning`) y resolución de problemas de varios pasos.
- Procesamiento de imágenes junto con texto (image-text-to-text), lo que permite tareas de descripción, VQA y análisis visual.
- Function calling / tool calling (tag `function-calling`), apto para integración en pipelines agénticos.
- Decodificación multi-token (MTP) para acelerar la inferencia.
- Comportamiento "abliterated": responde a peticiones que el modelo base rechazaría, orientado a red-teaming.
- Compatibilidad con endpoints (`endpoints_compatible`), lo que facilita su despliegue en infraestructuras compatibles con la API de Hugging Face.
- Capacidad de fine-tuning adicional (tags `post-training`, `fine-tuning`).

## Casos de uso

- Red-teaming y evaluación de seguridad: el modelo, al estar abliterated, permite a equipos de seguridad de IA probar ataques de jailbreak, medir la eficacia de filtros y estudiar comportamientos no alineados sin que el propio modelo bloquee las pruebas.
- Investigación en alineamiento: comparar las respuestas del modelo base frente a la versión uncensored permite aislar el efecto de las direcciones de rechazo y estudiar cómo se codifica la negativa en el espacio de activaciones.
- Análisis multimodal de documentos: al aceptar imagen y texto, puede extraer información de capturas, diagramas o documentos escaneados y responder preguntas sobre ellos en inglés o chino.
- Asistentes conversacionales multi-turno: su naturaleza conversacional y su soporte de function calling lo hacen adecuado para prototipos de agentes que necesiten invocar herramientas externas.
- Generación de datos sintéticos para entrenamiento: en entornos controlados, puede producir diálogos y respuestas variadas para aumentar datasets de fine-tuning, incluyendo casos límite que un modelo censurado evitaría.
- Evaluación de robustez de sistemas de moderación: al generar contenido que otros modelos rechazan, sirve para stress-testear clasificadores de toxicidad y filtros de contenido en producción.
- Investigación en razonamiento y MTP: su decodificación multi-token permite medir el impacto de esta técnica en latencia y calidad en cargas de trabajo de razonamiento largo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 321.323 millones de parámetros en FP8 (1 byte por parámetro), los pesos ocupan aproximadamente 321 GB, a los que hay que sumar overhead de activaciones y KV cache. Se necesita un nodo multi-GPU con al menos 4 GPU de 80 GB (A100/H100) para cubrir los pesos, y probablemente 8 GPU para operar con margen de contexto.
- GPU recomendadas: H100 80 GB, A100 80 GB, o clústeres equivalentes. El formato FP8 está optimizado para GPUs con soporte nativo de FP8 (H100, H200, B200).
- GPU de consumo: no cabe en ninguna GPU consumer actual (RTX 4090 con 24 GB, RTX 5090 con 32 GB) en FP8; requeriría cuantizaciones adicionales no publicadas en el repositorio.
- Opciones de despliegue: transformers (librería indicada en el repositorio), vLLM y TGI para servir en FP8; llama.cpp/Ollama no están confirmados para este tamaño y formato.
- Latencia y throughput: no disponibles en la información proporcionada. La decodificación MTP debería reducir la latencia por token frente a decodificación autoregresiva estándar, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Acceso |
|---|---|---|---|---|---|
| GLM-5.3-Flash-Uncensored-FP8 | 321,3 B (FP8) | no disponible | texto + imagen | MIT | gated |
| zai-org/GLM-5.3-Flash (base) | no disponible | no disponible | texto + imagen | no disponible | no disponible |
| Alternativas abliterated de gran escala | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la información proporcionada, por lo que la comparación cuantitativa de rendimiento no está disponible.

## Limitaciones y advertencias

- El proceso de abliteration elimina los mecanismos de rechazo, lo que implica un riesgo elevado de generar contenido dañino, ilegal o sexualmente explícito; no es apto para aplicaciones de cara al público sin moderación externa.
- Riesgo de alucinación inherente a los modelos de gran escala; no se han publicado evaluaciones de fidelidad factual.
- Sesgos conocidos: no se documentan en el repositorio; al entrenarse principalmente en inglés y chino, puede presentar sesgos culturales y lingüísticos en otros idiomas.
- Idiomas soportados limitados a inglés y chino; el rendimiento en castellano no está garantizado.
- La licencia es MIT, lo que permite uso comercial, pero el acceso está restringido (gated) y requiere aceptar condiciones en Hugging Face; conviene revisar los términos del modelo base zai-org/GLM-5.3-Flash, cuya licencia no se especifica en la información disponible.
- El tamaño de 321B parámetros en FP8 exige infraestructura multi-GPU de gama alta; no es viable en hardware de consumo.
- No se dispone de información sobre la longitud de contexto, lo que impide planificar cargas de trabajo con ventanas largas.
- Al ser un fine-tuning de un modelo base, puede heredar limitaciones no documentadas de GLM-5.3-Flash.

## Enlaces

- Hugging Face: https://huggingface.co/orcarouter/GLM-5.3-Flash-Uncensored-FP8
- Modelo base: https://huggingface.co/zai-org/GLM-5.3-Flash
