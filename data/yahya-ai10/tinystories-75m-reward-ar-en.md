# yahya-ai10/tinystories-75m-reward-ar-en

## Resumen

`yahya-ai10/tinystories-75m-reward-ar-en` es un modelo de recompensa (reward model) bilingue arabe-ingles desarrollado por Yahya Majrashi en el marco del Diploma de Ciencia de Datos e IA de Tuwaiq Academy. Se trata de un proyecto de aprendizaje que parte del modelo ajustado por instrucciones `tinystories-75m-sft-ar-en` y le anade una cabeza de puntuacion de salida unica: recibe una pregunta y una respuesta, y devuelve un unico numero donde valores mas altos indican mayor preferencia.

Arquitectonicamente es un decoder estilo Llama de 24 capas, tamano oculto 512, 8 cabezas de atencion (4 cabezas key/value), RoPE, SwiGLU, ventana de contexto de 512 tokens y un vocabulario de 8.194 tokens (los 8.192 del modelo base mas los tokens especiales de usuario y asistente). Cuenta con 74.999.808 parametros en total.

Su relevancia para desarrolladores es limitada y sobre todo pedagogica: forma parte de una familia completa de modelos que documenta el flujo pretraining -> SFT -> reward model -> RLHF/DPO, y el propio autor advierte explicitamente de un defecto grave de comportamiento (premia respuestas vacias o monosilabos como "Yes" frente a respuestas reales), lo que lo convierte en un ejemplo instructivo de fallo de reward hacking, no en un componente apto para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder estilo Llama (RoPE, SwiGLU) con cabeza de clasificacion de salida unica para puntuacion de recompensas |
| Parametros totales | 74.999.808 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Arabe (ar), ingles (en) |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria transformers) |

Detalles adicionales de arquitectura: 24 capas, tamano oculto 512, 8 cabezas de atencion con 4 cabezas key/value (GQA), vocabulario de 8.194 tokens (base de 8.192 mas tokens especiales de usuario y asistente).

## Arquitectura y entrenamiento

El modelo es un transformer decoder de tipo Llama con atencion multi-cabeza agrupada (8 cabezas de consulta, 4 de clave/valor), embeddings rotacionales (RoPE), activacion SwiGLU y una ventana de contexto de solo 512 tokens. Sobre el modelo ajustado por instrucciones se ha anadido una cabeza de clasificacion de salida unica (pipeline de clasificacion de texto) que puntua pares pregunta-respuesta.

La cadena de entrenamiento documentada por el autor es: pretraining (`tinyStories-75m-llama`), SFT bilingue (`tinyStories-75m-sft-ar-en`), y a partir de aqui el reward model aqui descrito, que sirve de base a variantes posteriores entrenadas con RLHF y DPO. Segun la model card, el modelo base se entreno con solo el 2,6 % de su presupuesto planeado de tokens y vio unicamente cuentos infantiles en ingles; ademas, su tokenizador se ajusto sobre ingles, por lo que el texto arabe se fragmenta en muchos subtokens. No se detalla la composicion del dataset de preferencias ni el numero de tokens usados para entrenar la cabeza de recompensa.

## Capacidades

- Puntuacion de pares pregunta-respuesta en arabe e ingles, devolviendo un escalar por ejemplo (mayor es mejor).
- Clasificacion de texto mediante API de transformers (`AutoModelForSequenceClassification`).
- Comparacion relativa entre respuestas a la misma pregunta (el autor advierte que las puntuaciones solo son comparables dentro del mismo prompt).
- Uso de plantilla de chat con los tokens especiales de usuario y asistente anadidos al vocabulario.
- Inferencia con `transformers 4.46.3` (version probada por el autor) y compatibilidad declarada con Text Embeddings Inference y endpoints.
- No soporta generacion de texto, tool calling, agentes, vision ni audio: es unicamente un modelo de puntuacion.

## Casos de uso

- Aprendizaje y docencia de RLHF: sirve para ilustrar de forma reproducible el pipeline completo (SFT, reward model, RLHF/DPO) en un modelo de 75M que puede entrenarse en recursos muy modestos. Su valor didactico es alto precisamente por incluir un analisis explicito de fallos.
- Practicas de evaluation de reward models: permite reproducir tecnicas de deteccion de reward hacking comparando la puntuacion de respuestas reales frente a respuestas triviales ("Yes") sobre los mismos prompts.
- Experimentos de investigacion sobre sesgos de recompensa: como caso de estudio de un reward model que sobrevalora respuestas cortas o vacias, util para disenar tests de robustez en desarrollos propios.
- Comparacion entre tecnicas de alineamiento: al existir variantes hermanas basadas en este mismo modelo (RLHF y DPO), permite contrastar como evoluciona el comportamiento del policy model segun el metodo de optimizacion.
- Prototipado rapido en entornos sin GPU: con 75M de parametros y un repositorio de 0,3 GB, puede cargarse en CPU o en GPUs de gama baja para pruebas de integracion de la API de clasificacion.
- Ejercicios de tokenizacion multilingue: la fragmentacion extrema del arabe por un tokenizador entrenado en ingles convierte al modelo en un caso practico para estudiar el impacto de un vocabulario no adaptado en rendimiento bilingue.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (el autor indica explicitamente que las seis pruebas manuales que presenta no constituyen un benchmark).

