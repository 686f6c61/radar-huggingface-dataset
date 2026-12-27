# optimainetwork/OptimAI-Music-Edge

## Resumen

OptimAI-Music-Edge es un modelo de generacion de musica instrumental a partir de texto desarrollado por OptimAI, pensado para ejecutarse integramente en el dispositivo del usuario, incluido el navegador. Se distribuye como grafos ONNX (libreria `onnxruntime`) con un peso total de repositorio de 0,1 GB (unos 130 MB con todos sus componentes), y produce audio estereo a 48 kHz con duraciones de 10 segundos a 3 minutos. Forma parte de la familia OptimAI Edge de modelos pequenos para creadores.

La arquitectura combina tres piezas encadenadas: un codificador de texto basado en `google/flan-t5-small` (`text.onnx`, ejecutado en WebAssembly), un modelo de flujo que convierte ruido en representaciones musicales en 16 pasos (`flow.onnx`, WebGPU) y un decodificador de audio derivado de `OpenMOSS-Team/MOSS-Audio-Tokenizer-Nano` ejecutado en etapas con solapamiento. El modelo esta ajustado para responder a descripciones en ingles de estilo, estado de animo, instrumentos y tempo.

Su relevancia actual reside en la inferencia local sin servidor: con WebGPU y onnxruntime-web, un navegador de escritorio (Chrome en Apple M1 Pro) genera 30 segundos de musica en unos 7 segundos y 3 minutos en unos 40, consumiendo entre 535 y 785 MB adicionales de memoria segun la duracion. Es un caso practico de generacion de audio en el borde con licencia permisiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de tres etapas: codificador de texto (flan-t5-small), modelo de flujo de 16 pasos y decodificador de audio (tokenizer MOSS-Audio) |
| Parametros totales | No disponible (repositorio de 0,1 GB; tamano del paquete completo: 130 MB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (entrada: descripcion textual; salida: ventanas de audio de 30 s encadenadas con 10 s de solapamiento) |
| Tipos de cuantizacion | No disponible; los pesos se distribuyen en formato ONNX con datos externos (`flow.onnx.data`, etc.) |
| Idiomas soportados | Ingles (el modelo fue entrenado con descripciones en ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (con archivos de datos externos asociados) |

## Arquitectura y entrenamiento

El modelo se estructura como una cadena de tres grafos ONNX. Primero, `text.onnx` procesa la descripcion en texto sobre WebAssembly y termina su hilo antes de comenzar la sintesis. A continuacion, `flow.onnx` transforma ruido en representaciones musicales en 16 pasos sobre WebGPU. Finalmente, los archivos `decoder-*` convierten esas representaciones en audio, ejecutando las tres ultimas etapas del decodificador en fragmentos cortos y solapados segun el plan de `pieces.json`. Las piezas de mas de 30 segundos se generan encadenando ventanas de 30 s, cada una continuada desde los 10 segundos finales de la anterior.

El modelo deriva por ajuste fino de `google/flan-t5-small` (para la parte de texto) y de `OpenMOSS-Team/MOSS-Audio-Tokenizer-Nano` (para la parte de audio). La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO; esos datos figuran como no disponibles. La semilla es determinista entre Python y navegador salvo redondeos, lo que sugiere un generador reproducible en ambos entornos.

## Capacidades

- Generacion de musica instrumental estereo a 48 kHz a partir de descripciones textuales, con duraciones de 10 segundos a 3 minutos.
- Control de estilo, estado de animo, instrumentacion y tempo mediante lenguaje natural en ingles (por ejemplo, "Warm lo-fi hip hop with a mellow piano and soft drums, 85 bpm").
- Generacion reproducible por semilla: la misma semilla produce la misma pieza en Python y en navegador (salvo redondeos).
- Ejecucion local en navegador con WebGPU y onnxruntime-web, y en Python con onnxruntime.
- Generacion de multiples variantes de una misma idea cambiando la semilla.
- Encadenamiento de ventanas de 30 segundos para piezas largas con continuidad de 10 s.
- No soporta voz cantada, voz hablada, letras ni artistas o canciones existentes conocidas.
- No dispone de tool calling, capacidades de agente ni vision.

## Casos de uso

- Musica de fondo para videos, podcasts y juegos: el modelo genera piezas instrumentales de hasta 3 minutos a 48 kHz sin depender de un servidor, adecuado para editores que necesitan bandas sonoras rapidas y sin derechos de terceros.
- Aplicaciones offline en movil o escritorio: al ejecutarse en el dispositivo (ONNX + WebGPU), permite a apps que no pueden enviar peticiones a la nube ofrecer generacion musical sin conexion.
- Prototipado creativo: generar varias tomas de una misma idea cambiando la semilla para explorar estados de animo antes de encargar una composicion a un compositor o modelo mayor.
- Herramientas web para creadores: integracion en el navegador via onnxruntime-web, con generacion de 30 s en ~7 s y 3 min en ~40 s en un Mac M1 Pro, sin coste de infraestructura de servidor.
- Generacion de pistas para multimedia educativa o presentaciones: descripciones simples en ingles (p. ej., "Slow ambient pads with soft bells") producen pistas instrumental adecuadas para fondos.
- Evaluacion y benchmarking de pipelines de audio en el borde: util como referencia reproducible (semilla determinista) para medir rendimiento de WebGPU, memoria y latencia en distintos dispositivos.
- Creacion de demos interactivas: el ejemplo `example.py` y la API `Music().make(...)` permiten integraciones rapidas en cuadernos o aplicaciones Python ligeras.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Latencia (navegador, Chrome en Apple M1 Pro, archivos ya descargados) | ~7 s para 30 s de musica; ~40 s para 3 min |
| Latencia (Python, CPU del mismo equipo en carga) | 11 a 19 s para 30 s de musica |
| Memoria adicional en Chrome (maximo) | 535-570 MB para 30 s; 745-785 MB para 3 min |
| Tasa de primeras tomas sin defecto detectable por programa | ~96 de 100 (1.024 tomas de 30 s, peticiones fuera de entrenamiento) |
| Voces parásitas detectadas por modelos oyentes | 2,0/100 (MOSS-Music); 1,1/100 (Qwen3-Omni-30B-A3B-Instruct) |
| Ajuste a la peticion frente al modelo profesor | Mejor en 59/100 pares (MOSS-Music) y 69/100 (Qwen3-Omni-30B-A3B-Instruct), 512 peticiones |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Las metricas anteriores provienen de evaluaciones automaticas y modelos de escucha; la model card indica que ningun humano ha juzgado la musica.

## Requisitos de hardware

- VRAM/RAM estimada: el paquete completo ocupa unos 130 MB en disco; en navegador Chrome consume 535-570 MB adicionales para 30 s y 745-785 MB para 3 min (medido en Mac).
- GPU recomendadas: no se especifican modelos concretos; la ejecucion en navegador requiere WebGPU (medido en Apple M1 Pro con Chrome). La ejecucion en Python puede hacerse en CPU (11-19 s para 30 s de audio en CPU en carga).
- Cabe en GPU de consumo: si, dado el tamano reducido (0,1 GB de repositorio); no se enumeran modelos de GPU concretos en la informacion disponible.
- Opciones de despliegue: onnxruntime (Python), onnxruntime-web (navegador, WebGPU y WebAssembly), con los archivos de datos externos pasados como `externalData`.
- Latencia y throughput: ver tabla de benchmarks; 30 s de musica en ~7 s en Chrome/M1 Pro y 11-19 s en CPU Python. No se ha medido en movil ni en otros equipos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/salida | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| OptimAI-Music-Edge | No disponible (130 MB) | Descripcion en ingles; audio hasta 3 min a 48 kHz | Apache-2.0 | Hugging Face (ONNX) | Ejecucion local/navegador, instrumental |
| Modelo profesor citado en la model card | No disponible | No disponible | No disponible | No disponible | Referencia de comparacion en el ajuste a la peticion |
| MOSS-Music | No disponible | No disponible | No disponible | No disponible | Modelo oyente; detecta voces parásitas en 2,0/100 piezas |
| Qwen3-Omni-30B-A3B-Instruct | 30B totales / 3B activos | No disponible | No disponible | No disponible | Modelo oyente; detecta voces parásitas en 1,1/100 piezas |

No se dispone de datos suficientes para una comparativa completa con alternativas de generacion de musica de tamano similar.

## Limitaciones y advertencias

- Solo instrumental: no canta, no tararea ni rapea, y no acepta letras.
- El ritmo puede desfasarse: en ~13 de 100 piezas con bateria dos compases a la vez (4 en el profesor); con tempo indicado baja a ~6, pero uno de los modelos oyentes percibe peor ajuste. La musica de baile y tempos superiores a 145 bpm son los casos mas dificiles.
- Aproximadamente 1 de cada 10 piezas suena apagada (muffled) y las piezas largas tienen mas siseo que las cortas.
- 2-3 piezas de cada 100 tienen un silencio en medio.
- Fue entrenado con descripciones en ingles; las descripciones en otros idiomas deben traducirse primero.
- No conoce artistas ni canciones existentes.
- Evaluacion automatica unicamente: no hay valoracion humana; los modelos oyentes detectan voces parásitas en 2,0/100 (MOSS-Music) y 1,1/100 (Qwen3-Omni-30B-A3B-Instruct).
- No se ha medido el rendimiento en movil ni en otros equipos.
- Licencia Apache-2.0: permite uso comercial, pero deben respetarse las condiciones de la licencia y de los modelos base (`google/flan-t5-small` y `OpenMOSS-Team/MOSS-Audio-Tokenizer-Nano`).

## Enlaces

- Hugging Face: https://huggingface.co/optimainetwork/OptimAI-Music-Edge
- Sitio del autor: https://optimai.studio
- Modelo base de audio: https://huggingface.co/OpenMOSS-Team/MOSS-Audio-Tokenizer-Nano
- Modelo base de texto: https://huggingface.co/google/flan-t5-small
- onnxruntime-web: https://www.npmjs.com/package/onnxruntime-web
