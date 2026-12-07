# ossia-music/beat-this-onnx

## Resumen

Beat This! final0 ONNX es una conversión a formato ONNX del checkpoint oficial `final0` del sistema de detección de beats y downbeats Beat This!, desarrollado originalmente por el grupo CPJKU (Foscarin, Schlüter y Widmer) y presentado en ISMIR 2024. Esta conversión la publica el usuario `ossia-music` para integrar el modelo en el reproductor y entorno de composición Ossia, y no constituye una release oficial de los autores originales.

El modelo resuelve la tarea de beat tracking y downbeat tracking: a partir de audio musical mono a 22.050 Hz, predice la posición temporal de los pulsos musicales (beats) y de los acentos de compás (downbeats). Se distribuye como dos grafos ONNX en FP32: un frontend log-mel (`logmel.onnx`, 4,4 MB) y el modelo principal (`beat_this_final0.onnx`, 83,1 MB), que devuelve logits por frame a 50 fps.

Su relevancia es práctica: permite ejecutar el modelo sin PyTorch, con ONNX Runtime, y el autor documenta una validación numérica frente al checkpoint original con diferencias máximas de logits de 0,000089. No se ha reentrenado ni cuantizado el modelo; el cambio principal es la sustitución del STFT oficial por una convolución DFT real equivalente para permitir la exportación a ONNX.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal profunda para beat/downbeat tracking (detalles internos no disponibles en la información proporcionada) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | Entrada de audio de 1 segundo a 20 minutos en Ossia; chunks de hasta 1.500 frames (50 fps) |
| Tipos de cuantizacion | FP32 únicamente (sin cuantización) |
| Idiomas soportados | en (la tarea es audio musical, no texto) |
| Licencia | MIT |
| Formato de pesos | ONNX (dos grafos: `logmel.onnx` y `beat_this_final0.onnx`) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo original (capas, atención, tamaño de embedding). Lo que sí se documenta es el pipeline de inferencia: un frontend log-mel que acepta audio FP32 `[1, samples]` a 22.050 Hz mono y produce `mel` FP32 `[frames, 128]` a 50 frames por segundo, seguido del modelo principal que acepta `mel` FP32 `[1, frames, 128]` y devuelve `beat_logits` y `downbeat_logits`, ambos FP32 `[1, frames]`. El batch size está fijado a 1 y el frontend usa reflection padding, por lo que el audio debe superar las 512 muestras.

No ha habido reentrenamiento ni cuantización de pesos en esta conversión. La modificación técnica relevante es que el frontend log-mel reemplaza el STFT oficial por una convolución DFT real equivalente, necesaria para la exportación a ONNX, lo que introduce pequeñas diferencias en coma flotante. Los logits no son directamente timestamps: se requiere chunking con solapamiento y un postprocesador de picos (el postprocesador mínimo oficial) para obtener beats y downbeats.

## Capacidades

- Detección de beats (pulsos musicales) sobre audio monofónico a 22.050 Hz.
- Detección de downbeats (primer pulso de cada compás).
- Procesamiento de fragmentos de audio de 1 segundo a 20 minutos mediante chunks solapados de hasta 1.500 frames.
- Salida de logits por frame a 50 fps, compatible con el postprocesador oficial de Beat This!.
- Ejecución sin PyTorch mediante ONNX Runtime.
- No soporta tool calling, agentes, visión, audio a texto ni capacidades multilingües de texto: es un modelo especializado exclusivamente en análisis rítmico.

## Casos de uso

- Sincronización rítmica en DAWs y entornos de composición: Ossia lo integra para alinear clips, loops y eventos musicales a la rejilla de beats y downbeats detectada en el audio.
- Análisis musical automatizado: extraer la estructura rítmica de grabaciones para estudios musicológicos o generación de anotaciones de referencia.
- Generación de partituras y transcripción rítmica: usar los timestamps de beats y downbeats como base para cuantizar notas detectadas por otros modelos.
- Mezcla automática y DJing: detectar downbeats para alinear transiciones entre pistas y construir rejillas de compás fiables.
- Sincronización audiovisual: alinear vídeo o efectos a los pulsos de una banda sonora en pipelines de postproducción.
- Investigación en MIR (Music Information Retrieval): servir como baseline ejecutable en ONNX Runtime para comparar sistemas de beat tracking sin depender de PyTorch.
- Aplicaciones de ritmo en tiempo casi real: con chunks de 1.500 frames y latencias de ~0,105 s por extracto de 10 s en CPU, es viable en herramientas interactivas de escritorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo incluye comprobaciones de conversión (no de precisión frente a anotaciones):

