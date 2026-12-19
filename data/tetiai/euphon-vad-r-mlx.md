# tetiai/euphon-vad-r-mlx

## Resumen
Euphon VAD-R para MLX es la portabilidad a Apple silicon del detector de actividad de voz (VAD) Euphon VAD-R 1.1.1 de TetiAI S.r.l. (Milan). Se trata de un modelo de 6.519.132 parametros orientado a la deteccion de turnos de palabra en agentes de voz: cada 20 ms de audio clasifica si el usuario esta hablando, si ha terminado su turno, si la voz sobre el agente es una interrupcion real (barge-in) y donde encajaria una reaccion breve (backchannel). Resuelve un problema especifico de los sistemas conversacionales en tiempo real: decidir cuando callar el asistente, cuando responder y cuando permitir que el usuario interrumpa sin falsos positivos.

La version MLX mantiene los mismos pesos y practicamente las mismas salidas que el modelo original en fp32: las probabilidades se desvian menos de 0,000002 y en una conversacion de dos hablantes de 18 s los eventos coinciden en instante y tipo. El modelo consume unos 4 ms de computo por cada 20 ms de audio en Apple silicon (macOS 15 en maquina virtual), lo que deja margen amplio para inferencia en tiempo real. Es relevante ahora porque los agentes de voz con streaming necesitan senales de turn-taking de baja latencia que funcionen en portatiles y equipos de escritorio con chip Apple, sin depender de GPU dedicadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 6.519.132 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (procesa audio en tramas de 20 ms, 320 muestras a 16 kHz) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria MLX) |

## Arquitectura y entrenamiento
La informacion disponible no detalla la arquitectura interna del modelo (tipo de red, numero de capas ni atencion). Se sabe que es un modelo de 6.519.132 parametros que opera sobre audio mono a 16 kHz en tramas de 20 ms (320 muestras) y que produce cuatro salidas por trama: `vad`, `eot`, `barge_in` y `backchannel`. La version MLX reutiliza los pesos del modelo base `tetiai/euphon-vad-r` y conserva sus reglas de decision calibradas, de modo que los eventos emitidos son equivalentes a los del modelo original en fp32.

No se dispone de informacion sobre el numero de tokens de audio, la composicion del dataset de entrenamiento, el uso de RLHF/DPO ni innovaciones tecnicas concretas mas alla del propio esquema de clasificacion multi-tarea por trama. Todos esos datos se remiten a la model card del modelo base, que no se ha incluido en la informacion proporcionada.

## Capacidades
- Deteccion de actividad de voz (VAD) por trama de 20 ms.
- Deteccion de fin de turno (end-of-turn) para decidir cuando el asistente debe responder.
- Deteccion de interrupcion real (barge-in) frente a voz de fondo o solapamiento no intencionado.
- Deteccion de backchannel: localizacion de huecos donde encaja una reaccion breve del agente.
- API de streaming: metodo `listener().push()` que acepta chunks de audio de cualquier tamano y emite eventos JSON (`speech_start`, `end_of_turn`, `barge_in`, etc.).
- API por trama: metodo `step()` que devuelve las cuatro probabilidades de cada trama de 320 muestras.
- Soporte multilingue declarado en los metadatos.
- Ejecucion nativa en Apple silicon mediante MLX.

## Casos de uso
- Agentes de voz en tiempo real: el modelo decide en cada trama si el usuario ha terminado de hablar, lo que permite al asistente responder sin esperar silencios artificiales largos y reduce la latencia percibida en conversaciones multi-turno.
- Gestion de barge-in en asistentes: al clasificar si la voz sobre el agente es una interrupcion real, el sistema puede detener la locucion del asistente solo cuando corresponde, evitando cortes por ruido de fondo o por backchannels del usuario.
- Reacciones conversacionales naturales: la salida `backchannel` indica donde encaja una reaccion breve ("si", "entiendo"), lo que hace que el asistente suene mas natural sin interrumpir el turno del usuario.
- Ejecucion local en Mac: con unos 4 ms de computo por cada 20 ms de audio en Apple silicon, el modelo puede correr en portatiles y equipos de escritorio con chip Apple dentro de aplicaciones de dictado, transcripcion o asistencia por voz.
- Integracion en pipelines de transcripcion: la salida `vad` permite segmentar audio antes de pasarlo a un modelo ASR, reduciendo el coste de transcripcion de silencios y ruido.
- Evaluacion y monitorizacion de calidad de llamadas: los eventos de turn-taking generados sobre grabaciones permiten medir solapamientos, interrupciones y tiempos de respuesta en sistemas de atencion al cliente.
- Prototipado de agentes conversacionales en macOS: la API de streaming con chunks de cualquier tamano facilita integrar el modelo en demos y pruebas de concepto sin infraestructura de GPU.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La unica cifra de rendimiento proporcionada es de latencia: aproximadamente 4 ms de computo por cada 20 ms de audio en Apple silicon (macOS 15 en maquina virtual), con una desviacion maxima de 0,000002 en probabilidades respecto al modelo original en fp32 y coincidencia exacta de eventos en una conversacion de dos hablantes de 18 s.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explicita; con 6.519.132 parametros, el modelo es muy pequeno y cabe con holgura en memoria unificada de cualquier chip Apple.
- GPU recomendadas: Apple silicon (M1, M2, M3, M4 y posteriores); el modelo esta pensado para MLX y no se documentan requisitos para GPU NVIDIA.
- Cabe en GPU de consumo: si, en cualquier Mac con chip Apple; no se indica soporte para GPUs de consumo NVIDIA en esta version.
- Opciones de despliegue: MLX (libreria `mlx`), con descarga via `huggingface_hub` y script `euphon_vadr_mlx.py`; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: unos 4 ms por cada 20 ms de audio en Apple silicon, es decir, aproximadamente 5 veces mas rapido que el tiempo real.

## Comparativa con modelos similares
No se dispone de datos de modelos comparables en la informacion proporcionada. Como referencia estructural, el modelo base `tetiai/euphon-vad-r` comparte pesos y salidas con esta version MLX, pero no se han incluido sus especificaciones detalladas ni las de otros detectores de actividad de voz o de turn-taking.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Euphon VAD-R para MLX | 6.519.132 | no disponible | Apache 2.0 | Hugging Face (MLX) |
| Euphon VAD-R (base) | no disponible | no disponible | Apache 2.0 | Hugging Face |
| Otros VAD/turn-taking | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Sesgos conocidos: no se documentan en la informacion disponible; deben consultarse en la model card del modelo base.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero si existe riesgo de falsos positivos y falsos negativos en las cuatro clasificaciones por trama; las reglas de decision calibradas del modelo original se conservan en esta version.
- Limitaciones de contexto o idioma: el soporte multilingue esta declarado, pero no se detallan los idiomas concretos ni su rendimiento por idioma.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y cumplimiento de las condiciones de la licencia; se recomienda citar el informe tecnico indicado por el autor.
- Caveats para produccion: la version MLX solo se ha validado en Apple silicon (macOS 15 en maquina virtual); no hay datos de rendimiento en otras plataformas. El repositorio muestra 0 descargas y 0 likes en el momento de la consulta, y el tamano del repo aparece como 0.0 GB en los metadatos, por lo que conviene verificar la integridad de la descarga. La arquitectura interna y los datos de entrenamiento no estan documentados en esta ficha.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/tetiai/euphon-vad-r-mlx
- Modelo base: https://huggingface.co/tetiai/euphon-vad-r
- Informe tecnico (DOI): https://doi.org/10.5281/zenodo.25344354
