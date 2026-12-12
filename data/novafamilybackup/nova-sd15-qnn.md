# novafamilybackup/nova-sd15-qnn

## Resumen

nova-sd15-qnn es un paquete de pesos precompilados de Stable Diffusion 1.5 empaquetados para ejecutarse sobre la NPU Hexagon (HTP) de Qualcomm mediante el Execution Provider QNN de ONNX Runtime. No es un modelo entrenado por el autor: se trata de una copia de seguridad, sin modificaciones, de los paquetes publicados en Qualcomm AI Hub bajo el identificador `qualcomm/Stable-Diffusion-v1.5` (release v0.68.0, cuantización w8a16), distribuidos en el repositorio por la familia de aplicaciones NovaFamily para su uso en Android.

El modelo resuelve un problema de despliegue: permitir la generación de imágenes texto-a-imagen en el propio dispositivo (on-device) en móviles con SoC Snapdragon, evitando la inferencia en la nube y la dependencia de GPUs de escritorio. Para ello se distribuyen archivos ZIP por chipset, cada uno con el grafo ONNX compilado para el backend QNN, más un índice `release_assets.json` que mapea cada chipset con su paquete correspondiente.

La relevancia es operativa: el repositorio ocupa 5,7 GB y contiene artefactos listos para cargar con ONNX Runtime QNN EP, sin pesos en formato safetensors ni GGUF. El modelo subyacente es Stable Diffusion 1.5 (UNet + VAE + codificador de texto CLIP), con pesos cuantizados a 8 bits para activaciones y 16 bits para pesos (w8a16), lo que reduce el consumo de memoria frente a la versión en fp16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Stable Diffusion 1.5 (UNet latente + VAE + codificador de texto CLIP), compilada para QNN HTP |
| Parametros totales | no disponible (SD 1.5 original: aproximadamente 860 M en UNet; total del pipeline no indicado en la informacion) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el codificador CLIP de SD 1.5 admite 77 tokens de prompt) |
| Tipos de cuantizacion | w8a16 (pesos 8 bits, activaciones 16 bits) |
| Idiomas soportados | no disponible (el codificador CLIP de SD 1.5 esta entrenado principalmente en ingles) |
| Licencia | CreativeML OpenRAIL-M, mas los terminos del modelo de Qualcomm AI Hub |
| Formato de pesos | ONNX compilado para QNN, empaquetado en ZIP por chipset; indice en `release_assets.json` |

## Arquitectura y entrenamiento

El pipeline corresponde a Stable Diffusion 1.5: un autoencoder variacional (VAE) que comprime imágenes a un espacio latente, una UNet que aplica difusión en ese espacio latente condicionada por el codificador de texto CLIP, y un decodificador VAE que reconstruye la imagen final. Sobre esta base, Qualcomm AI Hub ha compilado el grafo a ONNX y lo ha precompilado para el backend QNN, de modo que la inferencia se ejecuta en la NPU Hexagon (HTP) del SoC Snapdragon en lugar de la CPU o la GPU.

No se proporciona información sobre el entrenamiento original de SD 1.5 en esta ficha (número de tokens, composición del dataset, RLHF/DPO), ni sobre el proceso de calibración de la cuantización w8a16 empleado por Qualcomm AI Hub. La innovación técnica destacable es el despliegue on-device: paquetes compilados por chipset que aprovechan la NPU para reducir latencia y consumo energético en Android, con ejecución a través de ONNX Runtime QNN Execution Provider. No se documentan técnicas como decodificación especulativa ni atención lineal.

## Capacidades

- Generación de imágenes texto-a-imagen a partir de prompts en lenguaje natural, con el pipeline SD 1.5.
- Ejecución en la NPU Hexagon de chipsets Snapdragon compatibles mediante ONNX Runtime QNN EP.
- Paquetes precompilados por chipset, seleccionables a través del índice `release_assets.json`.
- Cuantización w8a16 orientada a reducir el uso de memoria en dispositivos móviles.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión de entrada, audio ni modo de pensamiento.
- Capacidad multilingüe: no disponible; el codificador CLIP de SD 1.5 está orientado principalmente al inglés.

## Casos de uso

