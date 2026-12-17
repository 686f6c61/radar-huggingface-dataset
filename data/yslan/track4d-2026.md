# yslan/Track4D-2026

## Resumen

Track4D es un conjunto de adaptadores publicados por el autor yslan (bajo el identificador yslan/Track4D-2026) que permiten extraer trayectorias 3D densas de un modelo de difusion de video. El proyecto corresponde al trabajo "Track4D: Representing Dense 3D Tracking for Video Diffusion Models", presentado en NeurIPS 2026, y se distribuye como repo de Hugging Face con libreria diffusers y pipeline video-to-video.

El repositorio contiene tres lineas de modelos adaptadores que no son intercambiables entre si: Track4D-RTV (sobre Wan2.1-I2V-14B), Track4D-NCMV (sobre Wan2.1-T2V-14B) y Track4D-Reg (sobre Wan2.2-TI2V-5B con un motion expert, llamado MoT en el codigo). Los adaptadores se publican en formato safetensors y no son modelos base autonomos: requieren descargar por separado los modelos base Wan, el encoder T5, el VAE y una cache de geometria preparada.

Es relevante porque propone una via para obtener seguimiento 3D denso directamente de las representaciones internas de modelos de difusion de video, sin entrenar un tracker 3D dedicado desde cero. El repo ocupa 52,9 GB y la licencia declarada es Apache-2.0, con la salvedad de que algunos componentes de terceros (Omega-DPT de FAIR) mantienen su propia licencia no comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores sobre modelos de difusion de video Wan (Wan2.1-I2V-14B, Wan2.1-T2V-14B, Wan2.2-TI2V-5B); Track4D-Reg anade un motion expert (MoT) con componente Omega-DPT |
| Parametros totales | No disponible (el repo contiene adaptadores LoRA y un adaptador MoT de 1.475 tensores entrenados; no se especifica el total de parametros) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (en el sentido de ventana de tokens; el modelo opera sobre clips de video de 49 fotogramas, con resoluciones nativas 512x512x49 en NCMV y datos de 49 fotogramas a resolucion diversa en RTV) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (codigo y adaptadores Track4D), con componentes de terceros bajo FAIR Noncommercial Research License (Omega-DPT) y terminos propios de los modelos base Wan |
| Formato de pesos | safetensors (adaptadores LoRA r64 y adaptador MoT; el repo pesa 52,9 GB) |

## Arquitectura y entrenamiento

Track4D no es un modelo generativo nuevo, sino un conjunto de adaptadores que se acoplan a modelos de difusion de video de la familia Wan para leer de ellos trayectorias 3D densas. La linea Track4D-RTV se construye sobre Wan2.1-I2V-14B con adaptadores LoRA de rango 64 entrenados con datos de 49 fotogramas a resolucion diversa; la linea Track4D-NCMV se construye sobre Wan2.1-T2V-14B con resolucion nativa 512x512x49; y Track4D-Reg (MoT) se construye sobre Wan2.2-TI2V-5B anadiendo un motion expert con un componente Omega-DPT y un encoder XYZ. El adaptador MoT contiene 1.475 tensores entrenados (588 de Wan, 822 de MoT, 62 de DPT y 3 del encoder XYZ) y no incluye estado de optimizador.

El entrenamiento se organiza en dos etapas para la linea RTV: primero un adaptador RTV-only (sin QI) y despues un adaptador conjunto RTV+NCMV que continua desde el anterior. La model card advierte explicitamente de que la mejora historica de puntuacion del modelo conjunto describe la receta completa de dos etapas y no es una estimacion causal aislada de la perdida NCMV. En inferencia, el modelo conjunto RTV+NCMV usa un unico paso de denoising, mientras que RTV-only usa 50 pasos. La reproduccion exacta emplea semilla base 42 mas el indice global de video sobre un orden fijo de conjuntos (ADT, PO, PStudio, DS/DR). No se detallan en la informacion disponible el numero total de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades

- Extraccion de trayectorias 3D densas a partir de videos, leyendo representaciones internas de modelos de difusion de video Wan.
- Seguimiento RGB y de geometria densa en la variante Track4D-Reg (MoT).
- Procesamiento de clips de 49 fotogramas, con soporte de resolucion nativa 512x512x49 en NCMV y de resolucion diversa en RTV.
- Evaluacion sobre los conjuntos WorldTrack (208 ficheros NPZ de entrada/GT) y Stream3R short256 (200 ficheros NPZ alineados de RGB/geometria).
- Integracion con el ecosistema diffusers mediante pipeline video-to-video.
- No se documentan en la informacion disponible capacidades de generacion de texto, tool calling, agentes, razonamiento multi-paso ni soporte multilingue.

## Casos de uso

