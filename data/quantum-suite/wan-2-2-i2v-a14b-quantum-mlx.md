# quantum-suite/Wan-2.2-I2V-A14B-Quantum-MLX

## Resumen

Wan 2.2 I2V A14B Quantum MLX es una conversión cuantizada a 8 bits del modelo de generación de vídeo imagen-a-vídeo Wan-AI/Wan.2.2-I2V-A14B, publicada por el colectivo quantum-suite para su uso en Apple Silicon mediante la librería MLX. El modelo original, desarrollado por Wan-AI, transforma una imagen fija en un clip de vídeo corto guiado por un prompt de texto. Esta copia reduce el peso de 126 GB a 40,4 GB manteniendo la misma arquitectura, lo que la hace viable en equipos Mac con memoria unificada de gama alta.

La arquitectura es un mixture of experts de dos denoisers de 14B parámetros cada uno: un experto de alto ruido que actúa en los primeros pasos de denoising y un experto de bajo ruido que completa el resto, con un encoder de texto umT5-XXL y un VAE de 16 canales latentes. Solo un experto reside en memoria a la vez. El paquete incluye el LoRA Lightning de 4 pasos, que reduce la generación de 40 pasos de denoising a 4.

La relevancia de esta ficha es doble: por un lado, documenta una alternativa práctica para generar vídeo localmente en hardware Apple sin GPU dedicada; por otro, ilustra el estado del ecosistema MLX para modelos de difusión de vídeo de gran tamaño. El modelo no es una publicación oficial de Wan-AI y su uso está pensado exclusivamente para las aplicaciones de Quantum Suite, no para pipelines PyTorch o diffusers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of experts con dos denoisers de 14B (alto ruido y bajo ruido), encoder de texto umT5-XXL, VAE Wan 2.1 de 16 canales latentes |
| Parametros totales | 28B (dos expertos de 14B; solo uno cargado en memoria a la vez) |
| Parametros activos | 14B por paso de denoising (un experto activo en cada momento) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX affine 8-bit, group size 64 (variante `q8`, unica publicada) |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), mas LoRA en safetensors y tokenizer en formato umT5 |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Wan 2.2 para imagen-a-vídeo: un pipeline de difusión con dos expertos denoiser de 14B parámetros cada uno. El experto de alto ruido se encarga de los primeros pasos de denoising, donde la señal es más ruidosa, y el de bajo ruido completa los pasos finales. El encoder de texto es umT5-XXL (8-bit en esta copia) y el VAE es el de Wan 2.1 con 16 canales latentes. La generación se realiza a 16 fotogramas por segundo con resoluciones de 832 × 480 o 1248 × 720.

Esta copia concreta no entrena ni ajusta nada: es una conversión de pesos. Los denoisers y el encoder de texto se convierten a MLX affine 8-bit con group size 64 (todas las capas lineales grandes se cuantizan; embeddings, normas, biases y VAE no). El VAE se convierte de `.pth` a safetensors sin cambios de valor y el tokenizer es copia byte a byte. Los LoRA Lightning de 4 pasos son copias byte a byte de los ficheros de lightx2v y la aplicación los aplica en tiempo de ejecución sobre los pesos de 8 bits. La conversión la realiza Quantum Image Studio (`qis-bench convert wan`, commit `2a4307b`). El autor declara verificación contra el código oficial PyTorch en formas pequeñas para cada módulo y de extremo a extremo, con informe en `src/engine/WAN-PORT-NOTES.md`.

## Capacidades

- Generación de vídeo imagen-a-vídeo: parte de una imagen fija y produce un clip corto guiado por prompt de texto.
- Generación de vídeo texto-a-vídeo: la model card incluye la etiqueta `text-to-video` y el pipeline base soporta esa modalidad.
- Modo Lightning de 4 pasos: reduce el denoising de 40 pasos a 4, aplicando los LoRA de lightx2v en tiempo de ejecución.
- Modo guiado original de 40 pasos: la ruta de guidance original sigue disponible.
- Resoluciones soportadas: 832 × 480 y 1248 × 720, a 16 fps.
- Idiomas de prompt: inglés y chino (según los tags del modelo).
- Sin audio: el modelo no genera sonido.
- No soporta tool calling, function calling ni razonamiento multi-paso: es un modelo generativo de vídeo, no un LLM.

## Casos de uso

- Prototipado de vídeo generativo en Mac: un estudio pequeño puede generar clips de 832 × 480 con 33 fotogramas en unos 178 s en un Mac de 96 GB, suficiente para iterar sobre ideas sin alquilar GPU en la nube.
- Animación de fotografía fija para redes sociales: a partir de una foto y un prompt como "el zorro gira hacia la cámara mientras empieza a nevar", se obtiene un clip que arranca en la imagen original, útil para contenido de marca con presupuesto limitado.
- Previsualización de storyboards: ilustradores y directores de arte pueden convertir viñetas estáticas en clips de 4 pasos para validar movimiento y composición antes de producir la animación final.
- Generación de material para demos de producto: clips cortos de 832 × 480 a 16 fps para incrustar en presentaciones o páginas web, donde no se requiere 720p.
- Investigación en ecosistema MLX: sirve como referencia reproducible de cómo portar un modelo de difusión de vídeo de 28B a Apple Silicon con cuantización 8-bit, con informe de verificación incluido.
- Docencia y experimentación con difusión de vídeo: al caber en un Mac de 64 GB o más, permite a estudiantes sin acceso a A100/H100 experimentar con un modelo de vídeo de gama alta.
- Integración en aplicaciones Quantum Suite: la app descarga los ficheros, verifica tamaños y hashes SHA-256 y los carga por ruta lógica, lo que simplifica el despliegue en flujos de trabajo ya existentes del ecosistema Quantum.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, VBench u otros) en la información disponible. El autor sí reporta una medición de rendimiento práctico:

