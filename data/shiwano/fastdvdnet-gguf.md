# shiwano/fastdvdnet-gguf

## Resumen
`shiwano/fastdvdnet-gguf` es una conversión al formato GGUF del checkpoint FastDVDnet para ruido gaussiano blanco aditivo limitado (clipped AWGN), publicado por Matias Tassano y colaboradores en CVPR 2020. El repositorio, mantenido por el usuario `shiwano`, no contiene un modelo de lenguaje sino una red convolucional de denoising de vídeo serializada para el runtime `imaging.cpp` del mismo autor. El objetivo es restaurar el fotograma central de una ventana de cinco fotogramas sin estimación de flujo óptico.

El modelo tiene 2.476.868 parámetros según los metadatos del Hub y ocupa 9.912.864 bytes en el fichero `fastdvdnet-f32.gguf` (cuantización F32), por lo que cabe en cualquier GPU de consumo e incluso puede ejecutarse en CPU. Su relevancia actual es acotada: interesa a quienes necesitan un denoiser de vídeo determinista y ligero dentro del ecosistema `imaging.cpp`/FFmpeg, no como alternativa a modelos generativos.

El repositorio registra 0 descargas y 0 likes en el momento de la consulta, sin pipeline declarado ni idiomas especificados. La licencia figura como `other` con nombre `fastdvdnet`, y el propio autor advierte de la ausencia de una licencia explícita de redistribución de pesos convertidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN de denoising de vídeo sin flujo óptico, con ventana temporal de 5 fotogramas y BatchNorm fusionada en convoluciones durante la conversión |
| Parametros totales | 2.476.868 (metadatos del Hub) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión); ventana temporal de 5 fotogramas con extremos reflejados |
| Tipos de cuantizacion | F32 (recomendada por el autor); no se listan otras variantes en el repo |
| Idiomas soportados | no disponible |
| Licencia | other, `fastdvdnet` (el código upstream es MIT; los pesos no tienen licencia separada explícita) |
| Formato de pesos | GGUF (GGML) para `imaging.cpp`; checkpoint original en PyTorch `.pth` |

## Arquitectura y entrenamiento
FastDVDnet es una red convolucional entrenada para eliminación de ruido gaussiano aditivo limitado en secuencias de vídeo. El modelo procesa una ventana de cinco fotogramas y devuelve únicamente el fotograma central, usando los extremos reflejados para completar la ventana en los bordes de la secuencia. A diferencia de enfoques como DVDnet, no emplea estimación de flujo óptico, lo que reduce el coste computacional. La conversión a GGUF pliega las estadísticas de BatchNorm de evaluación en los pesos y sesgos de las convoluciones y divide las convoluciones de entrada agrupadas para adaptarlas al runtime `imaging.cpp`.

No se dispone de información sobre el número exacto de tokens de entrenamiento (no aplica, al ser un modelo de visión), la composición del dataset ni el uso de RLHF o DPO. La referencia técnica es el artículo de Tassano, Delon y Veit, "FastDVDnet: Towards Real-Time Deep Video Denoising Without Flow Estimation", CVPR 2020, identificado con `arxiv:1907.01361`. El parámetro de nivel de ruido se especifica en unidades RGB8 enteras entre 5 y 55, con valor por defecto 30. La conversión se realizó a partir del checkpoint `model_clipped_noise.pth` de la revisión `c8fdf6182a0340e89dd18f5df25b47337cbede6f` del repositorio upstream.

## Capacidades
- Denoising de vídeo sobre ruido gaussiano blanco aditivo limitado (clipped AWGN), con niveles configurables entre 5 y 55 en unidades RGB8.
- Procesamiento temporal: restaura el fotograma central a partir de una ventana de cinco fotogramas con extremos reflejados.
- Ejecución en bloque de un plano (shot) cada vez, generando salidas en PNG RGB8 (`frame-0.png`, `frame-1.png`, etc.) mediante `imaging-cli`.
- Integración con FFmpeg y ffprobe presentes en el `PATH` del sistema.
- Determinista y ligero: 2.476.868 parámetros y 9.912.864 bytes en F32.
- No soporta generación de texto, razonamiento, código, matemáticas, visión general, tool calling, agentes ni capacidades multilingües: es exclusivamente un denoiser de vídeo.
- No dispone de modo "thinking", soporte de audio ni cualquier otra capacidad generativa.

