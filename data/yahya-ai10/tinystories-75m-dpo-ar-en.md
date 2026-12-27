# yahya-ai10/tinystories-75m-dpo-ar-en

## Resumen

`tinystories-75m-dpo-ar-en` es un modelo de generacion de texto de 75 millones de parametros desarrollado por Yahya Majrashi (usuario `yahya-ai10`) como proyecto de aprendizaje del Diploma en Ciencia de Datos e IA de Tuwaiq Academy. Se trata del cuarto paso (rama 4b) de una familia experimental de modelos basada en `tinystories-75m-llama`, en la que el checkpoint de ajuste supervisado `tinystories-75m-sft-ar-en` se entrena adicionalmente con Direct Preference Optimization (DPO) para comparar esta tecnica frente a una rama paralela entrenada con RLHF.

El modelo emplea una arquitectura tipo Llama (decoder-only) de 24 capas, tamano oculto 512, 8 cabezas de atencion (4 cabezas key/value), RoPE, SwiGLU y una longitud de contexto de 512 tokens. El vocabulario contiene 8.194 tokens: los 8.192 del modelo base mas los tokens especiales `<|user|>` y `<|assistant|>` para formato conversacional. El objetivo declarado es didactico: comparar DPO sin modelo de recompensa frente a RLHF con modelo de recompensa sobre un modelo pequeno entrenado con cuentos infantiles en ingles.

Su relevancia es limitada en terminos de rendimiento: el propio autor advierte que es un proyecto formativo cuyos resultados son erroneos y el arabe generado no es legible. Sin embargo, resulta util como referencia docente de un pipeline completo (pretraining, SFT, reward model, RLHF y DPO) replicado a escala reducida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Llama decoder-only (RoPE, SwiGLU), 24 capas, hidden size 512, 8 cabezas de atencion con 4 cabezas KV |
| Parametros totales | 74.999.296 |
| Parametros activos | No es MoE; no aplica |
| Longitud de contexto | 512 tokens |
| Vocabulario | 8.194 tokens (8.192 del base + `<|user|>` y `<|assistant|>`) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan versiones GGUF ni cuantizadas) |
| Idiomas soportados | Arabe (ar) e ingles (en), segun metadatos; en la practica el arabe no es legible |
| Licencia | No disponible |
| Formato de pesos | Safetensors |
| Modelo base | `yahya-ai10/tinystories-75m-sft-ar-en` |
| Libreria | transformers (probado con 4.46.3) |
| Pipeline | text-generation |
| Tamano del repositorio | 0,3 GB |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de estilo Llama con 24 capas, dimension oculta de 512, 8 cabezas de atencion y 4 cabezas key/value (GQA), usando RoPE para codificar posiciones y SwiGLU como funcion de activacion en el bloque feed-forward. La longitud de contexto es de 512 tokens. El tokenizador deriva del modelo base y se le anadieron dos tokens especiales para marcar los turnos de usuario y asistente: `<|user|>` y `<|assistant|>`.

El entrenamiento parte de `tinystories-75m-llama`, un modelo preentrenado sobre cuentos infantiles en ingles (dataset TinyStories) que, segun el autor, solo consumio el 2,6 % de su presupuesto planificado de tokens. Sobre ese checkpoint se aplico un ajuste supervisado con datos en arabe e ingles (`tinystories-75m-sft-ar-en`) y, posteriormente, una fase de DPO que aprende directamente a partir de pares de respuestas preferidas y rechazadas sin entrenar un modelo de recompensa separado. La rama experimental paralela es `tinystories-75m-rlhf-ar-en`, que si emplea un modelo de recompensa. No se documentan hiperparametros de entrenamiento, volumen de pares de preferencia ni composicion del dataset de DPO.

## Capacidades

- Generacion de texto en formato conversacional con plantilla de chat (`apply_chat_template`) y los roles de usuario y asistente.
- Alineacion mediante preferencias (DPO) para producir respuestas cortas ante preguntas de un turno.
- Cobertura nominal bilingue (arabe e ingles), aunque el arabe generado no es legible segun el propio autor.
- Generacion de completaciones cortas (el ejemplo del autor usa `max_new_tokens=60`).
- No dispone de tool calling, function calling ni capacidades de agente.
- No dispone de modo de razonamiento explicito, vision, audio ni otras modalidades.
- No dispone de entrenamiento de seguridad.

## Casos de uso

