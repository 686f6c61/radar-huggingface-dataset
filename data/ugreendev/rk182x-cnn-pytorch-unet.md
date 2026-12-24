# UGREENDEV/RK182X-CNN-Pytorch-UNet

## Resumen

CNN-Pytorch-UNet-T20 es una conversión al formato RKNN del modelo de segmentación de imágenes U-Net de `milesial/Pytorch-UNet`, publicada por el usuario UGREENDEV. El artefacto está pensado para ejecutarse en la NPU de los chips Rockchip RK1820 y RK1828, con el runtime RKNN v1.1.0, y no como un modelo de propósito general en PyTorch.

La configuración disponible (`Pytorch-UNet-512x288-w8a8-8`) trabaja a resolución 512x288 con cuantización de pesos y activaciones a 8 bits (w8a8) y utiliza 8 núcleos de NPU. Se trata de una red convolucional U-Net clásica para segmentación semántica binaria o multiclase, sin capacidades de lenguaje, visión generativa ni razonamiento.

Su relevancia es acotada pero práctica: permite desplegar un segmentador convolucional estándar en hardware Rockchip de bajo consumo sin reentrenar, siempre que se respete la licencia GPL-3.0 del modelo original y se use el runtime y los drivers correspondientes. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y no incluye model card con datos de entrenamiento ni métricas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN U-Net (encoder-decoder con conexiones de salto), derivada de `milesial/Pytorch-UNet` |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, no de texto) |
| Tipos de cuantizacion | w8a8 (pesos y activaciones a 8 bits) |
| Idiomas soportados | no disponible |
| Licencia | GPL-3.0 |
| Formato de pesos | RKNN (artefacto convertido para NPU Rockchip); no se distribuyen pesos safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo es una U-Net convolucional: un camino de contracción (encoder) que reduce la resolución espacial y un camino de expansión (decoder) que la recupera, unidos por conexiones de salto. La entrada se fija a 512x288 píxeles y la inferencia se ejecuta en la NPU de los chips RK1820 y RK1828 con 8 núcleos, usando el runtime RKNN v1.1.0.

No se proporciona información sobre el conjunto de datos de entrenamiento, el número de tokens o imágenes, el número de épocas, el esquema de aumentos de datos ni si hubo ajuste fino posterior. Tampoco se detalla el proceso de conversión a RKNN más allá de la referencia al modelo original `milesial/Pytorch-UNet` y a la versión de runtime. No hay innovaciones técnicas declaradas (ni decodificación especulativa, ni atención lineal, ni modos de razonamiento).

## Capacidades

- Segmentación de imágenes mediante una red convolucional U-Net a resolución fija de 512x288.
- Salida de máscaras de segmentación por píxel, adecuada para tareas binarias o multiclase según el modelo origen.
- Ejecución en NPU Rockchip RK1820 y RK1828 con cuantización w8a8 y 8 núcleos.
- Verificación de integridad mediante ficheros SHA256SUMS incluidos en el repositorio.
- No soporta generación de texto, razonamiento, código, matemáticas, tool calling, agentes ni capacidades multilingües.
- No dispone de modo de pensamiento ni de entrada de audio o vídeo declarada.

## Casos de uso

- Segmentación de imágenes médicas en dispositivos empotrados: el modelo puede generar máscaras de segmentación en un chip RK1820/RK1828 con bajo consumo, siempre que la tarea coincida con la del U-Net original y la resolución 512x288 sea aceptable.
- Inspección industrial en el borde: integración en cámaras o pasarelas Rockchip para detectar defectos o regiones de interés en tiempo real, usando la NPU en lugar de una CPU o GPU completa.
- Segmentación de escenas en robótica de bajo coste: el modelo puede ejecutarse localmente en un vehículo o robot con RK1828 para separar obstáculos o superficies, sin depender de la nube.
- Prototipado de pipelines de visión en hardware Rockchip: sirve como referencia para validar el flujo de conversión RKNN, la verificación SHA-256 y el despliegue con `rknn-smi`.
- Segmentación de imágenes satelitales o aéreas de baja resolución: el tamaño 512x288 y la cuantización w8a8 permiten procesar recortes en dispositivos con recursos limitados.
- Control de calidad en líneas de producción: el modelo puede clasificar píxeles de productos en cinta transportadora si se reentrena el U-Net origen con datos propios y se reconvierte a RKNN.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. El modelo está cuantizado a w8a8 y orientado a NPU, no a GPU; el consumo de memoria depende del runtime RKNN y del chip.
- GPU recomendadas: no aplica. El artefacto está preparado para NPU Rockchip RK1820 y RK1828.
- Compatibilidad con GPU de consumo: no disponible; el formato RKNN no es ejecutable directamente en GPUs NVIDIA o AMD.
- Opciones de despliegue: runtime RKNN v1.1.0 con los drivers correspondientes; verificación previa con `rknn-smi -v`. No se indica soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Resolucion | Cuantizacion | Hardware objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| CNN-Pytorch-UNet-T20 (este) | U-Net CNN convertida a RKNN | 512x288 | w8a8 | NPU RK1820, RK1828 | GPL-3.0 | Hugging Face, 0 descargas |
| milesial/Pytorch-UNet | U-Net CNN en PyTorch | configurable | FP32/FP16 | GPU/CPU genéricos | GPL-3.0 | GitHub, modelo origen |
| Otras conversiones RKNN de U-Net | U-Net CNN en RKNN | no disponible | no disponible | NPU Rockchip | variable | no disponible |

No se dispone de datos de rendimiento para establecer comparaciones cuantitativas con alternativas.

## Limitaciones y advertencias

- Licencia GPL-3.0: el uso comercial implica obligaciones de copyleft; hay que revisar `LICENSE` y `NOTICE` antes de integrarlo en productos propietarios.
- Los artefactos son derivados convertidos a RKNN y siguen sujetos a la licencia del modelo origen; además aplican las licencias del RKNN Toolkit y del RKNN Runtime, cuyas bibliotecas no se incluyen en el repositorio.
- Solo funciona en chips RK1820 y RK1828 con el runtime RKNN v1.1.0 y drivers compatibles; no es portable a GPU ni a CPU sin reconversión.
- La resolución está fijada a 512x288; entradas de otro tamaño requieren redimensionado previo.
- No hay información sobre sesgos, dominio de entrenamiento ni calidad de segmentación; el riesgo de resultados incorrectos en dominios distintos al del U-Net original es alto.
- El repositorio no incluye métricas, ejemplos de salida ni demos; la validación corre por cuenta del usuario.
- El tamaño del repositorio se reporta como 0.0 GB, lo que puede indicar que los artefactos no están presentes o que la métrica no se ha calculado; conviene verificar los ficheros tras la descarga con `sha256sum -c SHA256SUMS`.
- No se declaran idiomas soportados ni capacidades de texto; no debe usarse como modelo de lenguaje.

## Enlaces

- Hugging Face: https://huggingface.co/UGREENDEV/RK182X-CNN-Pytorch-UNet
- Modelo origen: https://github.com/milesial/Pytorch-UNet
- Documentación de configuración en el repositorio: `Pytorch-UNet-512x288-w8a8-8/README.md` y `Pytorch-UNet-512x288-w8a8-8/README_CN.md`
- Ficheros de licencia y atribución: `LICENSE` y `NOTICE` en el repositorio