## Casos de uso
- Restauración de material grabado con ruido de sensor: aplicar `imaging-cli -m fastdvdnet-f32.gguf -i shot.mkv --noise-sigma 25 -o output` sobre planos con ruido gaussiano estimado; el modelo destaca por eliminar ruido con un coste computacional mínimo y sin flujo óptico.
- Limpieza de grabaciones de vigilancia o cámaras de bajo coste: el tamaño de 2,47 M de parámetros permite ejecutarlo en tiempo casi real en hardware modesto, incluso en CPU, para preprocesar secuencias antes de tareas de detección.
- Preprocesado en pipelines de restauración de cine o archivo: encadenar `imaging-cli` con FFmpeg y ffprobe para convertir a PNG por fotograma, retocar y reensamblar, procesando planos uno a uno como recomienda el autor.
- Eliminación de ruido en material sintético o renderizado: útil como paso previo a la compresión o al análisis cuando el ruido es gaussiano aditivo limitado y el nivel es conocido.
- Pruebas de investigación sobre denoising temporal: al ser un checkpoint ligero en GGUF, sirve como línea base reproducible para comparar con modelos más pesados sin flujo óptico.
- Integración en aplicaciones de edición embebidas: el runtime `imaging.cpp` y el bajo consumo de memoria (menos de 10 MB de pesos) facilitan incrustar el denoiser en herramientas de escritorio o pipelines automatizados.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: inferior a 100 MB en F32 (el fichero pesa 9.912.864 bytes); con las activaciones de una ventana de cinco fotogramas, el consumo sigue siendo mínimo, aunque no se proporcionan cifras exactas.
- GPU recomendadas: ninguna específica; el modelo cabe en cualquier GPU de consumo (por ejemplo, RTX 4090, RTX 3060, GTX 1650) y también en CPU.
- Opciones de despliegue: `imaging.cpp` (runtime oficial del autor) con FFmpeg y ffprobe en el `PATH`; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que son runtimes de modelos de lenguaje y no aplican a esta arquitectura.
- Latencia y throughput estimados: no disponible; el artículo original de CVPR 2020 reporta tiempo real en GPU, pero no se han incluido cifras en la información proporcionada.

## Comparativa con modelos similares
No se ha proporcionado información sobre modelos comparables en la información disponible. Como referencia del contexto, el propio artículo cita enfoques previos de denoising de vídeo como DVDnet, pero no se aportan datos de parámetros, contexto, rendimiento ni licencia para construir una tabla comparativa fiable.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| fastdvdnet-gguf | 2.476.868 | no aplica | no disponible | other (fastdvdnet) | GGUF en el Hub, 0 descargas |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Licencia: el código upstream es MIT, pero el autor señala que los pesos no tienen una licencia separada explícita ni una concesión clara para redistribuir pesos convertidos; conviene revisar el fichero `LICENSE` antes de un uso comercial.
- Sesgos: no se han documentado sesgos específicos, pero al estar entrenado sobre ruido gaussiano blanco aditivo limitado, el comportamiento fuera de ese tipo de ruido (ruido real de sensor, artefactos de compresión, ruido impulsivo) no está garantizado.
- Alucinación: no aplica en el sentido generativo, pero el modelo puede suavizar detalles finos o texturas en escenas con ruido extremo, produciendo artefactos de reconstrucción.
- Limitaciones de contexto y alcance: procesa una ventana temporal de 5 fotogramas con extremos reflejados y devuelve solo el fotograma central; no maneja audio, texto ni idiomas.
- Restricciones de producción: el autor recomienda procesar un plano cada vez; el nivel de ruido debe conocerse o estimarse previamente en unidades RGB8 (rango 5–55, por defecto 30).
- Estado del repositorio: 0 descargas y 0 likes en el momento de la consulta, lo que sugiere un uso experimental y sin validación comunitaria amplia.
- Requisito de entorno: `imaging-cli` necesita FFmpeg y ffprobe en el `PATH`.

## Enlaces
- Hugging Face: https://huggingface.co/shiwano/fastdvdnet-gguf
- Repositorio del runtime: https://github.com/shiwano/imaging.cpp
- Repositorio upstream: https://github.com/m-tassano/fastdvdnet
- Revisión del checkpoint: https://github.com/m-tassano/fastdvdnet/tree/c8fdf6182a0340e89dd18f5df25b47337cbede6f
- Checkpoint original: https://raw.githubusercontent.com/m-tassano/fastdvdnet/c8fdf6182a0340e89dd18f5df25b47337cbede6f/model_clipped_noise.pth
- Artículo: https://arxiv.org/abs/1907.01361
