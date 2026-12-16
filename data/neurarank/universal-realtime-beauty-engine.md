# neurarank/universal-realtime-beauty-engine

## Resumen

Neuvy Fusion Universal Realtime Beauty Engine V2.4 es un motor de inferencia en el borde (edge) para mejora estetica facial en tiempo real, publicado por el usuario neurarank en Hugging Face. Se distribuye como un conjunto de subredes neuronales en formato ONNX (Opset 14) que se ejecutan indistintamente mediante CoreML, NNAPI, CUDA/TensorRT o CPUExecutionProvider, y esta disenado para procesar fotografia estatica y video webcam a 60 FPS sin dependencia de la nube.

El sistema combina redes ligeras (TinyTeethNet, DentalAestheticNet y StudentBeautyNet, todas por debajo del megabyte) con procesamiento algoritico clasico: separacion de frecuencias en tres bandas con filtro guiado para la piel, enrutado geometrico de contornos para labios, mapeo de landmarks malares para el colorete y deformacion de malla 3D para nariz y torso. El repositorio ocupa 0,2 GB e incluye un SDK de inferencia en Python, una aplicacion Gradio y una demo en Flutter para movil.

Su relevancia practica reside en el rendimiento declarado: 6,8 ms de latencia en Apple Silicon, 8,2 ms en GPU NVIDIA a 1080p y 12,4 ms en movil, con preservacion de resolucion nativa al 100 % y una ficha de QA que reporta cero pixeles de fuga de lengua sobre la mascara dental. La licencia Apache 2.0 permite uso comercial sin restricciones de atribucion mas alla de las habituales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conjunto de subredes neuronales ligeras (ONNX Opset 14) combinadas con procesamiento de imagen algoritico: separacion de frecuencias en 3 bandas, filtro guiado, enrutado geometrico de contornos y deformacion de malla 3D |
| Parametros totales | No disponible (los binarios individuales miden entre 408 KB y 948 KB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | No disponible; los pesos se distribuyen en ONNX Opset 14 y se ejecutan con CoreML, NNAPI, CUDA/TensorRT y CPUExecutionProvider |
| Idiomas soportados | en, vi |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX (Opset 14); integracion con CoreML y NNAPI |

## Arquitectura y entrenamiento

El motor no es un unico modelo generativo sino una arquitectura modular de estudiantes neuronales especializados por zona anatomica. La model card cita explicitamente `tiny_teeth_net.onnx` (408 KB), `tiny_teeth_net_candidate.onnx` (408 KB), `student_beauty_net.onnx` (756 KB) y `dental_aesthetic_net.onnx` (948 KB), todos en ONNX Opset 14 y ejecutables en CoreML, NNAPI y CPU. Sobre esas redes se superpone una capa de procesamiento deterministico: separacion de frecuencias en tres bandas con filtro guiado para la piel, enrutado geometrico de contorno con crominancia Lab para los labios, mapeo de landmarks malares para el colorete, y deformacion de malla facial 3D para el remodelado de nariz y torso.

La model card describe los pesos como "trained production weights" y menciona un diseno "zero-leakage" para el modulo dental, orientado a evitar que la mascara de dientes invada lengua o encias. No se detallan el numero de tokens ni la composicion del dataset de entrenamiento, ni se documenta el uso de RLHF, DPO o tecnicas de alineacion, que por otra parte no aplican a un modelo de vision de este tipo. Tampoco se especifica si hubo destilacion supervisada desde un modelo mayor, aunque la nomenclatura "student" y "candidate" sugiere ese enfoque.

## Capacidades

- Mejora dental: blanqueamiento translucido de marfil, elevacion de sombras profundas y correccion de dientes oscuros, con gating de oclusion para evitar sangrado hacia lengua y encias.
- Motor de piel: supresion de acne y marcas, armonizacion de tono y retencion de microporo mediante separacion de frecuencias en tres bandas y filtro guiado.
- Motor de labios: preservacion de pliegues del bermellon a multiples escalas, acabado mate o brillo y gating de oclusion dental.
- Motor de colorete: elevacion natural de tono sobre landmarks malares con exclusion del limite orbitario y mezcla gaussiana.
- Ojos y cejas: blanqueo de esclera, aumento de contraste del iris, reduccion de ojeras y densidad de cejas.
- Remodelado de nariz: adelgazamiento de alas, proyeccion de punta y ajuste de ancho y altura del puente mediante deformacion de malla facial 3D, con preservacion bit-exacta del fondo.
- Remodelado de torso: aislamiento de ROI corporal mediante estimacion de pose, aumento de busto, elevacion y recogida, con estabilidad temporal entre fotogramas.
- Procesamiento en tiempo real: streaming webcam a 60 FPS y procesado de fotografia estatica con preservacion del 100 % de la resolucion nativa.
- Ejecucion local sin nube en Apple Silicon, GPU NVIDIA, movil iOS/Android y CPU x86_64.
- No dispone de generacion de texto, razonamiento, codigo, tool calling ni capacidades de agente; es exclusivamente un modelo de imagen y video.

## Casos de uso

- Filtros de belleza en aplicaciones de videollamada y redes sociales: el motor procesa el flujo de webcam a 60 FPS con latencias de 6,8 a 12,4 ms segun plataforma, lo que permite aplicar la mejora en el dispositivo sin enviar video a servidores y sin acumulacion de cola en la ingesta.
- Edicion fotografica de retrato en aplicaciones de escritorio y movil: el SDK en Python expone `UnifiedInferenceAPI.process_image` con un contrato de configuracion por modulo (dientes, piel, labios, colorete, ojos, nariz), de modo que un editor puede ofrecer ajustes granulares manteniendo la resolucion nativa de la foto.
- Retoque automatizado en flujos de produccion fotografica: al preservar el 100 % de la resolucion nativa (verificado a 1280x720 en los tres estados de apertura bucal de la ficha de QA), el motor puede integrarse como paso previo a la exportacion en lotes de sesiones de estudio.
- Blanqueamiento dental en aplicaciones de salud y estetica dental: el modulo `TinyTeethNet` + `DentalAestheticNet` reporta cero pixeles de fuga de lengua en los tres estados evaluados, lo que lo hace apto para previsualizaciones de tratamiento donde el sangrado de mascara resultaria inaceptable.
- Procesamiento en el borde para privacidad y cumplimiento: al ejecutarse con CoreML, NNAPI o CPUExecutionProvider sin dependencia de la nube, encaja en escenarios con requisitos de residencia de datos o conectividad intermitente, como cabinas de fotos o terminales de retail.
- Demo interactiva y evaluacion de parametros: la aplicacion Gradio incluida (`python app.py`) expone streaming de webcam, galeria de QA estatica, control deslizante de comparacion y selector de modelo, util para que equipos de producto validen ajustes antes de integrar el SDK.
- Aplicaciones moviles multiplataforma: la demo en Flutter (`flutter_demo`) permite compilar para iOS y Android usando NNAPI y CoreML, con latencia declarada de 12,4 ms a 720p y 60 FPS, adecuada para apps de maquillaje virtual o previsualizacion de tratamientos.

## Benchmarks y rendimiento

La model card incluye una tabla de QA sobre fotografia real del autor con tres estados de apertura bucal:

| Foto / estado bucal | Resolucion nativa | Resolucion preservada | Cobertura dental | Fuga de lengua | Latencia CoreML | Estado |
|---|---|---|---|---|---|---|
| Estado 01 (apertura media) | 1280x720 | 100 % nativa | 1.366 px | 0 px (0,0 %) | 32,6 ms | Correcto |
| Estado 02 (guardia de lengua) | 1280x720 | 100 % nativa | 2.189 px | 0 px (0,0 %) | 35,5 ms | Correcto |
| Estado 03 (cavidad amplia) | 1280x720 | 100 % nativa | 1.673 px | 0 px (0,0 %) | 34,8 ms | Correcto |

Tabla de aceleracion por hardware declarada por el autor:

| Plataforma | Execution provider | Resolucion | FPS en streaming | Latencia |
|---|---|---|---|---|
| Apple Silicon (M1-M4) | CoreML (`CoreMLExecutionProvider`) | 720p HD | 60,0 FPS | 6,8 ms |
| GPU NVIDIA | CUDA / TensorRT | 1080p FHD | 60,0 FPS | 8,2 ms |
| Movil iOS / Android | CoreML / NNAPI | 720p HD | 60,0 FPS | 12,4 ms |
| CPU x86_64 | CPUExecutionProvider | 540p | 45,0 FPS | 18,5 ms |

No se han publicado resultados de benchmarks comparativos frente a otros modelos (FID, LPIPS, SSIM ni metricas de calidad perceptual) en la informacion disponible. Las cifras anteriores son mediciones de latencia y de QA de mascara reportadas por el propio autor, no evaluaciones independientes.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Los binarios ONNX individuales miden entre 408 KB y 948 KB, y el repositorio completo ocupa 0,2 GB, por lo que el modelo es compatible con entornos de muy baja memoria; la VRAM real dependera del tamano del fotograma de entrada y de las mallas 3D auxiliares.
- GPU recomendadas: el autor reporta ejecucion a 60 FPS en GPU NVIDIA con CUDA/TensorRT a 1080p (8,2 ms) y en Apple Silicon M1-M4 con CoreML a 720p (6,8 ms). No se especifica un modelo minimo de GPU.
- Compatibilidad con GPU de consumo: no se detalla, pero dado el tamano de los binarios (menos de 1 MB por subred) y la latencia declarada, es razonable esperar ejecucion en GPU de consumo; no obstante, el autor no publica mediciones en RTX 4090 ni en tarjetas equivalentes.
- Movil: CoreML en iOS y NNAPI en Android, con 12,4 ms de latencia a 720p y 60 FPS.
- CPU: CPUExecutionProvider a 540p con 45 FPS y 18,5 ms.
- Opciones de despliegue: ONNX Runtime con CoreMLExecutionProvider, NNAPI, CUDA/TensorRT y CPUExecutionProvider; aplicacion Gradio (`python app.py`, puerto 7860); demo Flutter (`flutter_demo`); SDK Python (`beauty_engine.pipeline.unified_inference.UnifiedInferenceAPI`). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de vision de este tipo.
- Latencia y throughput: 60 FPS en Apple Silicon, NVIDIA y movil; 45 FPS en CPU x86_64. La model card afirma una latencia de ingesta a pantalla inferior a 16 ms sin acumulacion de cola.

## Comparativa con modelos similares

No se han publicado comparativas con modelos de la misma categoria en la informacion disponible. El autor no referencia alternativas de mejora facial en tiempo real (por ejemplo, filtros de belleza basados en GAN o en difusion) ni ofrece metricas cruzadas. Los datos disponibles se limitan a las mediciones propias de latencia y QA descritas en la seccion anterior.

| Criterio | Neuvy Fusion V2.4 | Alternativas comparables |
|---|---|---|
| Parametros | Subredes de 408 KB a 948 KB | No disponible |
| Contexto | No aplica (vision) | No disponible |
| Rendimiento | 60 FPS, 6,8-12,4 ms segun plataforma | No disponible |
| Licencia | Apache 2.0 | No disponible |
| Disponibilidad | Hugging Face, ONNX + CoreML + Flutter | No disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos demograficos ni evaluaciones sobre distintos tonos de piel, etnias, edades o generos. El entrenamiento se describe sobre fotografia real del autor, lo que sugiere un conjunto de validacion muy reducido y potencialmente no representativo.
- Riesgo de artefactos: las deformaciones de malla 3D para nariz y torso, y el blanqueamiento dental, pueden producir artefactos en poses extremas, oclusiones parciales u oclusiones dentales no cubiertas por los tres estados de QA publicados. El modulo de torso (estimacion de pose y deformacion de malla) es especialmente sensible a oclusiones y a ropa.
- Limitaciones de contexto e idioma: el modelo no procesa lenguaje; los idiomas declarados (en, vi) se refieren a la documentacion y a la interfaz de la aplicacion Gradio, no a capacidades linguisticas del modelo. La documentacion esta mayoritariamente en ingles.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con las obligaciones habituales de incluir el aviso de licencia y el archivo NOTICE si existe. No se han identificado clausulas adicionales en la informacion disponible.
- Caveats para produccion: las metricas de rendimiento y de QA son autodeclaradas por el autor y no han sido verificadas de forma independiente. El modelo tiene 0 descargas y 0 likes en Hugging Face en el momento de la consulta, y el repositorio se creo y actualizo en noviembre de 2026, por lo que carece de historial de uso en produccion. La URL de clonado de la model card (`neuvy-fusion/universal-realtime-beauty-engine`) no coincide con el ID del repositorio en Hugging Face (`neurarank/universal-realtime-beauty-engine`), lo que puede causar errores al seguir las instrucciones de instalacion.
- La model card no detalla el pipeline de entrenamiento, los datos utilizados ni las metricas de calidad perceptual, lo que dificulta evaluar la robustez del modelo fuera de las condiciones de prueba del autor.

## Enlaces

- Hugging Face: https://huggingface.co/neurarank/universal-realtime-beauty-engine
- Repositorio citado en la model card (URL de clonado): https://huggingface.co/neuvy-fusion/universal-realtime-beauty-engine
- Recursos incluidos en el repositorio: `assets/before_after_comparison.png`, `assets/realtime_screencast_demo.gif`, `assets/realtime_beauty_demo.mp4`, `assets/mask_decomposition_grid.png`
- Aplicacion Gradio incluida: `app.py` (puerto 7860)
- Demo movil incluida: `flutter_demo/`
- SDK Python incluido: `beauty_engine/pipeline/unified_inference.py` y `beauty_engine/pipeline/config_contract.py`
