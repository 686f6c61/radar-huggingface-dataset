# sparerlemming/caramel-2-windows

## Resumen

Caramel-2 for Windows es un port no oficial de Caramel-2, el modelo de sintesis de voz (text-to-speech) desarrollado por Cloudy y publicado bajo licencia Apache-2.0. El port, mantenido por el usuario sparerlemming, traduce la implementacion original de Apple MLX a PyTorch para que pueda ejecutarse en Windows y Linux sobre GPUs NVIDIA con CUDA, manteniendo los mismos pesos, las dos voces y los seis tonos del modelo original.

El modelo original esta destilado de VoxCPM2 de OpenBMB (Apache-2.0) y esta orientado a la generacion de voz en ingles con control de estilo (normal, thinking, happy, excited, serious, shout), pausas explicitas y hesitaciones naturales. El port no incluye los pesos: estos se descargan del repositorio original de Cloudy en Hugging Face.

La relevancia de este port radica en que elimina la dependencia de hardware Apple para ejecutar Caramel-2, permitiendo su despliegue en estaciones de trabajo con GPU NVIDIA consumer o profesional, con tiempos de inferencia notablemente inferiores a los reportados en el original sobre un M3 Pro.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de sintesis de voz destilado de VoxCPM2; el port usa PyTorch con CUDA graphs) |
| Parametros totales | no disponible (~2.3 GB de pesos) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | Pesos descargados del repositorio `naklecha/caramel-2` (formato no especificado en la informacion disponible) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo original. Se sabe que Caramel-2 esta destilado de VoxCPM2 de OpenBMB (Apache-2.0) y que el pipeline original se ejecuta en Apple MLX. El port a PyTorch reproduce fielmente todas las etapas del original: tokenizacion, 36 caches KV, pasos de flow matching, patch encoder, vocoder y mastering de audio, con una coincidencia de coseno de 0.9999 o superior frente a la implementacion MLX de referencia.

El port sustituye `mx.compile` por PyTorch con CUDA graphs (sin `torch.compile`), y reemplaza el paso de Opus del mastering (que el original hace con ffmpeg/libopus) por el codificador Opus de libsndfile via soundfile. La salida es audio float32 mono a 48 kHz ya masterizado. No se dispone de informacion sobre el dataset de entrenamiento, numero de tokens ni si hubo RLHF/DPO.

## Capacidades

- Sintesis de voz en ingles con dos voces: `caramel-2-female` y `caramel-2-male`.
- Seis tonos o estilos: `normal`, `thinking`, `happy`, `excited`, `serious` y `shout`.
- Control de pausas mediante etiquetas en el texto (`<p:200>`, `<p:500>`, `<p:900>`).
- Generacion de hesitaciones naturales escribiendolas directamente en el texto (`um,`, `I... I think so`).
- Modo streaming con latencia de primer audio inferior a 0.1 s en GPU ociosa.
- Control de calidad mediante `--best-of 1..4` (por defecto 4) y `--steps` (por defecto 16).
- Reproducibilidad mediante semilla (`--seed`, por defecto 697), aunque los seeds no coinciden con los del original en Mac.
- Ejecucion en GPU CUDA o fallback a CPU (`--device cpu|cuda`).
- Opcion de omitir el paso de Opus (`--no-opus`).
- API Python (`CaramelEngine`) para cargar el modelo una vez y sintetizar multiples lineas.

## Casos de uso

- Doblaje y locucion automatizada en ingles: el modelo permite generar lineas de voz con estilo controlado (happy, serious, shout) para videos, audiolibros o contenido formativo, ajustando pausas con etiquetas `<p:...>` para respetar el ritmo del guion.
- Asistentes de voz en tiempo real: el modo streaming con primer audio en menos de 0.1 s permite integrar el modelo en pipelines conversacionales donde la latencia percibida es critica.
- Prototipado de interfaces de voz en Windows: al ejecutarse sobre CUDA con PyTorch, equipos de desarrollo con GPUs NVIDIA pueden integrar TTS en aplicaciones de escritorio sin depender de hardware Apple.
- Generacion de audio para videojuegos y contenido interactivo: las dos voces y los seis tonos permiten producir variaciones de dialogo para NPCs o narradores con un unico modelo y pesos de ~2.3 GB.
- Pruebas de accesibilidad y lectura de texto: sintesis de articulos o mensajes en ingles con hesitaciones y pausas configurables para mejorar la naturalidad percibida.
- Evaluacion comparativa de implementaciones MLX frente a PyTorch: el port sirve como referencia para validar que una migracion de MLX a PyTorch mantiene la calidad (WER de 3.7% femenino y 4.6% masculino medido con Whisper large-v3-turbo frente al 3.06% y 4.13% del original).
- Generacion por lotes desde Python: la API `CaramelEngine` permite cargar el modelo una vez y sintetizar muchas lineas con distintos estilos y voces en un mismo proceso.