- Docencia de tecnicas de alineacion: el modelo sirve como ejemplo reproducible y de bajo coste para explicar las diferencias entre SFT, RLHF (con reward model) y DPO (sin reward model) a estudiantes de ciencia de datos.
- Comparativa metodologica en laboratorio: permite replicar experimentos sobre colapso de respuestas (el autor senala que la rama RLHF colapsa a "Yes" mientras DPO no) y sobre degradacion del arabe tras la alineacion.
- Pruebas de pipeline de transformers: sirve para validar plantillas de chat, generacion greedy y carga de checkpoints Llama pequenos en entornos de desarrollo (probado con transformers 4.46.3).
- Referencia de arquitectura compacta: util para estudiar configuraciones GQA con 8 cabezas Q y 4 KV en modelos de 75M orientados a CPU o GPU de gama baja.
- Base para experimentos de continuacion de ajuste: al estar en safetensors y con codigo de uso publicado, se puede reentrenar con nuevos pares de preferencia en proyectos academicos.
- Analisis de tokenizacion multilingue deficiente: el tokenizador se ajusto en ingles, por lo que el arabe se fragmenta en muchos subtokens; el modelo es un caso ilustrativo de por que el vocabulario condiciona el rendimiento en idiomas no vistos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo ofrece una tabla de comparacion cualitativa con generacion greedy entre SFT, DPO y RLHF:

| Prompt | SFT | DPO | RLHF |
|---|---|---|---|
| What is the capital of Saudi Arabia? | The capital of Sri Lanka is Sri Lanka. | The capital of Sri is Sri Lanka. | Yes |
| Write one sentence about the sea. | The firstest tree is a country in the world. | is a world that is on the ground. | Yes |
| ما هي عاصمة السعودية؟ | العرة الصرابة الصحابة الصحابة ال | يي. | قاع. |

El autor concluye que DPO no colapso a "Yes" como el modelo RLHF, pero tampoco mejoro sobre SFT: algunas respuestas pierden el inicio y las respuestas en arabe se reducen a unas pocas letras.

## Requisitos de hardware

- VRAM estimada para inferencia en safetensors (fp16/bf16): aproximadamente 150 MB solo para los pesos, mas las activaciones, que son minimas con contexto de 512 tokens.
- VRAM estimada en fp32: aproximadamente 300 MB para los pesos.
- GPU recomendadas: cualquier GPU consumer, incluso integrada; cabe sin dificultad en RTX 3060, RTX 4090, A100 o H100, asi como en CPU.
- Cabe en GPU consumer: si, en practicamente todas las GPU con al menos 1 GB de VRAM.
- Opciones de despliegue: `transformers` (probado con 4.46.3), text-generation-inference (etiqueta TGI en el Hub) y endpoints compatibles. No se documentan versiones GGUF para llama.cpp ni Ollama.
- Latencia y throughput estimados: no disponible (no se publican mediciones).

## Comparativa con modelos similares

No se conocen modelos comparables publicados por el mismo autor con las mismas condiciones de entrenamiento; la comparativa directa disponible es dentro de la propia familia:

| Modelo | Etapa | Parametros | Contexto | Resultado cualitativo (manual) | Licencia |
|---|---|---|---|---|---|
| tinystories-75m-dpo-ar-en | DPO sin reward model | 74.999.296 | 512 | No colapsa a "Yes", pero no mejora SFT; arabe ilegible | No disponible |
| tinystories-75m-rlhf-ar-en | RLHF con reward model | ~75M (mismo base) | 512 | Colapsa a respuestas como "Yes" | No disponible |
| tinystories-75m-sft-ar-en | SFT | ~75M | 512 | Respuestas cortas y erroneas, sin plantilla de chat | No disponible |
| tinystories-75m-llama | Pretraining | ~75M | 512 | Modelo base; solo ingles | No disponible |

En cuanto a alternativas externas de tamano similar (p. ej. modelos TinyStories de ~70-125M entrenados solo en ingles), no se dispone de datos verificados en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de aprendizaje: el propio autor indica que las respuestas son cortas y normalmente erroneas, y desaconseja su uso para preguntas reales.
- El arabe generado no es legible. El tokenizador se ajusto en ingles y fragmenta el arabe en muchos subtokens, lo que degrada severamente la generacion en ese idioma.
- El modelo base solo consumio el 2,6 % del presupuesto planificado de tokens y se entreno unicamente con cuentos infantiles en ingles; el conocimiento factual es practicamente nulo.
- No hay evaluacion con benchmarks; los unicos datos son comprobaciones manuales con generacion greedy.
- No existe entrenamiento de seguridad, por lo que no hay garantias frente a contenidos inapropiados.
- Restricciones de licencia comercial: la licencia no esta disponible en la informacion proporcionada, por lo que no puede asumirse uso comercial sin verificacion directa con el autor.
- La ventana de contexto de 512 tokens limita cualquier tarea de contexto largo.
- Riesgo alto de alucinacion factual (las comprobaciones del autor muestran errores como situar la capital de Arabia Saudi en Sri Lanka).

## Enlaces

- Pagina del modelo en Hugging Face: https://huggingface.co/yahya-ai10/tinystories-75m-dpo-ar-en
- Modelo base (SFT): https://huggingface.co/yahya-ai10/tinystories-75m-sft-ar-en
- Pretraining: https://huggingface.co/yahya-ai10/tinystories-75m-llama
- Reward model: https://huggingface.co/yahya-ai10/tinystories-75m-reward-ar-en
- Rama RLHF: https://huggingface.co/yahya-ai10/tinystories-75m-rlhf-ar-en
- Perfil del autor: https://huggingface.co/yahya-ai10
