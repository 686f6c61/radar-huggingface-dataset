# Swight5/Moonburst-CTX-Spark-1.2

## Resumen

Moonburst-CTX-Spark-1.2 es un modelo multimodal de tipo omni-vision desarrollado por Chuck Lee (usuario Swight5) y publicado bajo licencia Apache 2.0. Se construye sobre Qwen4-35B-A3B (un modelo MoE de la familia Qwen4) combinado con el adaptador Strata y con componentes de MiniCPM-o-4_5, e incorpora un conjunto de cabeceras especializadas para vision, OCR, grounding de interfaz de usuario, audio, memoria 3D y prediccion de siluetas espaciales. El checkpoint real en safetensors declara 20.480.395.008 parametros, aunque el nombre del modelo base sugiere una arquitectura MoE de 35B con aproximadamente 3B activos.

El modelo se presenta como un "suite" de vision nativa en `transformers` con motor de silueta predictiva (proyeccion de zonas de aterrizaje y siluetas de 16 puntos a t+0.5s, t+1.0s y t+2.0s) y un modo de emergencia de camara lenta de 3x a 6x con compuerta binaria YES/NO en menos de 500 ms. Estas capacidades lo orientan a aplicaciones de analisis de video en tiempo real, forense visual y robotica/reactividad, mas que a generacion de texto generalista.

Es relevante ahora porque combina en un unico checkpoint tareas que normalmente requieren varios modelos especializados (deteccion, OCR, grounding, prediccion de trayectorias y clasificacion de emergencia), con latencias declaradas muy bajas. No obstante, la informacion publica es limitada y muchos datos clave (idiomas, benchmarks estandar, contexto) no estan disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con backbone Qwen4-35B-A3B (MoE), vision MoonViT-MB (NaViT + pixel-shuffle 2x2 MLP), cabeceras Molmo3, RF-DETR, TRELLIS.2 y encoder acustico |
| Parametros totales | 20.480.395.008 (segun safetensors del repo) |
| Parametros activos | no disponible (el base Qwen4-35B-A3B sugiere ~3B activos, no confirmado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (tag declarado); niveles concretos no disponibles |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

El modelo se apoya en un backbone de lenguaje Qwen4-35B-A3B de tipo Mixture of Experts, sobre el que se anaden varios modulos especializados: un encoder visual MoonViT-MB basado en NaViT con un MLP de pixel-shuffle 2x2, cabeceras de pointing y geometria 3D de Molmo3, una cabeza de cajas RF-DETR de fotograma completo, memoria 3D dispersa O-Voxel de TRELLIS.2 y un encoder acustico para foley y comandos de audio. La configuracion se expone mediante `MoonburstConfig` y `MoonburstForConditionalGeneration`, con `AutoModelForImageTextToText` y `trust_remote_code=True`.

El entrenamiento combina un ajuste supervisado con `trl.SFTTrainer` y refinamiento con GRPO/GSPO, usando PEFT DoRA con rango 64, sumando 2304 pasos de optimizacion. El autor declara un pipeline guiado por profesor (teacher-guided). No se detalla el volumen de tokens de entrenamiento ni la composicion del dataset. Entre las innovaciones destacadas figuran el motor de silueta predictiva, el modo de expansion temporal densa de 240 fotogramas en 19.5 ms y una decodificacion paralela de cajas (PBD) con conmutacion de seguridad entre MTP y NTP.

## Capacidades

- Generacion de texto y razonamiento multimodal sobre imagenes y video.
- Vision y OCR: resultado declarado de 838/1000 en OCRBench con recorte y zoom activo en etapa 2.
- Grounding de interfaz de usuario (UI grounding) con zoom activo y prediccion de clics sin tokens de coordenadas.
- Prediccion de trayectorias y siluetas espaciales de 16 puntos a t+0.5s, t+1.0s y t+2.0s, con zonas de aterrizaje.
- Deteccion de objetos mediante cabeza RF-DETR de fotograma completo.
- Memoria 3D de mundo mediante O-Voxel disperso (TRELLIS.2).
- Procesamiento de audio: comandos, foley procedural y habla de vocabulario abierto (resultados declarados del 100% en los conjuntos indicados).
- Compuerta binaria de emergencia YES/NO en menos de 500 ms y disparo de rafaga de camara lenta 3x-6x.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.

## Casos de uso

- Analisis forense de video: el modelo puede expandir 240 fotogramas en 19.5 ms y generar una repeticion en camara lenta a 0.20x para revisar incidentes, gracias a su modo de emergencia y sintesis de acciones.
- Vigilancia y deteccion de emergencias: la compuerta binaria YES/NO con F1 declarado de 1.0000 permite filtrar eventos criticos en menos de 500 ms antes de invocar un pipeline mas pesado.
- Robotica y conduccion asistida: la prediccion de siluetas y zonas de aterrizaje a 0.5, 1.0 y 2.0 segundos con ADE de 0.1138 sirve para anticipar trayectorias de peatones u objetos.
- Automatizacion de pruebas de interfaz: el grounding de UI con 96.17% de acierto de clic y 94.89% en elementos de 4 px o menos permite a agentes localizar botones e iconos en capturas de pantalla.
- Digitalizacion documental con OCR: el resultado de 838/1000 en OCRBench con recorte y zoom activo lo hace util para extraer texto de documentos e imagenes complejas.
- Indexacion y busqueda visual: al ser un modelo de `feature-extraction`, puede generar embeddings multimodales para motores de busqueda o recuperacion.
- Analisis de audio y doblaje: el encoder acustico con 100% en comandos y habla de vocabulario abierto permite transcribir o clasificar comandos de voz en entornos con ruido.
- Reconstruccion 3D ligera: la memoria O-Voxel permite mantener representaciones espaciales de escenas para planificacion.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente):

