# NoiraDEVIL/NoiraDEVIL-H3-Mixed

## Resumen

NoiraDEVIL-H3-Mixed es una reconstruccion en precision mixta (BF16 + INT8) del modelo MiniMax H3 FL2VA, publicado por el usuario NoiraDEVIL para su uso en ComfyUI. No se trata de un modelo entrenado desde cero ni de un fine-tune con pesos nuevos: cada tensor se copia byte a byte de los ficheros oficiales de Comfy-Org (BF16 o INT8 ConvRot) de MiniMax H3, y se combinan capas segun su sensibilidad a la cuantizacion. Las capas criticas (todas las `attn.out_proj`, todas las `adaln_proj` y todos los lineales de los bloques 0, 1, 48 y 49) permanecen en BF16, mientras que el resto usa los pesos INT8 ConvRot oficiales.

El objetivo declarado es acercarse a la calidad de BF16 con la velocidad propia de INT8 en una GPU de 16 GB de VRAM. El repositorio ocupa 74,6 GB y contiene un unico fichero de pesos de 50,3 GB en formato safetensors, pensado para cargarse en `models/diffusion_models/` de ComfyUI mediante el nodo estandar `UNETLoader`. La tarea del pipeline es text-to-video con generacion de audio asociada, e incluye compatibilidad con los adaptadores pi-H3 de Lakonik para flujos turbo de 2 pasos.

Su relevancia es practica: permite ejecutar un modelo de generacion de video de gran tamano en hardware de consumo (RTX 4070 Ti SUPER de 16 GB) con tiempos de 6-7 minutos por clip de 124 fotogramas a 1376x768, o de menos de 2 minutos en modo turbo, sin necesidad de un segundo fichero de pesos podado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de difusion para text-to-video y audio, base MiniMax H3 FL2VA) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (capas sensibles) + INT8 ConvRot (resto); precision mixta |
| Idiomas soportados | no disponible |
| Licencia | MiniMax H3 Community License Agreement (con Acceptable Use Policy, Exhibit A) |
| Formato de pesos | safetensors (un unico fichero de 50,3 GB) |
| Tamano del repositorio | 74,6 GB |
| Modelo base | MiniMaxAI/MiniMax-H3 |
| Libreria | ComfyUI |
| Pipeline | text-to-video |
| Text encoder | Qwen3-VL-32B (licencia Apache 2.0) |
| Fecha de creacion | 2026-12-06 |
| Fecha de actualizacion | 2026-12-06 |

## Arquitectura y entrenamiento

No hay informacion detallada sobre la arquitectura interna de MiniMax H3 en la documentacion proporcionada. Se sabe que es un modelo de difusion para generacion de video a partir de texto (pipeline `text-to-video`) con generacion de audio asociada, que emplea un text encoder Qwen3-VL-32B (Apache 2.0) y que la variante FL2VA usa un esquema de cuantizacion denominado INT8 ConvRot en los pesos oficiales de Comfy-Org. El modelo incorpora bloques con proyecciones de atencion (`attn.out_proj`) y proyecciones AdaLN (`adaln_proj`), lo que indica un transformer de difusion con modulacion adaptativa por paso de ruido.

No se ha realizado ningun entrenamiento ni fine-tune en esta version: el autor indica explicitamente que ningun peso fue reentrenado y que cada tensor se copia byte a byte de los ficheros oficiales BF16 o INT8 ConvRot. La innovacion tecnica del repositorio es la seleccion de capas a mantener en BF16 (proyecciones de salida de atencion, proyecciones AdaLN y todos los lineales de los bloques 0, 1, 48 y 49) para preservar calidad mientras el resto del modelo opera en INT8. El script `tools/make_mixed_fl2va.py` permite reconstruir el fichero desde los originales.

Ademas, el autor proporciona nodos propios (`NoiraDEVILNodes | Curve Loader` y `Cache V4 Curve`) que convierten las AdaLN al formato de curva requerido por los adaptadores pi-H3 de Lakonik en la primera carga, evitando la necesidad de un segundo fichero de pesos podado. Un fichero podado anterior de 24,3 GB fue retirado del repositorio.

## Capacidades

