# OrilinZ/Linden-4B

## Resumen

Linden-4B es un modelo multimodal de 4.547 millones de parámetros publicado por el usuario OrilinZ en Hugging Face, orientado a la extracción de características y a la toma de decisiones sobre un estado compartido de texto o imagen. No es un modelo generativo conversacional al uso: recibe un estado (texto o imágenes ordenadas) junto con un conjunto de preguntas tipadas y, en un único forward pass, emite decisiones para todas ellas, incluyendo elecciones, valoraciones y cajas delimitadoras (bounding boxes).

El modelo se presenta como el checkpoint original calibrado de «Antigravity» y su backbone combina tres ramas entrenadas con pesos del 45 %, 30 % y 25 %. El entrenamiento empleó componentes denominados Valen, SingVL y Piccolo, LoRA de rango 64 y destilación visual de SingVL. La capa final de decisión incorpora una temperatura ajustada sobre 2.404 elecciones de entrenamiento (T = 0.758247).

La relevancia del modelo radica en su planteamiento de evaluación mediante el «Decision Index Public v0.3», donde declara puntuaciones de 70,07 en texto y 76,54 en visión, con 140.178 y 12.210 peticiones exitosas respectivamente. El perfil evaluado utiliza 65.536 tokens compilados de contexto, aunque la configuración empaquetada del modelo establece por defecto 16.384 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone multimodal con tres ramas entrenadas (pesos 45 %, 30 %, 25 %); detalles de capas no disponibles |
| Parametros totales | 4.547.291.949 |
| Parametros activos | no disponible (no se declara como MoE) |
| Longitud de contexto | 65.536 tokens en el perfil evaluado; 16.384 tokens por defecto en la config empaquetada |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible como licencia unica; componentes upstream bajo Apache 2.0, el snapshot de pesos SingVL no declara licencia de pesos |
| Formato de pesos | safetensors |
| Pipeline | feature-extraction |
| Tamano del repo | 9,1 GB |
| Biblioteca | transformers (requiere custom_code) |

## Arquitectura y entrenamiento

La arquitectura combina tres ramas entrenadas cuyos pesos se integran con proporciones del 45 %, 30 % y 25 %. El backbone se apoya en componentes denominados Valen, SingVL y Piccolo, e incorpora destilación visual desde SingVL. El ajuste fino se realizó con LoRA de rango 64. La capa de decisión final aplica una temperatura calibrada (T = 0.758247) ajustada sobre 2.404 elecciones de entrenamiento, de modo que las probabilidades de decisión se emiten a temperatura 1.0 en el perfil evaluado.

El modelo no se entrena para generar texto libre, sino para responder preguntas tipadas sobre un estado compartido en un único forward pass. La selección del modelo y el diseño de la receta se guiaron con resultados de desarrollo sobre 70.173 peticiones de texto del Decision Index y 6.103 de visión. El autor declara haber comprobado cinco ficheros de receta de entrenamiento y calibración contra el conjunto Public completo, sin encontrar coincidencias exactas de estado y pregunta en texto ni en visión; el propio autor advierte que el chequeo no cubre pretraining de donantes, paráfrasis ni imágenes recodificadas.

## Capacidades

- Respuesta a preguntas tipadas sobre un estado compartido de texto o de imágenes ordenadas.
- Emisión de decisiones en un único forward pass para todas las preguntas de una petición.
- Producción de elecciones (choices), valoraciones (ratings) y cajas delimitadoras (bounding boxes).
- Procesamiento multimodal con hasta 1.638.400 píxeles por imagen en el perfil evaluado.
- Manejo de contexto largo de hasta 65.536 tokens compilados en el perfil evaluado.
- Extracción de características (pipeline feature-extraction).
- No se declaran capacidades de generación de texto libre, tool calling, agentes ni modo de razonamiento explícito.

## Casos de uso

