# Suraj527/srota-turn

## Resumen

Srota-Turn es un modelo de clasificación de audio especializado en la gestión de turnos de conversación (turn-taking) para agentes de voz. Lo desarrolla el equipo detrás de susrota.com y se distribuye como un ajuste fino del encoder de Qwen3-ASR-0.6B, al que se ha hecho causal y se le ha añadido un transformer de fusión y cabezas de clasificación. Su función es determinar, a partir de dos canales de audio (usuario y agente), cuándo termina el turno de un hablante y si un solapamiento es una interrupción real o un simple backchannel ("mm-hm", "ya", una risa).

El modelo resuelve un problema clásico de los agentes conversacionales: los temporizadores de silencio fijos (500-800 ms) resultan lentos cuando el usuario ha terminado claramente y demasiado rápidos cuando solo está pensando. Srota-Turn sustituye esa heurística por una predicción probabilística cada 80 ms y por hablante, con dos salidas: `eot` (probabilidad de fin de turno) e `int` (probabilidad de interrupción frente a backchannel). Es causal por construcción, de modo que cada salida solo depende del audio hasta ese instante y puede ejecutarse en tiempo real.

Con aproximadamente 200 millones de parámetros, procesa una hora de audio de dos canales en unos dos segundos en una GPU L40S. Se trata de un lanzamiento de investigación, no de un componente en producción, y está pensado para integrarse en pipelines de agentes de voz full-duplex.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder de Qwen3-ASR-0.6B (hacido causal) + transformer de fusion + cabezas de clasificacion |
| Parametros totales | 199.778.562 (~200 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (procesa en trozos causales de 1,04 s sin lookahead) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Srota-Turn parte del encoder de audio de Qwen3-ASR-0.6B (~186 M de parametros), al que se ha convertido en causal: el encoder procesa en trozos de 1,04 s sin mirar hacia delante, y las pruebas verifican que modificar audio futuro no altera las salidas pasadas. Sobre ese encoder se anade un transformer de fusion (~13 M de parametros) y cabezas de clasificacion que emiten, cada 80 ms y por hablante, las probabilidades `eot` e `int`. La entrada son dos canales de audio (usuario y agente, o dos hablantes cualesquiera).

El entrenamiento se realizo sobre mas de 1.300 horas de conversacion real entre dos personas, combinando los conjuntos otoSpeech-full-duplex (280 h, 141 h procesadas, 20 h task-oriented y v2) con datos de Open Yap 1K. Se aplico aumento de datos con banda telefonica, perdida de paquetes y ruido. No se uso audio de benchmark ni voz sintetica TTS. El modelo paso por al menos dos rondas de entrenamiento: la segunda redefinio las etiquetas de interrupcion/backchannel, incorporo datos de Open Yap, negativos no verbales y mas tiempo de entrenamiento, lo que elevo el AUC de interrupcion en TurnBench dev de 0,746 a 0,806.

## Capacidades

- Deteccion de fin de turno (end-of-turn): probabilidad `eot` de que el hablante este terminando su turno frente a una pausa interna.
- Deteccion de interrupcion frente a backchannel: probabilidad `int` de que un solapamiento sea una toma de palabra real frente a un "mm-hm", "right" o una risa.
- Procesamiento causal en tiempo real: salidas cada 80 ms sin lookahead, apto para ejecucion en vivo.
- Entrada de dos canales de audio (usuario y agente, o dos hablantes cualesquiera).
- Robustez ante audio de calidad telefonica: entrenado con aumento de banda telefonica, perdida de paquetes y ruido; conserva buena parte de su precision en llamadas simuladas a 8 kHz.
- Clasificacion de audio por hablante con salidas probabilisticas independientes.
- No soporta tool calling, agentes multi-paso ni generacion de texto; es un modelo de clasificacion, no un LLM generativo.

## Casos de uso

- Agentes de voz full-duplex: el modelo sustituye el temporizador de silencio por una prediccion de fin de turno cada 80 ms, de modo que el agente responde en cuanto el usuario termina y espera cuando solo esta pensando.
- Deteccion de barge-in en atencion al cliente: distingue una interrupcion real (el usuario quiere tomar la palabra) de un backchannel ("ya", "claro"), evitando que el agente se corte por sonidos de asentimiento o tos.
- Turnos en sistemas de transcripcion y diarizacion en vivo: las salidas `eot` e `int` por hablante permiten segmentar conversaciones de dos personas con marcas de cambio de turno y solapamientos.
- Telefonia y centros de llamadas: al entrenarse con aumento de banda telefonica y perdida de paquetes, mantiene precision en llamadas simuladas a 8 kHz, adecuado para lineas telefonicas reales.
- Moderacion de reuniones y notas automaticas: detectar quien tiene la palabra y cuando cede el turno facilita la generacion de actas y la atribucion de intervenciones en conversaciones de dos hablantes.
- Investigacion en interaccion conversacional: sirve como componente base para estudiar turn-taking, backchannels e interrupciones con un modelo causal y reproducible sobre TurnBench v2.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) en TurnBench v2 dev, con el scorer oficial, AUC a +200 ms:

