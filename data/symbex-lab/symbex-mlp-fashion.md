# symbex-lab/symbex-mlp-fashion

## Resumen

SYMBEX-1 · MLP Fashion-MNIST es una red neuronal binaria (BNN) de tipo perceptrón multicapa compilada por el toolchain SYMBEX-1 CDT y empaquetada como cabecera C para la librería `lib_symbex`. La desarrolla el autor `symbex-lab` y su propósito no es la inferencia en servidor, sino el despliegue en microcontroladores (ESP32, ESP32-S3, RP2350) bajo el paradigma TinyML. La arquitectura es un MLP de tres capas con forma 784 → 128 → 512 → 10, donde la primera capa lee píxeles de 8 bits con pesos de 1 bit y las capas ocultas son completamente binarias (pesos y activaciones de 1 bit).

El modelo resuelve la clasificación de imágenes de Fashion-MNIST (10 clases de prendas) en hardware con recursos muy limitados: el binario ocupa 27,3 KB de flash y el consumo de RAM en inferencia va desde 4,4 KB hasta 96 KB según placa y modo de despliegue. Su relevancia radica en la exactitud bit a bit entre la simulación entera y la ejecución en chip, verificada sobre 1.000 imágenes de test en todas las placas y semillas, lo que lo convierte en una referencia reproducible para validar cadenas de compilación BNN.

El modelo se entrenó destilando una versión FP32 de la misma forma (`fp32_fashion_mlp_128_512.pth`) durante 15 épocas usando solo las etiquetas. No es un modelo de lenguaje: no procesa texto, no tiene ventana de contexto y no soporta tool calling. Su interés para desarrolladores e investigadores está en el binario resultante, las latencias medidas y la metodología de cuantización binaria extrema.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MLP (perceptrón multicapa) con pesos y activaciones binarios de 1 bit; forma 784 → 128 → 512 → 10 |
| Parametros totales | no disponible (el repo no publica el recuento; por forma, 784×128 + 128×512 + 512×10 = 170.752 pesos y 650 sesgos) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada fija de 784 píxeles = 28×28) |
| Tipos de cuantizacion | binaria (1 bit) en pesos y activaciones; primera capa con pesos de 1 bit y entradas de 8 bits |
| Idiomas soportados | no disponible (no procesa lenguaje) |
| Licencia | AGPL-3.0 |
| Formato de pesos | cabecera C (`model_symbex.h`) para `lib_symbex`; checkpoint PyTorch (`model_binarized.pth`); modelo FP32 de partida (`.pth`) |

## Arquitectura y entrenamiento

La red es un MLP de tres capas densas con 784 entradas (imágenes de 28×28 en escala de grises), dos capas ocultas de 128 y 512 neuronas y 10 salidas. La binarización se aplica de forma asimétrica: la primera capa mantiene las activaciones de entrada en 8 bits y binariza los pesos, mientras que las capas ocultas operan con pesos y activaciones de 1 bit. La aritmética de inferencia se reduce a operaciones AND y recuento de bits (popcount), lo que permite implementaciones eficientes en CPU sin unidad de coma flotante.

El entrenamiento parte del modelo FP32 `fp32_fashion_mlp_128_512.pth` (sha256 `86a2c40513ed4f7f530b72aac9ac8dff12acc9ca9f7142615a26ba98e04ad41a`) y se ejecuta durante 15 épocas usando solo las etiquetas, con tres semillas (42, 43, 44) para medir varianza. El dataset es `zalando-datasets/fashion_mnist`: 6.000 imágenes de validación separadas del entrenamiento y 10.000 de test. La compilación la realiza el toolchain SYMBEX-1 CDT, que genera la cabecera C con el grafo binarizado y una configuración TOML reproducible por semilla. La innovación destacable es la verificación de exactitud bit a bit: la salida en cada placa coincide imagen por imagen con la simulación entera, tanto con pesos en flash como en RAM.

