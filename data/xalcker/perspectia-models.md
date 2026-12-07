# Xalcker/perspectia-models

## Resumen

PerspectIA-models es un repositorio de modelos convertidos y empaquetados para ejecución en dispositivo (on-device) en telefonos, mantenido por el usuario Xalcker. No contiene pesos entrenados desde cero, sino conversiones de dos modelos de vision por computador de terceros: Big-LaMa, para inpainting (relleno de zonas ocultas de una imagen), y MobileSAM, para segmentacion y deteccion del sujeto principal de una foto. Ambos se distribuyen en formatos optimizados para movil: Core ML para iOS 17+ y LiteRT/TFLite para Android.

El interes del repositorio es practico: demuestra como llevar modelos de vision de tamano medio a hardware movil manteniendo una fidelidad numerica alta respecto al original en PyTorch. En el caso de Big-LaMa, la conversion sustituye la transformada de Fourier rapida (FFT) por productos matriciales (DFT) para que el grafo completo pueda ejecutarse en delegados GPU/NPU, y aplica paletizacion de pesos a 8 bits en la variante Core ML.

El repositorio ocupa 0,5 GB y esta publicado bajo licencia Apache-2.0, la misma que los proyectos originales. No se trata de un modelo de lenguaje: no genera texto ni soporta conversacion, sino que resuelve dos tareas de imagen a imagen (inpainting y segmentacion) en el dispositivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Big-LaMa: red con convoluciones de Fourier (LaMa) para inpainting. MobileSAM: encoder TinyViT + decoder de mascaras (SAM) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelos de vision) |
| Tipos de cuantizacion | Core ML: float16 con paletizacion a 8 bits; TFLite: float32 y float16 (solo pesos) |
| Idiomas soportados | no aplica (no procesa lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | Core ML (`.mlpackage`), TFLite/LiteRT (`.tflite` en zip) |

## Arquitectura y entrenamiento

Big-LaMa corresponde a la arquitectura LaMa descrita por Suvorov et al. (WACV 2022), basada en convoluciones de Fourier para inpainting robusto a la resolucion. Los pesos son los originales del autor, entrenados sobre el dataset Places2 y sin modificar; en este repositorio solo cambia el formato y la forma de calcular la transformada de Fourier. La conversion envuelve el modelo como en el LaMa de Qualcomm AI Hub: la zona enmascarada se blanquea, la mascara se pasa como cuarto canal y la prediccion se pega de vuelta solo dentro de la mascara. Para Core ML se usa `torch.jit.trace` y coremltools 8.3; para TFLite se sustituye cada `rfftn`/`irfftn` de las `FourierUnit` por una DFT equivalente expresada como productos matriciales en tensores 4-D, y las tres `ConvTranspose2d` con `output_padding` se reescriben como convolucion transpuesta sin padding mas recorte.

MobileSAM es una version ligera de Segment Anything (Zhang et al., 2023) con encoder TinyViT de 1024x1024. En este repositorio se incluye un espejo byte a byte (verificado por SHA-256) de la conversion Core ML de john-rocky (Daisuke Majima), con pesos sin cambios. La conversion no incluye el `PromptEncoder`: la app calcula la codificacion de puntos a partir de los pesos originales. No se realizo entrenamiento adicional ni ajuste fino en ninguna de las dos conversiones.

## Capacidades

- Inpainting de imagenes de 512x512: relleno de zonas enmascaradas (1 = rellenar) con salida de la misma forma que la entrada.
- Segmentacion y deteccion del sujeto principal de una foto mediante MobileSAM.
- Ejecucion totalmente en dispositivo, sin conexion a servidor.
- Compatibilidad con aceleracion por GPU (Core ML `.cpuAndGPU`) y NPU (LiteRT con delegado QNN HTP en Snapdragon).
- Soporte de dos plataformas moviles: iOS 17+ (Core ML) y Android (LiteRT).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: no es un modelo de lenguaje.

## Casos de uso

- Edicion fotografica en apps moviles: borrar objetos no deseados de una foto y rellenar el hueco con Big-LaMa, ejecutando el inpainting en el telefono sin enviar la imagen a la nube.
- Reconstruccion de fondos en vistas 3D: en la app PerspectIA, rellenar el fondo oculto detras de objetos al rotar una escena, usando Big-LaMa sobre las regiones descubiertas.
- Recorte automatico de sujetos: usar MobileSAM para generar la mascara del sujeto principal y aplicarla a funciones de recorte, fondos transparentes o filtros selectivos.
- Preprocesado en pipelines de vision: generar mascaras de segmentacion en dispositivo antes de tareas posteriores (clasificacion, deteccion) sin depender de infraestructura servidor.
- Prototipado de apps de realidad aumentada: combinar la segmentacion de MobileSAM con el inpainting de Big-LaMa para ocluir o sustituir regiones de la camara en tiempo real.
- Aplicaciones de privacidad: procesar imagenes sensibles (documentos, caras) localmente, evitando el envio de datos a terceros gracias a la ejecucion on-device.
- Demos y pruebas de conversion de modelos: usar los scripts y variantes (float32, float16, paletizada) como referencia para convertir otros modelos de vision a Core ML o LiteRT.

## Benchmarks y rendimiento

Datos de fidelidad y velocidad publicados por el autor, comparados con el modelo original en PyTorch con FFT, medidos dentro de la mascara:

| Variante | Error absoluto medio | Velocidad |
|---|---|---|
| Core ML, 8 bits | 0,050 (por paletizacion) | ~250 ms en GPU de Mac (Apple Silicon) |
| TFLite, float32 | 3e-6 | 184 ms en NPU Snapdragon 8 Elite (QNN HTP, float16) |
| TFLite, float16 (pesos) | 2,4e-3 en CPU; identico a float32 en NPU | 166 ms en la misma NPU |

En la NPU Snapdragon, QNN compila el grafo la primera vez (2-4 minutos); con la cache de contexto de QNN, las cargas posteriores tardan menos de un segundo. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) porque no son aplicables a estos modelos de vision.

