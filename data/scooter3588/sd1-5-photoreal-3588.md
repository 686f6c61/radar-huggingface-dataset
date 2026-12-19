# scooter3588/sd1.5-photoreal-3588

## Resumen

`scooter3588/sd1.5-photoreal-3588` es una conversión a formato RKNN del modelo de difusión `Umranz/SD1.5-Uncensored-Photoreal`, un fine-tuning de Stable Diffusion 1.5 orientado a generación de imágenes fotorrealistas. Lo publica el usuario `scooter3588` en Hugging Face y su rasgo diferencial es la etiqueta `rknn` junto a `3588`, que apunta a su uso en los NPU de los SoC Rockchip RK3588 (placas como Orange Pi 5, Radxa Rock 5 o FriendlyElec NanoPi R6).

Se trata, por tanto, de un artefacto de despliegue en el borde (edge) más que de un modelo nuevo: el objetivo es ejecutar inferencia de texto a imagen en hardware ARM con aceleración NPU, sin GPU dedicada. El repositorio ocupa 2,2 GB y se distribuye bajo licencia CreativeML OpenRAIL-M, la misma familia de licencias que emplean los modelos derivados de Stable Diffusion.

La relevancia actual es limitada pero específica: permite a desarrolladores de sistemas embebidos y robótica local probar generación de imágenes en placas RK3588, un nicho donde las alternativas (ONNX Runtime, MNN, NCNN) tienen menos soporte maduro para modelos de difusión. No obstante, la ficha del modelo carece de documentación técnica detallada, por lo que muchos parámetros deben considerarse no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusión latente (UNet + VAE + encoder de texto CLIP), derivada de Stable Diffusion 1.5; conversión a RKNN para NPU Rockchip |
| Parametros totales | no disponible (el repositorio pesa 2,2 GB, coherente con pesos en precisión reducida o cuantizados) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible (en SD 1.5 el límite típico del prompt es de 77 tokens CLIP) |
| Tipos de cuantizacion | no disponible; el formato RKNN suele implicar cuantización int8 o fp16, pero no se especifica |
| Idiomas soportados | no disponible (los prompts de SD 1.5 se procesan habitualmente en inglés) |
| Licencia | creativeml-openrail-m |
| Formato de pesos | RKNN (conversión para NPU Rockchip; no se indica si se incluyen safetensors o checkpoints originales) |

## Arquitectura y entrenamiento

El modelo base es `Umranz/SD1.5-Uncensored-Photoreal`, un fine-tuning de Stable Diffusion 1.5. SD 1.5 emplea una arquitectura de difusión latente con un UNet de aproximadamente 860 millones de parámetros, un autoencoder VAE y un encoder de texto CLIP ViT-L/14 con 77 tokens de contexto. El fine-tuning del autor original está orientado a estética fotorrealista y a retirar las restricciones de contenido del modelo original, según se deduce del nombre del repositorio base.

La contribución de `scooter3588` es la conversión a RKNN, el formato de runtime de Rockchip para ejecutar redes neuronales en la NPU de sus SoC. No se documenta en la model card el proceso de conversión, la precisión final de los pesos, ni si se han cuantizado los componentes por separado (UNet, VAE, CLIP). Tampoco hay información sobre el dataset de entrenamiento del fine-tuning, el número de pasos, ni si se aplicaron técnicas como DreamBooth, LoRA fusionado o ajuste completo. No consta uso de RLHF ni de DPO, algo esperable en modelos de difusión.

## Capacidades

- Generación de imágenes a partir de texto (texto a imagen) mediante prompts descriptivos en inglés, heredadas de Stable Diffusion 1.5.
- Generación fotorrealista: el fine-tuning base está orientado a fotografías realistas.
- Contenido sin filtros de seguridad del modelo original, dado el nombre "Uncensored" del modelo base.
- Ejecución en NPU Rockchip RK3588 mediante el runtime RKNN.
- No se documenta soporte de image-to-image, inpainting, controlnet, LoRA adicional ni tool calling.
- No se documentan capacidades multilingües ni de razonamiento; el encoder CLIP de SD 1.5 está entrenado principalmente en inglés.
- No se documenta modo de pensamiento ni etiquetas think (no aplica a un modelo de difusión).

## Casos de uso