- Generacion de video a partir de texto (text-to-video) con resolucion de hasta 1376x768 y 124 fotogramas a 24 FPS en las pruebas publicadas.
- Generacion de audio asociada al video (tag `audio-generation`).
- Compatibilidad con flujos de trabajo de ComfyUI mediante el nodo estandar `Load Diffusion Model` (`UNETLoader`).
- Compatibilidad con los adaptadores pi-H3 de Lakonik en su version 1.5, incluyendo el modo turbo de 2 pasos con DWD.
- Soporte de cache de difusion (`Cache V4 Curve`) para acelerar la inferencia.
- Soporte de stacks de LoRA (`H3 Power LoRA Stack`) en los flujos de trabajo publicados.
- Deflicker mediante RAFT en el postprocesado de los flujos de trabajo.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multilingues, dado que es un modelo generativo de video y no un modelo de lenguaje conversacional.

## Casos de uso

- Generacion de clips de video cortos en local: el modelo permite producir clips de 124 fotogramas a 1376x768 y 24 FPS en una RTX 4070 Ti SUPER de 16 GB en 6-7 minutos con el flujo de 50 pasos, lo que lo hace viable para prototipado y creacion de contenido sin depender de servicios en la nube.
- Prototipado rapido de ideas visuales: con el flujo turbo pi-H3 de 2 pasos el tiempo baja a 1,5-2 minutos por clip, adecuado para explorar variaciones de escena o plano antes de renderizar una version de mayor calidad.
- Creacion de video con audio sincronizado: la generacion de audio integrada permite producir piezas con sonido sin un pipeline separado de audio, util para demos, storyboards sonoros y contenido para redes.
- Investigacion sobre cuantizacion de modelos de difusion: el repositorio documenta una metodologia reproducible (script `make_mixed_fl2va.py`) y metricas de similitud (SSIM 0,78 frente a BF16), lo que sirve como referencia para estudiar el impacto de la precision mixta en modelos de video.
- Evaluacion de calidad frente a BF16 en hardware limitado: los datos publicados (SSIM 0,78 frente a BF16, 0,75 para INT8 completo, 0,73 para INT8 podado; nitidez por fotograma dentro del 1 % de BF16 en escenas de accion rapida) permiten comparar compensaciones calidad/velocidad en un entorno de 16 GB.
- Integracion en flujos de ComfyUI existentes: al cargarse con el nodo estandar `UNETLoader` y usar los nodos de NoiraDEVIL, se puede insertar en grafos de ComfyUI ya montados para generacion de video, incluyendo stacks de LoRA y cache.
- Generacion de planos tranquilos con el modo turbo: el autor indica que la version de 2 pasos pi-H3 es la mas rapida y adecuada para planos calmados, util para secuencias de establishing shot o fondos animados.

## Benchmarks y rendimiento

Los datos publicados por el autor se midieron en una RTX 4070 Ti SUPER de 16 GB con 32 GB de RAM, a 1376x768, 124 fotogramas, 24 FPS, con audio y deflicker RAFT. Los tiempos son de extremo a extremo.

| Configuracion | Pasos | Tiempo |
|---|---:|---:|
| BF16 original, mismo grafo y cache | 50 | ~9 min 15 s |
| NoiraDEVIL Mixed + Cache V4 Curve | 50 | 6 min 04 s a 7 min 16 s |
| NoiraDEVIL Mixed (Curve Loader) + pi-H3 1.5 | 2 | 1 min 30 s a 1 min 58 s |

Metricas de calidad frente al render BF16:

| Metrica | Valor |
|---|---|
| SSIM del modelo mixto frente a BF16 (escena de azotea) | 0,78 |
| SSIM del fichero INT8 completo frente a BF16 | 0,75 |
| SSIM del fichero INT8 podado frente a BF16 | 0,73 |
| Nitidez por fotograma en escena de accion rapida | dentro del 1 % de BF16 |

