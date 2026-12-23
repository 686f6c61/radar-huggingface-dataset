# Skywalker0410/SkydiveDuo

## Resumen

Skydive Duo es un modelo de voz a voz (speech-to-speech) en modo full-duplex desarrollado por Skywalker0410 (equipo academico; primer autor Qize Yu) que se construye sobre el modelo de lenguaje congelado Qwen/Qwen3.8-27B. Su propuesta central es un "puente latente diferenciable" (CrossLink) que conecta una torre de voz especializada con el LLM congelado sin necesidad de disponer de transcripcion textual intermedia: la torre de audio y el modelo de lenguaje intercambian estados ocultos a traves de un cuello de botella de bajo rango en cada capa acoplada, permitiendo que los gradientes atraviesen el LM congelado durante el entrenamiento.

El modelo resuelve el problema de la conversacion por voz natural con interrupciones: puede escuchar mientras habla y reaccionar a correcciones a mitad de respuesta sin perder el hilo. Para ello reutiliza un unico LM congelado y una unica torre de voz repartidos en cuatro flujos independientes (S1 escucha, L1 razona, L2 planifica y controla el turno de palabra, S2 genera codigos de voz), cada uno con su propio historial. Segun el articulo, en los experimentos de 27B y 313B se actualizaron menos del 1 % de los parametros y, con la ruta de voz desactivada, los logits de texto del LM permanecen inalterados.

El repositorio contiene tres checkpoints de voz (Skydive Duo para full-duplex, Audio MoT para reconocimiento y sintesis, y EditX para dialogo hablado y continuacion de voz) que suman 26,29 GB. Es relevante ahora porque publica pesos, codigo y documentacion bajo CC0 1.0, lo que permite uso comercial sin atribucion de las contribuciones originales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LM congelado (Qwen/Qwen3.8-27B) acoplado mediante CrossLink (puente latente de bajo rango) a una torre de voz; cuatro flujos independientes en full-duplex (S1, L1, L2, S2) |
| Parametros totales | No disponible de forma desglosada; el modelo base es de 27B y el articulo menciona experimentos de 27B y 313B |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | CC0 1.0 Universal (codigo, pesos y documentacion propios); los componentes de terceros y parametros heredados mantienen sus licencias originales |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura se basa en CrossLink: un mecanismo que proyecta los estados ocultos a traves de un cuello de botella de bajo rango y los suma al flujo receptor en cada capa acoplada. Al ser diferenciable, permite propagar gradientes a traves del modelo de lenguaje congelado para entrenar unicamente el puente y la torre de voz, con menos del 1 % de parametros actualizados en los experimentos de 27B y 313B. El modelo Audio MoT intercambia estados ocultos mediante CrossLinks de bajo rango y predice texto y audio con cabezas separadas.

En la variante full-duplex, un mismo LM congelado y una misma torre de voz se reutilizan en cuatro flujos con historiales independientes: S1 recibe el audio entrante, L1 razona sobre el, L2 planifica la respuesta y decide cuando hablar, y S2 produce los codigos de voz. Cuando el usuario interrumpe, una compuerta (gate) silencia S2 mientras los cuatro historiales siguen avanzando, lo que permite retomar la conversacion sin perder contexto. El articulo menciona tambien exploraciones en vision, generacion de video y control de robots. No se han publicado en la informacion disponible datos sobre numero de tokens de entrenamiento, composicion del dataset ni uso de RLHF o DPO.

## Capacidades

- Reconocimiento automatico del habla (ASR) y sintesis de texto a voz (TTS) mediante los checkpoints Audio MoT.
- Conversacion de voz a voz en modo full-duplex: escucha mientras habla y gestiona interrupciones del usuario.
- Control de turno de palabra mediante el flujo L2, que decide cuando emitir voz.
- Razonamiento y respuesta a preguntas directamente desde el audio sin transcripcion intermedia; el articulo cita el ejemplo de responder "43" a "What is 17 plus 26?" con el flujo de escucha sin emitir texto.
- Dialogo hablado y continuacion de voz con el checkpoint EditX.
- Capacidades multilingues limitadas a ingles y chino.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision, audio generativo distinto de voz ni modo de razonamiento explicito en la informacion disponible.

## Casos de uso

