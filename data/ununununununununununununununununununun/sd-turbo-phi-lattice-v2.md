# ununununununununununununununununununun/sd-turbo-phi-lattice-v2

## Resumen

sd-turbo-phi-lattice-v2 es una compilación cuantizada a 4 bits del UNet de 866 millones de parámetros (865.910.724 exactos) del modelo de difusión stabilityai/sd-turbo, publicada por el usuario ununununununununununununununununununun. No se trata de un modelo nuevo entrenado desde cero, sino de un artefacto de compresión: aplica un esquema propio de cuantización denominado phi-lattice v2 sobre los 686 tensores del UNet, empaquetándolos en un archivo de 459,9 MiB que reduce el peso del UNet en VRAM hasta 3,59 veces frente a FP16 y 7,18 veces frente a FP32.

El problema que resuelve es el despliegue de un modelo de generación de imágenes texto-a-imagen en GPUs con poca memoria: el UNet original en FP16 ocupa 1.651,6 MiB, mientras que esta versión empaquetada ocupa 460,0 MiB, manteniendo el resto de componentes (text encoder, VAE, scheduler y tokenizer) del pipeline original de sd-turbo. El modelo conserva la naturaleza de sd-turbo: un modelo de difusión latente destilado para generar imágenes en 1-4 pasos de inferencia con guidance_scale=0.0.

La relevancia de esta ficha es acotada: se trata de una publicación con 11 descargas y 0 likes, sin model card convencional sobre capacidades ni idiomas, y con licencia "other" heredada del modelo base. Su interés técnico reside en el método de cuantización phi-lattice v2 y en las métricas de fidelidad de pesos (SQNR, sparsity estructural, SSIM) que el autor reporta frente a cuantización uniforme y a la versión phi-lattice v1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | UNet de difusión latente (Stable Diffusion / sd-turbo), backbone de 866M parámetros |
| Parametros totales | 865.910.724 (UNet); el pipeline completo incluye además text encoder, VAE y scheduler de sd-turbo |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo texto-a-imagen; no aplica ventana de contexto de tokens) |
| Tipos de cuantizacion | 4 bits empaquetado (low_vram_4bit, archivo .pt de 459,9 MiB); fallback FP16 desenrollado (safetensors de 1.651,6 MiB); el autor reporta también resultados de 3 bits (356 MiB) en la tabla de benchmarks |
| Idiomas soportados | no disponible (el prompt de texto se procesa con el text encoder de sd-turbo, que es en inglés) |
| Licencia | other (heredada de stabilityai/sd-turbo; requiere revisar los términos del modelo base para uso comercial) |
| Formato de pesos | safetensors (FP16 fallback), .pt empaquetado 4-bit (unet_phi_v2_packed_4bit.pt), config.json, phi_loader.py |

## Arquitectura y entrenamiento

El modelo es un artefacto de cuantización, no un modelo entrenado. La arquitectura subyacente es el UNet de sd-turbo, un modelo de difusión latente derivado de Stable Diffusion 2.1 y destilado por Stability AI para inferencia en pocos pasos. El autor no aporta información sobre el dataset de entrenamiento, el número de tokens ni sobre si hubo RLHF o DPO, porque no ha entrenado el modelo: solo ha recomprimido los pesos.

La innovación técnica es el esquema phi-lattice v2, una cuantización de 4 bits con estructura de retícula basada en la proporción áurea que introduce sparsity estructural: el autor reporta un 10,45 % de ceros exactos (89,0 M de pesos a cero) en la representación de 4 bits. El repositorio incluye un cargador independiente, phi_loader.py, con dos modos: low_vram_4bit, que mantiene los pesos de capas Linear y Conv2d empaquetados en uint8 de 4 bits en VRAM (460,0 MiB), y unrolled_fp16, que descomprime los 686 tensores al cargar (1.651,6 MiB). El pipeline se construye con AutoPipelineForText2Image de diffusers usando el UNet cuantizado junto al resto de componentes de stabilityai/sd-turbo. No se documentan técnicas de decodificación especulativa ni atención lineal.