- Generación de imágenes on-device en apps Android: la aplicación carga el paquete QNN correspondiente al chipset del teléfono y ejecuta la difusión en la NPU, sin enviar el prompt a un servidor.
- Funciones de edición creativa offline: avatares, fondos o ilustraciones generadas localmente en aplicaciones de fotografía, con la ventaja de que no se requiere conectividad.
- Prototipado de experiencias de IA generativa en móvil: equipos que quieran evaluar latencia y consumo reales de SD 1.5 sobre HTP antes de comprometerse con un despliegue en producción.
- Integración en pipelines de CI para apps móviles: verificar que los paquetes por chipset se cargan correctamente con ONNX Runtime QNN EP en dispositivos de prueba.
- Distribución controlada de artefactos: el repositorio sirve como espejo de los paquetes de Qualcomm AI Hub para apps que necesitan una copia estable y versionada (release v0.68.0).
- Investigación sobre cuantización y aceleración en NPU: comparar el comportamiento de w8a16 sobre HTP frente a ejecuciones en CPU o GPU con el mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM: no aplica en el sentido habitual; el modelo se ejecuta en la NPU Hexagon del SoC, no en una GPU dedicada. El repositorio completo ocupa 5,7 GB, pero cada paquete por chipset es un subconjunto.
- GPU recomendadas: no aplica; el destino es la NPU HTP de Qualcomm Snapdragon.
- Cabe en consumer GPU: no es el escenario previsto; el formato QNN compilado no está pensado para GPUs de escritorio.
- Opciones de despliegue: ONNX Runtime con QNN Execution Provider en Android, cargando el ZIP correspondiente al chipset indicado en `release_assets.json`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Destino |
|---|---|---|---|---|---|
| nova-sd15-qnn | no disponible (base SD 1.5) | 77 tokens de prompt (CLIP) | ONNX compilado QNN (ZIP por chipset) | CreativeML OpenRAIL-M + terminos Qualcomm AI Hub | NPU Hexagon en Android |
| Stable Diffusion 1.5 (original) | aproximadamente 860 M en UNet | 77 tokens de prompt | safetensors / diffusers | CreativeML OpenRAIL-M | GPU/CPU |
| qualcomm/Stable-Diffusion-v1.5 (AI Hub) | no disponible | 77 tokens de prompt | ONNX QNN precompilado | CreativeML OpenRAIL-M + terminos AI Hub | NPU Hexagon en Android |

La comparativa con otros modelos de difusión de tamaño similar (SD 2.1, SDXL Turbo) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Es una copia de seguridad sin modificaciones de los paquetes de Qualcomm AI Hub; no hay entrenamiento ni ajuste propio por parte del autor del repositorio.
- Los paquetes están compilados por chipset: un ZIP no es portable entre distintos SoC Snapdragon; es obligatorio consultar `release_assets.json`.
- La cuantización w8a16 puede degradar la calidad de imagen frente a la versión fp16 del modelo original.
- El codificador CLIP de SD 1.5 está orientado al inglés; el rendimiento con prompts en castellano puede ser limitado.
- Riesgo de sesgos y de contenido problemático inherente a Stable Diffusion 1.5; la licencia CreativeML OpenRAIL-M impone restricciones de uso que deben respetarse.
- Se aplican además los términos del modelo de Qualcomm AI Hub; es necesario revisarlos antes de un uso comercial.
- El repositorio no incluye pipeline declarado ni idiomas declarados en Hugging Face; la integración debe hacerse manualmente con ONNX Runtime.
- No se documentan benchmarks ni métricas de latencia, por lo que el rendimiento real debe medirse en el dispositivo objetivo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/novafamilybackup/nova-sd15-qnn
- Modelo base: https://huggingface.co/stable-diffusion-v1-5/stable-diffusion-v1-5
- Qualcomm AI Hub, modelo de referencia: https://huggingface.co/qualcomm/Stable-Diffusion-v1.5
- Qualcomm AI Hub (portal): https://aihub.qualcomm.com
- ONNX Runtime QNN Execution Provider: https://onnxruntime.ai/docs/execution-providers/QNN-ExecutionProvider.html
- Licencia CreativeML OpenRAIL-M: https://huggingface.co/spaces/CompVis/stable-diffusion-license
