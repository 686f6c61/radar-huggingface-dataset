# Prakani-Harness/voice-action-indic

## Resumen

voice-action-indic es un modelo de voz a accion (voice-to-action) desarrollado por Prakani-Harness para convertir habla en comandos estructurados sobre un catalogo de entidades proporcionado en tiempo de ejecucion (por ejemplo, un menu de restaurante). El modelo esta orientado a tamil, kannada, hindi e ingles indio, incluyendo habla con mezcla de codigos, y produce como salida JSON en ingles con acciones como anadir, fijar cantidad, eliminar, vaciar, abrir carrito o finalizar compra.

A diferencia de un modelo de lenguaje generativo, se trata de un lector ligero de 19,6 millones de parametros entrenado sobre las representaciones del torre de audio de Google EmbeddingGemma 2, que permanece congelado y no se distribuye en el repositorio. El unico artefacto entrenado es `models/reader/best.pt`; el backbone se descarga aparte desde `google/embeddinggemma-2` mediante el script `fetch_backbone.sh`, previa aceptacion de sus terminos.

Su relevancia actual radica en el enfoque de bajo coste computacional para interfaces de voz en lenguas indias: en lugar de un LLM grande con tool calling, emplea un cabezal pequeno sobre embeddings de audio preentrenados, lo que permite ejecucion local en Apple Silicon con macOS 14 o superior. El rendimiento reportado es de 89,0 % de coincidencia exacta en restaurantes no vistos y en torno al 90 % de extremo a extremo con deteccion de actividad de voz, aunque exclusivamente sobre habla sintetica generada por TTS.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Lector (reader) sobre embeddings del torre de audio de EmbeddingGemma 2 congelado |
| Parametros totales | 19,6 M (solo el lector entrenado; el backbone no esta incluido) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Tamil, kannada, hindi e ingles indio (incluye habla con mezcla de codigos) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`best.pt`) y configuracion JSON (`reader.json`) |

## Arquitectura y entrenamiento

El sistema se compone de dos piezas: un backbone congelado, el torre de audio de Google EmbeddingGemma 2, que extrae caracteristicas acusticas, y un lector entrenado de 19,6 M de parametros que mapea esas caracteristicas a acciones estructuradas sobre una lista de entidades suministrada en tiempo de ejecucion. Las entidades del menu se embeben una vez en la primera ejecucion sobre un menu nuevo y se cachean, lo que sugiere un mecanismo de comparacion o atencion contra representaciones de texto de los nombres del catalogo.

No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card indica que el entrenamiento se realizo unicamente con habla sintetica generada por TTS y que aun no existen grabaciones reales. El pipeline de inferencia incluye deteccion de actividad de voz (VAD); una pausa superior a 0,8 s se interpreta como fin de enunciado.

## Capacidades

- Conversion de habla a acciones estructuradas en JSON en ingles: anadir, fijar cantidad, eliminar, vaciar, abrir carrito y finalizar compra.
- Resolucion de entidades contra un catalogo proporcionado en tiempo de ejecucion (por ejemplo, un menu de diez elementos de ejemplo).
- Soporte de tamil, kannada, hindi e ingles indio, incluido el habla con mezcla de codigos.
- Deteccion de actividad de voz integrada para segmentar enunciados.
- Modos de ejecucion por fichero WAV, microfono en vivo e interfaz de kiosco en `http://localhost:8000`.
- No se documentan capacidades de generacion de texto libre, razonamiento general, codigo, matematicas, vision, tool calling generico, agentes ni modo de razonamiento extendido.

## Casos de uso

