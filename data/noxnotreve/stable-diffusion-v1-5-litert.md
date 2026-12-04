# NoxNotreve/stable-diffusion-v1-5-litert

## Resumen

Stable Diffusion v1.5 LiteRT es una exportación experimental del modelo de difusión texto-imagen Stable Diffusion v1.5 al formato LiteRT/TFLite, orientada a la inferencia en dispositivos móviles (Android e iOS). El autor del repositorio es NoxNotreve, que publica esta conversión como un artefacto de despliegue, no como un modelo nuevo entrenado desde cero: los pesos subyacentes son los de `stable-diffusion-v1-5/stable-diffusion-v1-5`. El objetivo es permitir que un pipeline de difusión multi-etapa se ejecute sobre aceleradores móviles mediante los delegados de LiteRT (QNN/NPU, GPU, XNNPACK/CPU y Core ML).

El repositorio descompone el pipeline en submodelos separados (text encoder, UNet y VAE decoder) y ofrece dos variantes base: una en fp32 de referencia y otra int8 mixta que combina un text encoder fp32 de respaldo, una UNet int8 dinámica exportada con PT2E y un VAE fp32 de respaldo. Sobre estas variantes se definen cuatro perfiles de despliegue (android-qnn-npu, android-gpu, android-cpu e ios-coreml) mapeados a través de un `conversion_manifest.json`, de modo que cada runtime selecciona los artefactos adecuados sin duplicar binarios.

La relevancia de esta ficha es acotada y debe interpretarse con cautela: el propio autor advierte que es un modelo experimental que nunca llegó a funcionar realmente en un dispositivo Android. Además, el repositorio no declara licencia, idiomas ni pipeline, y las imágenes de previsualización son pruebas de humo del decoder, no muestras finales de texto-imagen. Por tanto, se trata de un artefacto de investigación para evaluar la viabilidad de exportar difusión a LiteRT, no de un modelo listo para producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Pipeline de difusión multi-etapa (text encoder + UNet + VAE decoder) exportado a LiteRT/TFLite |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo texto-imagen, sin ventana de contexto conversacional) |
| Tipos de cuantización | fp32 (referencia) e int8 mixta (text encoder fp32 de respaldo, UNet int8 dinámica PT2E, VAE fp32 de respaldo) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | TFLite (`.tflite`), con assets compartidos en JSON y tokenizer/scheduler/configs |
| Tamaño del repositorio | 5,0 GB |
| Pipeline declarado | no disponible |
| Perfiles de despliegue | android-qnn-npu, android-gpu, android-cpu, ios-coreml |
| Submodelos por variante | `text_encoder.tflite`, `unet.tflite`, `vae_decoder.tflite` |

## Arquitectura y entrenamiento

El artefacto no entrena un modelo nuevo, sino que convierte Stable Diffusion v1.5, un pipeline de difusión latente compuesto por un text encoder, una UNet y un VAE decoder, a formato LiteRT/TFLite. La conversión se organiza en dos variantes base. La variante `fp32/` es la exportación de referencia en coma flotante, usada por los perfiles `android-gpu` e `ios-coreml`. La variante `int8/` es un paquete mixto que mantiene el text encoder en fp32 como respaldo, aplica cuantización int8 dinámica a la UNet mediante PT2E y conserva el VAE decoder en fp32 como respaldo.

Un detalle técnico destacable es el tratamiento del text encoder: el notebook de conversión intenta exportarlo primero con identificadores de token en INT32 para mejorar la compatibilidad con los delegados GPU y Core ML, y registra el dtype real de entrada exportado por variante y por perfil de despliegue. El bundle fp32 se marca como salida de depuración opcional y se omite por defecto en runtimes de CPU para evitar fallos del kernel durante la conversión de la UNet en fp32. Los cuatro perfiles de despliegue se emiten como mapeos a nivel de manifiesto en `conversion_manifest.json`, lo que evita duplicar binarios grandes y permite que cada runtime elija artefactos específicos de backend. No se dispone de información sobre datos de entrenamiento, número de tokens, composición del dataset ni sobre etapas de RLHF o DPO, ya que se heredan del modelo base y no se documentan en esta exportación.

## Capacidades

- Generación de imágenes a partir de descripciones textuales, heredada del pipeline Stable Diffusion v1.5 subyacente.
- Ejecución fragmentada por submodelos: text encoder, UNet y VAE decoder se cargan y ejecutan por separado.
- Despliegue en Android mediante delegados LiteRT: QNN (NPU de Qualcomm), GPU delegate y CPU/XNNPACK.
- Despliegue en iOS mediante el delegado Core ML.
- Selección de backend por perfil a través de `conversion_manifest.json`.
- Soporte de dos precisiones: fp32 de referencia e int8 mixta.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.
- No se documentan capacidades multilingües específicas.

