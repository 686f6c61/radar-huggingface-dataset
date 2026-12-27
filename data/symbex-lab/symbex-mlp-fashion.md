# symbex-lab/symbex-mlp-fashion

## Resumen

SYMBEX-1 MLP Fashion-MNIST es una red neuronal binaria (BNN) de tipo perceptrón multicapa (MLP) desarrollada por symbex-lab, pensada para clasificación de imágenes de Fashion-MNIST en microcontroladores y entornos de TinyML. Se compila mediante la herramienta SYMBEX-1 CDT en una cabecera C para la librería lib_symbex, con aritmética AND en lugar de multiplicaciones en coma flotante.

La arquitectura tiene forma 784 → 128 → 512 → 10: la primera capa lee píxeles de 8 bits con pesos de 1 bit y las capas ocultas son completamente binarias (pesos y activaciones de 1 bit). El modelo ocupa 27,3 KB en flash y alcanza 87,51 ± 0,18 % de precisión en test (10.000 imágenes), idéntica en chip y en simulación entera, lo que lo hace adecuado para inferencia determinista en placas como ESP32-S3, ESP32, Raspberry Pi Pico 2 y Hazard3 RISC-V.

Su relevancia radica en demostrar que un modelo de visión por computador puede ejecutarse con latencias por debajo del milisegundo en microcontroladores de bajo coste, con licencia Apache 2.0 y artefactos reproducibles (tres semillas con checksums).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MLP binario (BNN), forma 784 → 128 → 512 → 10 |
| Parametros totales | no disponible de forma explícita (derivables de la forma: 784×128 + 128×512 + 512×10 ≈ 171.776 pesos de 1 bit, más el tamaño de la primera capa con pesos de 1 bit y entradas de 8 bits) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (clasificación de imágenes de 28×28 píxeles) |
| Tipos de cuantizacion | Binaria (1 bit) en pesos y activaciones; primera capa con pesos de 1 bit y entradas de 8 bits; modelo base FP32 para entrenamiento |
| Idiomas soportados | no disponible (no aplica, modelo de visión) |
| Licencia | Apache 2.0 |
| Formato de pesos | Cabecera C (`model_symbex.h`), checkpoint PyTorch binarizado (`model_binarized.pth`) y modelo FP32 inicial (`fp32_fashion_mlp_128_512.pth`) |

## Arquitectura y entrenamiento

El modelo es un perceptrón multicapa de tres capas densas (784 → 128 → 512 → 10) binarizado mediante la herramienta SYMBEX-1 CDT. La primera capa procesa píxeles de 8 bits con pesos de 1 bit, mientras que las capas ocultas operan con pesos y activaciones de 1 bit. La inferencia en chip emplea aritmética AND y se compara contra la simulación entera, con una exactitud del 100 % imagen por imagen en las 1.000 imágenes de test evaluadas en todas las placas y semillas.

El entrenamiento parte de un modelo FP32 de la misma forma (`fp32_fashion_mlp_128_512.pth`, sha256 `86a2c40513ed4f7f530b72aac9ac8dff12acc9ca9f7142615a26ba98e04ad41a`), usando únicamente las etiquetas de Fashion-MNIST durante 15 épocas. Se reportan tres semillas (42, 43, 44). No se indica en la información disponible si hubo cuantización consciente del entrenamiento (QAT) en la versión binaria, ni detalles sobre aumento de datos o composición del conjunto de entrenamiento más allá del dataset estándar de Fashion-MNIST. Como referencia, el autor indica que un INT8 QAT de la misma forma y receta llega a 89,81 ± 0,11 %.

## Capacidades

- Clasificación de imágenes de Fashion-MNIST en 10 clases (camiseta, pantalón, jersey, vestido, abrigo, sandalia, camisa, zapatilla, bolso, botín).
- Inferencia determinista en microcontrolador: el resultado en chip es idéntico a la simulación entera, imagen por imagen.
- Ejecución con aritmética AND y pesos de 1 bit, sin multiplicaciones en coma flotante.
- Compatible con aceleración PIE SIMD en ESP32-S3, instrucciones cpop nativas en Hazard3 RISC-V y tablas LUT de 16 bits en Cortex-M33 sin popcount.
- Empaquetado como cabecera C (`model_symbex.h`) para integración en proyectos con lib_symbex.
- No se documentan capacidades de generación de texto, tool calling, agentes, razonamiento multi-paso ni procesamiento de lenguaje natural.

