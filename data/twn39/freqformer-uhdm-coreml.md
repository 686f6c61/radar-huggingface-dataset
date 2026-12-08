# twn39/Freqformer-UHDM-CoreML

## Resumen

Freqformer-UHDM-CoreML es una conversión a Core ML del modelo Freqformer, un transformer de restauración de imagen especializado en *demoiréing*, es decir, la eliminación del patrón de muaré que aparece al fotografiar pantallas de dispositivos con una cámara. El modelo original, presentado en ECCV 2026 por Xiaoyang Liu y colaboradores, emplea una descomposición efectiva en frecuencias para separar la componente de baja frecuencia de la imagen de la componente de alta frecuencia donde se concentra el patrón de interferencia. Esta versión, publicada por el usuario twn39, convierte los pesos PyTorch a formato Core ML (`MLProgram`) y los optimiza para ejecutarse íntegramente en el Apple Neural Engine (ANE) de dispositivos iOS 18+ y macOS 15+.

El checkpoint original de PyTorch ocupa 69,6 MB y contiene 6,065 millones de parámetros (6,023 millones tras podar 12 tensores de supervisión profunda no utilizados en la etapa 1). La conversión divide el modelo en dos submodelos: una rama global de baja frecuencia (`freqformer_low`, 5,6 MB) y una rama de alta frecuencia con Frequency Composition Transform (`freqformer_high_fct_768`, 7,1 MB), que en total suman 12,7 MB en FP16. El resultado alcanza 36,44 dB de PSNR de extremo a extremo frente a la implementación PyTorch FP32 a resolución completa, con una cobertura del 100 % en ANE y sin retrocesos a CPU o GPU.

La relevancia de esta ficha radica en que demuestra una ruta práctica para desplegar transformers de restauración de imagen en hardware móvil de Apple, con latencias de alrededor de 1,3 segundos para una imagen de 962×1536 píxeles en un iPhone 17 Pro. Es un caso de estudio útil para desarrolladores que necesiten llevar modelos de visión de tamaño medio a producción en iOS sin depender de servidores.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con descomposición en frecuencias (Freqformer), dividido en rama global de baja frecuencia y rama de alta frecuencia con FCT |
| Parámetros totales | 6.065 M en PyTorch; 6.023 M tras poda de tensores de supervisión profunda |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de imagen); entrada baja: 512×512; entrada alta: teselas de 768×768 |
| Tipos de cuantización | FP16 (única soportada en esta conversión); se probó W8A16 y cuantización int8 global, descartadas por latencia idéntica o colapso de PSNR |
| Idiomas soportados | No disponible (modelo de imagen, no lingüístico) |
| Licencia | No disponible |
| Formato de pesos | `.mlmodelc` precompilado y `.mlpackage` sin compilar (Core ML); checkpoint original en `.tar` de PyTorch |

## Arquitectura y entrenamiento

Freqformer se basa en un transformer con atención transpuesta al estilo Restormer, adaptado mediante una descomposición explícita en frecuencias. La imagen de entrada se descompone en una componente de baja frecuencia mediante cinco iteraciones de desenfoque separable 3×3 con radios de dilatación 1, 2, 4, 8 y 16, y una componente de alta frecuencia calculada como `(I - I_low) + 0.5`. La rama de baja frecuencia procesa la imagen reducida a 512×512 y produce un mapa de características de 64×256×256; la rama de alta frecuencia procesa teselas de 768×768 junto con el mapa de baja frecuencia reescalado, y aplica la Frequency Composition Transform para recomponer la imagen restaurada.

