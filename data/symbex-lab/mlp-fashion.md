# symbex-lab/mlp-fashion

## Resumen

SYMBEX-1 · MLP Fashion-MNIST es una red neuronal binaria (BNN) de tipo perceptrón multicapa, compilada por el toolchain SYMBEX-1 CDT a partir de un modelo FP32 de referencia. Desarrollada por symbex-lab, su propósito no es la generación de texto ni el razonamiento general, sino la clasificación de imágenes de Fashion-MNIST en microcontroladores de gama baja mediante aritmética AND sobre pesos y activaciones de 1 bit. La topología es 784 → 128 → 512 → 10, con la primera capa leyendo píxeles de 8 bits con pesos de 1 bit y las capas ocultas completamente binarias.

El modelo se distribuye como cabecera C (`model_symbex.h`) para la librería lib_symbex, junto con los pesos binarizados en PyTorch y los artefactos de medición por placa. Se entrenó durante 15 épocas partiendo del modelo FP32 `fp32_fashion_mlp_128_512.pth` y se validó con tres semillas (42, 43, 44), alcanzando una precisión de test de 87,51 ± 0,18 % sobre las 10.000 imágenes de Fashion-MNIST. La relevancia actual reside en su perfil TinyML: 27,3 KB de flash para los pesos y latencias por debajo del milisegundo en ESP32-S3, con equivalencia bit a bit entre la simulación entera y la ejecución en chip.

No es un modelo de lenguaje: no procesa texto, no soporta tool calling ni agentes, y su único dominio es la clasificación de 10 clases de prendas de vestir. Cualquier uso fuera de ese ámbito requiere reentrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MLP binario (BNN) 784 → 128 → 512 → 10; primera capa con pesos de 1 bit y entradas de 8 bits, capas ocultas con pesos y activaciones de 1 bit; aritmética AND |
| Parametros totales | no disponible (el repo ocupa 0.0 GB; el flash del modelo es de 27,3 KB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada fija de 784 píxeles, imagen 28×28 en escala de grises) |
| Tipos de cuantizacion | binaria de 1 bit (pesos y activaciones); modelo FP32 de partida disponible en `fp32_fashion_mlp_128_512.pth` |
| Idiomas soportados | no disponible (no procesa lenguaje) |
| Licencia | AGPL-3.0 |
| Formato de pesos | cabecera C (`model_symbex.h`) para lib_symbex; PyTorch (`.pth`) para el modelo binarizado y el FP32 de partida |

## Arquitectura y entrenamiento

La red es un perceptrón multicapa de tres capas densas con topología 784 → 128 → 512 → 10. La primera capa opera con pesos de 1 bit sobre píxeles de 8 bits, mientras que las dos capas ocultas son completamente binarias en pesos y activaciones, de modo que la inferencia se reduce a operaciones AND y conteo de bits (popcount). El toolchain SYMBEX-1 CDT compila el modelo a una cabecera C que se ejecuta sobre lib_symbex, con variantes de kernel según la plataforma: `swar` en ESP32 y ESP32-S3, `lut16` en Cortex-M33 (que carece de instrucción popcount y usa una tabla de 64 KB) y `cpop` nativo en el núcleo Hazard3 RISC-V.

El entrenamiento parte del modelo FP32 `fp32_fashion_mlp_128_512.pth` (sha256 `86a2c40513ed4f7f530b72aac9ac8dff12acc9ca9f7142615a26ba98e04ad41a`) y se ejecuta durante 15 épocas sobre las etiquetas de Fashion-MNIST, con tres semillas independientes. No se documenta uso de RLHF, DPO ni datasets adicionales. La innovación destacable es la equivalencia exacta entre la simulación entera y la ejecución en chip: los resultados son idénticos imagen a imagen en las 1.000 imágenes de test, en todas las placas y semillas, tanto con pesos en flash como en RAM.

## Capacidades

- Clasificación de imágenes de Fashion-MNIST en 10 clases (camiseta, pantalón, jersey, vestido, abrigo, sandalia, camisa, zapatilla, bolso, botín).
- Inferencia en microcontroladores con aritmética binaria (AND y popcount), sin unidad de coma flotante.
- Ejecución determinista: misma salida en simulación entera y en chip, verificada imagen a imagen.
- Dos modos de despliegue de pesos: en flash (menor uso de RAM) o en RAM (menor latencia en varias placas).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües ni procesamiento de texto.
- No dispone de modo thinking, visión general, audio ni otras modalidades fuera de la clasificación de imágenes 28×28 en escala de grises.

## Casos de uso

- Clasificación de prendas en dispositivos de borde: el modelo cabe en 27,3 KB de flash y clasifica una imagen en 0,418 ms en ESP32-S3, lo que permite integrarlo en etiquetadoras o probadores inteligentes sin conexión a la nube.
- Control de calidad en líneas de confección: un ESP32-S3 con cámara podría preclasificar la prenda capturada y descartar categorías erróneas antes de un inspector humano, gracias a la latencia sub-milisegundo y al bajo consumo.
- Demostraciones docentes de TinyML: el par FP32/binario y la equivalencia exacta con la simulación lo convierten en un caso de estudio reproducible para enseñar cuantización binaria y despliegue en microcontroladores.
- Investigación en redes binarias: las tres semillas con precisión de test de 87,51 ± 0,18 % y la comparación con INT8 QAT (89,81 ± 0,11 %) sirven de línea base para estudiar la brecha de precisión de la binarización.
- Sensores autónomos de bajo consumo: con pesos en flash y 4,4–4,8 KB de RAM en ESP32 o Hazard3, el modelo puede convivir con otros procesos en un nodo alimentado por batería.
- Validación de toolchains de compilación: los ficheros `export.json` y `chip/<board>_<flash|ram>.json` permiten verificar que un nuevo backend de lib_symbex produce resultados idénticos a la simulación.