## Capacidades

- Generación de imágenes texto-a-imagen con el pipeline de difusión de sd-turbo, en 1-4 pasos de inferencia y guidance_scale=0.0 (el ejemplo de la model card usa num_inference_steps=2).
- Compresión del UNet para despliegue en VRAM reducida: 460,0 MiB en modo low_vram_4bit frente a 1.651,6 MiB en FP16.
- Carga mediante diffusers estándar con el fallback safetensors en FP16 (Option B de la model card) o mediante phi_loader.py con el archivo empaquetado 4-bit (Option A).
- Compatibilidad con endpoints (tag endpoints_compatible) y con el pipeline AutoPipelineForText2Image.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni generación de código: es un modelo de imagen.
- Capacidades multilingües: no disponible; el text encoder de sd-turbo está orientado a prompts en inglés.
- No dispone de modo thinking, visión de entrada ni audio.

## Casos de uso

- Generación de imágenes en GPUs de consumo con poca VRAM: el UNet empaquetado a 460,0 MiB permite ejecutar el pipeline de sd-turbo en tarjetas donde el UNet en FP16 (1.651,6 MiB) dejaría poco margen para el text encoder, el VAE y las activaciones.
- Prototipado rápido de prompts visuales: con 2 pasos de inferencia y guidance_scale=0.0, el modelo sirve para iterar sobre descripciones de imagen (por ejemplo, retratos de androides de porcelana con filigrana geométrica, como en el ejemplo de la model card) sin esperar decenas de pasos.
- Servicios de generación de imágenes de bajo coste: al reducir el peso del UNet 3,59 veces frente a FP16, se pueden alojar más instancias por GPU en un endpoint compatible con diffusers.
- Integración en aplicaciones de escritorio o edge con GPU modesta: el modo low_vram_4bit mantiene los pesos empaquetados en VRAM, lo que encaja en entornos con presupuesto de memoria ajustado.
- Evaluación de técnicas de cuantización: el repositorio incluye una hoja comparativa de cuatro vías (baseline, uniforme, phi-lattice v1 y v2) útil para estudiar el impacto de la cuantización en la calidad visual.
- Pruebas de fidelidad de pesos en pipelines de difusión: las métricas de SQNR (18,67 dB a 4 bits), sparsity exacta (10,45 %) y SSIM estructural (0,4032 a 3 bits) permiten comparar esquemas de compresión antes de desplegar un modelo propio.
- Base para experimentos de compresión extrema: el autor reporta una variante de 3 bits (356 MiB) en la tabla de benchmarks, lo que permite explorar el límite de compresión aceptable para sd-turbo.

## Benchmarks y rendimiento

Los únicos datos publicados son los de la tabla de cuantización del autor, que comparan fidelidad de pesos y calidad estructural, no benchmarks estándar de generación de imágenes (FID, CLIP score, etc.):

| Metodo de cuantizacion | Memoria UNet (low_vram_4bit) | SQNR pesos 4-bit | Sparsity exacta 4-bit | SQNR pesos 3-bit | SSIM estructural 3-bit |
|---|---:|---:|---:|---:|---:|
| Baseline (FP32 / FP16) | 3.303 MiB / 1.652 MiB | Referencia | 0,00 % | Referencia | 1,0000 |
| Uniforme estandar | 460,0 MiB (4b) / 356 MiB (3b) | 18,43 dB | 0,00 % | 11,20 dB | 0,3520 |
| phi-lattice v1 | 460,0 MiB (4b) / 356 MiB (3b) | 18,66 dB | 10,45 % | 14,88 dB | 0,3812 |
| phi-lattice v2 (este repo) | 460,0 MiB (4b) / 356 MiB (3b) | 18,67 dB | 10,45 % (89,0 M ceros) | 14,79 dB | 0,4032 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, FID, CLIP score) en la informacion disponible. La comparación visual se limita a la imagen comparison_v2_grid.png incluida en el repositorio.

## Requisitos de hardware

