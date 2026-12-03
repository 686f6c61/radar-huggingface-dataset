# shubhampatle/ParallelInstanceDecoding-LocateAnything-3B

## Resumen

ParallelInstanceDecoding-LocateAnything-3B es un modelo de visión-lenguaje especializado en localización de objetos en imágenes aéreas y de teledetección. Lo desarrolla el autor independiente shubhampatle (usuario de Hugging Face) como parte del trabajo *Parallel Instance Decoding for Language-Guided Localization in Aerial Images*, y se construye mediante ajuste fino completo del modelo base nvidia/LocateAnything-3B. Resuelve un problema concreto: dada una referencia textual (una clase o una expresión), devolver las direcciones (puntos) de todas las instancias que coinciden y, en una segunda pasada, las cajas horizontales de cada instancia de forma paralela e independiente.

La innovación central es el método Parallel Instance Decoding (PID), cuyo nombre interno en el código es `refwave`. En lugar de generar cajas de forma autorregresiva secuencial, el modelo predice primero un punto por instancia y después todas las cajas en una única pasada de decodificación paralela, usando una máscara de atención aislada por instancia que impide que cada caja dependa de las demás. Esto reduce la dependencia entre objetos y acelera la inferencia en escenas con muchas instancias.

El modelo tiene 3.517.975.280 parámetros, combina un codificador visual MoonViT-SO-400M con un modelo de lenguaje Qwen2.5-3B y está pensado para detección condicionada por categoría, grounding de expresiones referidas y pointing en imágenes aéreas. Su relevancia actual radica en que aborda tareas de teledetección y observación de la Tierra con un enfoque de decodificación paralela poco habitual en modelos de grounding visual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje con codificador MoonViT-SO-400M y LLM Qwen2.5-3B; decodificación paralela de instancias (PID) |
| Parametros totales | 3.517.975.280 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (image_token_limit de 6000 parches pre-fusión en evaluación) |
| Tipos de cuantizacion | no disponible (checkpoint publicado en BF16 safetensors) |
| Idiomas soportados | en |
| Licencia | nvidia-license (other) |
| Formato de pesos | safetensors (BF16) con código del modelo LocateAnything (trust_remote_code) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de visión-lenguaje: un codificador visual MoonViT-SO-400M procesa la imagen aérea y un proyector conecta las representaciones visuales con un modelo de lenguaje Qwen2.5-3B, que genera las salidas en forma de tokens de coordenadas discretas en el rango [0, 1000] normalizadas sobre la imagen. La decodificación se estructura en dos rondas: una primera donde se generan las direcciones (puntos) de todas las instancias que coinciden con la referencia, y una segunda donde se predicen las cajas horizontales de todas las direcciones en una sola pasada paralela. La máscara de atención aislada por instancia permite que cada caja atienda a la imagen completa, a su referencia y a su propia dirección, pero no a las demás cajas.

El entrenamiento consistió en un ajuste fino completo de los 3.517.975.280 parámetros (MoonViT, proyector, modelo Qwen y cabeza de salida), sin adaptadores, en dos etapas curriculares de dos épocas cada una. La etapa 1 (gruesa) usó 116.386 episodios y 7.276 actualizaciones del optimizador; la etapa 2 (densa, con replay) usó 39.851 episodios y 2.492 actualizaciones, inicializada desde el mejor checkpoint de la etapa 1. Cada episodio entrena ambas rondas con las dos pérdidas ponderadas por igual. Se emplearon ocho GPU, un episodio por GPU y cuatro pasos de acumulación (lote efectivo 32), pesos en FP32 con autocast BF16, AdamW con weight decay 0.01, calentamiento del 3% y schedule coseno, con semilla 20260908. Las tasas de aprendizaje fueron 2e-6 y 1e-6 para el modelo Qwen en las etapas 1 y 2, 1e-6 y 5e-7 para la cabeza de salida, 1e-6 para MoonViT y 1e-5 para el proyector.

## Capacidades

- Detección de objetos condicionada por categoría en imágenes aéreas y de teledetección, con cajas horizontales.
- Grounding de expresiones referidas: localización de objetos a partir de una frase descriptiva.
- Pointing: devolución directa de las direcciones (puntos) de las instancias, sin pasar por la ronda de cajas.
- Decodificación paralela de múltiples instancias en una sola pasada gracias a la máscara de atención aislada por instancia.
- Generación de tokens de coordenadas discretas en [0, 1000] normalizadas sobre la imagen.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas al inglés (idioma declarado: en).
- Capacidad especial: modo de dos rondas (direcciones y luego cajas) con prompts específicos por interfaz.

## Casos de uso

