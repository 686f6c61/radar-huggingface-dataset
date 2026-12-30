# symbex-lab/mlp-fashion

## Resumen

symbex-lab/mlp-fashion es un modelo de red neuronal binaria (BNN) para clasificacion de imagenes de Fashion-MNIST, compilado por la herramienta SYMBEX-1 CDT dentro de la libreria lib_symbex. Lo desarrolla el proyecto Symbex-1 (repositorio GitHub de Eden-sudo) y esta pensado para inferencia en microcontroladores: ESP32, ESP32-S3 y Raspberry Pi Pico 2 (Cortex-M33 y Hazard3 RISC-V).

La red tiene forma 784 → 128 → 512 → 10. La primera capa lee los pixeles de 8 bits con pesos de 1 bit, y las capas ocultas son completamente binarias (pesos y activaciones de 1 bit). El objetivo es demostrar que un clasificador de 10 clases cabe en 27,3 KB de flash y ejecuta inferencia en menos de 0,5 ms por imagen en un ESP32-S3 a 240 MHz.

El modelo se entrena a partir de un modelo FP32 de la misma forma (`fp32_fashion_mlp_128_512.pth`) y alcanza un 87,51 % de exactitud en el conjunto de test de Fashion-MNIST (10.000 imagenes), con resultados identicos bit a bit entre la simulacion entera y el hardware real en las cuatro placas medidas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MLP binario (784 → 128 → 512 → 10); capa de entrada con pesos de 1 bit y pixeles de 8 bits, capas ocultas totalmente binarias |
| Parametros totales | No disponible de forma explicita (peso en flash: 27,3 KB en formato binario) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | Binaria (1 bit) en pesos y activaciones en capas ocultas; entrada de 8 bits |
| Idiomas soportados | No aplica (clasificacion de imagenes, 10 clases) |
| Licencia | Apache 2.0 |
| Formato de pesos | Cabecera C (`model_symbex.h` para lib_symbex) y PyTorch (`model_binarized.pth`, `fp32_fashion_mlp_128_512.pth`) |

## Arquitectura y entrenamiento

Se trata de un perceptron multicapa (MLP) de tres capas densas con 784 entradas, dos capas ocultas de 128 y 512 neuronas y 10 salidas correspondientes a las clases de Fashion-MNIST. La binarizacion se realiza con la herramienta SYMBEX-1 CDT: la primera capa conserva pixeles de 8 bits pero pesos de 1 bit, mientras que las capas ocultas usan pesos y activaciones binarias (aritmetica AND). El modelo se compila a una cabecera C que se enlaza con la libreria lib_symbex.

El entrenamiento parte del modelo FP32 de referencia `fp32_fashion_mlp_128_512.pth` (sha256 `86a2c40513ed4f7f530b72aac9ac8dff12acc9ca9f7142615a26ba98e04ad41a`) y se ejecuta durante 15 epocas usando solo las etiquetas del dataset `zalando-datasets/fashion_mnist`. Se documentan tres semillas (42, 43 y 44) con exactitud de validacion del 87,91 ± 0,38 % y de test del 87,51 ± 0,18 % (87,68 / 87,32 / 87,53 por semilla). Como referencia, el mismo modelo con cuantizacion INT8 y entrenamiento con cuantizacion alcanza el 89,81 ± 0,11 %.

La innovacion principal es la portabilidad exacta: los resultados en cada placa son identicos a la simulacion entera imagen a imagen (1.000 imagenes de test, todas las placas, todas las semillas, con pesos en flash y en RAM). El repositorio incluye `lut16` para Cortex-M33 (sin instruccion de popcount), `swar` para ESP32 y popcount nativo (`cpop`) para RISC-V Hazard3.

## Capacidades

- Clasificacion de imagenes en 10 clases de Fashion-MNIST.
- Inferencia en microcontroladores sin sistema operativo con 27,3 KB de flash.
- Exportacion a cabecera C para integrar en firmware con lib_symbex.
- Reproducibilidad determinista: igualdad exacta entre simulacion y chip.
- Sin soporte de tool calling, agentes, generacion de texto, razonamiento ni capacidades multilingues (no es un modelo de lenguaje).
- Sin modalidades adicionales mas alla de entrada de imagen en escala de grises de 28×28.

## Casos de uso

- Clasificacion de prendas en dispositivos de vision embebida: el modelo cabe en 27,3 KB de flash y clasifica a menos de 0,5 ms por imagen en ESP32-S3, adecuado para sensores de tienda o kioscos de autoservicio.
- Validacion de despliegues TinyML en aula o laboratorio: sirve como caso de referencia para comparar el rendimiento binario frente a INT8 y FP32 en placas concretas.
- Prototipos de moda y recomendacion local: puede clasificar imagenes capturadas por camaras de baja resolucion en sistemas sin conexion.
- Demostracion de portabilidad entre arquitecturas: la paridad exacta entre simulacion, ESP32, Cortex-M33 y Hazard3 permite verificar la correccion de un pipeline de compilacion de BNN.
- Sistemas de bajo consumo en el borde: no requiere GPU ni conexion a red; encaja en dispositivos alimentados por bateria con presupuesto de RAM inferior a 32 KB.
- Investigacion en binarizacion y cuantizacion: el repositorio incluye los ficheros de configuracion (`config_used.toml`), historiales de entrenamiento y checksums, utiles para reproducir experimentos.