- Reconstruccion de movimiento en video: el adaptador Track4D-RTV sobre Wan2.1-I2V-14B permite obtener trayectorias 3D densas de clips de 49 fotogramas a resolucion diversa, util para analizar movimiento de camara y de objetos en secuencias reales.
- Investigacion en vision 3D: los adaptadores NCMV y RTV permiten reproducir los resultados del paper sobre los conjuntos WorldTrack y Stream3R short256, sirviendo como linea base para nuevos metodos de tracking 3D denso.
- Seguimiento de geometria en generacion de video: la variante Track4D-Reg (MoT) sobre Wan2.2-TI2V-5B anade un motion expert que produce seguimiento RGB y de geometria, adecuado para estudiar coherencia temporal en videos generados.
- Evaluacion comparativa de modelos de difusion de video: el protocolo de replay exacto (semilla 42 mas indice global de video sobre ADT, PO, PStudio y DS/DR) permite comparar de forma reproducible distintos adaptadores y modelos base.
- Analisis de coherencia temporal en pipelines de video generativo: al leer trayectorias 3D de las representaciones internas del modelo, se puede auditar si un video generado mantiene consistencia geometrica entre fotogramas.
- Prototipado de herramientas de edicion de video basadas en 3D: las trayectorias densas extraidas pueden alimentar tareas posteriores de reencuadre, estabilizacion o composicion, siempre que se respeten los terminos de los modelos base Wan.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona una "scorecard" de WorldTrack para RTV y una mejora historica de puntuacion del modelo conjunto RTV+NCMV frente a RTV-only, pero no incluye cifras concretas en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El repo de adaptadores ocupa 52,9 GB, y el adaptador MoT recovery1000 pesa 7.129.090.808 bytes; a ello hay que sumar el modelo base Wan correspondiente (Wan2.1-I2V-14B, Wan2.1-T2V-14B o Wan2.2-TI2V-5B), el encoder T5, el VAE y la cache de geometria preparada.
- GPU recomendadas: no disponible en la informacion proporcionada. Por el tamano de los modelos base (14B en las lineas RTV y NCMV, 5B en Reg), se requiere hardware de gama alta, pero no se especifican modelos concretos.
- Cabe en GPU consumer: no disponible.
- Opciones de despliegue: inferencia mediante el repositorio de codigo de Track4D (script scripts/train/launch_v2v.py con el config configs/experiments/infer_mot_recovery1000_worldtrack49.yaml), con integracion diffusers y pipeline video-to-video. No se documentan opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible. Se conoce que el modelo conjunto RTV+NCMV usa un paso de denoising y RTV-only usa 50 pasos, pero no se aportan tiempos.

## Comparativa con modelos similares

| Modelo | Parametros base | Contexto / clip | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Track4D (RTV / NCMV / Reg) | Wan2.1-I2V-14B, Wan2.1-T2V-14B, Wan2.2-TI2V-5B | Clips de 49 fotogramas; 512x512x49 en NCMV | Adaptadores para tracking 3D denso sobre difusion de video | Apache-2.0 con componentes de terceros no comerciales | Hugging Face (yslan/Track4D-2026) y GitHub |
| Wan2.1-I2V-14B / Wan2.1-T2V-14B / Wan2.2-TI2V-5B | 14B / 14B / 5B | No disponible | Modelos base de difusion de video | Terminos propios de Wan | Descarga separada |
| Omega-DPT (FAIR) | No disponible | No disponible | Componente de geometria usado en Track4D-Reg | FAIR Noncommercial Research License | Incluido como componente de terceros |

No se dispone en la informacion proporcionada de otros modelos comparables de tracking 3D denso sobre modelos de difusion de video.

## Limitaciones y advertencias

- Los adaptadores no son modelos autonomos: requieren descargar por separado los modelos base Wan, el encoder T5, el VAE y la cache de geometria preparada.
- Los checkpoints de las tres lineas (RTV, NCMV y Reg/MoT) no son intercambiables entre si.
- El componente Omega-DPT de Track4D-Reg mantiene la FAIR Noncommercial Research License, por lo que su uso comercial esta restringido; el adaptador de Hugging Face no concede derechos para redistribuir o usar los modelos base de terceros mas alla de sus propios terminos.
- La mejora de puntuacion del modelo conjunto RTV+NCMV describe la receta completa de dos etapas y no es una estimacion causal aislada de la perdida NCMV.
- Los ficheros NPZ historicos pueden contener cadenas de rutas de origen solo con fines de procedencia; la evaluacion usa unicamente sus arrays embebidos.
- Los terminos de redistribucion especificos de cada dataset son independientes de la licencia del codigo Track4D.
- No se documentan sesgos conocidos, riesgo de alucinacion, limitaciones de idioma ni caveats adicionales de produccion en la informacion disponible.
- El repositorio figura con 0 descargas y 0 likes en el momento de la consulta, lo que indica una adopcion muy limitada y ausencia de validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/yslan/Track4D-2026
- Paper (arXiv 2611.15287): https://arxiv.org/abs/2611.15287
- Pagina del proyecto: https://nirvanalan.github.io/projects/track4d
- Codigo en GitHub: https://github.com/NIRVANALAN/Track4D
- Documentacion del componente MoT: https://github.com/NIRVANALAN/Track4D/blob/main/docs/MOT.md
- Componentes de terceros: https://github.com/NIRVANALAN/Track4D/tree/main/track4d/mot/vendor
