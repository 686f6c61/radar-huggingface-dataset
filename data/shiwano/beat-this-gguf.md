# shiwano/beat-this-gguf

## Resumen

Beat This! es un modelo de seguimiento de pulsos y tiempos fuertes (beat y downbeat tracking) para grabaciones musicales, desarrollado originalmente por el Institute of Computational Perception de la Universidad Johannes Kepler de Linz (CPJKU). Esta ficha corresponde a la conversión comunitaria a formato GGUF realizada por el usuario shiwano para su uso con el runtime audio.cpp, una implementación en C/C++ orientada a inferencia de audio.

El modelo resuelve la tarea de music information retrieval (MIR) consistente en detectar la posición temporal de cada pulso musical y de los tiempos fuertes (inicio de compás) en un fichero de audio. La innovación principal del trabajo original es que prescinde del postprocesado con redes bayesianas dinámicas (DBN), tradicionalmente usado en esta tarea, logrando mayor precisión con una arquitectura transformer sobre espectrogramas.

La conversión incluye dos variantes: un modelo por defecto con transformer de dimensión 512 (77,3 MiB) y un modelo compacto de dimensión 128 (8,0 MiB). El repositorio ocupa 0,1 GB y los pesos completos suman 20.251.696 parámetros. La relevancia actual radica en que permite ejecutar un modelo de MIR de calidad estado del arte en CPU sin dependencias de Python ni PyTorch, integrándolo en pipelines de audio nativos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer sobre características de audio (espectrograma), sin postprocesado DBN |
| Parametros totales | 20.251.696 (variante final0; small0 no disponible) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio procesada por el frontend; no se especifica en la información) |
| Tipos de cuantizacion | F32 (GGUF) |
| Idiomas soportados | zxx (sin contenido lingüístico; audio musical) |
| Licencia | MIT |
| Formato de pesos | GGUF (generado para audio.cpp / ggml) |

## Arquitectura y entrenamiento

El modelo original Beat This! emplea una arquitectura transformer que opera sobre representaciones de audio (espectrogramas) para predecir, en cada instante temporal, la probabilidad de pulso y de tiempo fuerte. A diferencia de los sistemas clásicos de beat tracking que combinan un modelo de observación con un postprocesado DBN para imponer restricciones de tempo y compás, Beat This! elimina esa etapa y confía en la propia capacidad del transformer para modelar la estructura rítmica global. El resultado es un pipeline más simple y, según el paper, más preciso.

La información disponible no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO (poco habituales en tareas de MIR). La conversión a GGUF preserva los pesos en precisión F32 junto con la configuración y la especificación del modelo para audio.cpp. El frontend mezcla el audio a mono a 22.050 Hz y el modelo aplica el postprocesador `minimal` del proyecto original, sin DBN. Para comparativas en CUDA frente a la referencia F32 se recomienda fijar `NVIDIA_TF32_OVERRIDE=0`.

## Capacidades

- Detección de pulsos (beats) en grabaciones musicales, con marcas temporales en segundos.
- Detección de tiempos fuertes (downbeats), es decir, inicio de compás.
- Salida en formato JSON con listas de timestamps para beats y downbeats.
- Procesamiento offline de audio mediante la tarea `midi` de audio.cpp.
- Ejecución en CPU con múltiples hilos (`--threads`), sin requerir GPU.
- Dos variantes de compromiso precisión/tamaño: `final0` (512 dimensiones) y `small0` (128 dimensiones).
- No soporta generación de texto, tool calling, agentes ni capacidades multilingües: es un modelo especializado exclusivamente en análisis rítmico de audio.

## Casos de uso

