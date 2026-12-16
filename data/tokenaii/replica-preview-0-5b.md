# tokenaii/Replica-Preview-0.5B

## Resumen

Replica Preview 0.5B es un modelo de texto a voz (TTS) multilingue desarrollado por TokenAI, disenado para sintesis de voz expresiva con clonacion de voz zero-shot. El modelo combina un modelo de lenguaje autorregresivo de tokens de habla (T3, ~520M parametros) con un vocoder basado en flow-matching (S3Gen), lo que permite generar audio de alta calidad a 24 kHz a partir de una referencia de audio de 6-10 segundos.

Con 535.989.248 parametros totales y soporte para 17 idiomas (incluyendo espanol, ingles, arabe, chino, japones, entre otros), el modelo se posiciona como una alternativa ligera y de licencia MIT para aplicaciones de sintesis de voz que requieren clonacion de voz y control expresivo mediante parametros de muestreo como `exaggeration` y `cfg_weight`. Su contexto de texto maximo de 2.048 tokens permite sintetizar fragmentos de texto relativamente largos en una sola pasada.

El modelo es relevante ahora porque combina clonacion de voz zero-shot, control expresivo y multilingue en un paquete de ~0.5B parametros que cabe en GPUs de consumo, con una licencia permisiva (MIT) que facilita su adopcion en productos comerciales. Sin embargo, el repositorio de Hugging Face indica que los pesos estan siendo empaquetados para su publicacion, por lo que la disponibilidad inmediata de los mismos puede requerir consultar la pagina oficial del proyecto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | T3 multilingual (~520M) speech-token LM + S3Gen vocoder (flow-matching) |
| Parametros totales | 535.989.248 (~0.5B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens de texto |
| Tipos de cuantizacion | No disponible (solo se reporta inferencia en bf16) |
| Idiomas soportados | 17: arabe, aleman, ingles, espanol, frances, hindi, italiano, japones, coreano, malayo, neerlandes, noruego, polaco, portugues, ruso, turco, chino |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria chatterbox) |
| Vocabulario de tokens de habla | 8.194 tokens |
| Dimension de embedding de hablante | 256 dimensiones |
| Frecuencia de muestreo | 24 kHz (mono, PCM16 WAV) |
| Condicionamiento de referencia | ~6-10 segundos de audio limpio, claro y de un solo hablante |
| Controles de muestreo | temperature, top_p, min_p, repetition_penalty, cfg_weight, exaggeration |
| Valores por defecto de expresion | exaggeration = 0.5, cfg_weight = 0.5 |
| Expresion dramatica | exaggeration ~0.7 (o superior), cfg_weight ~0.3 |

## Arquitectura y entrenamiento

Replica Preview 0.5B utiliza una arquitectura hibrida compuesta por dos modulos principales: un modelo de lenguaje autorregresivo de tokens de habla denominado T3 multilingual (~520M parametros) y un vocoder S3Gen basado en flow-matching. El modelo T3 genera secuencias de tokens de habla a partir de texto y condicionamiento de hablante (embedding de 256 dimensiones), mientras que el vocoder S3Gen convierte esos tokens en forma de onda de audio a 24 kHz. El vocabulario de tokens de habla es de 8.194 tokens.

El modelo soporta clonacion de voz zero-shot mediante condicionamiento con una grabacion de referencia de aproximadamente 6-10 segundos de audio limpio y de un solo hablante, sin necesidad de una lista fija de speaker-IDs. La generacion se controla mediante parametros de muestreo (temperature, top_p, min_p, repetition_penalty) y parametros de expresion (cfg_weight y exaggeration) que permiten ajustar la entrega de la voz, desde un estilo neutro (0.5/0.5) hasta una entrega dramatica (~0.7/0.3).

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card no detalla innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Sintesis de voz multilingue en 17 idiomas con condicionamiento por language-ID.
- Clonacion de voz zero-shot a partir de una grabacion de referencia de 6-10 segundos de audio limpio y de un solo hablante, sin lista fija de speaker-IDs.
- Control expresivo de la entrega mediante los parametros `exaggeration` y `cfg_weight` (valores por defecto 0.5/0.5; entrega dramatica ~0.7/0.3).
- Control de muestreo mediante temperature, top_p, min_p y repetition_penalty.
- Contexto de texto largo de hasta 2.048 tokens para sintetizar fragmentos extensos en una sola pasada.
- Generacion de audio a 24 kHz en formato mono PCM16 WAV.
- No se menciona soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio de entrada (mas alla de la referencia de voz) ni modo thinking.