- Inventario de infraestructuras en imágenes satelitales: solicitar por categoría (por ejemplo, "barcos" o "edificios") y obtener las cajas de todas las instancias en una sola pasada, aprovechando la decodificación paralela para escenas densas.
- Monitorización medioambiental: detectar instancias de una clase concreta en imágenes de observación de la Tierra (DIOR, DOTAv2) para seguimiento de cambios en cubierta vegetal o masas de agua.
- Búsqueda por expresión referida en ortofotos: localizar un objeto descrito con una frase ("el avión estacionado junto a la terminal") mediante grounding de expresiones referidas.
- Anotación asistida de datasets de teledetección: usar el modo pointing para preetiquetar puntos de instancias y acelerar el etiquetado humano en pipelines de datos.
- Análisis de imágenes de drones: detección condicionada por categoría sobre imágenes aéreas de baja altitud para tareas de inspección o agricultura de precisión.
- Integración en sistemas de evaluación de modelos de grounding: el checkpoint sirve como referencia reproducible para comparar métodos de decodificación paralela frente a decodificación autorregresiva en benchmarks como DIOR-RSVG o VRSBench-VG.

## Benchmarks y rendimiento

| Tarea | Benchmark | Métrica | PID |
|---|---|---|---|
| Detección | DIOR | F1@0.50 / mF1 | 82,24 / 65,91 |
| Detección | DOTAv2 | F1@0.50 / mF1 | 66,90 / 42,68 |
| Grounding | DIOR-RSVG | Acc@0.5 / mIoU | 78,99 / 70,59 |
| Grounding | VRSBench-VG | Acc@0.5 / mIoU | 76,25 / 65,11 |
| Pointing | DIOR / DOTAv2 | F1@Point | 85,31 / 68,28 |
| Pointing | DIOR-RSVG / VRSBench-VG | F1@Point | 83,64 / 86,53 |

No se han publicado en la información disponible resultados comparativos frente a otros modelos en estos mismos benchmarks.

## Requisitos de hardware

- VRAM estimada para inferencia: con 3.517.975.280 parámetros en BF16, los pesos ocupan aproximadamente 7 GB; sumando activaciones y el codificador visual se recomienda al menos 16 GB de VRAM.
- GPU recomendadas: A100, H100 o GPUs con 24 GB o más para inferencia cómoda en BF16.
- Cabe en GPU de consumo: sí, en tarjetas con 24 GB (por ejemplo, RTX 3090 o RTX 4090) en BF16; en GPUs con menos VRAM sería necesaria cuantización, no documentada en la información disponible.
- Opciones de despliegue: el autor indica usar el código del repositorio PID con `transformers==4.57.1`, `torch==2.5.1` y CUDA 12.1, cargando el modelo con `trust_remote_code=True`. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles. La configuración de evaluación usa `image_token_limit=6000`, `class_wave=18`, `box_wave=200`, `max_new_tokens=16384`, temperatura 0.7, top_p 0.9, repetition_penalty 1.1, modo de generación híbrido, `attn_implementation=sdpa` y dtype bfloat16.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ParallelInstanceDecoding-LocateAnything-3B | 3.517.975.280 | no disponible | Detección, grounding y pointing en imágenes aéreas | nvidia-license | Hugging Face |
| nvidia/LocateAnything-3B (modelo base) | no disponible en la información | no disponible | Localización visual general | nvidia-license | Hugging Face |
| Otros modelos de grounding en teledetección | no disponible | no disponible | Grounding referido | no disponible | no disponible |

No se dispone de datos de rendimiento comparativos entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al entrenarse sobre datasets de teledetección (DIOR, DOTAv2, DIOR-RSVG, VRSBench-VG), puede heredar sus sesgos de cobertura geográfica y de clases.
- Riesgo de alucinación: el modelo puede devolver cajas o direcciones para instancias inexistentes; el prompt de la ronda de cajas incluye una salida `None` para objetos ausentes, pero no se documenta su fiabilidad.
- Limitaciones de contexto e idioma: solo se declara inglés; el contexto de imagen se limita a `image_token_limit=6000` parches pre-fusión en la configuración de evaluación.
- Restricciones de licencia: la licencia es nvidia-license, derivada del modelo base; es necesario revisar sus términos antes de cualquier uso comercial.
- Caveat para producción: el checkpoint requiere el código del repositorio PID para la inferencia de dos rondas; `AutoModel.from_pretrained` carga la arquitectura pero no implementa el flujo completo. Las versiones de `torch` y `transformers` están fijadas.
- Coordenadas en el rango discreto [0, 1000]: la precisión está limitada por esta cuantización.
- El checkpoint seleccionado corresponde a la actualización 2.400 de la etapa 2, elegido por pérdida de validación; el checkpoint de entrenamiento original tiene SHA-256 `a1f8da46db0b3447b59900a848b035a11aeefa5b465f7a5faf6e2e64f52aedf3`, registrado en `refwave_export.json`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shubhampatle/ParallelInstanceDecoding-LocateAnything-3B
- Código: https://github.com/shubhamrpatle/PID
- Página del proyecto: https://shubhamrpatle.github.io/PID/
- Modelo base: https://huggingface.co/nvidia/LocateAnything-3B
- Guía de evaluación: https://github.com/shubhamrpatle/PID/blob/main/docs/EVALUATION.md
- Evaluación del paper: https://github.com/shubhamrpatle/PID/blob/main/paper_evaluation/README.md
