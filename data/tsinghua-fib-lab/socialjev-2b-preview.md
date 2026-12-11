# tsinghua-fib-lab/SocialJev-2B-Preview

## Resumen

SocialJEV-2B es un modelo de lenguaje de tipo texto, afinado a partir de Qwen3.5-2B-Base por el grupo tsinghua-fib-lab, orientado a la prediccion de comportamiento humano. No es un modelo de chat generalista: su funcion es puntuar opciones de respuesta ante una situacion o un contexto de encuestado, de modo que el token con mayor probabilidad entre las etiquetas (A), (B), (C)... indica la opcion mas probable. Esta formulado como una tarea de eleccion multiple puntuada por logits, no como generacion libre.

El modelo resuelve un problema concreto de las ciencias sociales computacionales: simular o predecir respuestas humanas ante escenarios y cuestionarios, algo util en investigacion de opinion, estudios de comportamiento y evaluacion de politicas. Al derivarse de un modelo base pequeno (1.881.825.088 parametros, unos 1,88 mil millones), puede ejecutarse en hardware modesto y con cuantizacion, lo que facilita su uso en entornos de investigacion con recursos limitados.

Se distribuye en pesos BF16 Safetensors bajo licencia Apache 2.0 y esta etiquetado como compatible con endpoints de Hugging Face. Su publicacion es reciente (diciembre de 2026) y el repositorio tiene un tamano de 3,8 GB. La model card no aporta datos sobre idiomas soportados, composicion del dataset de entrenamiento ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Qwen3.5-2B-Base, tag qwen3_5_text) |
| Parametros totales | 1.881.825.088 (~1,88 mil millones) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la model card; pesos publicados en BF16 (cuantizacion a 8/4 bits tecnicamente posible con herramientas estandar) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

SocialJEV-2B es un ajuste fino supervisado sobre Qwen3.5-2B-Base, un transformer decoder-only de la familia Qwen3.5. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. El tag `qwen3_5_text` y la referencia al modelo base indican una arquitectura de texto puro, sin componentes multimodales.

La innovacion principal no esta en la arquitectura sino en la formulacion de la tarea: el modelo se entrena para asignar puntuaciones a opciones de respuesta presentadas como etiquetas `(A)`, `(B)`... hasta `(L)`. En inferencia, se construye un prompt que termina en `Answer: (` y se comparan los logits del siguiente token restringidos a los identificadores de las etiquetas presentes en la pregunta, aplicando softmax para obtener probabilidades. Este esquema de puntuacion por logits evita la generacion autoregresiva libre y hace la prediccion determinista y comparable entre opciones.

## Capacidades

- Prediccion de comportamiento humano: puntua opciones de respuesta ante un contexto situacional o de encuestado.
- Eleccion multiple puntuada por logits: soporta hasta 12 opciones etiquetadas de `(A)` a `(L)`.
- Razonamiento social basico: infiere reacciones, emociones o actitudes probables de personas en escenarios descritos.
- Clasificacion de respuestas: util para tareas de seleccion entre alternativas discretas.
- Generacion de texto: hereda la capacidad generativa del modelo base, aunque la model card no la documenta como uso principal.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; la model card solo muestra ejemplos en ingles.
- Modo thinking, vision o audio: no disponible; el modelo es solo texto.

## Casos de uso

- Simulacion de encuestas: dado el perfil de un encuestado y una pregunta con opciones, el modelo devuelve la distribucion de probabilidad sobre las respuestas, lo que permite estimar opiniones agregadas sin realizar fieldwork.
- Investigacion en ciencias sociales: evaluar hipotesis sobre como reaccionarian distintos grupos ante escenarios descritos, usando la puntuacion de opciones como proxy cuantitativo.
- Analisis de opinion y estudios de mercado: presentar alternativas de producto o mensaje y obtener la opcion mas probable segun el contexto del consumidor.
- Evaluacion de politicas publicas: modelar la reaccion ciudadana ante medidas descritas en texto y comparar escenarios alternativos.
- Educacion e investigacion academica: generar datos sinteticos de comportamiento para entrenar o validar otros modelos cuando no hay datos reales disponibles.
- Pruebas A/B cualitativas: puntuar variantes de un mensaje o diseno y priorizar las que el modelo considera mas probables de aceptacion antes de un test real.
- Etiquetado asistido: usar las probabilidades por opcion como senal debil para anotar respuestas abiertas o clasificar casos en pipelines de anotacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 3,8 GB para los pesos mas overhead de activaciones; en la practica unos 5-6 GB.
- VRAM estimada en FP16/INT8: alrededor de 2 GB para pesos; en INT4, en torno a 1-1,5 GB.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para BF16 (RTX 3060 Ti, RTX 4060, RTX 4090, A10, L4); A100/H100 sobredimensionadas para este tamano.
- Cabe en GPU de consumo: si, en la mayoria de tarjetas modernas con 8 GB o mas; en cuantizacion INT4 puede ejecutarse en GPUs de 4-6 GB e incluso en CPU.
- Opciones de despliegue: transformers (requiere `transformers>=5.12.1` segun la model card), vLLM, TGI, llama.cpp y Ollama si se generan pesos GGUF (no publicados oficialmente).
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano del modelo se espera una latencia baja en GPU de consumo, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SocialJEV-2B | ~1,88 B | no disponible | Prediccion de comportamiento humano (eleccion multiple puntuada) | Apache 2.0 | Hugging Face |
| Qwen3.5-2B-Base | ~2 B | no disponible | Modelo base de texto general | no disponible en esta ficha | Hugging Face |
| Modelos de simulacion de encuestados (p. ej. variantes de Silicon Sampling) | variable | variable | Prediccion de respuestas de encuestados | variable | variable |

No se dispone de datos comparativos de rendimiento entre SocialJEV-2B y alternativas de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de chat: usarlo con generacion libre produce resultados fuera de su proposito; debe emplearse con el esquema de puntuacion por logits descrito en la model card.
- Sesgos conocidos: al derivarse de un modelo base y entrenarse presumiblemente con datos de comportamiento, puede reproducir sesgos demograficos, culturales o de muestreo del dataset de entrenamiento (no documentado).
- Riesgo de alucinacion: bajo en la tarea de puntuacion restringida a etiquetas, pero alto si se usa para generacion abierta.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no estan documentados; los ejemplos de la model card estan en ingles.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se heredan las condiciones de los pesos y el tokenizador de Qwen; conviene revisar el archivo LICENSE del repositorio.
- Caveat para produccion: el modelo se publica como "Preview" y con 0 descargas en el momento de la consulta; no hay validacion externa ni benchmarks publicados, por lo que su fiabilidad en produccion no esta contrastada.
- Requiere `transformers>=5.12.1`; versiones anteriores pueden no cargar correctamente la arquitectura.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tsinghua-fib-lab/SocialJev-2B-Preview
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B-Base
- Licencia (referenciada en el repositorio): LICENSE del repositorio de Hugging Face
- Paper, blog, repositorio o demo: no disponibles en la informacion proporcionada.
