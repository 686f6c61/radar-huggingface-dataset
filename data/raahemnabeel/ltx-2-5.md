# raahemnabeel/ltx-2.5

## Resumen

LTX-2.5 es un modelo de difusion transformer (DiT) conjunto de audio y video desarrollado por Lightricks, capaz de generar un clip de video y su banda sonora estereo sincronizada a partir de un prompt de texto, opcionalmente condicionado por un primer fotograma, un ultimo fotograma o keyframes intermedios. La version empaquetada aqui es el checkpoint destilado de 22B de parametros, con los pesos sin modificar respecto al modelo original, portado a hardware Tenstorrent mediante el stack TTNN (pipeline `tt_dit`).

El paquete que nos ocupa, publicado por el usuario `raahemnabeel`, es un port comunitario que ejecuta el modelo completo sobre dos aceleradores Tenstorrent p300x2: el codificador de texto Gemma-4 12B, el DiT de dos etapas (denoise a media resolucion, upsample 2x del latente y refine a resolucion completa), el decodificador de video DiffVAE o convolucional causal, y el VAE de audio con vocoder. Todo el pipeline corre en dispositivo, sin depender de GPU convencionales.

Es relevante porque demuestra la viabilidad de modelos generativos de video con audio de gran tamano sobre aceleradores no-NVIDIA, y porque el modelo base LTX-2.5 destilado ofrece una receta de inferencia muy eficiente (8+3 pasos) con salida hasta 1080p y duraciones de hasta 5 segundos (10 segundos a 540p). La licencia es la LTX-2.x Community License Agreement, no estandar OSI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT conjunto audio-video de 48 bloques (4096 ocultas, 32 cabezas) + codificador de texto Gemma-4 12B + decodificador de video DiffVAE / conv causal + VAE mel + vocoder BWE + duration head |
| Parametros totales | 22B (checkpoint destilado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | LTX-2.x Community License Agreement (no OSI) |
| Formato de pesos | safetensors (repo de 4,3 GB en el Hub; pesos completos del modelo base ~75 GB en `Lightricks/LTX-2.5`) |

## Arquitectura y entrenamiento

El modelo es un transformer de difusion (DiT) que procesa conjuntamente latentes de video y de audio. El backbone consta de 48 bloques con dimension oculta de 4096 y 32 cabezas de atencion. El codificador de texto es Gemma-4 de 12B de parametros. La generacion de video usa un esquema de dos etapas: una primera pasada de denoise a media resolucion, seguida de un upsample 2x del latente y una etapa de refine a resolucion completa. El decodificador de video es un DiffVAE o una convolucion causal, y el audio se genera mediante un VAE mel mas un vocoder BWE. Una duration head decide la longitud del clip de forma automatica.

El perfil por defecto sigue la receta `ltx_pipelines.distilled` de upstream (ltx-pipelines 1.4 o posterior): salida a 1536x1024, horario destilado de 8+3 pasos con muestreador Euler ancestral en ambas etapas, semilla 10 y 24 fps. El modelo base es una destilacion del LTX-2.5 completo; no se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron RLHF o DPO. El port a Tenstorrent usa el pipeline `tt_dit` de LTX con la ruta de texto Gemma-4 de LTX-2.5 y se empaqueta con `tt-model-manager` 0.1.0 (esquema de manifiesto 5.1).

## Capacidades

- Generacion de video a partir de texto (text-to-video) con audio estereo sincronizado.
- Generacion condicionada por imagen: primer fotograma, ultimo fotograma o keyframes intermedios (image-text-to-video).
- Generacion de audio integrada: banda sonora estereo alineada con el video, con vocoder y modelo de audio VAE.
- Seleccion automatica de duracion mediante duration head (clips de hasta 5 s en 720p-1080p, hasta 10 s a 540p).
- Resoluciones soportadas: 1536x1024 por defecto, 960x576 en el ejemplo de 540p, rango 720p-1080p.
- Reproducibilidad determinista: misma peticion y misma semilla producen el mismo archivo.
- Servidor HTTP propio con API REST (`/v1/health`, `/v1/videos/generations`, descarga de resultados).
- No soporta tool calling, function calling ni razonamiento multi-paso: es un modelo generativo de medios, no un LLM conversacional.

## Casos de uso

- Generacion de clips cortos para redes sociales: el modelo produce videos de 2-5 segundos con audio en 1536x1024 a partir de un prompt, adecuado para contenido vertical u horizontal de formato corto con banda sonora ya incluida.
- Prototipado de storyboards animados: a partir de keyframes intermedios y primer/ultimo fotograma se pueden generar transiciones coherentes para previsualizar secuencias antes de produccion.
- Creacion de ambientes sonoros y video de stock sintetico: escenas como naturaleza, oficinas o paisajes con audio ambiental sincronizado (pajaros, oleaje, maquinaria) sin necesidad de grabacion.
- Demostraciones de capacidades en hardware no-NVIDIA: el paquete sirve para evaluar el rendimiento de Tenstorrent p300x2 en cargas de difusion de video, comparando latencia y throughput frente a GPU.
- Investigacion en generacion conjunta audio-video: el pipeline completo (Gemma-4, DiT de dos etapas, VAE de audio, vocoder) permite estudiar la alineacion audio-video y la influencia de la duration head.
- Generacion de material para doblaje o localizacion: clips con audio sincronizado pueden servir como base para experimentos de sustitucion de voz o traduccion, aunque el modelo no soporta idiomas declarados.
- Pruebas de integracion de servidores de inferencia: la API REST y el arranque via `tt serve` permiten validar pipelines de orquestacion con Docker y cache de kernels compilados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: dos aceleradores Tenstorrent p300x2 (no es ejecutable en GPU convencional con este paquete).
- VRAM/espacio en chip: no disponible como cifra de VRAM; el modelo se distribuye entre los dos p300x2 y pagina pesos a RAM del host entre etapas.
- RAM del host: aproximadamente 125 GB para el perfil por defecto (unos 105 GB al estar listo, estabilizandose en ~120 GB al servir varios canvas).
- Disco: unos 75 GB para los pesos del modelo base `Lightricks/LTX-2.5` (siete archivos, repo con gated access) mas unos 30 GB para la cache de kernels compilados en el primer arranque.
- Hugepages: 1 GB montado en `/dev/hugepages-1G`.
- Software: Docker, Tenstorrent CLI (`tt`, instalable con `uv tool install tenstorrent`) o `tt-model` directamente; `tt-model-manager` 0.1.0.
- Despliegue: `tt serve raahemnabeel/ltx-2.5` o `tt-model serve raahemnabeel/ltx-2.5`; servidor HTTP en el puerto 20000 (o el siguiente libre).
- Arranque: el primer boot compila kernels (varios minutos); los arranques posteriores tardan unos 4,5 minutos gracias a la cache.
- Latencia y throughput: no disponibles; el modelo procesa una peticion a la vez segun la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / duracion | Hardware objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LTX-2.5 (este port, raahemnabeel) | 22B (destilado) | clips de hasta 5 s (10 s a 540p) | Tenstorrent p300x2 | LTX-2.x Community License | Hugging Face, repo de 4,3 GB |
| Lightricks/LTX-2.5 (upstream) | 22B (destilado) | clips de hasta 5 s (10 s a 540p) | GPU (no especificado en la informacion) | LTX-2.x Community License | Hugging Face, gated |
| Alternativas de video generativo con audio | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones de modelos competidores en la informacion proporcionada para establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- El paquete esta atado a hardware Tenstorrent p300x2; no es portable a GPU NVIDIA/AMD sin un port distinto.
- La licencia LTX-2.x Community License Agreement no es una licencia open source OSI; revisar los terminos antes de uso comercial.
- El modelo base `Lightricks/LTX-2.5` esta gated en Hugging Face: es necesario aceptar la licencia y autenticarse con `hf auth login` antes de descargar los pesos.
- Duracion maxima limitada: hasta 5 s en 720p-1080p y 10 s a 540p; no apto para videos largos.
- Una peticion simultanea: el servidor procesa un trabajo a la vez, lo que limita el throughput en produccion.
- Riesgo de alucinacion visual y sonora: como modelo generativo, puede producir artefactos, incoherencias temporales o audio mal sincronizado; los ejemplos de la model card son salidas no editadas pero seleccionadas.
- Idiomas soportados no declarados; no hay garantia de comprension multilingue de prompts.
- Sesgos conocidos: no documentados en la informacion disponible.
- No es un LLM: no soporta tool calling, agentes ni razonamiento multi-paso.
- Requiere gran cantidad de RAM de host (~125 GB) y disco (~105 GB entre pesos y cache), lo que encarece el despliegue.
- El primer arranque implica compilacion de kernels y puede tardar varios minutos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/raahemnabeel/ltx-2.5
- Modelo base: https://huggingface.co/Lightricks/LTX-2.5
- Licencia LTX-2.x: https://github.com/Lightricks/LTX-2/blob/main/LICENSE-2_x
- Tenstorrent CLI: https://github.com/tenstorrent/tt-cli/blob/main/docs/prerequisites.md
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- Muestras de video: https://huggingface.co/raahemnabeel/ltx-2.5/resolve/main/samples/fox_snow.mp4 (y el resto de archivos en `samples/`)
