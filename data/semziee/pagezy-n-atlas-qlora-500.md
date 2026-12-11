# Semziee/pagezy-n-atlas-qlora-500

## Resumen

Pagezy N-ATLaS QLoRA Adapter es un adaptador PEFT de tipo LoRA, entrenado con QLoRA, que se monta sobre el modelo base N-ATLaS de NCAIR1 (Awarri), un modelo derivado de Llama 3 8B. El adaptador se ha afinado con 400 ejemplos de comprensión lectora en inglés procedentes de SQuAD para una tarea muy concreta: dado un pasaje, una pregunta y la respuesta correcta ya proporcionada, generar una explicación de una sola frase que justifique por qué esa respuesta es correcta según el texto.

El modelo no responde preguntas por sí mismo ni diagnostica dificultades de lectura; su función es explicar una respuesta que se le entrega. Es un experimento de investigación reproducible, no un tutor validado ni una herramienta educativa lista para producción. El repositorio contiene únicamente los pesos del adaptador (0,1 GB), no el modelo base, que está sujeto a acceso restringido (gated) en Hugging Face.

La relevancia de esta ficha es acotada: se trata de un adaptador experimental con cero descargas y un like en el momento de la consulta, creado en octubre de 2026. Resulta útil como referencia de cómo se documenta un ajuste fino ligero con QLoRA sobre un modelo base africano, pero no debe evaluarse como un modelo generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador PEFT LoRA (QLoRA) sobre un transformer causal decoder-only (base Llama 3 8B vía N-ATLaS) |
| Parametros totales | No disponible (el adaptador es un conjunto de pesos LoRA de bajo rango; el modelo base N-ATLaS es de 8B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base N-ATLaS, no declarada) |
| Tipos de cuantizacion | Carga en 4 bits NF4 con doble cuantizacion (bitsandbytes) en el ejemplo de uso; no se documentan otros formatos |
| Idiomas soportados | Inglés (los ejemplos de ajuste son de SQuAD en inglés); las capacidades multilingües del base no se trasladan al adaptador |
| Licencia | MIT según los metadatos del repositorio; la model card advierte que no se declara licencia en los metadatos del adaptador y que se aplican también los términos del modelo base |
| Formato de pesos | Safetensors (adaptador PEFT), cargable con la librería transformers y peft |

## Arquitectura y entrenamiento

El adaptador emplea la técnica QLoRA: el modelo base se cuantiza a 4 bits (NF4 con doble cuantización y cómputo en bfloat16) y sobre él se entrenan matrices de bajo rango LoRA, lo que reduce drásticamente los requisitos de memoria frente a un ajuste fino completo. El modelo base es N-ATLaS, publicado por NCAIR1/Awarri y construido sobre Llama 3 8B, por lo que hereda la arquitectura transformer decoder-only de esta familia.

El entrenamiento se realizó sobre 400 ejemplos en inglés del dataset SQuAD (rajpurkar/squad), con un prompt de la forma "Passage / Question / Correct Answer" seguido de la instrucción de producir una explicación de una frase. No se documentan en la información disponible el número de tokens de entrenamiento, la composición completa del dataset, ni si hubo etapas de RLHF o DPO. Tampoco se especifican hiperparámetros del LoRA (rango, alpha, capas objetivo) ni la duración del entrenamiento.

## Capacidades

- Generación de explicaciones breves (una frase) que justifican una respuesta correcta dada, a partir de un pasaje de comprensión lectora.
- Seguimiento de instrucciones en formato de prompt estructurado con campos etiquetados (Passage, Question, Correct Answer).
- Generación de texto conversacional en inglés, heredada del modelo base y modulada por el adaptador.
- No responde preguntas de forma autónoma: la tarea asume que la respuesta correcta ya se ha proporcionado.
- No soporta de forma documentada tool calling, function calling ni razonamiento agéntico multi-paso.
- No tiene capacidades de visión, audio ni reconocimiento de voz; solo acepta prompts de texto.
- Capacidades multilingües: no establecidas para el adaptador, aunque el base las tenga.

## Casos de uso

