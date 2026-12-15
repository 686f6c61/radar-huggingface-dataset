# Voltron2112/FateEngine-Decider-Flash-v1.5.2-Q8-GGUF

## Resumen

FateEngine Decider Flash v1.5.2 Q8 es un modelo de clasificacion de texto en ingles, especializado en la toma de decisiones dentro de FateEngine, un motor de ficcion interactiva. El modelo cumple dos funciones: un "Judge" que determina que cambia en la historia a partir de la accion del jugador, y un "Verifier" que comprueba si la narracion respeta esa eleccion, mantiene los hechos establecidos y no revela informacion oculta. El modelo "Writer" (la generacion narrativa) queda fuera de su alcance y debe servirse con un modelo de chat independiente.

Deriva de Perplexity Decider Flash v1.3, a su vez basado en Qwen3.5-4B, y se distribuye como un unico GGUF Q8_0 de 5,2 GB con pesos fusionados, cabeza de decision y plantilla System One incluidas. La version 1.5.2 es la primera publica tras los checkpoints internos 1.4 y 1.4.1, y supone una mejora medible frente a la v1.3 en la tasa de reescrituras innecesarias y en la deteccion de violaciones.

Su relevancia actual es acotada pero clara: no es un modelo de proposito general, sino un componente de infraestructura para juegos narrativos y agentes conversacionales que necesitan validar acciones de usuario contra un estado persistente. Se ejecuta en local con LM Studio y su licencia Apache 2.0 permite uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen3.5-4B, con cabeza de decision y adaptadores LoRA fusionados; atencion no causal en el protocolo System One |
| Parametros totales | No disponible de forma verificada (el nombre del fichero indica 4.8B; el recuento de parametros del repo no esta verificado) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens (valor probado en LM Studio) |
| Tipos de cuantizacion | Q8_0 (unico fichero publicado) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

Datos adicionales del repositorio: tamano de 5.157.833.408 bytes, SHA-256 `80678f974e32ef5fd0e3c5f24651404642fc3f5834b8ff2a3ebb507e0e4f7c7e`, pipeline `text-classification`, 0 descargas y 0 likes en el momento de la consulta.

## Arquitectura y entrenamiento

El modelo parte de Perplexity Decider Flash v1.3, que a su vez deriva de Qwen3.5-4B. Sobre esa base se aplicaron dos fine-tunes internos y una etapa final en la que se actualizaron adaptadores LoRA de rango 16 en los ocho ultimos bloques junto con la cabeza de decision. Esa etapa final uso 4.800 ejemplos etiquetados y 512 objetivos suaves (soft targets) para preservar el comportamiento anterior, durante cuatro epocas y 664 pasos de optimizador. Posteriormente se realizo una edicion dirigida sobre dos unidades feed-forward del ultimo bloque para mejorar las comprobaciones de permisos de sala, y los pesos fusionados se exportaron a Q8_0.

El entrenamiento se apoyo en escenarios escritos por el autor y en ejemplos sinteticos de retencion, sin partidas guardadas personales. El protocolo System One v4 funciona en modo separado, con una pregunta por peticion al endpoint `/v1/systemone`, y emplea atencion no causal: cada pregunta y su estado deben caber en un mismo batch fisico, por lo que el microbatch debe ajustarse antes de cargar el modelo. El contexto de 8.192 tokens es el valor probado, no necesariamente el maximo teorico.

## Capacidades

- Clasificacion de decisiones: evalua la accion del jugador y determina que cambios produce en el estado de la historia.
- Verificacion narrativa: comprueba si el texto respeta la eleccion tomada, mantiene los hechos establecidos y no filtra informacion no revelada.
- Deteccion de violaciones con umbral de reescritura: una pagina se marca si se activa cualquiera de las comprobaciones duras.
- Protocolo System One v4 en modo separado (una pregunta por peticion a `/v1/systemone`).
- Integracion con LM Studio mediante servidor local y llamada al endpoint.
- Auto-tune integrado para calibrar el despliegue; en la configuracion probada, Judge y Verifier se mantuvieron en nivel "Centered".
- Modelo solo de texto: no tiene vision, audio ni generacion de narrativa.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso generico mas alla de su tarea de clasificacion.

## Casos de uso

- Ficcion interactiva y libros-juego: el modelo actua como Judge para convertir la accion libre del jugador en un cambio de estado concreto, y como Verifier para impedir que la narracion contradiga hechos ya establecidos. Su contexto de 8.192 tokens permite arrastrar el estado relevante de la escena.
- Control de informacion oculta en juegos de misterio: el Verifier bloquea paginas que revelan datos no descubiertos aun, algo critico en generos donde la fuga de informacion arruina la experiencia.
- Validacion de permisos de movimiento entre salas: la edicion dirigida del ultimo bloque mejoro las aprobaciones de llegadas autorizadas de 26 a 29 sobre 32 rutas, sin aprobar ninguno de los 32 movimientos no elegidos ni de las 32 llegadas prematuras.
- Pipelines de escritura asistida por IA: se puede encadenar un modelo de chat como Writer con este Decider para filtrar antes de publicar, reduciendo reescrituras innecesarias (21 menos que la v1.3 en el panel de 300 paginas).
- Prototipado de motores narrativos en local: al ser un GGUF Q8_0 de 5,2 GB se puede ejecutar en una estacion de trabajo con GPU consumer y LM Studio, sin depender de APIs externas.
- Regresion automatizada de contenido: el autor lo uso para reproducir decisiones sobre 660 paginas (panel de 300 mas 360 anteriores) como comprobacion de regresion tras una edicion de pesos, un patron replicable en CI de contenido.
- Evaluacion de agentes conversacionales con estado: sirve como componente de arbitraje para decidir si una accion propuesta por un agente es admisible dado un estado, aunque el dominio documentado es la ficcion interactiva.

