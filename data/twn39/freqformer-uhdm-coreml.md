# twn39/Freqformer-UHDM-CoreML

## Resumen

Freqformer-UHDM-CoreML es una conversión a Apple CoreML del modelo Freqformer, un transformer de restauración de imagen especializado en eliminar el efecto muaré (demoireing) de fotografías de pantallas de smartphone capturadas con cámara. El modelo original, presentado en ECCV 2026 bajo el título "Image-Demoiréing Transformer via Effective Frequency Decomposition", se distribuye aquí como un paquete CoreML optimizado para ejecución íntegra en el Apple Neural Engine (ANE) de dispositivos iOS 18+ y macOS 15+.

La conversión, publicada por el usuario twn39, parte del checkpoint preentrenado UHDM (`checkpoint_uhdm_000040.tar`) de 69,6 MB y 6,065 millones de parámetros, y lo divide en dos submodelos: una rama global de baja frecuencia (5,6 MB) y una rama tileada de alta frecuencia con Frequency Composition Transform (7,2 MB), sumando 12,7 MB en FP16. El resultado alcanza 38,96 dB de PSNR extremo a extremo frente a PyTorch FP32 a resolución completa, con cobertura del 100% en ANE (cero fallbacks a CPU/GPU).

Es relevante porque demuestra que un transformer de restauración de imagen de tipo Restormer puede desplegarse íntegramente en el Neural Engine de un iPhone con latencias de ~1,3 segundos para una imagen de 962×1536 píxeles, algo poco habitual en modelos de esta familia arquitectónica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con descomposición frecuencial (Freqformer, basado en atención transpuesta tipo Restormer), dividido en rama global de baja frecuencia y rama tileada de alta frecuencia + FCT |
| Parametros totales | 6,065 M (6,023 M tras podar 12 tensores de deep-supervision de Stage-1 no usados) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo image-to-image); entrada tileada de 768×768 y rama global de 512×512 |
| Tipos de cuantizacion | FP16 (única soportada en el paquete publicado); se probó W8A16 con latencia idéntica en ANE pero PSNR E2E colapsado a 11,97 dB, por lo que se descartó |
| Idiomas soportados | No aplica (modelo de imagen) |
| Licencia | No disponible |
| Formato de pesos | `.mlmodelc` precompilado y `.mlpackage` sin compilar (CoreML, MLProgram) |

## Arquitectura y entrenamiento

Freqformer sigue la estela de Restormer: un transformer con atención transpuesta multicabezal (MDTA) que opera sobre canales en lugar de sobre la dimensión espacial, lo que reduce el coste cuadrático respecto a la resolución. La innovación del modelo es una descomposición frecuencial recursiva: la imagen se separa en una componente de baja frecuencia (obtenida con 5 iteraciones de desenfoque separable 3×3 con radios de dilatación 1, 2, 4, 8 y 16) y una componente de alta frecuencia residual. La rama global procesa la baja frecuencia a 512×512 y produce un mapa de características de 64×256×256; la rama tileada procesa la alta frecuencia en parches de 768×768 con solapamiento de 64 píxeles y mezcla cosenoidal, aplicando después un Frequency Composition Transform que recombina ambas componentes.

El checkpoint UHDM procede del entrenamiento oficial del autor original sobre el dataset UHDM (Ultra-High-Definition Moiré), orientado a fotos de pantallas de smartphone recapturadas. No se dispone de detalles sobre el número exacto de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO, ya que la model card de esta conversión no los incluye. La conversión a CoreML introduce varias optimizaciones técnicas destacables: chunking de la dimensión H×W en grupos con M ≤ 4.096 para evitar la corrupción silenciosa de `matmul` en ANE con longitudes de reducción no potencia de dos, preescalado de Q y K con s = min(0,25, √(4000/HW)) para evitar el subdesbordamiento FTZ de FP16, y LayerNorm en layout 4D channels-first que elimina 144 transposiciones `to_3d`/`to_4d`. Estas técnicas elevan el PSNR de un solo tile en ANE de 37,85 dB a 60,70 dB respecto a PyTorch FP32.