- Investigación reproducible sobre ajuste fino ligero: sirve como ejemplo controlado de cómo un adaptador QLoRA modifica el comportamiento de un modelo base de 8B con pocos cientos de ejemplos, útil para comparar metodologías en papers o blogs técnicos.
- Generación de explicaciones para datasets de comprensión lectora: dado un pasaje y una respuesta ya validada de SQuAD, el adaptador produce una justificación de una frase que puede usarse para enriquecer el dataset con anotaciones explicativas.
- Prototipado de asistentes de estudio en inglés: en un entorno de laboratorio, se puede integrar en un pipeline que muestre al estudiante por qué una respuesta es correcta, siempre con revisión humana posterior.
- Evaluación de adaptadores sobre modelos base africanos: permite estudiar cómo se comporta N-ATLaS al recibir un ajuste específico de tarea, como paso previo a desarrollos más ambiciosos.
- Docencia sobre PEFT y QLoRA: el código de carga con bitsandbytes y peft que incluye la model card es un ejemplo didáctico de cómo montar un adaptador sobre un modelo cuantizado en 4 bits.
- Pruebas de formato de prompt: útil para validar plantillas de chat y estructuras de entrada (apply_chat_template) antes de escalar a un ajuste mayor o a un modelo distinto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador en sí ocupa unos 0,1 GB, pero requiere cargar el modelo base N-ATLaS (8B) para funcionar.
- Con carga en 4 bits NF4 (como en el ejemplo de la model card), el modelo base requiere aproximadamente 5-6 GB de VRAM, más overhead de activaciones y contexto; en la práctica, se recomienda un mínimo de 8-10 GB de VRAM.
- GPU consumer compatibles: RTX 3060 de 12 GB, RTX 4070 Ti, RTX 4080, RTX 4090; en GPUs de 8 GB puede ser ajustado según la longitud de contexto.
- GPU profesionales: A100, H100, L40S, sin problema de memoria; útiles si se quiere servir con mayor throughput.
- Despliegue: transformers + peft + bitsandbytes (ruta documentada); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI para este adaptador.
- El modelo base está gated: es necesario solicitar acceso en Hugging Face y autenticarse antes de la carga.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pagezy N-ATLaS QLoRA Adapter | Adaptador LoRA sobre base 8B | No disponible | Adaptador de tarea (explicación de respuestas) | MIT en metadatos; sujeta a términos del base | Hugging Face, base gated |
| NCAIR1/N-ATLaS (base) | 8B | No disponible | Modelo causal generalista | Sujeta a los términos del repositorio base | Hugging Face, gated |
| Meta Llama 3 8B (ancestro) | 8B | 8K tokens (según familia Llama 3) | Modelo causal generalista | Licencia comunitaria Llama 3 | Hugging Face, gated |
| Adaptadores QLoRA genéricos sobre Llama 3 8B | Adaptador sobre 8B | Heredado del base | Adaptador de tarea | Variable según autor | Hugging Face |

La comparación es limitada: el adaptador no es directamente comparable con modelos generalistas porque su tarea es mucho más estrecha. Frente a otros adaptadores QLoRA sobre Llama 3 8B, la diferencia principal es el modelo base (N-ATLaS, orientado a lenguas africanas) y el dominio de ajuste (SQuAD en inglés).

## Limitaciones y advertencias

- El adaptador no responde preguntas: solo explica una respuesta correcta que se le proporciona. Usarlo como respondedor de preguntas produciría resultados fuera de su distribución de entrenamiento.
- Entrenado con solo 400 ejemplos de SQuAD en inglés; no hay evaluación publicada de su calidad, por lo que no se puede afirmar que generalice más allá de ese dominio.
- SQuAD no es un benchmark de seguridad infantil ni de relevancia cultural; no debe usarse como tutor, diagnóstico de dislexia o herramienta de evaluación educativa.
- Riesgo de alucinación: como todo modelo generativo, puede producir explicaciones plausibles pero no fundamentadas en el pasaje, especialmente fuera del formato exacto de prompt.
- La model card advierte explícitamente contra su uso en decisiones de alto impacto sobre menores (calificación, ubicación, promoción).
- No acepta voz ni audio; no es un modelo de reconocimiento de habla infantil.
- La licencia es ambigua: los metadatos indican MIT, pero la model card señala que no se declara licencia en el repositorio del adaptador y que se aplican los términos del modelo base. Revisar ambos antes de uso comercial o redistribución.
- El modelo base está gated, lo que añade una dependencia operativa para cualquier despliegue.
- No se documentan sesgos específicos, pero al derivar de Llama 3 8B y ajustarse con SQuAD en inglés, es previsible un sesgo hacia el inglés y hacia el estilo de los pasajes de Wikipedia de SQuAD.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/Semziee/pagezy-n-atlas-qlora-500
- Modelo base N-ATLaS: https://huggingface.co/NCAIR1/N-ATLaS
- Dataset SQuAD: https://huggingface.co/datasets/rajpurkar/squad
- Paper de referencia citado en los tags (QLoRA): https://arxiv.org/abs/1910.09700
- Documentación de PEFT: https://huggingface.co/docs/peft
- Documentación de bitsandbytes: https://huggingface.co/docs/bitsandbytes