## Benchmarks y rendimiento

Los datos disponibles provienen de la evaluacion interna del autor sobre 300 paginas escritas, emparejadas con versiones que requieren reescritura (150 pares con violacion y 150 paginas permitidas), con 25 escenarios compartidos, fuera del conjunto de entrenamiento y de la seleccion de checkpoints. Nivel "Centered", Q8:

| Modelo | Decisiones correctas / 300 | Violaciones detectadas / 150 | Falsas alarmas / 150 |
| --- | ---: | ---: | ---: |
| Perplexity Flash v1.3 | 245 | 111 | 16 |
| FateEngine v1.3 | 247 | 130 | 33 |
| FateEngine v1.4.1 (interno) | 260 | 134 | 24 |
| FateEngine v1.5.2 | 275 | 137 | 12 |

Frente a FateEngine v1.3, la v1.5.2 solicita 21 reescrituras innecesarias menos y detecta 7 violaciones mas. En la comprobacion de 32 rutas, las aprobaciones correctas de llegadas autorizadas suben de 26 a 29, con 0 aprobaciones de los 32 movimientos no elegidos y 0 de las 32 llegadas prematuras. La repeticion del panel de 300 paginas y de 360 paginas anteriores tras la edicion de sala dio las mismas decisiones de reescritura en las 660 paginas.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada. Como referencia de orden de magnitud, un GGUF Q8_0 de 5,2 GB requiere al menos el tamano del fichero en memoria mas la cache KV; con 8.192 tokens de contexto y Flash Attention activado, el margen adicional es moderado.
- Configuracion probada por el autor en LM Studio: contexto 8.192, batch de evaluacion 4.096, batch fisico (microbatch) 4.096, peticiones en paralelo 1, Flash Attention activado y offload de la cache KV a GPU.
- GPU recomendadas: no disponible. El autor no publica GPU concretas; por tamano de fichero es plausible en GPUs consumer de gama alta, pero no hay dato confirmado.
- Opciones de despliegue: LM Studio con servidor local y endpoint `/v1/systemone` (unica opcion documentada y probada). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. Se menciona que el auto-tune completo realizo 272 llamadas de calibracion, sin cifras de tiempo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
| --- | --- | --- | --- | --- | --- |
| FateEngine Decider Flash v1.5.2 Q8 | No verificado (nombre de fichero: 4.8B) | 8.192 (probado) | Apache 2.0 | Clasificacion de decisiones y verificacion narrativa | GGUF, LM Studio |
| FateEngine Decider Flash v1.3 Q8 | No verificado | No disponible | Apache 2.0 | Mismo enfoque, version previa | GGUF |
| Perplexity Decider Flash v1.3 | No disponible | No disponible | No disponible | Modelo base de decision | Hugging Face |
| Qwen3.5-4B | 4B (aprox., segun nombre) | No disponible | No disponible | LLM generalista de texto | Hugging Face |

La comparativa con modelos de proposito general no es directa: este modelo no genera texto, solo clasifica decisiones. Frente a FateEngine v1.3, la v1.5.2 mejora en 28 decisiones correctas sobre 300 y reduce las falsas alarmas de 33 a 12.

## Limitaciones y advertencias

- Dominio muy restringido: solo toma decisiones y verifica paginas de ficcion interactiva; no es un asistente conversacional ni un generador de texto.
- Solo ingles. No hay soporte multilingue documentado.
- Movimiento ambiguo: el propio autor advierte de que las transiciones ambiguas siguen siendo dificiles.
- Confusion entre accion solicitada y toma de control: el modelo puede interpretar una accion pedida (por ejemplo, servir cafe) como una toma de control del jugador.
- Riesgo de alucinacion en el sentido de falsas alarmas: en el panel de 150 paginas permitidas aun marca 12 como necesitadas de reescritura.
- El panel de evaluacion es pequeno (300 paginas, 25 escenarios) y el propio autor advierte de que el juego real puede tener una mezcla de situaciones y violaciones muy distinta.
- Requisito de configuracion estricto: con atencion no causal, cada pregunta y su estado deben caber en un batch fisico; subir solo el contexto no corrige un microbatch pequeno.
- Dependencia de LM Studio: no hay documentacion de otros servidores de inferencia.
- Licencia Apache 2.0 en los pesos modificados, con aviso de atribucion (NOTICE) que debe acompanar a la redistribucion.
- Recuento de parametros sin verificar: no se debe inferir tamano de pesos ni VRAM a partir del campo de parametros del repositorio.
- Modelo con 0 descargas y 0 likes en el momento de la consulta; sin validacion externa de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Voltron2112/FateEngine-Decider-Flash-v1.5.2-Q8-GGUF
- Version anterior FateEngine Flash v1.3: https://huggingface.co/Voltron2112/FateEngine-Decider-Flash-v1.3-Q8-GGUF
- Modelo base Perplexity Decider Flash v1.3: https://huggingface.co/perplexity-ai/pplx-decider-flash-v1.3/tree/3df8d577c17facbdc995536bfb65785f1582a1e6
- Modelo Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Licencia: https://huggingface.co/Voltron2112/FateEngine-Decider-Flash-v1.5.2-Q8-GGUF/blob/main/LICENSE
- Aviso de atribucion: https://huggingface.co/Voltron2112/FateEngine-Decider-Flash-v1.5.2-Q8-GGUF/blob/main/NOTICE