El autor advierte que el modelo mixto no es bit-identico a BF16: con la misma semilla y prompt produce una toma relacionada de la misma escena, no los mismos pixeles. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, VBench u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el autor reporta ejecucion en una GPU de 16 GB (RTX 4070 Ti SUPER) con el fichero de 50,3 GB, lo que implica descarga de pesos a RAM del sistema; no se especifica un minimo de VRAM distinto de 16 GB.
- RAM del sistema: 32 GB en las pruebas publicadas.
- GPU recomendadas: RTX 4070 Ti SUPER de 16 GB es la unica configuracion con datos medidos; no se documentan resultados en A100, H100 u otras GPU de datacenter.
- Cabe en GPU de consumo: si, en al menos una RTX 4070 Ti SUPER de 16 GB con 32 GB de RAM.
- Opciones de despliegue: ComfyUI con el nodo `UNETLoader` (Load Diffusion Model) para el flujo de 50 pasos, y los nodos `NoiraDEVILNodes | Curve Loader` y `Cache V4 Curve` para el flujo turbo pi-H3. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput: 6 min 04 s a 7 min 16 s por clip de 124 fotogramas en el flujo de 50 pasos; 1 min 30 s a 1 min 58 s en el flujo turbo de 2 pasos; ~9 min 15 s para BF16 con el mismo grafo y cache.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NoiraDEVIL-H3-Mixed | no disponible | no disponible | SSIM 0,78 vs BF16; 6-7 min por clip (50 pasos) en 16 GB | MiniMax H3 Community License | Hugging Face, repo de 74,6 GB |
| MiniMax-H3 (Comfy-Org, BF16) | no disponible | no disponible | Referencia de calidad; ~9 min 15 s por clip en 16 GB | MiniMax H3 Community License | Hugging Face (Comfy-Org/MiniMax-H3) |
| MiniMax-H3 (Comfy-Org, INT8 ConvRot) | no disponible | no disponible | SSIM 0,75 vs BF16 | MiniMax H3 Community License | Hugging Face (Comfy-Org/MiniMax-H3) |
| pi-H3 adapters (Lakonik) | no disponible | no disponible | Flujo turbo de 2 pasos, 1,5-2 min por clip | no disponible | Hugging Face (Lakonik/pi-H3) |

No se dispone de datos sobre otros modelos de generacion de video comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Restriccion territorial de licencia: el uso y la redistribucion solo estan licenciados fuera de la Union Europea, el Reino Unido, la Republica de Corea y los Estados Unidos de America. No se deben descargar ni usar estos ficheros en esos territorios.
- La licencia MiniMax H3 Community License incluye una Acceptable Use Policy (Exhibit A) que vincula al receptor; cualquier redistribucion debe incluir los ficheros LICENSE y NOTICE.
- Divulgacion de IA: el contenido generado por maquina que se publique debe indicarse claramente como generado por maquina.
- El modelo mixto no es bit-identico a BF16: con la misma semilla y prompt produce una toma relacionada de la misma escena, no los mismos pixeles. No es apto para flujos que requieran reproducibilidad exacta frente a BF16.
- El modo turbo de 2 pasos pi-H3 produce smear en movimiento muy rapido; el autor lo recomienda solo para planos calmados.
- No se documentan sesgos conocidos, tasas de alucinacion ni limitaciones de idioma en la informacion disponible.
- No se dispone de informacion sobre parametros totales, contexto, idiomas soportados ni arquitectura detallada de MiniMax H3 en la documentacion proporcionada.
- El repositorio tiene 0 descargas y 2 likes en el momento de la consulta, lo que indica que es una publicacion reciente y poco validada por la comunidad.
- El text encoder asociado (Qwen3-VL-32B) tiene licencia Apache 2.0, distinta de la licencia del modelo de difusion.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/NoiraDEVIL/NoiraDEVIL-H3-Mixed
- Modelo base MiniMax H3: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Pesos oficiales Comfy-Org MiniMax H3 (BF16 e INT8 ConvRot): https://huggingface.co/Comfy-Org/MiniMax-H3
- Adaptadores pi-H3 de Lakonik: https://huggingface.co/Lakonik/pi-H3
- Nodos y flujos de trabajo ComfyUI (NoiraDEVILNodes): https://github.com/NoiraDEVIL/NoiraDEVILNodes
- Script de reconstruccion: `tools/make_mixed_fl2va.py` (incluido en el repositorio del modelo)
- Ficheros de licencia y aviso: `LICENSE` y `NOTICE` (incluidos en el repositorio del modelo)