La conversión a Core ML introduce varias optimizaciones técnicas destacables. La atención transpuesta original aplana `H×W` hasta 147.456 en teselas de 768×768, lo que excede el límite de eje de 16.384 del ANE y desborda las normas L2 en FP16; la solución consiste en trocear `H×W` en grupos `G` con `M = H*W/G ≤ 16.384` y añadir normalización RMS espacial, logrando ejecución 100 % en ANE con tiempos de compilación inferiores a 1 segundo. Además, se mantiene el layout `[1, C, H, W]` en todo el grafo para eliminar 144 operaciones de transposición `to_3d`/`to_4d`, y se optó por FP16 en lugar de W8A16 porque la cuantización int8 global hacía colapsar el PSNR de 36,44 dB a 11,97 dB. No se dispone de información sobre el dataset de entrenamiento, el número de tokens ni el uso de RLHF o DPO, ya que la model card no los detalla.

## Capacidades

- Restauración de imagen: eliminación de patrón de muaré en fotografías de pantallas recapturadas con cámara.
- Descomposición en frecuencias de 5 niveles con desenfoque dilatado separable.
- Inferencia por teselas con solapamiento de 64 píxeles y ventana de mezcla cosenoidal para imágenes de cualquier resolución.
- Ejecución 100 % en Apple Neural Engine, sin retrocesos a CPU o GPU.
- Ejecución en iOS 18+ y macOS 15+ mediante Core ML `MLProgram`.
- Entrada y salida en RGB normalizado `[0, 1]` en FP16.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües, al ser un modelo de imagen puro.
- No dispone de modo de razonamiento (*thinking*) ni de entrada de audio o vídeo.

## Casos de uso

- Limpieza de capturas de pantalla fotografiadas: una app de iOS puede procesar una foto tomada a un monitor o móvil y devolver la imagen sin muaré, usando la rama de baja frecuencia y las teselas de alta frecuencia con solapamiento para preservar detalle.
- Preprocesado en apps de escaneo de documentos: integrado en el pipeline de captura, el modelo restaura fotos de pantallas antes de aplicar OCR, mejorando la legibilidad del texto en documentos digitales fotografiados.
- Edición fotográfica móvil: un editor puede ofrecer un filtro de "quitar muaré" que se ejecuta en el dispositivo en aproximadamente 1,3 segundos para una imagen de 962×1536, sin enviar datos a la nube.
- Archivado y digitalización: digitalización de material mostrado en pantallas antiguas o monitores CRT, donde el patrón de interferencia es frecuente, con procesamiento por lotes en macOS.
- Investigación en restauración de imagen: servir como referencia reproducible de despliegue de un transformer de restauración en ANE, útil para comparar latencias y calidades frente a implementaciones PyTorch.
- Integración en apps de realidad aumentada o captura en vivo: el modelo puede invocarse tras la captura de un fotograma para eliminar el muaré de pantallas presentes en la escena, con latencias compatibles con flujos de trabajo interactivos.
- Evaluación de hardware Apple: banco de pruebas para medir el rendimiento de ANE en tareas de visión con transformers, comparando `MLComputeUnits` y footprints de memoria.

## Benchmarks y rendimiento

Rendimiento medido en un iPhone 17 Pro físico con una imagen de 962×1536 píxeles (6 teselas de 768×768):

| `MLComputeUnits` | Carga en caché | `low` (512²) | `high_fct_768` (768²) | E2E (6 teselas) | Footprint | MAE vs ANE | Recomendación |
|---|---:|---:|---:|---:|---:|---:|---|
| `.cpuAndNeuralEngine` | 91,6 ms | 31,6 ms | 198,9–202,4 ms | 1.279,7 ms | 208,9–210,8 MB | ref (0,00000) | Recomendado: más rápido y menor RAM |
| `.all` | 11.083,8 ms | 32,0–35,0 ms | 200,8–205,5 ms | 1.281,1–1.304,8 ms | 229,4 MB | 0,00000 | Idéntico bit a bit, +20 MB RAM y recarga lenta |
| `.cpuAndGPU` | 591,9–600,2 ms | 69,1–75,7 ms | 511,6–536,0 ms | 3.203,4–3.293,4 ms | 829,8–914,3 MB | 0,00283 | 2,5× más lento, mucha memoria GPU |
| `.cpuOnly` | 518,5–522,0 ms | 87,5–88,0 ms | 593,2–607,7 ms | 3.972,5–4.201,8 ms | 223,0 MB | 0,00497 | 3,1× más lento; BNNS desborda la pila de 512 KB en hilo de fondo de iOS |