| Metrica | Valor |
|---|---|
| Hardware | Mac con 96 GB de memoria unificada |
| Resolucion | 832 × 480 |
| Fotogramas | 33 |
| Pasos de denoising | 4 (Lightning) |
| Tiempo de generacion | 178 s |
| Memoria MLX pico | 19,8 GB |
| Verificacion | clip revisado a ojo por el autor |

## Requisitos de hardware

- VRAM/memoria unificada estimada: el autor reporta 19,8 GB de pico MLX para un clip de 832 × 480 y 33 fotogramas con 4 pasos; el repo completo pesa 40,4 GB en disco.
- Hardware recomendado: Apple Silicon con memoria unificada. El autor indica que 832 × 480 es el tamaño práctico en Mac con 64 GB o menos; los clips de 720p de 81 fotogramas tardan decenas de minutos.
- GPU dedicadas (A100, H100, RTX 4090): no aplica, esta copia es específica para MLX y Apple Silicon. Para PyTorch/CUDA, usar el modelo original Wan-AI/Wan.2.2-I2V-A14B.
- Cabe en consumer GPU: no aplica en el sentido tradicional; cabe en Mac de gama alta con memoria unificada. No se documenta soporte para GPUs de consumo NVIDIA en esta copia.
- Opciones de despliegue: exclusivamente a través de las aplicaciones Quantum Suite (Quantum Image Studio) y su model store; no es drop-in para vLLM, llama.cpp, Ollama, TGI ni diffusers.
- Latencia y throughput: 178 s por clip de 33 fotogramas a 832 × 480 con 4 pasos en un Mac de 96 GB; no se reportan cifras para 40 pasos ni para 720p.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Wan 2.2 I2V A14B Quantum MLX (este) | 28B (2 × 14B) | 832 × 480 o 1248 × 720, 16 fps | Apache 2.0 | Hugging Face, solo MLX | 8-bit, 40,4 GB, incluye LoRA Lightning 4 pasos |
| Wan-AI/Wan.2.2-I2V-A14B (original) | 28B (2 × 14B) | 832 × 480 o 1248 × 720, 16 fps | Apache 2.0 | Hugging Face, PyTorch/diffusers | 126 GB, requiere GPU CUDA de gran memoria |
| Wan-AI/Wan.2.2-T2V-A14B | 28B (2 × 14B) | no disponible | Apache 2.0 | Hugging Face | Variante texto-a-vídeo de la misma familia |
| Alternativas de vídeo imagen-a-vídeo de otros proveedores | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificables en la informacion proporcionada |

## Limitaciones y advertencias

- No es una publicación oficial de Wan-AI: el autor lo declara explícitamente; para uso en producción conviene evaluar el modelo original.
- Exclusivo para MLX y Apple Silicon: no es drop-in para PyTorch, diffusers, vLLM, llama.cpp, Ollama ni TGI.
- Solo una variante publicada: `q8` (8-bit, group size 64); no hay versiones 4-bit ni otras cuantizaciones.
- Sin audio: el modelo no genera sonido.
- Idiomas limitados: inglés y chino según los tags; no se documenta soporte de castellano en prompts.
- Resolución y duración limitadas: 832 × 480 es el tamaño práctico en Mac de 64 GB o menos; 720p de 81 fotogramas tarda decenas de minutos.
- Riesgo de artefactos y alucinación visual: como todo modelo de difusión de vídeo, puede producir movimiento incoherente, morphing no deseado o deriva respecto a la imagen de partida; el autor solo reporta verificación "a ojo" de un clip.
- Sin benchmarks públicos: no hay métricas estándar (VBench u otras) que permitan comparar calidad objetivamente con alternativas.
- Licencia Apache 2.0: permite uso comercial, pero requiere mantener la atribución y la declaración de cambios del fichero NOTICE; los LoRA de lightx2v también son Apache 2.0.
- Fecha de creación futura (2026-12-11): la metadata del repo indica una fecha posterior a la actual; conviene verificar la integridad de los ficheros con los hashes SHA-256 incluidos en `quantum-model.json`.
- Cero descargas y cero likes en el momento de la consulta: sin validación comunitaria todavía.

## Enlaces

- Hugging Face: https://huggingface.co/quantum-suite/Wan-2.2-I2V-A14B-Quantum-MLX
- Modelo base: https://huggingface.co/Wan-AI/Wan.2.2-I2V-A14B
- Modelo T2V de la familia (origen del tokenizer): https://huggingface.co/Wan-AI/Wan.2.2-T2V-A14B
- LoRA Lightning (lightx2v): https://huggingface.co/lightx2v/Wan.2.2-Distill-Loras
- Repositorio del código Wan 2.2: https://github.com/Wan-Video/Wan.2.2
- Quantum Image Studio (aplicación y conversor): https://github.com/exalandru/Quantum-Image-Studio
- Informe de port y verificación: `src/engine/WAN-PORT-NOTES.md` en el repositorio de Quantum Image Studio
