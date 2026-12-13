# singletonstudio/RIFE-CoreML

## Resumen

RIFE-CoreML es una conversión a Core ML del modelo RIFE (Real-Time Intermediate Flow Estimation) v4, una red neuronal diseñada para interpolación de fotogramas de vídeo. El modelo original fue desarrollado por investigadores de Megvii Inc. y presentado en el paper "Real-Time Intermediate Flow Estimation for Video Frame Interpolation" (ECCV 2022). Esta conversión concreta, publicada por singletonstudio, empaqueta el modelo en formato ML Program con precisión fp16 para su ejecución en dispositivos Apple con iOS 18 o superior.

El modelo resuelve un problema clásico de posproducción y reproducción de vídeo: generar fotogramas intermedios sintéticos entre dos fotogramas consecutivos para aumentar la tasa de refresco (por ejemplo, pasar de 30 a 60 o 120 fps). A diferencia de enfoques más costosos computacionalmente, RIFE estima el flujo óptico intermedio de forma directa y en tiempo real, lo que lo hace adecuado para aplicaciones en el dispositivo.

La relevancia de esta ficha radica en su naturaleza de artefacto de despliegue: no es un modelo de lenguaje ni un modelo generativo de propósito general, sino una red especializada de visión por computador convertida para el ecosistema Core ML de Apple. El repositorio tiene 0 descargas y 1 like en el momento de la consulta, y un tamaño de 0.0 GB reportado, lo que sugiere un artefacto compacto o una métrica de tamaño no poblada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RIFE v4 (IFNet, estimación de flujo óptico intermedio); red convolucional especializada en interpolación de fotogramas |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | fp16 (pesos almacenados en fp16 en la conversión Core ML) |
| Idiomas soportados | no aplica (modelo de vídeo, sin capacidades lingüísticas) |
| Licencia | MIT (© Megvii Inc.) |
| Formato de pesos | `.mlpackage` (Core ML ML Program); pesos originales en safetensors (`flownet.safetensors`) |

## Arquitectura y entrenamiento

RIFE v4 se basa en una red de estimación de flujo óptico intermedio (IFNet) que predice el movimiento entre dos fotogramas y sintetiza el fotograma central en t = 0.5. La innovación principal del trabajo original es la estimación directa del flujo intermedio sin necesidad de calcular flujos bidireccionales completos, lo que reduce el coste computacional y permite inferencia en tiempo real. El modelo original se entrenó sobre datasets de vídeo de alta tasa de refresco, aunque la model card de esta conversión no detalla el número de tokens, la composición del dataset ni si hubo fases de refinamiento con RLHF o DPO (no aplicables a este tipo de red).

La conversión a Core ML se realizó con coremltools 9 manteniendo los pesos sin cambios y almacenándolos en fp16. El trabajo técnico destacable es la reconstrucción de la rejilla de `grid_sample` sin lecturas de forma, de modo que un único grafo trazado admite dos formas de entrada: 544×960 y 960×544. La matemática es idéntica a la del modelo original. El modelo produce únicamente el fotograma intermedio en t = 0.5; para interpolación ×4 se ejecuta de forma recursiva (primero 0.5, luego 0.25 y 0.75).

## Capacidades

- Interpolación de fotogramas de vídeo: genera el fotograma intermedio (t = 0.5) entre dos fotogramas de entrada.
- Estimación de flujo óptico intermedio mediante IFNet.
- Soporte de dos resoluciones enumeradas: 544×960 y 960×544 (entrada float32 `1×3×H×W`, RGB en 0…1).
- Salida float32 `1×3×H×W` en RGB aproximadamente 0…1 (requiere clamp antes de su uso).
- Interpolación recursiva para factores ×4 (ejecuciones sucesivas en 0.5, 0.25 y 0.75).
- Ajuste de otras resoluciones mediante escalado y padding a 960×544 o 544×960.
- No dispone de tool calling, function calling, razonamiento multi-paso, capacidades multilingües ni modo thinking: es un modelo puramente visual y especializado.

## Casos de uso