## Benchmarks y rendimiento

Precisión sobre Fashion-MNIST (media ± desviación estándar muestral, 3 semillas: 42, 43, 44):

| Split | Precisión |
|---|---|
| Validación (6.000 imágenes, extraídas del entrenamiento) | 87,91 ± 0,38 % |
| Test (10.000 imágenes) | 87,51 ± 0,18 % (por semilla: 87,68, 87,32, 87,53) |
| Referencia INT8 QAT, misma forma y receta | 89,81 ± 0,11 % |

Latencia por imagen (mediana sobre 1.000 imágenes de test, 3 semillas, aritmética AND):

| Placa | Kernel | Pesos en flash | Pesos en RAM |
|---|---|---|---|
| ESP32-S3 (240 MHz, PIE SIMD) | `swar` | 0,418 ± 0,000 ms (4,7 KB RAM) | 0,411 ± 0,000 ms (32,0 KB RAM) |
| ESP32 (240 MHz) | `swar` | 3,404 ± 0,000 ms (4,4 KB RAM) | 2,107 ± 0,000 ms (31,7 KB RAM) |
| Raspberry Pi Pico 2, Cortex-M33 (150 MHz) | `lut16` | 4,560 ± 0,002 ms (68,7 KB RAM) | 1,527 ± 0,001 ms (96,0 KB RAM) |
| Raspberry Pi Pico 2, Hazard3 RISC-V (150 MHz) | `cpop` nativo | 4,410 ± 0,001 ms (4,8 KB RAM) | 1,400 ± 0,000 ms (32,1 KB RAM) |

La RAM incluye búferes, entrada y pila; en Cortex-M33 añade la tabla `lut16` de 64 KB. No se han publicado resultados de benchmarks de lenguaje (MMLU, HumanEval, GSM8K) porque el modelo no realiza esas tareas.

## Requisitos de hardware

- VRAM: no aplica; el modelo se ejecuta en microcontroladores, no en GPU.
- Huella de memoria: 27,3 KB de flash para los pesos; RAM de 4,4 a 4,8 KB con pesos en flash y de 31,7 a 32,1 KB con pesos en RAM (96,0 KB en Cortex-M33 con pesos en RAM por la tabla `lut16`).
- Placas validadas: ESP32-S3, ESP32, Raspberry Pi Pico 2 (Cortex-M33) y Raspberry Pi Pico 2 (Hazard3 RISC-V).
- GPU recomendadas: no aplica para inferencia; el entrenamiento del FP32 de partida y la binarización se realizan en PC.
- Cabe en cualquier microcontrolador con al menos ~32 KB de RAM y ~28 KB de flash libres, incluidas placas de consumo masivo.
- Opciones de despliegue: lib_symbex con la cabecera `model_symbex.h` (ejemplo mínimo en `Symbex1_PIO/src/main.cpp`); medición en placa con `python tools/chip_test.py seed_42 --board esp32 --port /dev/ttyUSB0 --weights flash`.
- Latencia: de 0,411 ms (ESP32-S3, pesos en RAM) a 4,560 ms (Pico 2 Cortex-M33, pesos en flash) por imagen; throughput aproximado de 2.400 imágenes/s en ESP32-S3 y de 219 imágenes/s en el caso más lento.

## Comparativa con modelos similares

| Modelo | Tipo | Precisión test (Fashion-MNIST) | Huella | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SYMBEX-1 MLP Fashion (este) | BNN 1 bit, 784→128→512→10 | 87,51 ± 0,18 % | 27,3 KB flash; 4,4–96,0 KB RAM | AGPL-3.0 | Hugging Face + GitHub |
| INT8 QAT misma forma y receta | MLP INT8 | 89,81 ± 0,11 % | no disponible en la información | no disponible | referenciado en el README del benchmark |
| FP32 `fp32_fashion_mlp_128_512.pth` | MLP FP32 | no disponible en la información | no disponible | no disponible | incluido en el repo |

No se dispone de datos de otros modelos binarios comparables en la información proporcionada.

## Limitaciones y advertencias

- Dominio cerrado: solo clasifica las 10 clases de Fashion-MNIST; no generaliza a otras imágenes ni tareas sin reentrenamiento.
- Brecha de precisión frente a INT8: 87,51 % frente a 89,81 % con la misma forma y receta, una diferencia de unos 2,3 puntos porcentuales atribuible a la binarización.
- Entrada rígida: 784 píxeles en escala de grises a 28×28; no admite otras resoluciones ni color sin adaptación.
- Sin capacidades de lenguaje, tool calling, agentes ni multimodalidad; no debe evaluarse con benchmarks de LLM.
- Riesgo de sesgo y alucinación en el sentido habitual no aplica, pero el modelo hereda los sesgos del dataset Fashion-MNIST y del modelo FP32 de partida, no documentados en la información disponible.
- Licencia AGPL-3.0: el uso comercial en productos distribuidos exige cumplir las obligaciones de copyleft del código y del modelo; conviene revisar la compatibilidad antes de integrarlo en firmware propietario.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación externa de la comunidad.
- La fecha de creación y actualización (2026-12-09) y las mediciones están declaradas por el autor; no se han verificado de forma independiente en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/symbex-lab/mlp-fashion
- Repositorio de código: https://github.com/Eden-sudo/Symbex-1 (ruta `benchmarks/mlp/mlp_fashion`, script `fashion_sizing.py`, commit `4953550`)
- Dataset: https://huggingface.co/datasets/zalando-datasets/fashion_mnist
