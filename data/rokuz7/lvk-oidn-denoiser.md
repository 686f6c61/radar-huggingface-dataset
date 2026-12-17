# rokuz7/lvk-oidn-denoiser

## Resumen

`rokuz7/lvk-oidn-denoiser` es un modelo de eliminacion de ruido (denoising) para renderizado por trazado de rayos en tiempo real, publicado por el usuario rokuz7. Se trata de una red U-Net `rt_hdr_alb_nrm` procedente de Intel Open Image Denoise (OIDN) 2.5.1, reentrenada (fine-tuning) sobre fotogramas de trazado de caminos a 1 muestra por pixel generados con el motor LightweightVK y cuantizada a int8. El objetivo es reducir el ruido de imagenes HDR de baja tasa de muestras antes de un escalador temporal, manteniendo la resolucion nativa de render.

El modelo es relevante porque demuestra un flujo completo de despliegue de denoising neuronal en movil y GPU de escritorio: incluye pesos en fp16 e int8, escalas de activacion y grafos TOSA (`.vgf`) precompilados para resoluciones concretas (960x544 y 960x608), lo que facilita su integracion en pipelines Vulkan. Con 1,05 ms por fotograma en una RTX 4090 en int8, es una alternativa practica a OIDN 2.5.1 con latencia menor y PSNR ligeramente superior en la escena evaluada.

No es un modelo de lenguaje: no tiene parametros de contexto, idiomas ni capacidades de generacion de texto. Es un modelo de vision especializado en reconstruccion de imagen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | U-Net `rt_hdr_alb_nrm` (derivada de Intel Open Image Denoise 2.5.1) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen; entrada `[1, H, W, 9]`, H y W multiplos de 16) |
| Tipos de cuantizacion | fp16 e int8 (activaciones con zero point -128, pesos por canal de salida, sesgos int32) |
| Idiomas soportados | no aplica |
| Licencia | Apache-2.0 |
| Formato de pesos | `.tza` (fp16 e int8), `.qtza`, `.scales` y grafos TOSA `.vgf` |

## Arquitectura y entrenamiento

La arquitectura es una U-Net de denoising con tres entradas auxiliares: color en la funcion de transferencia perceptual de OIDN tras autoexposicion, albedo y normal mapeada a `[0, 1]`, empaquetadas en un tensor de entrada `[1, H, W, 9]`. La salida es `[1, H, W, 3]` en la misma funcion de transferencia. Las dimensiones H y W deben ser multiplos de 16.

El modelo parte de los pesos de Intel Open Image Denoise 2.5.1 (Apache-2.0) y se somete a fine-tuning sobre fotogramas de trazado de caminos a 1 muestra por pixel de la escena `ARM_005_NeuralPathTracing` de LightweightVK. El dataset de entrenamiento esta publicado como `rokuz7/lvk-oidn-denoiser-data`. Ademas del modelo fp16, se incluye una variante obtenida mediante entrenamiento consciente de cuantizacion (quantization-aware training) y convertida a int8 con pesos por canal de salida, sesgos int32, multiplicadores y desplazamientos de reescalado por canal, y salida int16 con escala 2^-14. El detalle del procedimiento esta en el `RUNBOOK.md` del repositorio.

## Capacidades

- Eliminacion de ruido de imagenes HDR de trazado de caminos a 1 muestra por pixel.
- Uso de guias geometricas (albedo y normales) ademas del color para mejorar la reconstruccion.
- Operacion a resolucion de render, antes de un escalador temporal.
- Ejecucion en fp16 e int8, con grafos TOSA precompilados para 960x544 y 960x608.
- Compatibilidad con Vulkan mediante los grafos `.vgf` generados para TOSA.
- No soporta generacion de texto, codigo, tool calling, agentes ni capacidades multilingues.

## Casos de uso