Calidad: 36,44 dB de PSNR de extremo a extremo frente a PyTorch FP32 a resolución completa. La primera compilación ANE en dispositivo tarda unos 11 segundos y queda cacheada por iOS (cargas posteriores de unos 91 ms). No se han publicado resultados de benchmarks en la información disponible para métricas estándar como MMLU, HumanEval o GSM8K, que no aplican a este modelo.

## Requisitos de hardware

- VRAM/RAM estimada: footprint de 208,9–210,8 MB con `.cpuAndNeuralEngine`; 229,4 MB con `.all`; 829,8–914,3 MB con `.cpuAndGPU`.
- GPU recomendadas: no aplica GPU dedicada; el modelo está diseñado para el Apple Neural Engine de chips A17 Pro o posteriores (probado en iPhone 17 Pro).
- Cabe en hardware de consumo Apple: sí, en iPhone y iPad con iOS 18+ y en Mac con macOS 15+ y chip Apple Silicon.
- Opciones de despliegue: Core ML (`MLModel` con `MLModelConfiguration`), con los `.mlmodelc` precompilados o los `.mlpackage` recompilados con `coremltools`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato.
- Latencia: 1.279,7 ms de extremo a extremo para 962×1536 con `.cpuAndNeuralEngine`; 31,6 ms para la rama baja y 198,9–202,4 ms por tesela de la rama alta.
- Throughput: aproximadamente 4,7 teselas por segundo en la rama alta en iPhone 17 Pro.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto/entrada | Calidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Freqformer-UHDM-CoreML (este) | 6,023 M | Teselas 768×768; baja 512×512 | 36,44 dB PSNR E2E vs PyTorch FP32 | No disponible | Hugging Face, Core ML |
| Freqformer (PyTorch original) | 6,065 M | Resolución completa | Referencia FP32 | No disponible | GitHub xyLiu339/Freqformer |
| Restormer | No disponible en la información | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos comparativos de otros modelos de demoiréing en la información proporcionada.

## Limitaciones y advertencias

- La licencia no está indicada en la model card; es necesario consultar los términos del repositorio original xyLiu339/Freqformer antes de cualquier uso comercial.
- Solo se distribuye en FP16; la cuantización int8 global degrada el PSNR de 36,44 dB a 11,97 dB, por lo que no es viable para reducir tamaño.
- Requiere iOS 18+ o macOS 15+ y chip con Neural Engine; no funciona en hardware Apple antiguo ni en otras plataformas.
- El proceso por teselas con solapamiento de 64 píxeles implica que imágenes muy grandes aumentan linealmente el tiempo de inferencia (6 teselas para 962×1536).
- La primera compilación ANE en dispositivo tarda unos 11 segundos; en producción conviene precargar el modelo.
- `.cpuOnly` puede desbordar la pila de 512 KB del hilo de fondo de iOS en BNNS, lo que desaconseja ese modo en apps reales.
- Riesgo de alucinación no aplica al ser un modelo de restauración, pero puede introducir artefactos o suavizado excesivo en regiones sin muaré.
- No se documentan sesgos, composición del dataset de entrenamiento ni evaluación multilingüe o multicultural.
- El modelo está entrenado para muaré de pantallas; su comportamiento en otros tipos de interferencia periódica no está documentado.

## Enlaces

- Hugging Face: https://huggingface.co/twn39/Freqformer-UHDM-CoreML
- Repositorio original Freqformer: https://github.com/xyLiu339/Freqformer
- Paper (ECCV 2026): Freqformer: Image-Demoiréing Transformer via Effective Frequency Decomposition, Liu et al.
- Descarga directa: `hf download twn39/Freqformer-UHDM-CoreML --local-dir ./Freqformer-UHDM-CoreML`