- Atencion al cliente por voz con interrupciones: el modelo puede gestionar conversaciones telefonicas en las que el usuario corrige o interrumpe a mitad de respuesta, gracias a la compuerta que pausa S2 mientras los cuatro historiales siguen activos.
- Asistentes de voz para manos libres: en entornos donde el usuario no puede usar pantalla ni teclado (conduccion, cocina, operacion de maquinaria), el modo full-duplex permite dialogos naturales en ingles o chino.
- Transcripcion y sintesis integradas: el checkpoint Audio MoT sirve para pipelines de ASR y TTS con un unico modelo acoplado a un LM de 27B, reduciendo la fragmentacion de la pila de voz.
- Sistemas de interpretacion y traduccion oral ingles-chino: la combinacion de ASR, razonamiento del LM y TTS permite traducir voz a voz en conversaciones entre hablantes de ambos idiomas.
- Prototipado de agentes conversacionales de investigacion: al liberarse bajo CC0 1.0 y con pesos safetensors, es adecuado para experimentos academicos sobre acoplamiento de torres de voz a LMs congelados sin coste de licencia.
- Continuacion de voz y edicion de dialogo hablado: el checkpoint EditX permite generar continuaciones coherentes de una intervencion hablada, util en doblaje asistido o generacion de podcasts sinteticos.
- Evaluacion de tecnicas de puente latente: el codigo y los pesos permiten reproducir los experimentos de CrossLink del articulo y comparar el efecto de activar o desactivar el puente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio completo ocupa 26,29 GB (tres checkpoints), pero la model card indica que se descargue solo la rama necesaria; el checkpoint full-duplex se apoya en un LM base de 27B, por lo que la VRAM requerida para inferencia es la de un modelo de ese tamano mas la torre de voz.
- VRAM estimada para inferencia: no disponible de forma explicita; como referencia orientativa, un LM de 27B en precision de 16 bits requiere del orden de 54 GB solo para pesos, y en cuantizacion de 8 bits alrededor de 27 GB, sin contar la torre de voz ni las cache de los cuatro flujos.
- GPU recomendadas: no disponible en la informacion proporcionada; por tamano, cabria esperar despliegue en A100 80 GB o H100, y no es viable en GPU de consumo de 24 GB sin cuantizacion agresiva.
- Cabe en consumer GPU: no disponible; con el LM base de 27B no se espera que quepa en RTX 4090 (24 GB) sin cuantizacion de 4 bits y aun asi con margen muy ajustado.
- Opciones de despliegue: la model card indica `inference: false` y remite a un loader propio; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Full-duplex | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Skydive Duo | Base LM de 27B + torre de voz | No disponible | Si (cuatro flujos, gate de interrupcion) | CC0 1.0 (propios) | Hugging Face, ModelScope, GitHub |
| Moshi (Kyutai) | No disponible en esta informacion | No disponible | Si | No disponible en esta informacion | No disponible en esta informacion |
| GPT-4o Realtime | No disponible | No disponible | Si | Propietaria | API |

No se dispone de datos de benchmarks ni de especificaciones detalladas de alternativas en la informacion proporcionada para establecer una comparativa cuantitativa rigurosa.

## Limitaciones y advertencias

- Idiomas limitados a ingles y chino; no se documenta soporte de castellano.
- La longitud de contexto no esta publicada, lo que dificulta dimensionar conversaciones largas en produccion.
- Riesgo de alucinacion: al ser un LM de 27B acoplado a voz, la generacion de respuestas factuales puede contener errores; el articulo no reporta tasas de alucinacion.
- La model card marca `inference: false` y el despliegue depende de un loader propio, por lo que no hay integracion estandar con servidores de inferencia habituales.
- La licencia CC0 1.0 cubre solo las contribuciones originales; los parametros heredados de Qwen/Qwen3.8-27B y los componentes de terceros siguen sujetos a sus licencias originales, que deben revisarse antes de uso comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion comunitaria publicada.
- No se documentan sesgos conocidos, pero al entrenarse sobre datos de habla en ingles y chino es esperable un sesgo hacia esos idiomas y acentos.
- No se especifican requisitos de hardware ni latencias, lo que complica la planificacion de despliegues en tiempo real.

## Enlaces

- Hugging Face: https://huggingface.co/Skywalker0410/SkydiveDuo
- ModelScope: https://www.modelscope.ai/models/Skywalker0410/SkydiveDuo
- Pagina del proyecto: https://skywalker-yqz.github.io/SkydiveDuo/
- Repositorio GitHub: https://github.com/Skywalker-yqz/SkydiveDuo
- Repositorio DuoCodec: https://github.com/Skywalker-yqz/DuoCodec
- Articulo arXiv: https://arxiv.org/abs/2612.27098
- PDF del articulo: https://arxiv.org/pdf/2612.27098
- Muestras de voz: https://skywalker-yqz.github.io/SkydiveDuo/#listen
- Licencia: https://huggingface.co/Skywalker0410/SkydiveDuo/blob/main/LICENSE