## Capacidades

- Eliminación de muaré (demoireing) en fotografías de pantallas de smartphone recapturadas con cámara.
- Restauración de imagen genérica en el dominio de alta definición (UHD), con entrada RGB en [0,1] y salida RGB en [0,1].
- Procesamiento tileado de imágenes de resolución arbitraria mediante padding por reflexión y ventana cosenoidal de mezcla.
- Descomposición frecuencial recursiva de 5 niveles con radios de dilatación 1, 2, 4, 8 y 16.
- Ejecución íntegra en Apple Neural Engine (100% de cobertura, 0 fallbacks a CPU/GPU).
- Inferencia en dispositivo iOS 18+ y macOS 15+ mediante CoreML `MLProgram`.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente image-to-image.

## Casos de uso

- Limpieza de fotos de pantalla en apps de cámara para iOS: integrado en el pipeline de captura, el modelo puede eliminar el muaré de fotos tomadas a monitores, televisores o pantallas de móvil antes de guardarlas en el carrete, con ~1,3 s de latencia para una imagen de 962×1536 en un iPhone 17 Pro.
- Escaneo de documentos desde pantalla: cuando un usuario fotografía una tableta o monitor para digitalizar un documento, la rama de baja frecuencia y el tileado de alta frecuencia recuperan texto y detalles finos que el muaré destruye.
- Preprocesado en apps de OCR: el modelo puede actuar como etapa previa a un motor de reconocimiento de texto, reduciendo el patrón de interferencia que degrada la precisión del OCR sobre capturas de pantalla.
- Restauración de archivos fotográficos: fotos antiguas o mal capturadas de pantallas pueden reprocesarse en lote en macOS mediante el `.mlpackage`, aprovechando el ANE de los chips Apple Silicon.
- Pipeline de visión por computador en el borde: al ejecutarse 100% en ANE con 217,8 MB de huella de memoria, encaja en apps que necesitan restauración previa a detección o segmentación sin enviar imágenes a la nube.
- Prototipado e investigación en restauración de imagen: el `.mlpackage` sin compilar permite a investigadores inspeccionar con `coremltools` la conversión, recompilar con otras configuraciones o comparar la fidelidad FP16 frente a PyTorch FP32.
- Demostración de despliegue de transformers en ANE: sirve como referencia técnica para portar arquitecturas tipo Restormer a CoreML con las técnicas de chunking y preescalado documentadas.

## Benchmarks y rendimiento

La model card incluye un benchmark medido en un iPhone 17 Pro físico con una imagen de 962×1536 (6 tiles de 768×768):

| `MLComputeUnits` | Carga en caché | `low` (512²) | `high_fct_768` (768²) | E2E (6 tiles) | Huella | MAE vs ANE | Recomendación |
|---|---:|---:|---:|---:|---:|---:|---|
| `.cpuAndNeuralEngine` | 94,9 ms | 32,0 ms | 204,3 ms | 1.294,5 ms | 217,8 MB | ref (0,00000) | Recomendado: más rápido y menor RAM |
| `.all` | 11.166,4 ms | 32,0 ms | 201,6 ms | 1.292,4 ms | 238,9 MB | 0,00000 | Idéntico bit a bit, +21 MB RAM y recarga lenta |
| `.cpuAndGPU` | 651,0 ms | 66,5 ms | 520,0 ms | 3.244,9 ms | 928,6 MB | 0,00149 | 2,5× más lento, mucha memoria GPU |
| `.cpuOnly` | 551,3 ms | 86,0 ms | 585,7 ms | 4.110,3 ms | 236,8 MB | 0,00375 | 3,2× más lento; BNNS desborda la pila de 512 KB en hilo de fondo iOS |