## Benchmarks y rendimiento

Rendimiento medido en una RTX 5070 Ti (16 GB) frente al original en un M3 Pro:

| Metrica | Port PyTorch (RTX 5070 Ti) | Original MLX (M3 Pro) |
|---|---|---|
| Linea de 32 palabras, best-of 1 | ~2.6 s + 0.3 s vocoder | 9.6 s |
| Linea de 32 palabras, best-of 4 (por defecto) | ~3.2 s + 0.9 s | 17.7 s |
| Streaming, primer audio | < 0.1 s en GPU ociosa | no disponible |
| Carga del modelo | 2-3 s | no disponible |
| VRAM en uso | ~2.9 GB (hasta 4.8 GB reservados) | no disponible |
| WER (Whisper large-v3-turbo, 11 lineas por voz, sin numeros) | 3.7% femenino / 4.6% masculino | 3.06% femenino / 4.13% masculino (model card original) |

Nota: las mediciones se realizaron en un unico PC; los numeros pueden variar segun el hardware.

## Requisitos de hardware

- VRAM estimada: ~2.9 GB en uso con hasta 4.8 GB reservados en una RTX 5070 Ti; se requiere una GPU NVIDIA con driver reciente para ejecucion CUDA.
- GPUs recomendadas: cualquier GPU NVIDIA con al menos ~5 GB de VRAM; las RTX 50xx necesitan una build de CUDA 12.8 o superior.
- Cabe en GPUs consumer: si, con al menos ~5 GB de VRAM disponibles (por ejemplo, RTX 3060 12 GB, RTX 4070, RTX 5070 Ti).
- Opciones de despliegue: script CLI `caramel_torch.py` y API Python `CaramelEngine`; no se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a un modelo TTS).
- Latencia y throughput: ~3.2 s + 0.9 s por linea de 32 palabras con best-of 4; primer audio en streaming < 0.1 s; carga del modelo 2-3 s.
- Requisitos de software: Python 3.10 o superior (probado en 3.12), PyTorch con CUDA, ~2.3 GB de pesos descargados de `naklecha/caramel-2`. No requiere ffmpeg.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Caramel-2 for Windows (este port) | TTS PyTorch/CUDA | Ingles | Apache-2.0 | Hugging Face (port) + pesos en `naklecha/caramel-2` | Port no oficial; 2 voces, 6 tonos, streaming |
| Caramel-2 original | TTS MLX | Ingles | Apache-2.0 | Hugging Face (`naklecha/caramel-2`) | Requiere Apple MLX; mismas voces y tonos |
| VoxCPM2 (OpenBMB) | TTS base | no disponible | Apache-2.0 | no disponible en la informacion proporcionada | Modelo del que Caramel-2 esta destilado |

No se dispone de datos comparativos de parametros, contexto ni benchmarks frente a otras alternativas TTS en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles; no hay capacidades multilingues documentadas.
- Los digitos y letras son un punto debil: la model card original reporta un 10.2% de errores de palabra para numeros y letras, y el port se comporta igual. Se recomienda escribir los numeros como palabras.
- Los seeds no son equivalentes a los del original en Mac: el ruido proviene del generador de PyTorch, por lo que un mismo seed produce tomas distintas entre plataformas (aunque repetibles en el mismo PC).
- El paso de Opus del mastering usa libsndfile en lugar de ffmpeg/libopus, con resultados cercanos pero no identicos al original.
- No se han probado: el fallback a CPU mas alla de un smoke test, tonos distintos de normal y happy, textos muy largos ni otras GPUs.
- Es un port no oficial; todo el credito del modelo corresponde a Cloudy y el mantenimiento del port no garantiza soporte.
- Riesgo de alucinacion en el sentido de pronunciacion erronea o artefactos de audio no documentados; no hay evaluacion exhaustiva publicada.
- Licencia Apache-2.0: permite uso comercial, pero deben conservarse los avisos de licencia y NOTICE de Cloudy.
- Los pesos no estan incluidos en el repositorio del port y deben descargarse por separado.

## Enlaces

- Repositorio del port: https://huggingface.co/sparerlemming/caramel-2-windows
- Modelo original Caramel-2: https://huggingface.co/naklecha/caramel-2
- Cloudy (autor original): https://cloudy.so
- PyTorch con CUDA (instalacion): https://pytorch.org/get-started/locally/