## Casos de uso

- Clasificación de prendas en dispositivos IoT de bajo consumo: el modelo cabe en 27,3 KB de flash y clasifica una imagen en 0,411 ms en ESP32-S3 con pesos en RAM, lo que permite etiquetado local en sensores de inventario textil sin conexión a la nube.
- Prototipado rápido de TinyML en placas Raspberry Pi Pico 2 (Cortex-M33 o Hazard3 RISC-V): con latencias de 1,400 a 1,527 ms con pesos en RAM, sirve como referencia reproducible para comparar implementaciones binarias frente a INT8.
- Validación de compiladores y toolchains para BNN: los ficheros `train.json`, `export.json` y `chip/<board>_<flash o ram>.json` permiten auditar exactitud entre simulación y hardware, útil en pipelines de verificación de compiladores SYMBEX.
- Educación y formación en TinyML: el repositorio incluye un ejemplo mínimo (`Symbex1_PIO/src/main.cpp`) y un script de medición (`tools/chip_test.py`) que facilitan reproducir entrenamiento, exportación y medida en placa.
- Investigación en cuantización binaria: la comparación documentada con INT8 QAT (87,51 % frente a 89,81 %) permite estudiar el coste en precisión de la binarización total en una tarea de visión estándar.
- Clasificación embebida en sistemas con requisitos estrictos de memoria: con 4,4 a 4,8 KB de RAM cuando los pesos residen en flash (ESP32 y Hazard3), el modelo es adecuado para aplicaciones donde el presupuesto de memoria es mínimo.
- Evaluación de inferencia determinista en producción: al garantizarse igualdad exacta entre chip y simulación, es útil en escenarios que exigen reproducibilidad bit a bit, como auditoría de modelos embebidos.

## Benchmarks y rendimiento

Precisión (media ± desviación estándar muestral, 3 semillas: 42, 43, 44):

| Split | Precisión |
|---|---|
| Validación (6.000 imágenes extraídas del entrenamiento) | 87,91 ± 0,38 % |
| Test (10.000 imágenes) | 87,51 ± 0,18 % (por semilla: 87,68 %, 87,32 %, 87,53 %) |
| Referencia INT8 QAT, misma forma y receta | 89,81 ± 0,11 % |

Tiempo de inferencia por imagen (mediana sobre 1.000 imágenes de test, 3 semillas, aritmética AND):

| Placa | Recuento de bits | Pesos en flash | Pesos en RAM |
|---|---|---|---|
| ESP32-S3 (240 MHz, PIE SIMD) | `swar` | 0,418 ± 0,000 ms (4,7 KB RAM) | 0,411 ± 0,000 ms (32,0 KB RAM) |
| ESP32 (240 MHz) | `swar` | 3,404 ± 0,000 ms (4,4 KB RAM) | 2,107 ± 0,000 ms (31,7 KB RAM) |
| Raspberry Pi Pico 2, Cortex-M33 (150 MHz) | `lut16` | 4,560 ± 0,002 ms (68,7 KB RAM) | 1,527 ± 0,001 ms (96,0 KB RAM) |
| Raspberry Pi Pico 2, Hazard3 RISC-V (150 MHz) | cpop nativo | 4,410 ± 0,001 ms (4,8 KB RAM) | 1,400 ± 0,000 ms (32,1 KB RAM) |