- VRAM estimada del UNet: 460,0 MiB en modo low_vram_4bit; 1.651,6 MiB en modo unrolled_fp16; 3.303,2 MiB si se usa el UNet en FP32.
- VRAM total del pipeline: no disponible de forma explícita; hay que sumar al UNet el text encoder, el VAE y las activaciones del pipeline de sd-turbo, que el autor no cuantifica.
- GPU recomendadas: no disponible en la información proporcionada. El ejemplo de la model card usa CUDA si está disponible y, en su defecto, CPU con dtype bfloat16.
- Cabe en GPU de consumo: el UNet empaquetado a 460,0 MiB está diseñado precisamente para ese escenario, aunque el autor no especifica modelos concretos de tarjeta.
- Opciones de despliegue: diffusers (AutoPipelineForText2Image), phi_loader.py para el modo 4-bit, y compatibilidad con endpoints según el tag endpoints_compatible. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de difusión).
- Latencia y throughput: no disponibles; el autor solo indica que el ejemplo usa 2 pasos de inferencia con guidance_scale=0.0.

## Comparativa con modelos similares

| Modelo | Parametros (UNet) | Memoria UNet | Contexto / pasos | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sd-turbo-phi-lattice-v2 (este repo) | 865.910.724 | 460,0 MiB (4-bit) / 1.651,6 MiB (FP16) | 1-4 pasos de inferencia (ejemplo con 2) | other | Hugging Face, 11 descargas |
| stabilityai/sd-turbo (base) | 865.910.724 | 1.651,6 MiB (FP16) / 3.303,2 MiB (FP32) | 1-4 pasos de inferencia | other (Stability AI) | Hugging Face, ampliamente usado |
| phi-lattice v1 (referencia interna del autor) | 865.910.724 | 460,0 MiB (4-bit) | 1-4 pasos | no disponible | no disponible como repo separado en la información |
| Cuantización uniforme 4-bit (referencia interna del autor) | 865.910.724 | 460,0 MiB (4-bit) | 1-4 pasos | no disponible | no disponible |

La comparativa con alternativas externas de la misma categoría (por ejemplo, otros UNets cuantizados de sd-turbo o modelos de difusión destilados de tamaño similar) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Es un artefacto de cuantización, no un modelo entrenado: hereda todas las limitaciones de sd-turbo, incluidas sus sesgos visuales y de representación.
- La cuantización a 4 bits introduce pérdida de fidelidad de pesos: el autor reporta 18,67 dB de SQNR frente a la referencia FP32/FP16, lo que puede degradar detalles finos en las imágenes generadas.
- La variante de 3 bits (356 MiB) muestra una caída notable de calidad estructural (SSIM de 0,4032 frente a 1,0000 del baseline), por lo que no es adecuada para producción sin validación.
- Riesgo de alucinación visual: como todo modelo de difusión, puede generar anatomías incorrectas, texto ilegible y artefactos, especialmente con prompts ambiguos.
- Idiomas: no hay información sobre soporte multilingüe; el text encoder de sd-turbo está orientado al inglés, por lo que los prompts en castellano pueden rendir peor.
- Licencia "other" heredada de stabilityai/sd-turbo: es imprescindible revisar los términos del modelo base antes de cualquier uso comercial; el repositorio no aclara restricciones adicionales.
- El autor no documenta el pipeline completo cuantizado: solo el UNet está comprimido, por lo que el ahorro total de VRAM es menor que el 7,18x que se anuncia para el UNet aislado.
- Publicación con muy poca tracción (11 descargas, 0 likes) y sin revisión externa: no hay garantía de mantenimiento ni de compatibilidad futura con versiones de diffusers.
- El uso del modo low_vram_4bit requiere cargar phi_loader.py desde el repositorio, lo que añade una dependencia de código no auditado al pipeline.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ununununununununununununununununununun/sd-turbo-phi-lattice-v2
- Modelo base: https://huggingface.co/stabilityai/sd-turbo
- Documentación de diffusers (AutoPipelineForText2Image): https://huggingface.co/docs/diffusers
- Repositorio de diffusers: https://github.com/huggingface/diffusers
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la información proporcionada.