## Casos de uso

- Evaluación de viabilidad de difusión en móvil: usar los perfiles `android-qnn-npu` y `android-gpu` para medir si un pipeline de difusión puede ejecutarse sobre aceleradores móviles y comparar latencias entre NPU, GPU y CPU.
- Prototipado de generación de imágenes offline en Android: integrar los tres submodelos TFLite en una aplicación que genere imágenes sin conexión, aceptando que el autor reporta que no funcionó en dispositivo real y que requiere depuración adicional.
- Investigación sobre cuantización PT2E: emplear la variante `int8/` para estudiar el impacto de la cuantización dinámica int8 en la UNet manteniendo text encoder y VAE en fp32.
- Benchmarking de delegados LiteRT: comparar el rendimiento de XNNPACK/CPU, GPU delegate, QNN y Core ML sobre el mismo conjunto de submodelos exportados.
- Desarrollo de pipelines multi-etapa en iOS: usar el perfil `ios-coreml` para validar la orquestación de text encoder, UNet y VAE decoder con el delegado Core ML.
- Reproducibilidad de conversiones: reutilizar `conversion_manifest.json`, el tokenizer, el scheduler y los configs compartidos como base para reexportar otras versiones de Stable Diffusion a LiteRT.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente indica que ambas variantes base se sometieron a pruebas de humo recargando los modelos LiteRT serializados y ejecutando inferencia, y que las imágenes de `preview/` son pruebas de humo del decoder, no muestras finales de texto-imagen. No se aportan métricas de latencia, throughput, FID, CLIP score ni comparaciones numéricas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio está orientado a dispositivos móviles, no a GPU de escritorio.
- GPU recomendadas: no disponible para el artefacto móvil. Los perfiles apuntan a aceleradores integrados en dispositivos (NPU Qualcomm vía QNN, GPU delegate en Android, Core ML en iOS).
- ¿Cabe en GPU de consumo? No disponible; el formato TFLite y los perfiles de despliegue están pensados para móvil, no para RTX 4090, A100 o H100.
- Opciones de despliegue: LiteRT/TFLite con delegados QNN (NPU), GPU delegate, CPU/XNNPACK y Core ML. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible. El autor advierte que el modelo nunca funcionó realmente en un dispositivo Android.

## Comparativa con modelos similares

| Modelo | Formato | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Stable Diffusion v1.5 LiteRT (este repo) | TFLite/LiteRT | no disponible | no aplica | no disponible | Hugging Face, 5,0 GB, 0 descargas |
| Stable Diffusion v1.5 (original) | safetensors/diffusers | ~860 M en UNet (dato del modelo base, no verificado en esta ficha) | no aplica | CreativeML Open RAIL-M (según el modelo base) | Hugging Face |
| Otras exportaciones TFLite de difusión | TFLite | no disponible | no aplica | variable | no disponible |

No se dispone de datos verificados de benchmarks ni de parámetros totales en la información proporcionada para establecer una comparación cuantitativa rigurosa con alternativas.

## Limitaciones y advertencias

- El autor declara explícitamente que es un modelo experimental y que nunca llegó a funcionar realmente en un dispositivo Android.
- El repositorio no declara licencia, lo que impide determinar las condiciones de uso comercial; debe consultarse la licencia del modelo base Stable Diffusion v1.5 antes de cualquier uso.
- No se declaran idiomas soportados ni pipeline, por lo que la integración con herramientas estándar (diffusers, etc.) no está garantizada.
- Las imágenes de `preview/` son pruebas de humo del decoder, no muestras representativas de la calidad texto-imagen final.
- La variante int8 mixta mantiene text encoder y VAE en fp32, por lo que el ahorro de memoria es parcial y depende de la UNet.
- El bundle fp32 se omite por defecto en CPU para evitar fallos del kernel durante la conversión de la UNet, lo que limita la depuración en ese backend.
- El perfil `android-qnn-npu` es un perfil orientado a LiteRT/QNN, no un binario de contexto AOT de Qualcomm, lo que puede afectar al rendimiento real en NPU.
- Riesgo de alucinación y sesgos: heredados del modelo base Stable Diffusion v1.5, no documentados en esta exportación.
- Sin descargas ni likes en el momento de la consulta, lo que reduce la validación comunitaria del artefacto.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/NoxNotreve/stable-diffusion-v1-5-litert
- Modelo base: https://huggingface.co/stable-diffusion-v1-5/stable-diffusion-v1-5
- No se han encontrado en la información proporcionada enlaces adicionales a papers, blogs, repositorios o demos.
