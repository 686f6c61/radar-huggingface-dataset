# raahemnabeel/ltx-2.5

## Resumen
`raahemnabeel/ltx-2.5` es un port comunitario del modelo de generacion conjunta de video y audio Lightricks/LTX-2.5 (checkpoint destilado de 22 000 millones de parametros, pesos sin modificar) para hardware Tenstorrent p300x2 mediante la pila TTNN (`tt_dit`, pipeline LTX). No es un modelo nuevo: es un empaquetado de despliegue ("bring-up" comunitario) que permite ejecutar el pipeline completo de difusion audio-video —codificador de texto Gemma-4 12B, DiT AV de dos etapas, decodificador de video DiffVAE/convolucional, VAE mel + vocoder BWE y cabecera de duracion— enteramente en silicio Tenstorrent.

El modelo resuelve la generacion de clips de video cortos (hasta 5 s de 720p a 1080p, o 10 s a 540p) con banda sonora estereo sincronizada a partir de un prompt de texto o de texto mas imagenes de condicionamiento (primer fotograma, ultimo fotograma o keyframes interiores), una peticion concurrente cada vez. El perfil por defecto replica la receta `ltx_pipelines.distilled` de Lightricks (ltx-pipelines 1.4 o posterior): salida de 1536x1024, planificador destilado de 8+3 pasos con muestreador Euler ancestral, seed 10 y 24 fps.