- Pedidos por voz en restaurantes de comida india: el modelo recibe el menu del establecimiento como JSON y transcribe la peticion hablada del cliente en acciones concretas (anadir un plato, cambiar la cantidad) que el sistema de punto de venta puede aplicar directamente.
- Kioscos de autoservicio en aeropuertos o estaciones: el modo `ui` levanta una pagina de kiosco en localhost que se integra con pantallas tactiles y microfono, adecuado porque el lector es ligero y puede ejecutarse en hardware de borde.
- Atencion al cliente multilingue en comercio electronico: al soportar tamil, kannada, hindi e ingles indio con mezcla de codigos, permite a usuarios que alternan lenguas dictar acciones sobre el carrito sin cambiar de interfaz.
- Automatizacion de cocina o logistica con listas de tareas: el catalogo de entidades puede ser una lista de ingredientes o de referencias de pedido, y las acciones de anadir o eliminar se traducen en actualizaciones de inventario.
- Prototipado de interfaces de voz para lenguas indias: al no requerir un LLM grande ni GPU dedicada, un equipo puede validar flujos de voz a accion en un Mac con Apple Silicon antes de invertir en infraestructura.
- Investigacion en comprension de habla con mezcla de codigos: el modelo sirve como linea base reproducible para experimentos de mapeo directo de audio a estructura, con un backbone congelado y un cabezal pequeno facil de reentrenar.
- Asistentes de pedidos telefonicos: combinado con un sistema de telefonia que entregue WAV por enunciado, el modelo puede procesar pedidos grabados y devolver JSON para su validacion posterior.

## Benchmarks y rendimiento

| Metrica | Resultado | Condiciones |
|---|---|---|
| Coincidencia exacta (exact match) | 89,0 % | Restaurantes no vistos en el conjunto de evaluacion |
| Rendimiento extremo a extremo con VAD | ~90 % | Incluye segmentacion por deteccion de actividad de voz |
| Tipo de datos de evaluacion | Solo habla sintetica TTS | Sin grabaciones reales |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el lector de 19,6 M de parametros es minimo, pero el backbone de audio de EmbeddingGemma 2, descargado aparte, condiciona el consumo real.
- Entorno objetivo declarado: Apple Silicon con macOS 14 o superior y Python 3.10 o superior.
- GPU recomendadas: no se especifican; por el tamano del lector, cabe previsiblemente en cualquier GPU consumer, aunque el requisito efectivo depende del backbone congelado.
- Cabe en GPU consumer: si, segun el diseno del lector; el backbone debe evaluarse por separado.
- Opciones de despliegue: scripts propios (`setup.sh`, `fetch_backbone.sh`, `run.sh`) con modos WAV, microfono y UI de kiosco; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| voice-action-indic | 19,6 M (lector) + backbone congelado | no disponible | Audio a accion estructurada sobre catalogo | Apache 2.0 | Hugging Face, backbone aparte |
| Google EmbeddingGemma 2 | no disponible | no disponible | Embeddings multimodales (texto y audio) | terminos propios en Hugging Face | Hugging Face |
| Alternativas de voz a accion para lenguas indias | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado exclusivamente con habla sintetica TTS; no hay grabaciones reales, por lo que el rendimiento con audio de usuarios reales, ruido ambiental o acentos no validados puede degradarse.
- Puntos debiles declarados: tres o mas cambios en un mismo enunciado, varios articulos en un mismo enunciado y mezcla de elementos del menu con elementos fuera de catalogo.
- Una pausa superior a 0,8 s corta el enunciado, lo que puede fragmentar peticiones largas o con vacilaciones.
- La salida es JSON en ingles: no genera texto libre ni respuestas conversacionales.
- El backbone no se incluye y requiere aceptar los terminos de `google/embeddinggemma-2`; la licencia Apache 2.0 del repositorio no cubre por si sola ese componente externo.
- Riesgo de alucinacion de entidades o acciones no presentes en el catalogo, especialmente con nombres de menu ambiguos o escritos de forma distinta a la del catalogo.
- No se documentan sesgos especificos por lengua, genero o dialecto; la cobertura se limita a tamil, kannada, hindi e ingles indio.
- Sin descargas ni likes en el momento de la consulta y sin datos de benchmarks estandar: madurez de produccion no demostrada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Prakani-Harness/voice-action-indic
- Backbone base: https://huggingface.co/google/embeddinggemma-2