- Análisis de documentos con preguntas estructuradas: dado un texto largo (hasta 65.536 tokens) y un conjunto de preguntas tipadas, el modelo devuelve todas las decisiones en un solo forward pass, lo que resulta adecuado para extracción por lotes sin generación autoregresiva.
- Etiquetado visual con cajas delimitadoras: sobre imágenes de hasta 1.638.400 píxeles, el modelo puede emitir bounding boxes para preguntas de localización, útil en pipelines de anotación asistida o control de calidad visual.
- Valoración automática de contenido: la salida de ratings permite puntuar elementos de un estado compartido (por ejemplo, calidad o relevancia) de forma consistente y calibrada gracias a la temperatura fijada en la capa de decisión.
- Selección entre opciones en formularios o encuestas: el modelo responde preguntas de elección sobre un estado textual, aplicable a clasificación de respuestas o enrutamiento de casos.
- Evaluación comparativa reproducible: al integrarse con el motor `linden_engine:Linden64K` y el runner fijado del autor, sirve para reproducir el Decision Index y comparar recetas de calibración.
- Investigación en calibración de decisiones: la combinación de LoRA rango 64, destilación visual y temperatura ajustada lo convierte en un banco de pruebas para estudiar cómo la calibración afecta a las probabilidades de decisión en tareas multimodales.

## Benchmarks y rendimiento

| Benchmark | Modalidad | Puntuacion | Peticiones exitosas |
|---|---|---:|---:|
| Decision Index Public v0.3 | Texto | 70,07 | 140.178 / 140.178 |
| Decision Index Public v0.3 | Vision | 76,53885639616787 | 12.210 / 12.210 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 4.547 millones de parámetros en safetensors (9,1 GB de repo), una carga en precisión completa requiere del orden de 9 GB solo para pesos, sin contar activaciones ni el contexto de 65.536 tokens, que eleva notablemente el consumo.
- GPU recomendadas: no disponibles en la informacion proporcionada; por tamano, cabria esperar GPUs de 24 GB o superiores para contexto largo, pero el autor no lo especifica.
- Cabe en GPU de consumo: no confirmado; probablemente ajustado en GPUs de 24 GB con cuantizacion, aunque no se declaran tipos de cuantizacion.
- Opciones de despliegue: el autor indica el uso del motor `linden_engine:Linden64K` con el runner fijado; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| Linden-4B | 4.547 M | 65.536 (evaluado) / 16.384 (por defecto) | Decisiones tipadas multimodales | No disponible (componentes Apache 2.0; SingVL sin licencia de pesos) | Hugging Face, requiere custom_code |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre modelos comparables de la misma categoria en la documentacion proporcionada.

## Limitaciones y advertencias

- El modelo no es generativo: no produce texto libre ni conversacion; solo emite decisiones tipadas sobre un estado compartido.
- La licencia no esta unificada: los componentes upstream cubiertos son Apache 2.0, pero el snapshot de pesos SingVL no declara licencia de pesos, lo que genera incertidumbre para uso comercial.
- El autor reconoce que su comprobacion de contaminacion no cubre pretraining de donantes, parafrasis ni imagenes recodificadas, por lo que no puede garantizar ausencia total de solapamiento con el conjunto Public.
- La configuracion empaquetada usa 16.384 tokens por defecto, mientras que el perfil evaluado emplea 65.536; usar el modelo sin el motor indicado puede alterar el comportamiento respecto a los resultados publicados.
- Requiere codigo personalizado (`custom_code`) y el motor `linden_engine:Linden64K`; no es un modelo plug-and-play con transformers estandar.
- No se declaran idiomas soportados ni sesgos conocidos; sin esa informacion no puede evaluarse su comportamiento multilingue ni su equidad.
- Riesgo de alucinacion no caracterizado: al no ser generativo, el riesgo se traslada a decisiones mal calibradas fuera de la distribucion de entrenamiento.
- Sin descargas ni likes en el momento de la consulta y con fecha de creacion futura (2026-12-08), lo que limita la validacion independiente por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OrilinZ/Linden-4B
- Resultados y runner de reproduccion (Decision Index): https://huggingface.co/datasets/OrilinZ/Linden-4B-Decision-Index-results
- Snapshot de pesos upstream SingVL: https://huggingface.co/inclusionAI/SingVL_S1_4B/tree/c0846efa6a53bd21537f0f78e262dadcdabf39f7
- Texto de licencia Apache 2.0 incluido en el repo: licenses/Linden-Apache-2.0.txt
