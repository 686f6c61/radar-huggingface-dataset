# ricardo-manuel-22/editoria-models

## Resumen

EditorIA on-device models es una colección de modelos ONNX publicada por el usuario ricardo-manuel-22 bajo el identificador `ricardo-manuel-22/editoria-models`, pensada para ejecutar tareas de edición de imagen directamente en dispositivos Android sin enviar las fotografías a ningún servicio remoto. No se trata de un modelo único, sino de un paquete de artefactos de inferencia que cubre tres funciones: borrado de objetos (inpainting con Big-LaMa), superresolución (Real-ESRGAN x4 v3) y generación/edición texto-a-imagen (Stable Diffusion 1.5 con LoRA LCM de 4 pasos ya fusionado en el UNet).

El repositorio (1,5 GB) incluye los archivos ONNX junto con el tokenizador CLIP y el codificador de texto de Stable Diffusion 1.5, de modo que la aplicación cliente puede realizar el pipeline completo de difusión en local. La propuesta encaja en la tendencia de inferencia on-device, donde la privacidad y la latencia sin red son prioritarias, a costa de renunciar a los modelos de difusión de mayor calidad disponibles en servidor.

La relevancia de esta ficha es acotada: no hay benchmarks publicados, ni parámetros declarados del transformer de difusión, ni idiomas documentados. Los datos disponibles se limitan a la procedencia de los pesos, los tamaños de archivo, los hashes SHA-256 y las licencias de cada componente, que conviene revisar por separado porque no son homogéneas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline híbrido: U-Net de difusión (SD 1.5 + LoRA LCM), VAE decoder, codificador de texto CLIP, red de inpainting Big-LaMa y red de superresolución Real-ESRGAN |
| Parametros totales | no disponible (no se declaran recuentos; el UNet INT8 ocupa 864.392.265 bytes y el codificador de texto FP16 246.305.776 bytes) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 77 tokens de texto (entrada `input_ids` int64 `[1, 77]` del codificador CLIP) |
| Tipos de cuantizacion | FP32 (LaMa completo), FP16 (Big-LaMa, codificador de texto, VAE decoder), INT8 con `DequantizeLinear` (UNet) |
| Idiomas soportados | no disponible (el prompt de texto se procesa con el tokenizador CLIP de SD 1.5, orientado principalmente a inglés) |
| Licencia | other (agregada); por componente: Apache-2.0 (Big-LaMa), BSD-3-Clause (Real-ESRGAN), MIT (CLIP), CreativeML OpenRAIL-M (VAE y UNet) |
| Formato de pesos | ONNX (`.onnx`), más vocabulario y merges del tokenizador CLIP en JSON y TXT |

## Arquitectura y entrenamiento

El paquete no entrena nada nuevo: reempaqueta y exporta a ONNX pesos de terceros. El componente generativo es Stable Diffusion 1.5, con un U-Net al que se ha fusionado el LoRA de consistencia latente (LCM) de 4 pasos, lo que reduce el número de pasos de muestreo respecto al scheduler original. El U-Net se exporta con pesos INT8 y nodos `DequantizeLinear`, mientras que activaciones, entradas y salida permanecen en FP32; las dimensiones del latente son dinámicas (48 o 64), lo que permite resolver 384x384 y 512x512. El decodificador VAE se distribuye por separado en FP16 con conversión a FP32 antes de cada convolución, y no incluye el factor de escala 0.18215, que debe aplicar la aplicación.

El resto de componentes son redes convolucionales independientes. Big-LaMa se ofrece en dos variantes: FP32 completa (208.044.816 bytes) y una versión mixta con convoluciones y pesos en FP16 pero interfaz y transformada de Fourier en FP32 (109.398.440 bytes); el autor declara una validación numérica de la variante FP16 contra el ONNX FP32 con error absoluto medio de 0.013547 y error relativo medio de 0.000098. Real-ESRGAN se incluye en dos variantes x4 v3 (con y sin eliminación de ruido) de unos 4,86 MB cada una. No se documentan datos de entrenamiento, número de tokens, ni procesos de RLHF o DPO, porque el autor no ha entrenado estos modelos.

## Capacidades

- Borrado de objetos e inpainting: Big-LaMa rellena regiones enmascaradas de una fotografía con contenido coherente con el entorno.
- Superresolución x4: Real-ESRGAN general x4 v3 reescala imágenes y la variante `wdn` añade reducción de ruido.
- Generación texto-a-imagen: pipeline SD 1.5 con muestreo LCM de 4 pasos a partir de un prompt codificado por CLIP.
- Edición imagen-a-imagen: el mismo U-Net permite partir de un latente inicial y aplicar fuerza de denoising.
- Inferencia totalmente local en Android mediante ONNX Runtime, sin llamadas a servicios remotos.
- Control de integridad de artefactos: cada archivo incluye hash SHA-256 en la model card.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión de entrada, audio ni modo thinking.

## Casos de uso

