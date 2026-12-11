# quantum-suite/Wan-2.2-T2V-A14B-Quantum-MLX

## Resumen

Wan 2.2 T2V A14B Quantum MLX es una conversión a formato MLX del modelo de generación de vídeo texto-a-vídeo Wan 2.2 T2V A14B, desarrollado originalmente por Wan-AI (Alibaba). Esta variante, publicada por quantum-suite, reempaqueta los pesos originales en cuantización afín de 8 bits para su ejecución nativa en Apple Silicon a través de la librería MLX, reduciendo el tamaño de descarga de 126 GB a 40,3 GB. No es una versión oficial de Wan-AI.

El modelo genera clips de vídeo cortos a partir de una descripción textual, con soporte de resolución 832 × 480 y 1280 × 720 a 16 fotogramas por segundo. Incorpora los LoRA Lightning de lightx2v, que permiten reducir el proceso de denoising de 40 pasos a solo 4, acelerando notablemente la inferencia en hardware de Apple. No genera audio.

La relevancia de esta ficha radica en que permite ejecutar un modelo de vídeo de 14B de parámetros en un Mac con memoria unificada, algo inviable con los pesos originales en bf16. La arquitectura es un mixture de dos denoisers de 14B (experto de alto ruido y experto de bajo ruido), con codificador de texto umT5-XXL y VAE de Wan 2.1. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Wan 2.2: mezcla de dos denoisers de 14B (experto de alto ruido y experto de bajo ruido), codificador de texto umT5-XXL, VAE Wan 2.1 con 16 canales latentes |
| Parametros totales | 14B por experto (dos expertos, solo uno en memoria a la vez) |
| Parametros activos | no disponible (no es MoE clasico; es una mezcla secuencial de dos denoisers) |
| Longitud de contexto | no disponible (modelo texto-a-video; el contexto lo determina el codificador umT5) |
| Tipos de cuantizacion | MLX affine 8-bit, group size 64 (variante `q8`, unica publicada) |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), organizados por rutas logicas: `lora_high_noise/`, `lora_low_noise/`, `text_encoder/`, `tokenizer/`, `transformer_high_noise/`, `transformer_low_noise/`, `vae/` |

## Arquitectura y entrenamiento

El modelo base Wan 2.2 T2V A14B emplea una arquitectura de difusion con dos denoisers de 14B de parametros: un experto de alto ruido que actua en los primeros pasos del proceso de denoising y un experto de bajo ruido que completa los pasos restantes. Solo uno de los dos expertos reside en memoria en cada momento. El codificador de texto es umT5-XXL (convertido a 8-bit en esta variante) y el decodificador latente es el VAE de Wan 2.1 con 16 canales latentes, mantenido sin cuantizar.

Esta version concreta no ha sido reentrenada ni afinada: la model card indica explicitamente que no hubo entrenamiento, merging ni fine-tuning. La conversion aplica cuantizacion afin de 8 bits (group size 64) a todas las capas lineales grandes de los denoisers y del codificador de texto; embeddings, normas, biases y VAE quedan sin cuantizar. Los LoRA Lightning de lightx2v (rank 64, 4 pasos) se copian byte a byte y se aplican en tiempo de ejecucion sobre los pesos de 8 bits, permitiendo reducir el denoising de 40 a 4 pasos. El codigo de conversion es `qis-bench convert wan` de Quantum Image Studio (commit `2a4307b`).

## Capacidades

- Generacion de video texto-a-video: produce clips cortos a partir de un prompt textual, con resoluciones de 832 × 480 o 1280 × 720 y 16 fotogramas por segundo.
- Modo Lightning de 4 pasos: aplica los LoRA de destilacion para reducir el denoising de 40 a 4 pasos, acelerando la generacion.
- Modo de 40 pasos original: mantiene la ruta de guiado original para mayor calidad cuando se requiere.
- Idiomas de prompt: ingles (en) y chino (zh).
- No genera audio: los clips son exclusivamente visuales.
- No soporta tool calling ni function calling (no es un modelo de lenguaje).
- No soporta agentes ni razonamiento multi-paso.
- No dispone de modo thinking ni vision de entrada.

## Casos de uso

