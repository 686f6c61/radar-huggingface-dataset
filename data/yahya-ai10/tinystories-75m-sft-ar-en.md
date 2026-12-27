# yahya-ai10/tinystories-75m-sft-ar-en

## Resumen

tinystories-75m-sft-ar-en es un modelo de generacion de texto de 75 millones de parametros desarrollado por yahya-ai10 (Yahya Majrashi) como proyecto de aprendizaje del Diploma de Data Science e IA de Tuwaiq Academy. Se trata del segundo paso de una cadena de modelos que arranca en tinystories-75m-llama (entrenado desde cero) y continua con un ajuste supervisado (SFT) para seguir un formato de chat en arabe e ingles, sirviendo ademas de base para las variantes de reward model, RLHF y DPO de la misma familia.

El modelo emplea una arquitectura decoder tipo Llama con 24 capas, tamano oculto de 512, 8 cabezas de atencion (4 cabezas key/value) y un vocabulario de 8.194 tokens. El autor advierte explicitamente de que se trata de un proyecto didactico: el modelo ha aprendido la forma de una respuesta breve, pero no hechos fiables ni arabe fluido, por lo que no debe usarse para preguntas reales. Con 78 descargas y una licencia no especificada, su relevancia es mas educativa que practica: ilustra el pipeline completo de alineacion (pretraining, SFT, reward model, RLHF/DPO) a escala pequena y reproducible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder tipo Llama (24 capas, hidden 512, 8 cabezas de atencion, 4 cabezas key/value, RoPE, SwiGLU) |
| Parametros totales | 74.999.296 (~75M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | arabe (ar), ingles (en) |
| Licencia | no disponible |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo es un decoder transformer estilo Llama con 24 capas, dimension oculta de 512, 8 cabezas de atencion y 4 cabezas key/value (GQA), con RoPE para codificacion posicional y activacion SwiGLU en las capas feed-forward. El vocabulario tiene 8.194 tokens: los 8.192 del modelo base mas los tokens especiales `<|user|>` y `<|assistant|>`, anadidos para el formato de chat. El modelo base tinystories-75m-llama se entreno desde cero con historias infantiles en ingles y el autor indica que solo se consumio un 2,6 % del presupuesto de tokens planificado.

Sobre esa base se aplico un ajuste supervisado (SFT) para que el modelo siguiera el formato conversacional con plantilla de chat (`apply_chat_template`), en arabe e ingles. El autor confirma que no hubo entrenamiento de seguridad. El modelo forma parte de una cadena que incluye un reward model (tinystories-75m-reward-ar-en) y dos variantes posteriores, RLHF (tinystories-75m-rlhf-ar-en) y DPO (tinystories-75m-dpo-ar-en), todas en el mismo repositorio de la familia.

## Capacidades

- Generacion de texto en formato conversacional con roles de usuario y asistente.
- Responde en el idioma de la pregunta (arabe o ingles), aunque el contenido es incorrecto o inventado.
- Sigue la forma de una respuesta breve, sin que ello implique exactitud factual.
- No dispone de vision, audio ni modalidades adicionales.
- No se ha documentado soporte de tool calling ni function calling.
- No se ha documentado soporte de agentes ni razonamiento multi-paso.
- Capacidad multilingue nominal arabe/ingles; el arabe presenta tokens fragmentados y salidas repetitivas.

## Casos de uso

Dado que el autor desaconseja explicitamente su uso para preguntas reales, los casos de uso son educativos o de investigacion sobre el proceso de alineacion:

- Docencia sobre pipelines de alineacion: sirve para ilustrar paso a paso la secuencia pretraining, SFT, reward model, RLHF y DPO, con un modelo lo bastante pequeno para entrenar en hardware modesto.
- Estudio de tokenizadores: el vocabulario entrenado en ingles fragmenta el arabe en muchos subtokens; util como caso practico para ilustrar el impacto del tokenizador en modelos multilingues.
- Analisis de agujeros de conocimiento: las salidas erroneas documentadas (por ejemplo, responder "Sri Lanka" a la capital de Arabia Saudi) permiten estudiar como modelos muy pequenos aprenden plantillas de respuesta sin hechos.
- Comparacion de variantes de alineacion: permite contrastar SFT, RLHF y DPO sobre la misma base para evaluar sus efectos a pequeña escala.
- Material para desarrollo de benchmarks: como no existe puntuacion publicada, sirve como caso de estudio para disenar evaluaciones manuales.
- Prototipado de plantillas de chat: demuestra el uso de `apply_chat_template` con tokens especiales de rol en transformers.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que no existe puntuacion de benchmark para este modelo y que los ejemplos mostrados son una pequena comprobacion manual con decodificacion greedy:

| Prompt | Salida (decodificacion greedy) |
|---|---|
| What is the capital of Saudi Arabia? | The capital of Sri Lanka is Sri Lanka. |
| Write one sentence about the sea. | The firstest tree is a country in the world. |
| ما هي عاصمة السعودية؟ | العرة الصرابة الصحابة الصحابة ال |

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 0,3-0,5 GB en fp16/bf16 segun el tamano del repo (0,3 GB), mas las activaciones; la asignacion exacta en fp16 es aproximadamente 150 MB de pesos.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; tambien funciona en CPU.
- Cabe en GPU de consumo (RTX 4090, RTX 3060, incluso integradas) y en portatiles, gracias a sus 75M de parametros y contexto de 512 tokens.
- Opciones de despliegue: transformers (probado con la version 4.46.3), text-generation-inference (el repositorio es compatible con endpoints) y cualquier runtime que cargue safetensors; el autor no documenta pruebas con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible, aunque por tamano deberia ser de milisegundos por token en GPU y de decenas de milisegundos en CPU.

## Comparativa con modelos similares

No se han documentado comparativas en la informacion disponible. Por categoria, los modelos mas cercanos serian otros TinyStories-style de ~75M (por ejemplo, variantes de TinyStories con arquitecturas GPT-Neo/Phi), pero el autor no proporciona datos comparativos ni benchmarks que permitan una tabla rigurosa.

## Limitaciones y advertencias

- El autor lo declara explicitamente un proyecto de aprendizaje: no debe usarse para preguntas reales.
- El modelo base solo consumio el 2,6 % del presupuesto de tokens planificado y vio unicamente historias infantiles en ingles.
- El tokenizador se ajusto en ingles, por lo que el arabe se fragmenta en muchos subtokens y la salida arabe es mayoritariamente repetitiva o inventada.
- El conocimiento factual es nulo y el riesgo de alucinacion es practicamente seguro en cualquier pregunta sobre hechos.
- Contexto de 512 tokens, insuficiente para conversaciones largas o documentos.
- Sin entrenamiento de seguridad: no hay filtros ni mitigaciones documentadas.
- Licencia no disponible: no se puede asumir uso comercial sin contactar al autor.
- No hay benchmark publicado; las unicas referencias son tres salidas manuales con decodificacion greedy.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/yahya-ai10/tinystories-75m-sft-ar-en
- Modelo base: https://huggingface.co/yahya-ai10/tinystories-75m-llama
- Reward model de la familia: https://huggingface.co/yahya-ai10/tinystories-75m-reward-ar-en
- Variante RLHF: https://huggingface.co/yahya-ai10/tinystories-75m-rlhf-ar-en
- Variante DPO: https://huggingface.co/yahya-ai10/tinystories-75m-dpo-ar-en