- Aumento de tasa de refresco en reproducción de vídeo: el modelo genera fotogramas intermedios para pasar de 30 a 60 fps en dispositivos Apple, aprovechando la ejecución en el dispositivo vía Core ML y la ventana de dos fotogramas consecutivos como única entrada.
- Posproducción y edición de vídeo en iOS/macOS: integrable en apps de edición que necesiten slow-motion sintético o conversión de material de 24/30 fps a 60/120 fps, con la ventaja de que el modelo corre localmente y no requiere subir el vídeo a la nube.
- Creación de contenido para redes sociales: generación de clips con movimiento más fluido a partir de grabaciones de baja tasa, usando la interpolación recursiva ×4 para obtener 0.25 y 0.75 además del fotograma central.
- Restauración y mejora de material de archivo: interpolación de vídeo antiguo o de baja tasa de refresco para mejorar la percepción de fluidez, con escalado y padding a las resoluciones soportadas (544×960 o 960×544).
- Aplicaciones de realidad aumentada y vídeo en tiempo real: al ser un modelo compacto convertido a Core ML fp16, puede integrarse en pipelines de captura y procesamiento en directo en iPhone/iPad con iOS 18 o superior.
- Investigación en visión por computador: uso como referencia reproducible del modelo RIFE v4 en formato Core ML para experimentos de interpolación y comparación de flujos ópticos, partiendo de los pesos oficiales reempaquetados en safetensors.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas como PSNR, SSIM, VFIPS ni comparaciones cuantitativas con otros métodos de interpolación.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (no se especifica el número de parámetros ni el consumo de memoria).
- GPU recomendadas: no disponible; el modelo está orientado a hardware Apple (Neural Engine y GPU integrada) mediante Core ML, no a GPUs NVIDIA.
- Compatibilidad con GPU de consumo: el artefacto es específico para el ecosistema Apple (iOS 18+); no se distribuye en formato GGUF ni para CUDA.
- Opciones de despliegue: Core ML (ML Program) en iOS 18+ y macOS compatible; requiere coremltools para su manipulación. No se indica soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput estimados: no disponibles; dependen del dispositivo Apple concreto y de la resolución de entrada.

## Comparativa con modelos similares

| Modelo | Tipo | Resolución de entrada | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RIFE-CoreML (esta ficha) | Interpolación de fotogramas (RIFE v4) | 544×960 y 960×544 | `.mlpackage` (Core ML, fp16) | MIT | Hugging Face (singletonstudio/RIFE-CoreML) |
| RIFE v4 original (hzwer/Practical-RIFE) | Interpolación de fotogramas | flexible (según implementación) | PyTorch | MIT | GitHub |
| RIFE-safetensors (TensorForger) | Pesos RIFE v4 | no aplica (pesos) | safetensors | MIT | Hugging Face |

No se dispone de datos de benchmarks que permitan comparar el rendimiento cuantitativo (PSNR/SSIM) frente a alternativas como FILM, DAIN o Super SloMo en la información proporcionada.

## Limitaciones y advertencias

- Modelo especializado: no es un modelo de lenguaje ni generativo de propósito general; no admite texto, tool calling ni razonamiento.
- Solo genera el fotograma central t = 0.5; para otros instantes temporales hay que recurrir a ejecuciones recursivas.
- Resoluciones de entrada limitadas a 544×960 y 960×544; otras resoluciones requieren escalado y padding, lo que puede introducir artefactos en los bordes.
- La salida debe aplicarse clamp antes de su uso (valores RGB aproximadamente en 0…1).
- Dependencia del ecosistema Apple: requiere Core ML e iOS 18 o superior; no es portable a otras plataformas sin reconversión.
- Riesgo de artefactos en movimientos oclusiones complejas, propio de los métodos de estimación de flujo óptico (no cuantificado en la información disponible).
- Licencia MIT permite uso comercial, pero exige conservar el aviso de copyright de Megvii Inc. al redistribuir.
- Repositorio con 0 descargas y 1 like: ecosistema de validación muy limitado; conviene verificar la integridad del `.mlpackage` antes de usarlo en producción.
- No se documentan sesgos ni evaluaciones de robustez específicas para esta conversión.

## Enlaces

- Hugging Face: https://huggingface.co/singletonstudio/RIFE-CoreML
- Paper (ECCV 2022): Zhewei Huang, Tianyuan Zhang, Wen Heng, Boxin Shi, Shuchang Zhou, "Real-Time Intermediate Flow Estimation for Video Frame Interpolation"
- Código original: https://github.com/hzwer/ECCV2022-RIFE
- Código práctico: https://github.com/hzwer/Practical-RIFE
- Pesos en safetensors: https://huggingface.co/TensorForger/RIFE-safetensors