- Borrado de objetos en apps de retoque fotográfico: la app dibuja una máscara sobre el objeto y ejecuta `lama_fp32.onnx` o la variante FP16 para rellenar la zona; la segunda reduce a la mitad el peso en disco con error numérico despreciable según el autor.
- Restauración de fotos antiguas o de baja resolución: `realesr-general-x4v3.onnx` cuadruplica la resolución; la variante `wdn` es preferible en imágenes con grano o ruido de compresión.
- Edición de imágenes sin conexión en dispositivos móviles: el pipeline SD 1.5 + LCM permite generar o modificar imágenes en 4 pasos, lo que encaja con presupuestos de cómputo móvil y con requisitos de privacidad estrictos.
- Aplicaciones de privacidad por diseño: al no enviar fotografías a ningún servidor, el paquete sirve para sectores con obligaciones de protección de datos (salud, menores, documentación personal).
- Prototipado de funciones de edición en Android: los ONNX con dimensiones de latente dinámicas (48 o 64) permiten integrar dos resoluciones de salida sin reexportar el modelo.
- Verificación de integridad en pipelines de distribución: los SHA-256 publicados permiten validar la descarga de cada artefacto antes de cargarlo en la app.
- Experimentación con cuantización INT8 en difusión: el UNet INT8 con `DequantizeLinear` sirve como referencia para medir el impacto de la cuantización post-entrenamiento en calidad y latencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El único dato cuantitativo es la validación numérica de Big-LaMa FP16 frente al ONNX FP32 (error absoluto medio 0.013547, error relativo medio 0.000098). No hay cifras de MMLU, HumanEval, GSM8K, FID, CLIP score ni latencias medidas.

## Requisitos de hardware

- VRAM estimada: no disponible; el paquete está orientado a Android y no se publican requisitos de memoria en GPU.
- Peso en disco del conjunto: 1,5 GB de repositorio; el mayor artefacto individual es el UNet INT8 (864 MB), seguido del codificador de texto FP16 (246 MB) y Big-LaMa FP32 (208 MB).
- GPU recomendadas: no disponible. Para servidor, los componentes de difusión son compatibles con GPUs convencionales, pero no hay cifras publicadas.
- GPU de consumo: no hay datos de que quepa o no en tarjetas como RTX 4090; el diseño apunta a aceleradores móviles (NNAPI, GPU integradas en SoC) más que a GPUs de escritorio.
- Opciones de despliegue: ONNX Runtime en Android (principal), y en servidor cualquier runtime compatible con ONNX (ONNX Runtime, TensorRT con conversión previa). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto / resolución | Licencia | Disponibilidad |
|---|---|---|---|---|
| EditorIA on-device models | Paquete ONNX (inpainting + SR + SD 1.5 LCM) | 77 tokens de prompt; latente 48 o 64 | Agregada "other"; componentes Apache-2.0, BSD-3-Clause, MIT y OpenRAIL-M | Hugging Face, 0 descargas |
| Carve/LaMa-ONNX | Exportación ONNX de Big-LaMa | No aplica (inpainting por máscara) | Según el repo original (Apache-2.0 en LaMa) | Hugging Face |
| Stable Diffusion 1.5 (original) | Difusión texto-a-imagen | 77 tokens; 512x512 | CreativeML OpenRAIL-M | Hugging Face, ampliamente usado |
| Real-ESRGAN (original) | Superresolución | No aplica | BSD-3-Clause | GitHub y Hugging Face |

La comparativa es limitada porque EditorIA no es un modelo propio sino una redistribución empaquetada; su valor diferencial está en la integración de los tres pipelines en ONNX para Android y en la cuantización INT8 del UNet, no en mejoras de calidad sobre los originales.

## Limitaciones y advertencias

- Licencias heterogéneas: el campo `license: other` del repositorio no refleja que el VAE y el UNet están bajo CreativeML OpenRAIL-M, con restricciones de uso (incluida la prohibición de usos dañinos y la obligación de compartir restricciones en derivados). Revisar `LICENSE-OPENRAIL-M.txt` antes de uso comercial.
- El UNet incorpora el LoRA LCM como derivado de SD 1.5 y conserva las restricciones de OpenRAIL-M.
- El decodificador VAE no incluye la escala 0.18215; si la aplicación no la aplica, la imagen de salida será incorrecta.
- El prompt está limitado a 77 tokens por el tokenizador CLIP; no hay soporte de prompts largos.
- Idiomas no documentados; el tokenizador CLIP de SD 1.5 rinde peor en castellano que en inglés.
- Sin benchmarks ni evaluación de calidad publicada; el único dato numérico es la validación de Big-LaMa FP16.
- Riesgo de alucinación visual inherente a la difusión: el inpainting puede generar contenido no presente en la escena original.
- Sesgos de los datasets de entrenamiento de SD 1.5, LaMa y Real-ESRGAN, no evaluados por el autor del paquete.
- Repositorio con 0 descargas y 0 likes: sin validación por parte de la comunidad.
- No se documentan requisitos mínimos de Android, versión de ONNX Runtime ni aceleradores soportados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ricardo-manuel-22/editoria-models
- LaMa (código original): https://github.com/advimman/lama
- Exportación ONNX de referencia de Big-LaMa: https://huggingface.co/Carve/LaMa-ONNX
- Real-ESRGAN: https://github.com/xinntao/Real-ESRGAN
- Stable Diffusion 1.5: https://huggingface.co/stable-diffusion-v1-5/stable-diffusion-v1-5
- LoRA LCM para SD 1.5: https://huggingface.co/latent-consistency/lcm-lora-sdv1-5
- Texto de la licencia CreativeML OpenRAIL-M: https://github.com/CompVis/stable-diffusion/blob/main/LICENSE
