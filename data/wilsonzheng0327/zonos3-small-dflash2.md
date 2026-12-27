# wilsonzheng0327/ZONOS3-Small-dflash2

## Resumen

ZONOS3-Small-dflash2 es un modelo borrador (*draft*) de decodificacion especulativa de 569 millones de parametros, publicado por el usuario wilsonzheng0327, que acelera la generacion de texto codicioso (greedy) del modelo base Zyphra/ZONOS3-Small. No es un modelo autonomo: se sirve junto al modelo objetivo mediante sglang-omni y depende por completo de sus embeddings y su cabeza de texto, de los que no guarda copia.

Su relevancia practica es medible: en una H200, el borrador multiplica por hasta 2,72x el rendimiento de transcripcion ASR con un solo cliente y por hasta 1,71x el de respuestas de chat, con una perdida de precision minima (WER de 1,24-1,27 % frente a 1,22-1,27 %; GSM8K de 85,7 % frente a 85,2 %). El modelo se entreno integramente sobre las salidas codiciosas del propio ZONOS3-Small, con 339.812 peticiones y 110,3 millones de posiciones.

El modelo esta disponible bajo licencia Apache 2.0, en formato safetensors y con un unico idioma declarado (ingles). Su uso esta restringido a texto codicioso: las peticiones de audio, guiado o temperatura mayor que cero se rechazan con HTTP 400.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Borrador DFlash2 con 5 capas de ventana deslizante de estilo Qwen3 y un selector de candidatos |
| Parametros totales | 569.052.928 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el modelo objetivo con el que se sirve usa NVFP4 para el modelo de lenguaje) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repositorio de 2,3 GB) |

## Arquitectura y entrenamiento

El borrador lee las entradas del mixer del modelo objetivo en las capas 3, 24 y 43, ademas de su estado oculto final, y propone 7 tokens por ronda de verificacion a traves de 5 capas de ventana deslizante de estilo Qwen3 y un selector de candidatos. No mantiene copia de los embeddings ni de la cabeza de texto del objetivo, por lo que el servidor reutiliza los del modelo base. La libreria de referencia es sglang-omni, que expone el algoritmo especulativo como DFLASH.

El entrenamiento se hizo desde cero sobre las salidas codiciosas de ZONOS3-Small (checkpoint de la revision 39209811e793187767dc8cd633aee2314c5b44ae, con el modelo de lenguaje NVFP4 que sirve sglang-omni): 339.812 peticiones y 110,3 millones de posiciones, compuestas por transcripciones de LibriSpeech (CC BY 4.0) y respuestas a 207.565 prompts de UltraChat (MIT). El proceso consto de 6 epocas como borrador DFlash sobre las transcripciones de LibriSpeech y los primeros 100.000 prompts de UltraChat, 3 epocas adicionales sobre todos los datos y 2 epocas finales sobre todos los datos como DFlash2 con el selector, todo sobre una H200. Los prompts y clips de evaluacion quedaron fuera del entrenamiento.

## Capacidades

- Prediccion especulativa de hasta 7 tokens por ronda para la generacion de texto codiciosa del modelo objetivo ZONOS3-Small.
- Aceleracion de transcripcion ASR cuando el objetivo genera transcripciones en modo greedy.
- Aceleracion de respuestas de chat generadas en modo greedy.
- Reutilizacion de los embeddings y la cabeza de texto del modelo objetivo.
- Compatibilidad con el algoritmo DFLASH de sglang-omni.
- No soporta: generacion de voz o audio, guiado, texto con guion, `top_logprobs` ni temperaturas de texto mayores que cero (las peticiones de este tipo devuelven HTTP 400).
- No acelera la generacion de voz del modelo objetivo.
- Soporte multilingue: no disponible (solo ingles declarado).

## Casos de uso

- Transcripcion ASR en produccion: sirve transcripciones codiciosas con una aceleracion de hasta 2,72x a un solo cliente (356 frente a ~130 tokens/s) y hasta 2,00x con 8 clientes, manteniendo un WER de 1,24-1,27 % frente al 1,22-1,27 % sin borrador. Adecuado para pipelines de subtitulado o dictado donde la precision no puede degradarse.
- Atencion al cliente automatizada en modo greedy: con 12 peticiones concurrentes alcanza 1.105 tokens/s con 16 clientes (1,24x), lo que ayuda a sostener conversaciones multi-turno en picos de carga. Requiere separar el servidor de voz.
- Generacion de texto de alto rendimiento con el objetivo: para cargas de chat puro, el borrador ofrece 254 tokens/s con un cliente (1,71x) y 842 tokens/s con 8 clientes (1,36x), util en backends de API con SLA de latencia.
- Evaluacion matematica y razonamiento: mantiene 85,7 % en GSM8K frente al 85,2 % sin borrador, por lo que es apto para servir tareas de razonamiento en modo greedy sin sacrificar calidad medible.
- Investigacion sobre decodificacion especulativa: el repositorio documenta aceptacion simulada de 2,81 tokens por ronda en chat y 6,27 en ASR, lo que lo convierte en un punto de partida para estudiar el compromiso entre velocidad y aceptacion en modelos de audio-texto.
- Servicio dual con y sin borrador: la model card recomienda servir la voz desde un servidor independiente sin borrador y el texto desde el servidor con borrador, lo que permite desplegar un cluster mixto donde cada tipo de peticion recibe el mejor tratamiento.
- Pruebas de regresion de calidad: las diferencias entre respuestas con y sin borrador (84 de 100 respuestas greedy de chat cambian con un cliente) permiten construir suites de comparacion para detectar desviaciones introducidas por la decodificacion especulativa.