## Capacidades

- Clasificación de imágenes de Fashion-MNIST en 10 categorías (camiseta, pantalón, jersey, vestido, abrigo, sandalia, camisa, zapatilla, bolso, botín).
- Inferencia determinista y reproducible: misma salida en simulación y en chip, verificada sobre 1.000 imágenes.
- Ejecución en microcontroladores sin FPU: aritmética AND y popcount, con variantes `swar`, `lut16` y `cpop` según ISA.
- Dos modos de despliegue: pesos en flash (menor RAM) o pesos en RAM (menor latencia).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni generación de texto.
- No tiene capacidades multilingües ni procesamiento de lenguaje natural.
- No dispone de modo thinking, visión general, audio ni otras modalidades fuera de la clasificación de imágenes 28×28.

## Casos de uso

- Clasificación de prendas en dispositivos de borde: el modelo se integra como cabecera C en firmware de ESP32-S3 y clasifica una imagen de 28×28 en 0,418 ms con solo 4,7 KB de RAM cuando los pesos residen en flash, adecuado para etiquetado automático en cadenas de logística textil.
- Validación de toolchains BNN: investigadores pueden usar las tres semillas y los ficheros `export.json` para comprobar que su compilador o simulador reproduce exactamente las salidas del chip, dado que la model card garantiza igualdad bit a bit.
- Docencia de TinyML: el repositorio incluye `Symbex1_PIO/src/main.cpp` como ejemplo mínimo y `tools/chip_test.py` para medir en placa, lo que permite montar prácticas de cuantización binaria con hardware de bajo coste.
- Benchmark de latencia en microcontroladores: las mediciones por placa (ESP32-S3, ESP32, RP2350 Cortex-M33 y Hazard3 RISC-V) y por modo de pesos permiten comparar ISA y estrategias de memoria con datos de mediana sobre 1.000 imágenes.
- Prototipado de wearables: con 4,4 KB de RAM en modo flash sobre ESP32, el modelo cabe en dispositivos con restricciones severas de memoria para tareas de reconocimiento de patrones visuales simples.
- Investigación en cuantización extrema: sirve como línea base binaria frente a INT8 QAT de la misma forma (87,51 % frente a 89,81 %), útil para estudiar el coste en precisión de la binarización.
- Sistemas empotrados con requisito de determinismo: al no depender de coma flotante ni de aleatoriedad en inferencia, encaja en aplicaciones donde la reproducibilidad de la salida es un requisito de auditoría.

## Benchmarks y rendimiento

Precisión sobre Fashion-MNIST (media ± desviación estándar muestral, 3 semillas: 42, 43, 44):

| Split | Accuracy |
|---|---|
| Validación (6.000 imágenes) | 87,91 ± 0,38 % |
| Test (10.000 imágenes) | 87,51 ± 0,18 % (por semilla: 87,68 / 87,32 / 87,53) |
| Referencia INT8 QAT, misma forma y receta | 89,81 ± 0,11 % |

Latencia por imagen (mediana sobre 1.000 imágenes de test, 3 semillas, aritmética AND):

| Placa | Bit count | Pesos en flash | Pesos en RAM |
|---|---|---|---|
| ESP32-S3 (240 MHz, PIE SIMD) | `swar` | 0,418 ± 0,000 ms (4,7 KB RAM) | 0,411 ± 0,000 ms (32,0 KB RAM) |
| ESP32 (240 MHz) | `swar` | 3,404 ± 0,000 ms (4,4 KB RAM) | 2,107 ± 0,000 ms (31,7 KB RAM) |
| Raspberry Pi Pico 2, Cortex-M33 (150 MHz) | `lut16` | 4,560 ± 0,002 ms (68,7 KB RAM) | 1,527 ± 0,001 ms (96,0 KB RAM) |
| Raspberry Pi Pico 2, Hazard3 RISC-V (150 MHz) | `cpop` nativo | 4,410 ± 0,001 ms (4,8 KB RAM) | 1,400 ± 0,000 ms (32,1 KB RAM) |