| Conjunto / tarea | Baseline de actividad de voz | Pilot | Srota-Turn |
|---|---:|---:|---:|
| TurnBench v2 dev, fin de turno | 0,648 | 0,864 | 0,866 |
| TurnBench v2 dev, interrupcion vs backchannel | 0,712 | 0,746 | 0,806 |
| Hablantes reservados (17 conversaciones, 6,7 h), fin de turno | 0,575 | 0,810 | 0,825 |

El autor indica que la entrada en el split de test esta enviada y que la puntuacion se anadira cuando los mantenedores la publiquen. La mejora en interrupcion sobre conjuntos propios reservados es pequena y no estadisticamente significativa. En llamadas simuladas a 8 kHz el modelo conserva 0,79 / 0,79 de AUC.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con ~200 M de parametros en safetensors (repo de 0,8 GB), la inferencia en fp32 requiere del orden de 1 GB y en fp16 la mitad, mas overhead de activaciones.
- GPU recomendadas: el autor cita una L40S para procesar una hora de audio de dos canales en unos dos segundos; cualquier GPU con suficiente VRAM para el encoder deberia servir.
- GPU de consumo: por tamano, cabe en GPUs de consumo modernas (por ejemplo, RTX 4090 o superiores), aunque no se han publicado requisitos oficiales.
- Opciones de despliegue: no se han documentado integraciones con vLLM, llama.cpp, Ollama o TGI; al ser un modelo de clasificacion de audio, el despliegue habitual seria via transformers con el pipeline de audio-classification.
- Latencia y throughput: ~2 s por hora de audio de dos canales en una L40S; salidas cada 80 ms, apto para tiempo real.

## Comparativa con modelos similares

No se dispone de datos de comparacion con otros modelos de turn-taking en la informacion proporcionada. Como referencia de categoria, el baseline de actividad de voz (VAD) obtiene 0,648 de AUC en fin de turno y 0,712 en interrupcion en TurnBench v2 dev, frente a 0,866 y 0,806 de Srota-Turn. No hay datos publicados de alternativas comparables en la informacion disponible.

## Limitaciones y advertencias

- Solo soporta ingles; no se ha validado en otros idiomas.
- Es un lanzamiento de investigacion: no esta en produccion ni se ha probado en un producto real.
- La mejora en deteccion de interrupcion sobre conjuntos propios reservados es pequena y no estadisticamente significativa; el salto en TurnBench dev puede no generalizar.
- La simulacion de llamadas a 8 kHz usa el mismo tipo de procesamiento que el aumento de entrenamiento, por lo que las lineas telefonicas reales pueden ser mas dificiles.
- Riesgo de alucinacion no aplica como tal (es clasificador), pero si de falsos positivos/negativos en la prediccion de turno e interrupcion.
- Sesgos conocidos: no documentados en la informacion disponible; al entrenarse con conversaciones reales, puede heredar sesgos de los hablantes y dominios de los datasets.
- Restricciones de licencia: Apache-2.0 permite uso comercial; los datos de entrenamiento se eligieron por licencias compatibles (otoSpeech CC BY 4.0, Open Yap bajo su acuerdo de uso).
- Requiere entrada de dos canales sincronizados; no funciona con audio mono de un solo hablante.
- No se han publicado requisitos de hardware oficiales ni opciones de cuantizacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Suraj527/srota-turn
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-0.6B
- Benchmark TurnBench v2: https://github.com/SesameAILabs/turnbench
- Datos otoSpeech: https://huggingface.co/otoearth
- Proyecto: https://www.susrota.com/
- Modelo hermano (Srota, Hinglish ASR): https://huggingface.co/moorlee/qwen3-asr-0.6b-hinglish
- Paper (referencia arXiv en tags): arxiv:2601.21337