Flash del modelo: 27,3 KB. La RAM incluye buffers, entrada y pila (y la tabla `lut16` de 64 KB en Cortex-M33, que carece de instrucción popcount). No se han publicado resultados de MMLU, HumanEval, GSM8K ni benchmarks de lenguaje, al no ser un modelo de texto.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo está diseñado para microcontroladores con 27,3 KB de flash y entre 4,4 KB y 96,0 KB de RAM según placa y ubicación de pesos.
- GPU recomendadas: no aplica para inferencia en producción. Para entrenamiento y binarización se usa PyTorch, pero no se especifican requisitos de GPU en la información disponible.
- Cabe en consumer GPU y en microcontroladores: sí, en placas ESP32-S3, ESP32, Raspberry Pi Pico 2 (Cortex-M33 y Hazard3 RISC-V).
- Opciones de despliegue: librería lib_symbex con cabecera C `model_symbex.h`; medición en placa mediante `python tools/chip_test.py seed_42 --board esp32 --port /dev/ttyUSB0 --weights flash`; checkpoint PyTorch para reentrenamiento o análisis.
- Latencia y throughput estimados: 0,411 ms/imagen en ESP32-S3 con pesos en RAM (aproximadamente 2.400 imágenes/s) y 0,418 ms en flash; 1,400 a 1,527 ms/imagen en Raspberry Pi Pico 2 con pesos en RAM; 2,107 a 3,404 ms/imagen en ESP32; 4,410 a 4,560 ms/imagen en Raspberry Pi Pico 2 con pesos en flash.

## Comparativa con modelos similares

| Modelo | Arquitectura | Precisión en Fashion-MNIST | Tamaño en flash | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SYMBEX-1 MLP Fashion (BNN, 784→128→512→10) | MLP binario | 87,51 ± 0,18 % (test) | 27,3 KB | Apache 2.0 | Hugging Face y GitHub |
| INT8 QAT misma forma y receta | MLP con pesos INT8 | 89,81 ± 0,11 % | no disponible | no disponible | Referencia citada en el README |
| Modelo FP32 de partida (`fp32_fashion_mlp_128_512.pth`) | MLP en coma flotante | no disponible | no disponible | Apache 2.0 (según repositorio) | Incluido en el repositorio |

No se dispone de información sobre otros modelos binarios comparables en la documentación proporcionada.

## Limitaciones y advertencias

- El modelo está especializado exclusivamente en Fashion-MNIST (10 clases, imágenes de 28×28); no es un modelo de propósito general ni procesa lenguaje.
- La precisión en test (87,51 %) es inferior a la referencia INT8 QAT de la misma forma (89,81 %), una pérdida de aproximadamente 2,3 puntos porcentuales atribuible a la binarización.
- El entrenamiento se realizó durante solo 15 épocas y usando únicamente las etiquetas del dataset; no se documentan técnicas de aumento de datos ni regularización.
- No se especifican sesgos conocidos, riesgos de alucinación ni limitaciones multilingües, ya que no aplican a un clasificador de imágenes.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero si se distribuyen los modelos debe mantenerse el reconocimiento en el fichero NOTICE.
- En producción conviene tener en cuenta que la precisión reportada corresponde a Fashion-MNIST estándar; el rendimiento en datos reales de cámara puede degradarse por diferencias de distribución no evaluadas.
- El modelo tiene 0 descargas y 0 likes en Hugging Face en la fecha de actualización, por lo que no hay validación independiente de la comunidad en la información disponible.
- El repositorio reporta un tamaño de 0,0 GB, pero contiene múltiples ficheros y artefactos por semilla; verificar los checksums (`SHA256SUMS`) antes de usar.

## Enlaces

- Hugging Face: https://huggingface.co/symbex-lab/symbex-mlp-fashion
- Repositorio GitHub: https://github.com/Eden-sudo/Symbex-1 (rutas `benchmarks/mlp/mlp_fashion`, `fashion_sizing.py`, commit `4953550`)
- Dataset: https://huggingface.co/datasets/zalando-datasets/fashion_mnist
- Ficheros relevantes en el repo de Hugging Face: `fp32_fashion_mlp_128_512.pth`, `seed_<n>/model_symbex.h`, `seed_<n>/model_binarized.pth`, `seed_<n>/config_used.toml`, `seed_<n>/train.json`, `seed_<n>/export.json`, `seed_<n>/chip/<board>_<flash or ram>.json`, `SHA256SUMS`, `LICENSE`, `NOTICE`
