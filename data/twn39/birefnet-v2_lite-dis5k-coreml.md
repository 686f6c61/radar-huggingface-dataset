# twn39/BiRefNet-V2_lite-DIS5K-CoreML

## Resumen

BiRefNet-V2_lite-DIS5K-CoreML es una conversión a formato CoreML (MLProgram, iOS 18+ / macOS 15+) del modelo ZhengPeng7/BiRefNet-V2_lite-DIS5K, una variante ligera de BiRefNet-V2 con backbone DINOv3-S+ de aproximadamente 35,4 millones de parámetros. Está especializado en segmentación dicotómica de imágenes (DIS) y generación de máscaras de primer plano, tareas orientadas a eliminación de fondo y recorte automático de objetos. Lo publica el usuario twn39 y su valor principal es que permite ejecutar un modelo de segmentación de alta resolución de forma nativa en Apple Silicon, tanto en iOS como en macOS.

El repositorio incluye cuatro variantes empaquetadas: dos resoluciones de entrada (1024×1024 y 512×512) y dos precisiones de almacenamiento (FP16 mixto quirúrgico y cuantización de pesos INT8 por canal con activaciones FP16, denotada w8a16). Todas las variantes se han verificado numéricamente contra la referencia FP32 en PyTorch sobre imágenes reales, con valores de IoU que llegan a 1,0000 en el mejor caso. El tamaño del repositorio es de 0,2 GB y los bundles individuales ocupan entre 43,7 MB y 77,0 MB en disco.

La relevancia actual del modelo reside en que resuelve un problema concreto de despliegue: el modelo original fue entrenado en bfloat16 y rechaza explícitamente `model.half()` porque FP16 puro produce máscaras completamente NaN. Esta conversión identifica el punto exacto de desbordamiento (convoluciones no normalizadas de la etapa 0 del decodificador) y aplica una precisión mixta selectiva que mantiene solo unas pocas operaciones en FP32, lo que permite obtener un modelo CoreML estable, ligero y rápido sin renunciar a la fidelidad de la máscara.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BiRefNet-V2 con backbone DINOv3-S+ (transformer de segmentación con decodificador multi-etapa y atención guiada semánticamente) |
| Parametros totales | ~35,4 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de imagen 1024×1024 o 512×512) |
| Tipos de cuantizacion | FP16 mixto quirúrgico (mixed_fp16) y pesos INT8 por canal con activaciones FP16 (w8a16) |
| Idiomas soportados | no disponible (modelo de imagen, sin procesamiento de lenguaje) |
| Licencia | MIT y DINOv3 (licencia compuesta "mit-and-dinov3") |
| Formato de pesos | CoreML `.mlpackage` (MLProgram, minimum_deployment_target iOS 18) |
| Tamano en disco | 77,0 MB (1024 mixed_fp16), 44,5 MB (1024 w8a16), 76,2 MB (512 mixed_fp16), 43,7 MB (512 w8a16) |
| Resolucion de entrada | 1024×1024 o 512×512, RGB de 8 bits vía CVPixelBuffer |
| Salida | máscara Float32 `[1, 1, H, W]` en rango [0, 1] con sigmoid fusionada |
| Modelo base | ZhengPeng7/BiRefNet-V2_lite-DIS5K |

## Arquitectura y entrenamiento

El modelo subyacente es BiRefNet-V2 en su variante lite, con un backbone DINOv3-S+ y un decodificador multi-etapa que combina referencias internas (inward references), cuellos de pirámide y atención de ventana guiada semánticamente (`SemanticallyGuidedGateWindowAttn`). La conversión a CoreML aplica cuatro reescrituras de grafo matemáticamente exactas verificadas con diferencia máxima de 0,00e+00 frente al forward de PyTorch: fusión de parches de referencia en una sola convolución estriada, atención de ventana con rango ≤5 mediante `chunk` antes del particionado 5D, RoPE 2D estático precalculado con dimensiones espaciales plegadas en estático, y un wrapper de E/S de copia cero que acepta `ct.ImageType` RGB y fusiona la normalización ImageNet y el sigmoid final.