- Prototipado de video generativo en Mac: un desarrollador puede generar clips de prueba de 832 × 480 con 4 pasos en aproximadamente 176 segundos en un Mac de 96 GB, lo que permite iterar sobre prompts sin depender de GPU dedicada.
- Creacion de storyboards y previsualizaciones: equipos de produccion audiovisual pueden generar clips de referencia rapidos a partir de descripciones textuales para validar escenas antes de rodar.
- Generacion de contenido para redes sociales: clips cortos de 16 fps y resolucion moderada aptos para publicaciones en plataformas que aceptan video breve.
- Pruebas de concepto en investigacion sobre difusion de video: al estar en MLX y ser reproducible con hashes SHA-256 verificables, sirve como banco de pruebas para estudiar cuantizacion de modelos de video en Apple Silicon.
- Integracion en aplicaciones de escritorio para macOS: las apps de Quantum Suite (Quantum Image Studio) cargan el modelo desde su store compartido, permitiendo incorporar generacion de video en flujos de trabajo nativos de Mac.
- Educacion y demostraciones: permite mostrar generacion de video con un modelo de 14B en hardware de consumo, sin necesidad de infraestructura de servidor.
- Generacion de material de fondo para videojuegos o animacion: clips de baja resolucion que pueden servir como placeholders o referencias de ambiente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card unicamente aporta una medicion de rendimiento de inferencia: en un Mac con 96 GB de memoria unificada, un clip de 832 × 480 de 33 fotogramas con Lightning (4 pasos) se genera en 176 segundos, con un pico de memoria MLX de 19,8 GB.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: pico medido de 19,8 GB en MLX para un clip de 832 × 480 de 33 fotogramas con 4 pasos. El tamano total del repo es de 40,3 GB, aunque solo un experto se carga en memoria a la vez.
- GPU recomendadas: Apple Silicon con memoria unificada. La model card menciona un Mac de 96 GB como referencia de medicion.
- Cabe en consumer GPU: si, en Macs con memoria unificada. La model card advierte que 832 × 480 es el tamano practico en un Mac con 64 GB o menos; los clips de 720p de 81 fotogramas tardan decenas de minutos.
- Opciones de despliegue: exclusivamente MLX a traves de las apps de Quantum Suite (Quantum Image Studio). La model card indica explicitamente que no es un reemplazo directo para PyTorch ni diffusers; para esos entornos debe usarse el modelo original Wan-AI/Wan2.2-T2V-A14B.
- Latencia y throughput: 176 segundos por clip de 33 fotogramas a 832 × 480 con 4 pasos en un Mac de 96 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/resolucion | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Wan 2.2 T2V A14B Quantum MLX (este) | 14B por experto (dos) | 832 × 480 / 1280 × 720, 16 fps | MLX affine 8-bit | Apache 2.0 | Hugging Face, solo MLX |
| Wan-AI/Wan2.2-T2V-A14B (original) | 14B por experto (dos) | 832 × 480 / 1280 × 720, 16 fps | bf16 (126 GB) | Apache 2.0 | Hugging Face, PyTorch/diffusers |
| Otros modelos texto-a-video | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No es una version oficial de Wan-AI: la model card lo declara explicitamente. La responsabilidad de la conversion recae en quantum-suite.
- Solo funciona con MLX: no es compatible con PyTorch ni diffusers. Para esos entornos hay que usar el modelo original.
- Idiomas limitados a ingles y chino: los prompts en otras lenguas pueden degradar la calidad del resultado.
- Sin audio: los clips generados son exclusivamente visuales.
- Resolucion practica limitada: en Macs con 64 GB o menos, 832 × 480 es el tamano viable; 720p con 81 fotogramas requiere decenas de minutos.
- Riesgo de artefactos y alucinacion visual: como todo modelo de difusion de video, puede generar contenido incoherente, deformaciones anatomicas o inconsistencias temporales.
- Sesgos de los datos de entrenamiento originales: no se documentan en la informacion disponible, pero el modelo base puede reflejar sesgos de su dataset.
- Un solo experto en memoria a la vez: esto implica que el cambio entre experto de alto y bajo ruido conlleva carga/descarga, lo que puede afectar a la latencia en funcion del almacenamiento.
- Licencia Apache 2.0: permite uso comercial, pero debe conservarse el NOTICE con la atribucion y la declaracion de cambios.
- Verificacion de integridad: los archivos incluyen hashes SHA-256 en `q8/quantum-model.json`, pero no hay garantia de que el proceso de cuantizacion no introduzca diferencias sutiles respecto al original.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/quantum-suite/Wan-2.2-T2V-A14B-Quantum-MLX
- Modelo base original: https://huggingface.co/Wan-AI/Wan2.2-T2V-A14B
- Repositorio del codigo original Wan 2.2: https://github.com/Wan-Video/Wan2.2
- LoRA Lightning (high noise): https://huggingface.co/lightx2v/Wan2.2-Distill-Loras/blob/57adea585d1d21085e2dfc91ce3c7b646cdd9345/wan2.2_t2v_A14b_high_noise_lora_rank64_lightx2v_4step_1217.safetensors
- LoRA Lightning (low noise): https://huggingface.co/lightx2v/Wan2.2-Distill-Loras/blob/57adea585d1d21085e2dfc91ce3c7b646cdd9345/wan2.2_t2v_A14b_low_noise_lora_rank64_lightx2v_4step_1217.safetensors
- Quantum Image Studio (app y convertidor): https://github.com/exalandru/Quantum-Image-Studio
- Notas del port a MLX: `src/engine/WAN-PORT-NOTES.md` dentro del repositorio de Quantum Image Studio
- Tokenizer umT5-XXL: https://huggingface.co/google/umt5-xxl