- Sincronización de reproductores musicales: el modelo genera marcas de beat y downbeat que permiten animar visualizaciones, luces o efectos al ritmo de la canción en tiempo real o en postprocesado.
- Análisis musicológico automatizado: extracción de tempo y estructura de compás a partir de los timestamps de downbeats para estudios de corpus musicales.
- Edición automática de vídeo y DJ: alineación de cortes y transiciones con los tiempos fuertes detectados, evitando cortes a contratiempo.
- Etiquetado de datasets de audio: generación masiva de anotaciones rítmicas para entrenar o evaluar otros modelos de MIR sin depender de anotadores humanos.
- Aplicaciones de fitness y danza: detección de pulsos para sincronizar instrucciones o métricas de movimiento con el ritmo de la música.
- Integración en pipelines nativos en C/C++: al ejecutarse con audio.cpp en CPU, puede embeberse en herramientas de escritorio o servidores sin stack Python, reduciendo dependencias y huella de despliegue.
- Análisis de grandes volúmenes de audio en servidores sin GPU: la variante `small0` (8 MiB) permite procesar lotes amplios en CPU con bajo consumo de memoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El paper asociado (arXiv:2407.21658, ISMIR 2024) reporta métricas de beat y downbeat tracking, pero no se incluyen cifras concretas en la información proporcionada para esta ficha.

## Requisitos de hardware

- VRAM estimada: no aplica en modo CPU; en GPU, el modelo `final0` en F32 ocupa aproximadamente 77 MiB de pesos, por lo que la VRAM necesaria es mínima (inferior a 1 GB incluyendo buffers).
- GPU recomendadas: cualquier GPU con soporte CUDA es suficiente; no se requiere hardware de gama alta. Para la referencia F32 en CUDA se recomienda `NVIDIA_TF32_OVERRIDE=0`.
- Cabe holgadamente en cualquier GPU de consumo (RTX 3060, RTX 4090, etc.) e incluso en iGPU.
- Opciones de despliegue: `audiocpp_cli` de audio.cpp con `--family beat_this`, backend `cpu` (o CUDA), parámetro `--threads` para paralelismo. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la información proporcionada. El procesamiento es offline sobre ficheros de audio completos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Beat This! (final0, GGUF) | 20,25 M | no disponible | Beat/downbeat tracking | MIT | GGUF para audio.cpp |
| Beat This! (small0, GGUF) | no disponible (8 MiB) | no disponible | Beat/downbeat tracking | MIT | GGUF para audio.cpp |
| Beat This! original (PyTorch) | 20,25 M (final0) | no disponible | Beat/downbeat tracking | MIT | Checkpoints PyTorch en CPJKU |
| Madmom (DBN-based) | no disponible | no disponible | Beat/downbeat tracking | BSD (proyecto original) | Python |

La comparación con madmom es cualitativa: Beat This! prescinde del postprocesado DBN que madmom utiliza, lo que simplifica el pipeline. No se dispone de cifras comparativas de rendimiento en la información proporcionada.

## Limitaciones y advertencias

- Modelo especializado exclusivamente en audio musical: no genera texto ni responde a instrucciones.
- El frontend fuerza audio mono a 22.050 Hz; otras frecuencias de muestreo requieren remuestreo previo (se recomienda libsoxr).
- La salida depende del postprocesador `minimal` sin DBN; no se aplican restricciones explícitas de tempo o compás.
- Riesgo de errores en música con cambios de tempo abruptos, compases irregulares o grabaciones de baja calidad, aunque no se cuantifica en la información disponible.
- La licencia MIT permite uso comercial, pero se debe mantener la atribución al CPJKU (copyright 2024 Institute of Computational Perception, JKU Linz).
- Es una conversión comunitaria: la fidelidad numérica frente a la referencia PyTorch puede variar; en CUDA conviene desactivar TF32 para comparativas exactas.
- Requiere una build de audio.cpp que incluya el loader `beat_this`; versiones anteriores pueden no reconocer la familia.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/shiwano/beat-this-gguf
- Paper: https://arxiv.org/abs/2407.21658
- Repositorio original: https://github.com/CPJKU/beat_this
- Commit de referencia: https://github.com/CPJKU/beat_this/tree/b95c8ab0c58c2d9fcfd40508ae8dffbc05ac4f5c
- Runtime audio.cpp: https://github.com/0xShug0/audio.cpp
- Checkpoint final0: https://cloud.cp.jku.at/public.php/dav/files/7ik4RrBKTS273gp/final0.ckpt
- Checkpoint small0: https://cloud.cp.jku.at/public.php/dav/files/7ik4RrBKTS273gp/small0.ckpt