El hallazgo técnico central es el diagnóstico del desbordamiento FP16. Las activaciones hoja del backbone DINOv3-S+ se mantienen por debajo de 6.139, muy por debajo del techo de FP16 (65.504), pero tres convoluciones no normalizadas de la etapa 0 del decodificador (canales 1536/1632, rejilla espacial de 16×16 o 32×32, menos del 1 % de los FLOPs totales) alcanzan picos de 367.709, 81.701 y 65.476. La solución mantiene en FP32 solo esas cuatro convoluciones de la etapa 0, sus tres transposiciones y una concatenación de puente, además de 88 operaciones `layer_norm` y 16 `scaled_dot_product_attention`, ejecutando las más de 1.340 operaciones restantes en FP16. Esto elimina los NaN, restaura un IoU de 0,9989–1,0000 y reduce el tamaño a la mitad y la latencia en GPU en torno a un 25 % frente a FP32 completo. No se dispone de información sobre el dataset de entrenamiento original (número de tokens, composición, uso de RLHF/DPO) en la documentación proporcionada.

## Capacidades

- Segmentación dicotómica de imágenes (DIS) de alta resolución con generación de máscara de primer plano en rango [0, 1].
- Eliminación de fondo automática sobre fotografías naturales, documentos e imágenes sintéticas de alto contraste.
- Generación de máscaras de recorte para objetos individuales o escenas complejas.
- Inferencia nativa en Apple Silicon mediante CoreML MLProgram, con soporte de iOS 18+ y macOS 15+.
- Ejecución en GPU de Apple con `MLComputeUnits.cpuAndGPU`, sin NaN y con fidelidad numérica verificada.
- Entrada de imagen de copia cero vía `CVPixelBuffer` RGB/BGRA de 8 bits, con escalado 1/255 y normalización ImageNet fusionados en el grafo.
- Dos perfiles de resolución: 1024×1024 para máxima calidad y 512×512 para uso interactivo.
- Dos perfiles de precisión: mixed_fp16 para máxima fidelidad y w8a16 para menor huella en disco.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües, al ser un modelo puramente de visión.

## Casos de uso

- Eliminación de fondo en apps de fotografía para iOS y macOS: el bundle de 512×512 mixed_fp16 ofrece una latencia en caliente de ~84 ms en GPU, adecuada para previsualización interactiva mientras el usuario ajusta el encuadre, y el de 1024×1024 (~490 ms) sirve para la exportación final de alta calidad.
- Recorte automático de productos en comercio electrónico: la máscara de primer plano en [0, 1] con sigmoid fusionada permite generar imágenes de catálogo con fondo transparente de forma por lotes en un Mac con Apple Silicon, sin depender de servicios en la nube.
- Procesamiento de documentos escaneados: el modelo se ha validado sobre fotografías reales de documentos, por lo que puede separar el papel o el objeto principal del fondo en flujos de digitalización y archivo.
- Edición de vídeo y streaming en macOS: la variante w8a16 de 1024×1024 ocupa 44,5 MB y tarda ~534 ms, lo que permite integrarla en pipelines de postproducción donde el espacio en disco y la memoria son limitados.
- Herramientas de diseño gráfico y maquetación: la generación de máscaras de alta resolución a 1024×1024 con IoU de hasta 1,0000 frente a la referencia FP32 permite aislar sujetos para composición sin halos ni bordes imprecisos.
- Aplicaciones de realidad aumentada en iOS: el bundle de 512×512 w8a16 (43,7 MB) cabe holgadamente en el presupuesto de una app móvil y permite segmentar el entorno o al sujeto en tiempo casi real.
- Automatización de fondos en capturas de pantalla y material de marketing: la entrada de copia cero y la normalización fusionada simplifican la integración en apps nativas sin preprocesado adicional en Swift.

## Benchmarks y rendimiento

Los datos disponibles comparan cada bundle contra la referencia FP32 de PyTorch en Apple Silicon con `MLComputeUnits.cpuAndGPU`, sobre 4 imágenes de validación (fotografías naturales y de documentos reales más una escena sintética de alto contraste).

| Bundle | Entrada | Precision | Tamano | IoU vs PyTorch | Cosine sim | MAE | Latencia en caliente (GPU) |
|---|---|---|---:|---:|---:|---:|---:|
| 1024 mixed_fp16 | 1024×1024 | FP16/FP32 mixto | 77,0 MB | 0,9989–1,0000 | 0,99997–1,00000 | ≤ 0,00010 | ~490 ms |
| 1024 w8a16 | 1024×1024 | INT8 pesos + FP16/FP32 mixto | 44,5 MB | 0,9830–0,9999 | 0,99649–1,00000 | ≤ 0,00156 | ~534 ms |
| 512 mixed_fp16 | 512×512 | FP16/FP32 mixto | 76,2 MB | 0,9970–1,0000 | 0,99991–1,00000 | ≤ 0,00022 | ~84 ms |
| 512 w8a16 | 512×512 | INT8 pesos + FP16/FP32 mixto | 43,7 MB | 0,9563–1,0000 | 0,99017–1,00000 | ≤ 0,00312 | ~98 ms |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible, al tratarse de un modelo de segmentación de imagen y no de lenguaje.