- Generación de imágenes en placas RK3588 sin GPU: el modelo se cargaría con el runtime RKNN en una Orange Pi 5 o Radxa Rock 5 para producir ilustraciones o prototipos visuales en local, aprovechando la NPU de 6 TOPS del SoC.
- Prototipado de aplicaciones de borde con privacidad: al ejecutarse íntegramente en dispositivo, permite generar imágenes sin enviar prompts a servicios en la nube, útil en entornos con requisitos de confidencialidad.
- Kioscos y señalización digital: generación bajo demanda de fondos o carteles en dispositivos empotrados con RK3588, siempre que la latencia de la NPU sea aceptable para el caso de uso.
- Educación e investigación en IA embebida: banco de pruebas para estudiar el rendimiento de modelos de difusión en NPU de bajo consumo y comparar con implementaciones en CPU o GPU integrada.
- Generación de assets para videojuegos o prototipos: creación rápida de texturas o conceptos visuales en un equipo de desarrollo con hardware ARM, sin depender de estaciones con GPU.
- Evaluación de fine-tunings fotorrealistas: el modelo sirve para comparar la calidad del fine-tuning `Umranz/SD1.5-Uncensored-Photoreal` frente a SD 1.5 original en un entorno de ejecución concreto (RKNN), aunque no se publican métricas al respecto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de calidad de imagen (FID, CLIP score), ni de latencia o throughput en RK3588.

## Requisitos de hardware

- Hardware objetivo: SoC Rockchip RK3588 o RK3588S con NPU de hasta 6 TOPS (Orange Pi 5, Radxa Rock 5, NanoPi R6, FriendlyElec CM3588, entre otros).
- VRAM/RAM estimada: no disponible; el repositorio pesa 2,2 GB, por lo que se necesita al menos esa cantidad de memoria más el overhead del runtime RKNN. En placas RK3588 con 4 GB de RAM el margen puede ser ajustado; se recomienda 8 GB o más.
- GPU dedicada: no aplica; el artefacto está pensado para NPU. No se documenta si los pesos RKNN son compatibles con CUDA o ROCm.
- Cabe en GPU de consumo: no disponible; al estar en formato RKNN, no se puede cargar directamente en PyTorch con CUDA sin reconvertir.
- Opciones de despliegue: runtime RKNN de Rockchip (librería `rknn-toolkit2` / `rknnlite`), habitualmente a través de Python o C++ en la placa. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de difusión de este tipo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| scooter3588/sd1.5-photoreal-3588 | no disponible (base SD 1.5, ~860 M en UNet) | 77 tokens CLIP (no confirmado) | RKNN | CreativeML OpenRAIL-M | Conversión para NPU RK3588 |
| Umranz/SD1.5-Uncensored-Photoreal | ~860 M (UNet SD 1.5) | 77 tokens CLIP | safetensors (habitual) | no disponible en la información | Modelo base del que deriva |
| Stable Diffusion 1.5 (runwayml) | ~860 M (UNet) | 77 tokens CLIP | safetensors, ckpt | CreativeML OpenRAIL-M | Referencia original, sin cuantizar para NPU |
| SDXL (Stability AI) | ~2,6 B (UNet) + encoders | 77 tokens CLIP + OpenCLIP | safetensors | CreativeML OpenRAIL++-M | Mayor calidad, pero demasiado grande para NPU RK3588 en la práctica |

La comparativa se limita a modelos de la misma familia; no se dispone de datos de rendimiento para comparar calidad de imagen ni velocidad de inferencia.

## Limitaciones y advertencias

- Documentación mínima: la model card no incluye instrucciones de uso, precisión de los pesos, ni detalles de la conversión RKNN; el usuario deberá inferir el flujo de despliegue.
- Licencia CreativeML OpenRAIL-M: permite uso comercial con restricciones de uso (prohibiciones de usos dañinos descritas en la licencia); conviene revisar las cláusulas de uso aceptable antes de integrarlo en producción.
- Contenido sin filtros: el modelo base se denomina "Uncensored", por lo que puede generar contenido sensible o inapropiado; se recomienda aplicar filtros o moderación en aplicaciones orientadas al público.
- Sesgos heredados de SD 1.5: sesgos de género, etnia y estereotipos presentes en los datos de entrenamiento originales de Stable Diffusion.
- Riesgo de alucinación visual: como todo modelo de difusión, puede producir anatomías incorrectas, texto ilegible y artefactos, especialmente con prompts complejos.
- Idioma: el encoder CLIP de SD 1.5 rinde peor con prompts en castellano que en inglés; se recomienda escribir los prompts en inglés.
- Contexto limitado: 77 tokens de CLIP (valor típico de SD 1.5, no confirmado en esta ficha) restringe la complejidad de los prompts.
- Sin métricas de rendimiento: no hay datos de latencia ni de calidad de imagen en RK3588, por lo que el rendimiento real debe medirse en la placa objetivo.
- Sin soporte documentado de ecosistema: no se indica compatibilidad con difusers, ComfyUI ni pipelines estándar; el uso queda ligado al runtime RKNN.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso en la comunidad ni de validación por terceros.

## Enlaces

- Hugging Face: https://huggingface.co/scooter3588/sd1.5-photoreal-3588
- Modelo base: https://huggingface.co/Umranz/SD1.5-Uncensored-Photoreal
- Licencia CreativeML OpenRAIL-M: https://huggingface.co/spaces/CompVis/stable-diffusion-license
- Documentación de RKNN (Rockchip): no disponible en la información proporcionada