Su relevancia es acotada pero concreta: habilita la inferencia de un DiT de 22B con acompanamiento de audio sobre aceleradores Tenstorrent (no CUDA) con un despliegue declarativo (`tt serve raahemnabeel/ltx-2.5`) y una API HTTP compatible con rutas de generacion de video. El repo pesa 4,3 GB (manifiesto y artefactos de despliegue), pero los pesos se descargan aparte desde `Lightricks/LTX-2.5` (unos 75 GB, repo con acceso restringido).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT audio-video de 48 bloques (hidden 4096, 32 cabezas) con codificador de texto Gemma-4 12B, decodificador de video DiffVAE / convolucional causal, VAE mel + vocoder BWE y cabecera de duracion (duracion automatica del clip) |
| Parametros totales | 22 000 millones (checkpoint destilado de Lightricks/LTX-2.5) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (modelo de difusion; el contexto efectivo depende de la secuencia del codificador de texto) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (pesos sin modificar; no se documentan variantes cuantizadas) |
| Idiomas soportados | No disponibles (el codificador de texto es Gemma-4 12B, multilingu: no se especifican idiomas de prompts) |
| Licencia | LTX-2.x Community License Agreement (licencia "other", enlace: https://github.com/Lightricks/LTX-2/blob/main/LICENSE-2_x) |
| Formato de pesos | No disponible en la informacion proporcionada (se sirven los ficheros del repo Lightricks/LTX-2.5; empaquetado con tt-model-manager 0.1.0, manifest schema 5.1) |

## Arquitectura y entrenamiento
La arquitectura del modelo base es un DiT conjunction audio-video de 48 bloques con dimension oculta de 4096 y 32 cabezas de atencion; el checkpoint es la variante destilada de 22B de Lightricks/LTX-2.5. La inferencia se divide en dos etapas: una desruidizacion a media resolucion y un refinado a resolucion completa tras un upsampling de latentes x2. Acompanan al DiT un codificador de texto Gemma-4 de 12B, un decodificador de video (DiffVAE o convolucional causal), un VAE mel con vocoder BWE para el audio, y una cabecera de duracion que decide la longitud del clip.

Esta ficha corresponde a un port para hardware Tenstorrent: el trabajo del autor es la integracion con la pila TTNN (`tt_dit`, pipeline `models/tt_dit/pipelines/ltx`) y la ruta de texto LTX-2.5 Gemma-4, junto con el empaquetado via tt-model-manager. No se describe entrenamiento adicional, dataset, numero de tokens ni procesos de RLHF/DPO; el checkpoint destilado procede del pipeline oficial de Lightricks y los pesos no se han modificado. La receta por defecto sigue el perfil `ltx_pipelines.distilled` con planificador destilado de 8+3 pasos y muestreador Euler ancestral en ambas etapas, seed 10 y 24 fps.

## Capacidades
- Generacion de video corto a partir de prompt de texto (image-text-to-video), con salida por defecto de 1536x1024 y clips de hasta 5 s en el rango 720p-1080p, o hasta 10 s a 540p.
- Generacion simultanea de audio estereo sincronizado (banda sonora) mediante VAE mel + vocoder BWE.
- Condicionamiento por imagen: primer fotograma, ultimo fotograma o keyframes interiores, ademas del prompt de texto.
- Duracion automatica del clip mediante la cabecera de duracion (los ejemplos muestran 2,7 s, 3,4 s y 4,4 s segun el prompt).
- Reproducibilidad por semilla: la misma peticion con la misma semilla produce el mismo archivo.
- Ejecucion integra en dispositivo Tenstorrent p300x2 (codificador de texto, DiT, decodificadores de video y audio).
- API HTTP con rutas `/v1/health`, `/v1/videos/generations` y `/v1/videos/generations/{id}/download` para generacion asincrona con consulta de estado.
- Concurrencia: una peticion cada vez ("one request at a time").
- No se documentan capacidades de tool calling, agentes, razonamiento textual ni control del lenguaje natural: el modelo no es un LLM conversacional que se exponga como tal.

## Casos de uso
- Generacion de clips cortos de stock audiovisual: crear planos breves de 2,7 a 5 s con sonido sincronizado (confirmado en los ejemplos: zorro en la nieve, pajarillo, barista, faro) para bancos de video o piezas de redes sociales, evitando el proceso de doblaje o Foley.
- Prototipado de guion grafico (storyboard) con audio: a partir de un prompt y un primer fotograma, obtener un plano de referencia con ambiente sonoro coherente (viento, surf, conversacion de fondo) para validar escenas antes de la produccion real.
- Animacion de keyframes en publicidad y e-commerce: condicionar con un ultimo fotograma o keyframes interiores para interpolar movimiento entre imagenes fijas de producto y anadir efectos sonoros ambientales.
- Generacion de video de 10 s a 540p para pruebas de concepto: usar la configuracion de 960x576/5 s (o 10 s a 540p segun la intencion de uso declarada) para evaluar ritmo y narrativa en piezas breves sin incurrir en el coste de 1080p.
- Evaluacion y portabilidad de pipelines de difusion AV sobre aceleradores no CUDA: el paquete permite a ingenieros de infraestructura validar la fidelidad del port TTNN comparando las muestras reproducidas (misma seed, mismo archivo) frente a la implementacion de referencia.
- Demostraciones de investigacion en evento o laboratorio: el despliegue de un solo comando (`tt serve raahemnabeel/ltx-2.5`) con API HTTP y generacion asincrona facilita entornos de demostracion donde el hardware disponible es Tenstorrent p300x2 y no hay GPUs NVIDIA.
- Sintesis de ambiente sonoro para escenas generadas: usar los audios de los ejemplos (pasos en nieve, himno de olas, lluvia y truenos) como referencia para pipelines de doblaje y mezcla de audio en video generativo.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

Los unicos datos de rendimiento documentados son operativos: el primer arranque compila kernels para el dispositivo y tarda varios minutos; los arranques posteriores con cache de kernels en disco tardan aproximadamente 4,5 minutos; el proceso del servidor mide unos 105 GB de RAM de host en estado listo y se estabiliza en torno a 120 GB al servir varios lienzos.

## Requisitos de hardware
- Hardware objetivo declarado: Tenstorrent p300x2. No se documenta ejecucion en GPU NVIDIA, CPU ni otros aceleradores.
- VRAM/memoria: el peso de los pesos se descarga en host y se pagina a los chips durante las etapas; se recomiendan unos 125 GB de RAM de host para el perfil por defecto (medido: ~105 GB en reposo, ~120 GB sirviendo).
- Disco: aproximadamente 75 GB para los pesos de `Lightricks/LTX-2.5` (siete ficheros de un repo con acceso restringido que requiere aceptar la licencia en el Hub y `hf auth login`) y unos 30 GB adicionales para la cache de kernels compilados.
- Hugepages: 1 GB montado en `/dev/hugepages-1G`.
- Contenedor: Docker obligatorio; el despliegue se realiza con `tt serve raahemnabeel/ltx-2.5` o `tt-model serve`, que descarga la imagen y los pesos y arranca un servidor HTTP en el puerto 20000 (o el siguiente libre).
- Herramientas: Tenstorrent CLI (`uv tool install tenstorrent`) para la via `tt serve`, o `tt-model` directamente.
- Opciones de despliegue alternativas (vLLM, llama.cpp, Ollama, TGI): no disponibles para este paquete; solo se documenta el servidor HTTP propio del modelo empaquetado con tt-model-manager 0.1.0 (schema 5.1).
- Latencia y throughput: no disponibles mas alla del tiempo de arranque indicado; no se publican tiempos por peticion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perfil de salida | Licencia | Disponibilidad en este port |
|---|---|---|---|---|---|
| raahemnabeel/ltx-2.5 (este) | 22B (destilado) | No disponible | Video + audio sincronizado, hasta 5 s 720p-1080p / 10 s 540p | LTX-2.x Community License Agreement | Solo Tenstorrent p300x2 |
| Lightricks/LTX-2.5 (referencia) | 22B (destilado) | No disponible | Mismo modelo base, pesos originales | LTX-2.x Community License Agreement | Repo gated en Hugging Face; no se detalla hardware |
| No disponible | - | - | - | - | - |

La comparativa con otros modelos de difusion video+audio de tamano equivalente (por ejemplo, alternativas de la familia LTX u otros DiT audio-video) no puede completarse con los datos proporcionados; no se aportan metricas ni caracteristicas de terceros.

## Limitaciones y advertencias
- Clips cortos: la intencion de uso declarada limita a 5 s en 720p-1080p y 10 s a 540p; no es un modelo de video largo.
- Solo una peticion concurrente: no es adecuado para servidores de alta concurrencia sin escalado horizontal.
- Hardware especifico: requiere Tenstorrent p300x2 con 1 GB hugepages, Docker y unos 125 GB de RAM de host; no hay soporte documentado para GPU NVIDIA, CPU u otros aceleradores.
- Repositorio de pesos con acceso restringido: hay que aceptar la licencia de `Lightricks/LTX-2.5` en el Hub y autenticarse (`hf auth login`) antes de descargar; el repo de este port no contiene los pesos.
- Licencia comunitaria: la LTX-2.x Community License Agreement no es una licencia OSI de codigo abierto; hay que revisar sus terminos (incluidas posibles restricciones de uso comercial y de redistribucion) en el enlace oficial antes de desplegar en produccion.
- Port comunitario: el propio autor lo describe como "a community bring-up"; no hay garantia de soporte empresarial ni de fidelidad numerica frente a la implementacion de referencia mas alla de las muestras reproducidas.
- Riesgo de alucinacion e inconsistencias visuales/audio: como todo modelo generativo de difusion, las salidas pueden contener artefactos, incoherencias fisicas o audio no sincronizado con la accion; los ejemplos publicados son salidas no editadas que conviene inspeccionar antes de uso publicitario.
- Sesgos: no se documenta analisis de sesgos en la informacion disponible; el filtrado de prompts y la revision de contenido generado son responsabilidad del operador.
- Idiomas: los idiomas de los prompts no estan especificados ("no disponibles"), aunque el codificador de texto es Gemma-4 12B.
- No se publican benchmarks de calidad ni de latencia; la evaluacion comparativa con otras soluciones debera hacerse mediante pruebas propias sobre el mismo hardware.
- Arranque lento en frio (compilacion de kernels) y cache de kernels de ~30 GB en disco: hay que prever espacio y tiempo en entornos efimeros.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/raahemnabeel/ltx-2.5
- Modelo base: https://huggingface.co/Lightricks/LTX-2.5
- Licencia LTX-2.x Community License Agreement: https://github.com/Lightricks/LTX-2/blob/main/LICENSE-2_x
- Herramienta de empaquetado tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- Requisitos previos de Tenstorrent CLI: https://github.com/tenstorrent/tt-cli/blob/main/docs/prerequisites.md
- Muestras de video generadas: https://huggingface.co/raahemnabeel/ltx-2.5/resolve/main/samples/fox_snow.mp4, https://huggingface.co/raahemnabeel/ltx-2.5/resolve/main/samples/hummingbird.mp4, https://huggingface.co/raahemnabeel/ltx-2.5/resolve/main/samples/forest_valley.mp4, https://huggingface.co/raahemnabeel/ltx-2.5/resolve/main/samples/barista.mp4, https://huggingface.co/raahemnabeel/ltx-2.5/resolve/main/samples/lighthouse_storm.mp4, https://huggingface.co/raahemnabeel/ltx-2.5/resolve/main/samples/ocean_540p.mp4