| Prueba | Resultado |
|---|---|
| Diferencia máxima absoluta del frontend frente a PyTorch | 0,000219 |
| Diferencia máxima absoluta de logits extremo a extremo | 0,000089 |
| Diferencia máxima de logits con entradas de 13, 51, 127, 512 y 1.500 frames | < 0,001 |
| Diferencia máxima de activación frente a la exportación comunitaria en Ossia (~60 s de piano) | 0,000034 |
| Tiempo CPU solo modelo, extractos de 10 s (3 ejecuciones) | 0,105–0,106 s (esta exportación) |
| Tiempo CPU solo modelo, extractos de 10 s (3 ejecuciones) | 0,105–0,106 s (exportación comunitaria) |
| Tiempo CPU solo modelo, extractos de 10 s (3 ejecuciones) | 0,059–0,065 s (PyTorch oficial) |

Estas cifras son comprobaciones de conversión y tiempos de inferencia parciales, no métricas de exactitud (F-measure, etc.).

## Requisitos de hardware

- VRAM estimada: no disponible; el modelo es pequeño (83 MB de pesos FP32) y puede ejecutarse en CPU.
- GPU recomendadas: no se especifican; el autor solo valida CPU en macOS arm64. Cualquier GPU compatible con ONNX Runtime (CUDA, DirectML, CoreML) podría usarse, pero no está verificado.
- GPU de consumo: por tamaño de pesos, cabría en cualquier GPU de consumo moderna, aunque no hay validación publicada.
- Despliegue: ONNX Runtime (versión validada 1.23.2) y el worker Rust de Ossia; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: ~0,105 s por extracto de 10 s en CPU macOS arm64 con 4 hilos, sin incluir carga, todas las vistas de tempo de Ossia ni procesamiento de pista completa.
- Plataformas validadas: solo macOS arm64; Windows, Linux y GPU no están verificados.

## Comparativa con modelos similares

| Modelo | Formato | Licencia | Contexto/entrada | Estado de validación |
|---|---|---|---|---|
| Beat This! final0 ONNX (esta ficha) | ONNX FP32 | MIT | Audio 1 s–20 min, chunks de 1.500 frames | Validado en macOS arm64 CPU |
| Beat This! final0 oficial (PyTorch) | PyTorch checkpoint | MIT | Audio variable | Referencia oficial; 0,059–0,065 s por 10 s en CPU |
| Exportación comunitaria `nilsbc/beat-this-onnx` | ONNX | no disponible en la información | no disponible | Usada actualmente por Ossia; comparada con diferencias de 0,000034 |

No se dispone de datos de benchmarks que permitan comparar exactitud con otros sistemas de beat tracking.

## Limitaciones y advertencias

- No es una release oficial de los autores originales; es una conversión de terceros.
- Solo se ha validado en macOS arm64 con CPU de 4 hilos; no hay evidencia de funcionamiento en Windows, Linux o GPU.
- El batch size está fijado a 1 y las entradas de formas distintas a las probadas (13, 51, 127, 512 y 1.500 frames) no están establecidas como soportadas.
- Los logits no son timestamps: requieren chunking con solapamiento y postprocesado de picos; sin ello la salida no es utilizable.
- El audio debe ser mono a 22.050 Hz y superar las 512 muestras; el frontend usa reflection padding.
- La sustitución del STFT por convolución DFT introduce diferencias numéricas pequeñas pero no nulas frente a PyTorch.
- La reproducibilidad byte a byte solo se verificó en el mismo entorno macOS; no se garantiza entre sistemas operativos o versiones de dependencias.
- Los pesos originales son MIT, pero los autores advierten de que algunos ficheros de entrenamiento tienen copyright o licencias limitadas; el usuario debe evaluar su caso de uso.
- Riesgo de alucinación y sesgos: no aplica en el sentido de texto; el riesgo es de detección errónea en música con tempo ambiguo, rubato extremo o mezclas complejas, no cuantificado en la información disponible.
- No se han publicado métricas de exactitud (F-measure) para esta exportación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ossia-music/beat-this-onnx
- Repositorio oficial de código: https://github.com/CPJKU/beat_this
- Commit oficial referenciado: https://github.com/CPJKU/beat_this/tree/b95c8ab0c58c2d9fcfd40508ae8dffbc05ac4f5c
- Checkpoint oficial `final0.ckpt`: https://cloud.cp.jku.at/public.php/dav/files/7ik4RrBKTS273gp/final0.ckpt
- Declaración de licencia upstream: https://github.com/CPJKU/beat_this#license
- Exportación comunitaria ONNX: https://huggingface.co/nilsbc/beat-this-onnx/tree/0d66b58ee1b3b42ec5e82334949626295f3ed82b
- Ossia: https://github.com/micooz/ossia
- Paper: Foscarin, Schlüter y Widmer, "Beat This! Accurate Beat Tracking Without DBN Postprocessing", ISMIR 2024 (cita disponible en el repositorio upstream).