## Casos de uso

- Audiolibros y narracion automatizada: el modelo puede sintetizar fragmentos de hasta 2.048 tokens de texto en una sola pasada, con control expresivo mediante `exaggeration` y `cfg_weight` para ajustar la entonacion narrativa. La clonacion zero-shot permite mantener una voz consistente a lo largo de un capitulo usando una referencia de 6-10 segundos.
- Atencion al cliente con voz personalizada: integrado en un pipeline de IVR o asistente virtual, el modelo permite generar respuestas habladas con la voz de la marca clonada a partir de una grabacion de referencia, en cualquiera de los 17 idiomas soportados, con una RTF media de 0.463 (~2.22x tiempo real) en una RTX PRO 6000 Blackwell.
- Doblaje y localizacion de contenido: al soportar 17 idiomas con condicionamiento por language-ID y clonacion de voz, el modelo puede generar versiones dobladas de un mismo contenido manteniendo la voz del hablante original en espanol, ingles, frances, aleman, etc.
- Generacion de voces para videojuegos y animacion: el control expresivo (`exaggeration` ~0.7, `cfg_weight` ~0.3 para entrega dramatica) permite generar lineas de dialogo con distintos niveles de expresividad sin necesidad de un actor de voz para cada variacion.
- Accesibilidad y lectura de textos: el modelo puede convertir articulos, correos o documentos en audio para usuarios con discapacidad visual, con la ventaja de una licencia MIT que permite su integracion en aplicaciones comerciales sin restricciones.
- Prototipado rapido de productos de voz: con ~0.5B parametros y un pico de VRAM de 3.809 GB en bf16, el modelo cabe en GPUs de consumo (por ejemplo, RTX 4090) y permite iterar rapidamente en el diseno de experiencias de voz antes de pasar a modelos mayores.
- Generacion de contenido para redes sociales y podcasts: la clonacion zero-shot permite crear narraciones con una voz concreta a partir de una muestra corta, util para creadores que quieren generar audio sin grabar cada pieza.

## Benchmarks y rendimiento

La model card reporta un benchmark de inferencia en ingles y de integridad de salida (2026-11-13, 8 prompts fijos en ingles, con semilla, peticion unica, NVIDIA RTX PRO 6000 Blackwell Server Edition):

| Metrica | Resultado |
|---|---:|
| Prompts en ingles | 8 |
| Audio total generado | 57.96 s |
| Tiempo total de generacion | 26.65 s |
| Tiempo medio de generacion | 3.331 s (mediana 3.205 s, P95 5.028 s) |
| RTF medio | 0.463 |
| Throughput aproximado | ~2.22x tiempo real |
| Tiempo de carga del modelo | 9.280 s |
| Formato de salida | 24 kHz mono PCM16 WAV |
| Memoria GPU pico asignada | 3.809 GB (3.548 GiB) |
| Memoria GPU pico reservada | 4.100 GB |
| Muestras no finitas (NaN/Inf) | 0 |
| Muestras recortadas (clipping) | 0 |

Las comprobaciones de integridad de salida pasaron 8/8: generacion de WAV, frecuencia de muestreo, formato mono, muestras finitas, sin clipping duro, sin archivos vacios y sin excepciones en tiempo de ejecucion. Se ejecuto una generacion de calentamiento antes de las muestras cronometradas.