Calidad medida frente a PyTorch FP32 a resolución completa: PSNR E2E de 38,96 dB (a 0,21 dB del tileado PyTorch FP32 de 39,17 dB) y PSNR de un solo tile en ANE de 60,70 dB frente a PyTorch FP32. La primera compilación ANE en dispositivo tarda ~11 s y queda cacheada por iOS (~95 ms en cargas posteriores).

## Requisitos de hardware

- VRAM/RAM: 217,8 MB de huella con `.cpuAndNeuralEngine`; 238,9 MB con `.all`; 928,6 MB con `.cpuAndGPU`.
- GPU recomendadas: no aplica GPU dedicada; el modelo está diseñado para el Apple Neural Engine de chips Apple Silicon (A17 Pro en adelante para iOS 18+, M-series para macOS 15+). El benchmark se midió en un iPhone 17 Pro.
- Cabe en hardware de consumo: sí, en cualquier iPhone o Mac con ANE y iOS 18+/macOS 15+. No está pensado para GPU NVIDIA ni para ejecución en servidor x86.
- Opciones de despliegue: CoreML nativo (`.mlmodelc` precompilado con `MLModelConfiguration.computeUnits = .cpuAndNeuralEngine`), o recompilación desde `.mlpackage` con `coremltools`. No soporta vLLM, llama.cpp, Ollama ni TGI (no es un modelo de lenguaje).
- Latencia y throughput: ~1.294 ms E2E para 962×1536 con 6 tiles en iPhone 17 Pro; 32 ms para la rama global de 512² y 204 ms para la rama tileada de 768².

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto/entrada | PSNR E2E | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Freqformer-UHDM-CoreML (este) | 6,065 M | Tiles 768×768 + global 512×512 | 38,96 dB (ANE vs PyTorch FP32) | No disponible | Hugging Face, CoreML |
| Freqformer UHDM (PyTorch original) | 6,065 M | Resolución completa | 39,17 dB (tiled FP32) | No disponible | GitHub oficial |
| Restormer (referencia arquitectónica) | ~26 M (variante demoireing) | Resolución completa | No disponible en la información proporcionada | No disponible | GitHub oficial |

No se dispone de datos de benchmarks de alternativas comparables en la información proporcionada.

## Limitaciones y advertencias

- Modelo especializado exclusivamente en demoireing: no es un modelo de propósito general y no debe esperarse que restaure otros tipos de degradación (ruido, desenfoque de movimiento, compresión) con la misma calidad.
- Solo se distribuye en FP16: la cuantización W8A16 se probó y colapsó el PSNR E2E a 11,97 dB, por lo que no hay alternativa de menor precisión disponible.
- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; es imprescindible contactar con el autor o consultar la licencia del repositorio original de Freqformer antes de integrarlo en un producto.
- Dependencia de plataforma: requiere iOS 18+ o macOS 15+ y hardware con ANE; no es ejecutable en Android, Linux ni Windows sin reconversión.
- La primera compilación ANE en dispositivo tarda ~11 s; en apps con restricciones de tiempo de arranque conviene precargar el modelo.
- El modo `.cpuOnly` desborda la pila de 512 KB en hilos de fondo de iOS según la model card, lo que puede provocar fallos en segundo plano.
- Riesgo de artefactos en imágenes con patrones de muaré extremos o resoluciones muy superiores a las del entrenamiento (UHDM), no cuantificado en la información disponible.
- No se documentan sesgos ni evaluación en dominios distintos al de pantallas de smartphone; el rendimiento en otros tipos de muaré (textiles, impresión) es desconocido.
- El tileado con solapamiento de 64 píxeles y mezcla cosenoidal puede introducir costuras visibles en imágenes con bordes de alto contraste, aunque no se reportan métricas específicas.

## Enlaces

- Hugging Face: https://huggingface.co/twn39/Freqformer-UHDM-CoreML
- Repositorio oficial de Freqformer: https://github.com/xyLiu339/Freqformer
- Paper (ECCV 2026): no disponible en la información proporcionada
- Demo: no disponible en la información proporcionada