## Benchmarks y rendimiento

Rendimiento medido en una H200, con clientes en bucle cerrado tras un calentamiento, `max_tokens` 512 y media de una ejecucion en cada una de dos GPU. Cada celda indica tokens por segundo con borrador y, entre parentesis, la aceleracion frente al servidor sin borrador.

| Carga | Ajuste del borrador | 1 cliente | 4 | 8 | 16 |
|---|---|---|---|---|---|
| Chat | 4 peticiones (por defecto) | 254 (1,71x) | 605 (1,50x) | 612 (0,99x) | 616 (0,69x) |
| Chat | 12 peticiones | 254 (1,70x) | 610 (1,51x) | 842 (1,36x) | 1105 (1,24x) |
| ASR | 4 peticiones (por defecto) | 353 (2,70x) | 663 (2,11x) | 714 (1,59x) | 713 (1,17x) |
| ASR | 12 peticiones | 356 (2,72x) | 673 (2,14x) | 899 (2,00x) | 1134 (1,85x) |

Metricas de calidad:

| Metrica | Con borrador | Sin borrador |
|---|---|---|
| WER en 200 clips de LibriSpeech | 1,24-1,27 % | 1,22-1,27 % |
| GSM8K (1.319 preguntas de test) | 85,7 % | 85,2 % |

- Aceptacion simulada sin conexion: 2,81 tokens por ronda de verificacion en 300 prompts de chat; 6,27 en 300 clips de LibriSpeech.
- No hay comparativas con otros modelos borrador publicadas en la informacion disponible.

## Requisitos de hardware

- El repositorio ocupa 2,3 GB y los pesos suman 569 millones de parametros; la VRAM estimada para el borrador a 16 bits ronda los 1,1 GB, aunque no se publica un dato oficial de VRAM.
- Toda la medicion publicada se realizo sobre una NVIDIA H200; no se han publicado datos para A100, H100, RTX 4090 u otras GPU consumer.
- Por defecto el servidor con borrador ejecuta como maximo 4 peticiones simultaneas en una H200; en una H200 dedicada se recomienda anadir `--tts_engine.gpu_memory_fraction 0.91 --tts_engine.engine.max_running_requests 12`.
- El borrador no es utilizable sin el modelo objetivo Zyphra/ZONOS3-Small desplegado, por lo que el requisito real de memoria incluye al objetivo.
- Opciones de despliegue: sglang-omni con el algoritmo DFLASH; no hay instrucciones publicadas para vLLM, llama.cpp, Ollama ni TGI.
- Con el ajuste por defecto de 4 peticiones, el chat queda por debajo del servidor sin borrador con 16 clientes (0,69x); es necesario subir a 12 peticiones para superar al servidor base.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Funcion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ZONOS3-Small-dflash2 | 569M | no disponible | Borrador especulativo greedy para ZONOS3-Small | apache-2.0 | Hugging Face (52 descargas) |
| Zyphra/ZONOS3-Small | no disponible en la informacion | no disponible | Modelo objetivo (texto y voz) | no disponible | Hugging Face |
| Otros borradores DFlash2 | no disponible | no disponible | Decodificacion especulativa | no disponible | no disponible |

No se han identificado en la informacion disponible alternativas publicadas que ocupen exactamente la misma funcion; el unico punto de comparacion claro es el modelo base ZONOS3-Small, sobre el que el borrador se apoya.

## Limitaciones y advertencias

- Solo sirve generacion de texto codicioso: rechaza con HTTP 400 las peticiones de voz, sonido, guiado, texto con guion, `top_logprobs` y temperatura de texto mayor que cero.
- No acelera la generacion de voz del modelo objetivo; la voz debe servirse desde un servidor separado sin borrador.
- Las respuestas no son identicas a las del servidor sin borrador: con un cliente cambian 84 de 100 respuestas greedy de chat. Ademas, sin borrador, 85 de 100 respuestas cambian ya al pasar de 1 a 4 clientes, lo que indica variabilidad del propio modelo objetivo.
- Con la configuracion por defecto (4 peticiones concurrentes), el rendimiento en chat cae por debajo del servidor sin borrador a partir de 8 clientes (0,99x) y especialmente a 16 (0,69x).
- El entrenamiento se hizo sobre un checkpoint concreto (revision 39209811e793187767dc8cd633aee2314c5b44ae) con el modelo de lenguaje NVFP4; no hay garantia de ganancia con revisiones o cuantizaciones distintas del objetivo.
- Los datos de evaluacion proceden unicamente de LibriSpeech y UltraChat, ambos en ingles; el borrador solo declara soporte de ingles y su comportamiento en otros idiomas no esta documentado.
- El modelo tiene 52 descargas y 0 likes, sin senales de adopcion ni de mantenimiento posterior.
- Riesgo de alucinacion y sesgos: no disponible en la informacion proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wilsonzheng0327/ZONOS3-Small-dflash2
- Modelo base: https://huggingface.co/Zyphra/ZONOS3-Small
- Dataset LibriSpeech: https://huggingface.co/datasets/openslr/librispeech_asr
- Dataset UltraChat: https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k
- Libreria sglang-omni: no disponible