Tambien se reporta entropia cruzada con teacher-forcing (no es MOS, WER, CER ni puntuaciones de naturalidad humana):

| Conjunto de evaluacion | Text CE | Speech CE |
|---|---:|---:|
| Ingles | 1.907 | 3.835 |
| Arabe combinado | 1.744 | 4.278 |
| Solo egipcio | 1.717 | 4.051 |

Estos resultados establecen que el modelo carga, sintetiza los prompts en ingles probados y produce audio valido a 24 kHz mono a la velocidad medida sin fallos numericos ni clipping. No establecen una puntuacion de calidad humana, fidelidad de transcripcion ni capacidad de produccion bajo concurrencia.

## Requisitos de hardware

- VRAM estimada para inferencia: 3.809 GB asignados (4.100 GB reservados) en bf16 con CUDA, medido en una NVIDIA RTX PRO 6000 Blackwell Server Edition con una sola peticion.
- GPU recomendadas: NVIDIA RTX PRO 6000 Blackwell (medida); por el perfil de memoria (~4 GB), deberia caber en GPUs de consumo como RTX 4090, RTX 3090 o superiores, aunque no se han publicado mediciones en esas GPUs.
- Cabe en GPU de consumo: si, segun el pico de memoria de ~4 GB en bf16; no se han medido configuraciones de baja VRAM ni cuantizaciones.
- Opciones de despliegue: la libreria indicada es `chatterbox`; no se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: tiempo medio de generacion 3.331 s (mediana 3.205 s, P95 5.028 s), RTF medio 0.463 (~2.22x tiempo real), tiempo de carga del modelo 9.280 s. No se han medido inferencia en CPU, batch, concurrencia (1/2/4/8 peticiones) ni comportamiento con poca VRAM.

## Comparativa con modelos similares

No se han publicado comparativas con modelos similares en la informacion disponible. La model card no incluye tablas comparativas frente a otros sistemas TTS (como XTTS, Bark, Tortoise, F5-TTS o similares), por lo que no es posible establecer una comparacion cuantitativa rigurosa con alternativas de la misma categoria.

## Limitaciones y advertencias

- La cobertura de benchmarks es solo en ingles (8 prompts fijos); la inferencia en arabe y entre idiomas no se mide en el informe.
- No hay puntuacion MOS ni de naturalidad humana; la escucha nativa sigue pendiente.
- No se ha medido WER/CER con ASR; la entropia cruzada con teacher-forcing no es una puntuacion de inteligibilidad.
- La similitud de la clonacion de voz no esta certificada en esta ejecucion (el proxy de voice-encoder no estaba disponible); no se hace ninguna afirmacion de verificacion de hablante.
- No se han medido la continuidad en formato largo (>10 s), la concurrencia (1/2/4/8 peticiones), la inferencia por lotes, la inferencia en CPU ni el comportamiento con poca VRAM.
- La entropia cruzada con teacher-forcing en ingles es practicamente plana (1.905 -> 1.907); no debe interpretarse como una mejora en ingles.
- La calidad de la clonacion depende de la limpieza de la referencia y de que sea de un solo hablante (la model card se corta en este punto, pero la recomendacion es usar audio limpio de 6-10 s).
- Los pesos del repositorio estan siendo empaquetados para su publicacion; hasta que se publiquen en Hugging Face, el acceso puede requerir consultar la pagina oficial del modelo.
- No se dispone de informacion sobre sesgos conocidos, riesgo de alucinacion en TTS (por ejemplo, artefactos o pronunciacion incorrecta) ni restricciones de licencia para uso comercial mas alla de la licencia MIT.
- La model card advierte explicitamente que los resultados no establecen capacidad de produccion bajo concurrencia.

## Enlaces

- Hugging Face: https://huggingface.co/tokenaii/Replica-Preview-0.5B
- Pagina oficial del modelo: https://tokenai.llc/projects/models/replica-preview-0.5b
- Pagina de la familia Replica Preview: https://tokenai.llc/projects/replica-preview