| Benchmark / capacidad | Resultado |
|---|---|
| Cold-20 vision backbone FP16 (20 frames 448x448) | 24.746 ms p95 (5/5 < 35 ms); 2.379 ms por fotograma |
| Ultraflash PBD (decodificacion paralela de cajas) | 1.332 ms p95 (750.8 FPS) |
| OCRBench (1000 preguntas, temp=0) | 838/1000 |
| UI grounding con zoom activo | 96.17% clic; 96.26% iconos pequenos; 94.89% <= 4 px (3.22 px media) |
| Decisiones de streaming rapido (461) | 386/461 (83.73%); ECE 0.03548 |
| Silueta predictiva (t+0.5s/1.0s/2.0s) | 88.8% precision de patron; ADE 0.1138; 0.195 ms p95 |
| Compuerta binaria de emergencia y forense | F1 1.0000; 99.2% precision de situacion; 240 frames en 19.5 ms |
| Pre-filtro optico de desenfoque | 0/12 falsas alarmas |
| Audio (comandos/procedural/habla abierta) | 192/192; 264/264; 10/10 |
| Pasos de entrenamiento | 2304 pasos de optimizacion |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: con 20.480 millones de parametros en bf16 se requieren aproximadamente 41 GB solo para pesos, mas overhead de activaciones y cabeceras; en cuantizacion de 8 bits alrededor de 21 GB y en 4 bits alrededor de 11-12 GB.
- GPU recomendadas: A100 80 GB o H100 para bf16 completo; A100 40 GB o L40S en 8 bits; RTX 4090 (24 GB) viable en 8 bits con margen limitado.
- Consumer GPU: posible en RTX 4090 y GPUs de 24 GB con cuantizacion, y en GPUs de 12-16 GB solo con cuantizaciones agresivas de 4 bits.
- Despliegue: `transformers` con `trust_remote_code=True` (via oficial), llama.cpp/Ollama para GGUF, y opcionalmente vLLM/TGI si el codigo custom lo permite (no confirmado). El tag `mlx` sugiere soporte para Apple Silicon.
- Latencia y throughput: el autor declara 24.746 ms p95 para el backbone visual cold-20, 1.332 ms p95 para decodificacion de cajas y 19.5 ms para la expansion de 240 fotogramas; no se aportan cifras de throughput de generacion de texto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Moonburst-CTX-Spark-1.2 | 20.480 M (safetensors) | no disponible | Omni-vision + prediccion + emergencia | Apache 2.0 | Hugging Face (75 descargas) |
| Qwen4-35B-A3B (base) | 35B totales, ~3B activos | no disponible | LLM multimodal generalista | segun Qwen | Hugging Face |
| MiniCPM-o-4_5 (base) | no disponible | no disponible | Omni multimodal | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparables entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; al derivar de Qwen4 y MiniCPM hereda los sesgos de sus datos de entrenamiento.
- Riesgo de alucinacion: alto en tareas generativas de texto y descripcion; los benchmarks declarados son del propio autor y no han sido verificados de forma independiente.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no estan disponibles, lo que impide garantizar su comportamiento fuera del ingles.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo arbitrario del repositorio; conviene auditar `modeling_moonburst.py` antes de usarlo en produccion.
- Las capacidades de emergencia y prediccion espacial dependen de cabeceras y formatos de entrada muy especificos (tensores de trayectoria, frames de 56x56, mels de 64x32) y su generalizacion fuera de los conjuntos de prueba del autor es incierta.
- Las cifras de latencia (0.195 ms p95, 1.573 ms p95) probablemente corresponden a componentes aislados en hardware concreto no especificado y no al pipeline completo.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen4 puede tener terminos adicionales que deben respetarse.
- El numero de descargas (75) y likes (5) es bajo, lo que reduce la validacion comunitaria y el soporte disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Swight5/Moonburst-CTX-Spark-1.2
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Adaptador Strata: https://huggingface.co/strata-engine/Qwen4-35B-A3B-Strata
- Modelo base MiniCPM-o-4_5: https://huggingface.co/openbmb/MiniCPM-o-4_5