## Benchmarks y rendimiento

Exactitud (3 semillas: 42, 43, 44):

| Particion | Exactitud |
|---|---|
| Validacion (6.000 imagenes) | 87,91 ± 0,38 % |
| Test (10.000 imagenes) | 87,51 ± 0,18 % (87,68 / 87,32 / 87,53) |

Latencia por imagen (mediana sobre 1.000 imagenes de test, aritmetica AND):

| Placa | Instruccion | Pesos en flash | Pesos en RAM |
|---|---|---|---|
| ESP32-S3 (240 MHz) | `swar` | 0,418 ± 0,000 ms (4,7 KB RAM) | 0,411 ± 0,000 ms (32,0 KB RAM) |
| ESP32 (240 MHz) | `swar` | 3,404 ± 0,000 ms (4,4 KB RAM) | 2,107 ± 0,000 ms (31,7 KB RAM) |
| Raspberry Pi Pico 2, Cortex-M33 (150 MHz) | `lut16` | 4,560 ± 0,002 ms (68,7 KB RAM) | 1,527 ± 0,001 ms (96,0 KB RAM) |
| Raspberry Pi Pico 2, Hazard3 RISC-V (150 MHz) | `cpop` | 4,410 ± 0,001 ms (4,8 KB RAM) | 1,400 ± 0,000 ms (32,1 KB RAM) |

Referencia del propio autor: el mismo modelo con cuantizacion INT8 (entrenamiento con cuantizacion) alcanza el 89,81 ± 0,11 %.

## Requisitos de hardware

- Inferencia en microcontroladores: 27,3 KB de flash para el modelo; entre 4,4 y 4,8 KB de RAM con pesos en flash y entre 31,7 y 32,1 KB de RAM con pesos en RAM (la variante Cortex-M33 con `lut16` requiere 96,0 KB por la tabla de 64 KB).
- Placas soportadas y medidas: ESP32, ESP32-S3, Raspberry Pi Pico 2 (Cortex-M33 y Hazard3 RISC-V).
- No requiere GPU: la inferencia se ejecuta en CPU embebida.
- Para reproducir el entrenamiento hace falta PyTorch y, para la medida en placa, `tools/chip_test.py`.
- Despliegue: copiar `model_symbex.h` al proyecto con lib_symbex (ejemplo minimo en `Symbex1_PIO/src/main.cpp`); no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia medida entre 0,41 ms (ESP32-S3, pesos en RAM) y 4,56 ms (Cortex-M33, pesos en flash).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Exactitud test (Fashion-MNIST) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| symbex-lab/mlp-fashion (este modelo) | forma 784 → 128 → 512 → 10, 27,3 KB en flash | No aplica | 87,51 ± 0,18 % | Apache 2.0 | Hugging Face y GitHub |
| MLP FP32 de misma forma (punto de partida, segun model card) | misma forma | No aplica | No disponible | No disponible en la informacion | En el mismo repositorio (`fp32_fashion_mlp_128_512.pth`) |
| MLP INT8 QAT de misma forma (referencia del autor) | misma forma | No aplica | 89,81 ± 0,11 % | No disponible en la informacion | Segun el README del benchmark |

No se han facilitado datos de modelos binarios comparables de otros autores.

## Limitaciones y advertencias

- Solo clasifica las 10 clases de Fashion-MNIST; no generaliza a otras tareas de vision.
- Exactitud inferior en 2,3 puntos porcentuales aproximados frente a la variante INT8 del mismo modelo (87,51 % frente a 89,81 %).
- No es un modelo de lenguaje: no tiene capacidad de generacion de texto, tool calling ni agentes.
- El repositorio indica un tamano de 0,0 GB en Hugging Face y 0 descargas y 0 likes; el proyecto es experimental y muy reciente.
- La licencia Apache 2.0 exige conservar los creditos en el fichero NOTICE al distribuir los modelos.
- Las cifras de latencia dependen de la placa y de la ubicacion de los pesos (flash o RAM); la variante Cortex-M33 exige 96,0 KB de RAM con pesos en RAM.
- No se documentan sesgos especificos ni evaluacion fuera de Fashion-MNIST; el riesgo de error se limita a las imagenes de ese dominio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/symbex-lab/mlp-fashion
- Repositorio de código: https://github.com/Eden-sudo/Symbex-1 (carpeta `benchmarks/mlp/mlp_fashion` y `fashion_sizing.py`, commit `4953550`)
- Dataset: https://huggingface.co/datasets/zalando-datasets/fashion_mnist