## Requisitos de hardware

- VRAM o memoria unificada estimada: los bundles ocupan entre 43,7 MB y 77,0 MB en disco; el consumo en memoria durante la inferencia es del orden de unos cientos de MB, no especificado en la documentación.
- GPU recomendadas: cualquier chip de Apple Silicon (series M1, M2, M3, M4 y posteriores) con soporte de CoreML MLProgram; el modelo está pensado para `MLComputeUnits.cpuAndGPU`.
- Cabe en hardware de consumo: sí, en cualquier Mac con Apple Silicon y en dispositivos iOS 18+ compatibles; no requiere GPU dedicada.
- Opciones de despliegue: CoreML de forma nativa (`.mlpackage`), integrable en apps Swift/Objective-C para iOS y macOS; no se distribuyen pesos en GGUF, safetensors ni otros formatos para vLLM, llama.cpp, Ollama o TGI.
- Latencia estimada: ~84 ms (512 mixed_fp16), ~98 ms (512 w8a16), ~490 ms (1024 mixed_fp16) y ~534 ms (1024 w8a16) en caliente sobre GPU de Apple Silicon.
- Throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| BiRefNet-V2_lite-DIS5K-CoreML (este) | ~35,4 M | imagen 1024×1024 o 512×512 | CoreML `.mlpackage` | MIT y DINOv3 | Optimizado para Apple Silicon, cuatro variantes de precision y resolucion |
| ZhengPeng7/BiRefNet-V2_lite-DIS5K | ~35,4 M | imagen (resolucion no especificada) | PyTorch (safetensors/binario) | no disponible en la informacion | Modelo base original, entrenado en bfloat16, sin conversión CoreML |
| BiRefNet-V2 (variantes completas) | no disponible | no disponible | PyTorch | no disponible en la informacion | Versiones de mayor tamano de la familia BiRefNet-V2, no comparadas numéricamente aqui |

No se dispone de datos de rendimiento de los modelos alternativos en la información proporcionada, por lo que la comparación se limita a parametros, formato y licencia.

## Limitaciones y advertencias

- El modelo original rechaza FP16 puro porque produce máscaras completamente NaN; solo las variantes convertidas con precisión mixta quirúrgica son estables, por lo que no debe intentarse una conversión FP16 ingenua.
- La variante w8a16 de 512×512 presenta el peor IoU del conjunto (0,9563–1,0000) y un MAE de hasta 0,00312, por lo que puede mostrar imprecisión en bordes finos o escenas de bajo contraste.
- La verificación numérica se realizó sobre solo 4 imágenes de validación, un conjunto muy reducido que no garantiza el comportamiento en dominios muy distintos (imágenes médicas, satelitales, microscopía).
- Riesgo de alucinación en el sentido de máscaras incorrectas: al ser un modelo de segmentación, puede generar máscaras plausibles pero erróneas en objetos ambiguos, transparentes o con bordes de bajo contraste.
- Sesgos conocidos: no disponibles en la información proporcionada; al entrenarse presumiblemente sobre DIS5K, puede estar sesgado hacia los tipos de objeto y composiciones de ese dataset.
- Limitaciones de idioma: no aplica, el modelo no procesa texto.
- Restricciones de licencia: la licencia es compuesta (MIT y DINOv3); el uso comercial está sujeto a los términos de la licencia DINOv3 incluida en `LICENSE-DINOv3.md`, que debe revisarse antes de desplegar en producción.
- Requiere iOS 18+ o macOS 15+ por el target mínimo de despliegue de MLProgram; no funciona en versiones anteriores del sistema.
- No se distribuyen pesos en formatos alternativos (GGUF, safetensors, ONNX), lo que limita el despliegue fuera del ecosistema Apple.
- El rendimiento medido corresponde a `MLComputeUnits.cpuAndGPU`; otros ajustes de compute units pueden alterar latencia y estabilidad numérica.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/twn39/BiRefNet-V2_lite-DIS5K-CoreML
- Modelo base: https://huggingface.co/ZhengPeng7/BiRefNet-V2_lite-DIS5K
- Licencia DINOv3: https://huggingface.co/twn39/BiRefNet-V2_lite-DIS5K-CoreML/blob/main/LICENSE-DINOv3.md
- Paper referenciado (arXiv:2611.11272): https://arxiv.org/abs/2611.11272
- Paper referenciado (arXiv:2508.10104): https://arxiv.org/abs/2508.10104