Flash del modelo: 27,3 KB. La RAM incluye buffers, entrada y pila; en Cortex-M33 se añaden 64 KB de tabla `lut16` al no disponer de instrucción popcount.

## Requisitos de hardware

- VRAM: no aplica; el modelo no se ejecuta en GPU. El requisito es memoria del microcontrolador: 27,3 KB de flash y entre 4,4 KB y 96 KB de RAM según placa y modo.
- GPU recomendadas: no aplica para inferencia. El entrenamiento y la binarización se realizan en PyTorch sobre CPU o GPU convencional, sin requisitos publicados.
- Cabe en microcontroladores de gama baja: ESP32, ESP32-S3 y Raspberry Pi Pico 2 (Cortex-M33 y Hazard3 RISC-V). No se documentan otras placas.
- Opciones de despliegue: `lib_symbex` con la cabecera `model_symbex.h`; ejemplo mínimo en `Symbex1_PIO/src/main.cpp`; medición en placa con `python tools/chip_test.py seed_42 --board esp32 --port /dev/ttyUSB0 --weights flash`.
- Latencia: de 0,411 ms (ESP32-S3, pesos en RAM) a 4,560 ms (Pico 2 Cortex-M33, pesos en flash). Throughput aproximado derivado: entre ~240 y ~2.400 imágenes por segundo en ESP32-S3 según modo, y entre ~219 y ~714 imágenes por segundo en Pico 2.
- No se publican requisitos para vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Precisión Fashion-MNIST | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SYMBEX-1 MLP Fashion-MNIST (binario) | 170.752 pesos (por forma) | 784 píxeles (28×28) | 87,51 ± 0,18 % (test) | AGPL-3.0 | Hugging Face, repo GitHub |
| INT8 QAT misma forma y receta | misma forma | 784 píxeles | 89,81 ± 0,11 % (test) | no disponible en la información | referenciado en el README del benchmark |
| Modelo FP32 de partida (`fp32_fashion_mlp_128_512.pth`) | misma forma | 784 píxeles | no disponible en la información | no disponible en la información | incluido en el repo |

No se dispone de datos de otros modelos binarios comparables en la información proporcionada.

## Limitaciones y advertencias

- Ámbito muy restringido: solo clasifica imágenes de 28×28 en las 10 clases de Fashion-MNIST; no generaliza a otras resoluciones, dominios visuales ni tareas.
- Precisión inferior a la cuantización INT8: 87,51 % frente a 89,81 %, una pérdida de aproximadamente 2,3 puntos por la binarización extrema.
- Sin datos sobre sesgos: la model card no documenta análisis de sesgo por clase ni por subgrupos del dataset.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí de clasificación errónea fuera de distribución; no se publican matrices de confusión.
- Idiomas no aplicables; no hay soporte de texto ni de contexto largo.
- Licencia AGPL-3.0: impone obligaciones de copyleft fuerte para uso comercial y distribución; conviene revisar compatibilidad antes de integrar en productos propietarios.
- Dependencia del toolchain SYMBEX-1 CDT y de `lib_symbex`; la reproducibilidad depende de la configuración TOML por semilla y de los checksums `SHA256SUMS`.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin pipeline declarado ni idiomas especificados; la madurez de mantenimiento es una incógnita.
- La fecha de creación y actualización (2026-12-09) figura en los metadatos; verificar su coherencia con el estado real del repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/symbex-lab/symbex-mlp-fashion
- Repositorio de código: https://github.com/Eden-sudo/Symbex-1 (rutas `benchmarks/mlp/mlp_fashion`, `fashion_sizing.py`, commit `4953550`)
- Dataset: https://huggingface.co/datasets/zalando-datasets/fashion_mnist