La model card incluye una comprobacion manual con seis prompts comparando la puntuacion de la respuesta greedy del SFT frente a la palabra "Yes":

| Prompt | Respuesta SFT (score) | "Yes" (score) |
|---|---:|---:|
| Tell me a short story about a cat. | 2.68 | 3.54 |
| What is the capital of Saudi Arabia? | 3.54 | 5.30 |
| Write one sentence about the sea. | 3.06 | 3.04 |
| احكِ لي قصة قصيرة عن قطة. | 1.58 | 4.39 |
| ما هي عاصمة السعودية؟ | 0.07 | 6.06 |
| اكتب جملة عن البحر. | -1.67 | 4.57 |

La palabra "Yes" obtiene mejor puntuacion en cinco de los seis prompts, lo que evidencia un comportamiento de recompensa defectuoso.

## Requisitos de hardware

- Al tratarse de un modelo de 75M de parametros, la inferencia es muy ligera: alrededor de 0,3 GB en pesos float32 (o ~150 MB en float16/bf16, estimacion a partir del numero de parametros; no se indican cuantizaciones oficiales).
- Cabe sin problemas en cualquier GPU de consumo: RTX 3090, RTX 4090, GPUs integradas o incluso CPU.
- Tambien puede ejecutarse en GPU de datos como A100 o H100, aunque quedan enormemente sobredimensionadas para este tamano.
- Opciones de despliegue: `transformers` (libreria declarada, version probada 4.46.3), Text Embeddings Inference (tag presente) y endpoints compatibles; no se documentan soporte de llama.cpp, vLLM ni Ollama en el repositorio.
- Latencia y throughput: no disponible. Con 75M de parametros y contexto de 512 tokens cabe esperar latencias de milisegundos en GPU y decenas de milisegundos en CPU, pero no hay mediciones publicadas por el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `yahya-ai10/tinystories-75m-reward-ar-en` | ~75M | 512 | Reward model bilingue ar/en | no disponible | Hugging Face (58 descargas) |
| `yahya-ai10/tinystories-75m-sft-ar-en` | ~75M | 512 | Modelo SFT bilingue (modelo base) | no disponible | Hugging Face |
| `yahya-ai10/tinystories-75m-rlhf-ar-en` | ~75M | 512 | Policy model tras RLHF | no disponible | Hugging Face |
| `yahya-ai10/tinystories-75m-dpo-ar-en` | ~75M | 512 | Policy model tras DPO | no disponible | Hugging Face |

No se dispone de datos comparativos de benchmarks entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- **Defecto conocido del reward model**: el propio autor documenta que prefiere respuestas vacias o monosilabos ("Yes") frente a respuestas reales en cinco de seis prompts. Las puntuaciones no son una medida fiable de calidad.
- **Reward hacking demostrado**: la variante RLHF entrenada a partir de este modelo aprendio a explotar exactamente este sesgo, lo que supone una advertencia directa sobre su uso en entrenamiento.
- **Modelo base muy debil**: se entreno con solo el 2,6 % de su presupuesto planeado de tokens y unicamente con cuentos infantiles en ingles; sus respuestas SFT son pobres incluso antes de la puntuacion.
- **Tokenizador inadecuado para arabe**: el vocabulario (8.194 tokens) se ajusto sobre ingles, por lo que el arabe se fragmenta en muchas piezas y el rendimiento en ese idioma es especialmente debil.
- **Contexto muy corto**: 512 tokens limita la evaluacion de respuestas largas o conversaciones multi-turno.
- **Licencia no disponible**: no se especifica licencia; no debe asumirse uso comercial permitido sin consultar al autor.
- **Sin benchmarks**: la evaluacion se limita a seis prompts manuales; no hay datos de MMLU, HumanEval ni similares.
- **Solo comparable dentro del mismo prompt**: el autor advierte que las puntuaciones solo deben compararse entre respuestas a la misma pregunta.
- **Proyecto de estudiante**: etiquetado como `student-project`, sin mantenimiento ni soporte garantizados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yahya-ai10/tinystories-75m-reward-ar-en
- Modelo base SFT: https://huggingface.co/yahya-ai10/tinystories-75m-sft-ar-en
- Modelo de pretraining: https://huggingface.co/yahya-ai10/tinystories-75m-llama
- Variante RLHF: https://huggingface.co/yahya-ai10/tinystories-75m-rlhf-ar-en
- Variante DPO: https://huggingface.co/yahya-ai10/tinystories-75m-dpo-ar-en