## Requisitos de hardware

- iOS 17+ para Core ML; Android con LiteRT para las variantes TFLite.
- Big-LaMa Core ML: ~50 MB; requiere `computeUnits = .cpuAndGPU` porque la FFT no esta soportada en el Neural Engine.
- Big-LaMa TFLite float16: 95 MB comprimido (104 MB descomprimido); recomendado para Android.
- Big-LaMa TFLite float32: 190 MB comprimido (206 MB descomprimido).
- MobileSAM Core ML: encoder 14 MB (ejecutar en Neural Engine, `.cpuAndNeuralEngine`) y decoder 10 MB (CPU).
- Aceleracion recomendada: GPU en iOS, NPU QNN HTP en Snapdragon 8 Elite para Android.
- Despliegue: Core ML en apps iOS; LiteRT/TFLite en apps Android. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a estos modelos.
- Latencia observada: 166-184 ms por inferencia de inpainting en NPU Snapdragon 8 Elite; ~250 ms en GPU de Mac.

## Comparativa con modelos similares

| Modelo | Tarea | Tamano | Plataforma | Licencia |
|---|---|---|---|---|
| Big-LaMa (este repo, Core ML/TFLite) | Inpainting 512x512 | 50-190 MB segun variante | iOS, Android | Apache-2.0 |
| LaMa original (advimman/lama) | Inpainting | no disponible | PyTorch (servidor/escritorio) | Apache-2.0 |
| MobileSAM (este repo, Core ML) | Segmentacion | 24 MB (encoder + decoder) | iOS | Apache-2.0 |
| SAM original | Segmentacion | no disponible | PyTorch | Apache-2.0 |

La ventaja de este repositorio frente a los originales es la ejecucion en dispositivo movil con conversiones verificadas numericamente; la desventaja es que queda limitado a las plataformas y formatos soportados.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona y no soporta conversacion ni agentes.
- Big-LaMa trabaja a resolucion fija de 512x512; imagenes de otra resolucion requieren redimensionado previo.
- La variante Core ML paletizada a 8 bits introduce un error absoluto medio de 0,050, notablemente superior al de las variantes TFLite.
- La FFT no esta soportada en el Neural Engine de Apple; es obligatorio usar GPU en Core ML.
- La primera compilacion en QNN tarda 2-4 minutos; sin cache de contexto, la latencia inicial es alta.
- Los pesos de Big-LaMa se entrenaron sobre Places2; conviene revisar los terminos de ese dataset para usos concretos.
- La conversion de MobileSAM no incluye el `PromptEncoder`; la app debe calcular la codificacion de puntos por su cuenta.
- Riesgo de artefactos o rellenos poco realistas en inpainting con mascaras grandes o escenas complejas.
- Licencia Apache-2.0 permite uso comercial, pero se debe mantener la atribucion a los autores originales (LaMa y MobileSAM) y al conversor de MobileSAM.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xalcker/perspectia-models
- LaMa (codigo original): https://github.com/advimman/lama
- Pesos Big-LaMa (copia): https://huggingface.co/smartywu/big-lama
- MobileSAM (codigo original): https://github.com/ChaoningZhang/MobileSAM
- MobileSAM Core ML (conversion de john-rocky): https://huggingface.co/mlboydaisuke/MobileSAM-CoreML
- Paper LaMa (Suvorov et al., WACV 2022): no disponible en la informacion proporcionada
- Paper MobileSAM (Zhang et al., 2023): no disponible en la informacion proporcionada