- Renderizado en tiempo real en videojuegos: el modelo se aplica sobre el fotograma HDR a 1 spp antes del escalador temporal, reduciendo el ruido visible con 1,05 ms por fotograma en int8 en RTX 4090.
- Trazado de caminos neuronal en movil: los grafos TOSA precompilados para 960x544 (ventana 1920x1080) y 960x608 (ventana 1920x1200) permiten desplegar el denoiser en GPUs compatibles con TOSA sin recompilar el grafo.
- Integracion en LightweightVK: al derivar de la escena `ARM_005_NeuralPathTracing`, encaja directamente en el pipeline de ese motor para sustituir o complementar el denoiser clasico.
- Prototipado de renderizado offline de baja tasa de muestras: permite generar imagenes de calidad aceptable con 1 spp en lugar de 4096 spp, acelerando previsualizaciones y pruebas de escena.
- Evaluacion de cuantizacion en pipelines graficos: el par fp16/int8 con PSNR 32,82 dB y 32,57 dB respectivamente sirve para medir la perdida de calidad frente al ahorro de latencia (1,54 ms frente a 1,05 ms).
- Investigacion en denoising guiado por albedo y normales: el modelo y su dataset asociado permiten reproducir y extender el fine-tuning sobre nuevas escenas.

## Benchmarks y rendimiento

Resultados en 960x600, escena Bistro, comparados contra 4096 muestras por pixel:

| Modelo | PSNR (dB) | RTX 4090 (ms) |
|---|---|---|
| OIDN 2.5.1 | 32,09 | no disponible |
| fp16 | 32,82 | 1,54 |
| int8 | 32,57 | 1,05 |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el tamano del repositorio es de 0,0 GB y los pesos son fp16 e int8, por lo que la huella es reducida.
- GPU recomendadas: RTX 4090 (medida de referencia con 1,54 ms en fp16 y 1,05 ms en int8); no se han publicado medidas para otras GPU.
- GPU de consumo: no hay datos publicados sobre modelos concretos; el uso de int8 y grafos TOSA sugiere viabilidad en GPU de gama media y movil, pero no esta cuantificado.
- Opciones de despliegue: grafos TOSA `.vgf` para Vulkan; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: 1,54 ms (fp16) y 1,05 ms (int8) por fotograma a 960x600 en RTX 4090.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada | PSNR (Bistro, 960x600) | Latencia RTX 4090 | Licencia |
|---|---|---|---|---|---|
| OIDN 2.5.1 | U-Net denoiser | color, albedo, normal | 32,09 dB | no disponible | Apache-2.0 |
| lvk-oidn-denoiser fp16 | U-Net fine-tuned | color, albedo, normal | 32,82 dB | 1,54 ms | Apache-2.0 |
| lvk-oidn-denoiser int8 | U-Net fine-tuned cuantizada | color, albedo, normal | 32,57 dB | 1,05 ms | Apache-2.0 |

No se dispone de comparativas con otros denoisers neuronales (por ejemplo, OptiX denoiser o NRD) en la informacion proporcionada.

## Limitaciones y advertencias

- El fine-tuning se realizo sobre una unica escena (`ARM_005_NeuralPathTracing`), por lo que la generalizacion a otras escenas no esta documentada.
- La entrada exige H y W multiplos de 16 y un formato concreto `[1, H, W, 9]` con color en la funcion de transferencia perceptual de OIDN tras autoexposicion; un preprocesado incorrecto degrada el resultado.
- Los grafos TOSA solo estan precompilados para 960x544 y 960x608; otras resoluciones requieren generar nuevos grafos.
- La cuantizacion int8 reduce el PSNR en 0,25 dB frente a fp16 (32,57 frente a 32,82 dB), lo que puede ser apreciable en escenas con detalles finos.
- No hay datos publicados de sesgos, alucinacion ni comportamiento fuera de la distribucion de entrenamiento.
- La licencia Apache-2.0 permite uso comercial; los pesos derivan de OIDN (Apache-2.0, Copyright Intel Corporation) y los datos de entrenamiento provienen de la escena Amazon Lumberyard Bistro (CC BY 4.0), cuya atribucion debe respetarse.
- El repositorio no presenta descargas ni likes y no tiene pipeline asignado, por lo que su madurez y soporte comunitario son limitados.

## Enlaces

- Hugging Face: https://huggingface.co/rokuz7/lvk-oidn-denoiser
- Dataset de entrenamiento: https://huggingface.co/datasets/rokuz7/lvk-oidn-denoiser-data
- Intel Open Image Denoise: https://github.com/RenderKit/oidn
- LightweightVK: https://github.com/corporateshark/lightweightvk
- RUNBOOK de entrenamiento: `RUNBOOK.md` en el repositorio de Hugging Face
