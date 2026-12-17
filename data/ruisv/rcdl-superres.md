# ruisv/rcdl-superres

## Resumen

`ruisv/rcdl-superres` es un paquete de modelos de superresolucion x4 precompilados para la NPU de los SoC Rockchip RK3588 y RK3588S. Deriva de `realesr-general-x4v3` de Real-ESRGAN, el modelo compacto de proposito general para reescalado x4, y se distribuye en dos formatos: `.rknn` (compilado con rknn-toolkit2 2.3.2 para el runtime librknnrt de Rockchip) y `.rnpu` (compilado por el compilador propio de RCDL para su runtime de NPU, que solo requiere el driver del kernel `rknpu`).

El interes practico es que elimina todo el pipeline de exportacion a ONNX, calibracion y compilacion con rknn-toolkit2: los ficheros se cargan directamente en la placa. Cada fichero procesa un tile fijo de 128x128 RGB y lo amplia a 512x512, y la libreria RCDL se encarga de trocear la imagen con solape y recomponerla. Hay builds en fp16 (por defecto) e int8, con tamanos de 1,2 a 3,5 MB.

Es relevante porque cubre un nicho concreto de vision en el borde (edge): reescalado de video o imagen en tiempo real sobre hardware Rockchip sin GPU dedicada, con licencia BSD-3-Clause que permite redistribucion y uso comercial de los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red de superresolucion derivada de Real-ESRGAN (`realesr-general-x4v3`), factor de escala x4 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen a imagen) |
| Tipos de cuantizacion | fp16 e int8 |
| Idiomas soportados | no disponible (modelo de imagen, sin componente textual) |
| Licencia | BSD-3-Clause (pesos y ficheros compilados); RCDL es Apache-2.0 |
| Formato de pesos | `.rknn` (librknnrt) y `.rnpu` (runtime propio de RCDL) |

Ficheros incluidos:

| Fichero | Descripcion | Tamano |
|---|---|---|
| `realesr_general_x4v3_128_fp16_rk3588.rknn` | 128x128 a 512x512, fp16 (por defecto) | 3,5 MB |
| `realesr_general_x4v3_128_i8_rk3588.rknn` | Igual en int8, ~1,6x mas rapido y visiblemente mas ruidoso | 1,9 MB |
| `realesr_general_x4v3_128_fp16_rk3588.rnpu` | Modelo fp16 para el runtime propio de RCDL | 2,4 MB |
| `realesr_general_x4v3_128_i8_rk3588.rnpu` | Modelo int8 para el runtime propio de RCDL | 1,2 MB |

## Arquitectura y entrenamiento

El modelo subyacente es `realesr-general-x4v3` de Real-ESRGAN, una red compacta de proposito general para superresolucion x4. La model card no detalla la arquitectura interna, el numero de parametros ni el dataset de entrenamiento; lo unico que indica es que el entrenamiento es perceptual: el modelo genera textura plausible en lugar de la imagen borrosa que minimizaria el error cuadratico medio.

Los ficheros distribuidos no son pesos en sentido estricto, sino grafos ya compilados para la NPU del RK3588. Los `.rknn` se generaron con rknn-toolkit2 2.3.2; los `.rnpu` los produce el compilador propio de RCDL en la misma precision. La entrada es un tile fijo de 128x128 RGB en rango 0..255 (bytes para int8, float32 para fp16); la division por 255 esta dentro del modelo. La salida es un tile de 512x512. RCDL (`SuperResolver`) divide una imagen de cualquier tamano en tiles solapados, ejecuta una inferencia por tile y mezcla los resultados con cross-fade.

## Capacidades

- Superresolucion x4 de imagenes RGB: cada tile de 128x128 se convierte en 512x512.
- Procesado de imagenes de cualquier resolucion mediante troceado con solape y fusion (cross-fade) gestionado por la libreria RCDL.
- Ejecucion sobre la NPU del RK3588/RK3588S mediante dos rutas: librknnrt (`.rknn`) o el runtime propio de RCDL (`.rnpu`), este ultimo sin necesidad de librknnrt.
- Pipeline zero-copy con RGA y VPU cuando se usa a traves de RCDL (C++17 / Python).
- No soporta generacion de texto, codigo, tool calling ni capacidades de lenguaje: es un modelo exclusivamente de imagen a imagen.
- No dispone de modo de razonamiento ni de etiquetas think.

## Casos de uso

- Reescalado de video en el borde: en una placa RK3588 se puede aplicar el modelo a fotogramas de video de baja resolucion (por ejemplo, 480x270 a 1920x1080) usando el troceado de RCDL; con 15 tiles por fotograma el coste medido es de 1237 ms en fp16, por lo que encaja en flujos con pocos fotogramas por segundo o en reescalado offline.
- Captura de camaras embebidas: camaras de bajo coste que entregan imagenes de baja resolucion pueden mejorarse en la propia placa antes de enviarlas por red o almacenarlas, evitando subir el ancho de banda del enlace.
- Previsualizacion y miniaturas en dispositivos con pantalla: generar miniaturas nitidas a partir de fuentes pequenas sin recurrir a interpolacion bicubica, con un modelo de 1,2-3,5 MB que cabe en cualquier imagen de sistema.
- Restauracion de imagenes historicas o de baja calidad en equipos autonomos: el modelo esta entrenado de forma perceptual y produce bordes mas nitidos que bicubico (magnitud de gradiente media de 55,3 frente a 40,5 en bicubico), lo que resulta util para documentos escaneados o fotografia antigua.
- Integracion en pipelines de vision por computador: como etapa previa de un detector o clasificador que rinda mejor con entradas de mayor resolucion, ejecutandose en la NPU mientras la CPU queda libre para el resto del pipeline.
- Prototipado y despliegue en produccion sin toolchain: al no requerir exportacion a ONNX, calibracion ni rknn-toolkit2, se puede cargar el fichero en la placa y empezar a inferir en minutos, lo que reduce el tiempo de integracion en productos con RK3588.
- Evaluacion comparativa de precisiones: el par fp16/int8 permite medir en la propia placa el compromiso entre velocidad (1,6x en int8) y calidad (ruido de cuantizacion en los bordes).

## Benchmarks y rendimiento

Mediciones en RK3588S con librknnrt 2.3.2, driver de NPU 0.9.8 y un nucleo de NPU:

| Build | Concordancia con el ONNX en float | Energia de borde | Un tile 128x128 |
|---|---|---|---|
| fp16 (por defecto) | 63,2 dB | 55,3 (igual que el modelo float) | 70-82 ms |
| int8 | 31,5 dB | 66,4, por encima del original (62,3) | 40-53 ms |

Coste lineal en tiles: 480x270 a 1920x1080 son 15 tiles y 1237 ms en fp16, 796 ms en int8.

Comparacion de calidad frente a bicubico x4 sobre seis pares de reduccion y ampliacion x4:

| | PSNR frente al original | Magnitud de gradiente media |
|---|---|---|
| Bicubico x4 | 28,35 dB | 40,5 |
| El modelo | 24,55 dB | 55,3 |
| Original | no aplica | 62,3 |

El modelo obtiene peor PSNR que bicubico pero es mucho mas nitido; la model card recomienda juzgarlo por nitidez y no por PSNR.

Rendimiento con el runtime propio de RCDL (`.rnpu`), un nucleo de NPU, mediana de nueve ejecuciones:

| Build | Infer, RK3588S | Un tile, RK3588S | Infer, RK3588 | Un tile, RK3588 | Resultado |
|---|---|---|---|---|---|
| fp16 | 52,56 ms | 58,9 ms | 50,97 ms | 56,9 ms | 128x128 a 512x512, 1 tile |

El `.rnpu` int8 no aparece en esa tabla; el changelog de RCDL indica que se ejecuta solo en la NPU (incluidos PReLU y cola), con 34 ms por tile en un nucleo y 19 ms en tres, y una similitud coseno de 0,99924 frente al modelo float tras calibracion con correccion de sesgo.

## Requisitos de hardware

- Hardware objetivo: NPU de Rockchip RK3588 o RK3588S. No hay soporte documentado para GPU, CPU ni otros aceleradores.
- Memoria: los ficheros ocupan entre 1,2 y 3,5 MB, por lo que el modelo cabe holgadamente en la memoria de la NPU y del sistema.
- Nivel de consumo: es un modelo de borde, no requiere GPU de datacenter ni tarjetas de consumo como RTX 4090.
- Despliegue: mediante la libreria RCDL (C++17 / Python) instalada desde el canal conda `https://mirrors.ruis.ai/conda` en linux-aarch64; con los `.rknn` se usa librknnrt y con los `.rnpu` el runtime propio de RCDL (requiere RCDL 0.3.0 o superior y solo el driver `rknpu` del kernel).
- Cambio de runtime sin modificar codigo: manteniendo ambos builds junto al mismo nombre y activando `RCDL_OPEN_NPU=1`, `Engine` carga el `.rnpu` correspondiente.
- Latencia medida: 70-82 ms por tile en fp16 con `.rknn` en RK3588S; 58,9 ms por tile con `.rnpu` fp16 en RK3588S y 56,9 ms en RK3588; en int8, 40-53 ms por tile con `.rknn` y 34 ms (un nucleo) o 19 ms (tres nucleos) con `.rnpu`.
- Throughput: no se ha publicado una cifra agregada de imagenes por segundo; al ser el coste lineal en tiles, se puede estimar a partir del tiempo por tile.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ruisv/rcdl-superres` (Real-ESRGAN compact x4) | no disponible | no aplica | 63,2 dB de concordancia con float (fp16); 70-82 ms por tile en RK3588S | BSD-3-Clause | Hugging Face, ficheros `.rknn` y `.rnpu` |
| Real-ESRGAN `realesr-general-x4v3` (pesos originales) | no disponible | no aplica | Modelo de referencia en float; no hay datos de latencia en NPU | BSD-3-Clause | GitHub de Real-ESRGAN |
| Bicubico x4 (interpolacion clasica) | no aplica | no aplica | PSNR 28,35 dB, gradiente medio 40,5 | no aplica | Implementado en OpenCV y similares |

No se dispone de datos de benchmarks de otros modelos de superresolucion compilados para RK3588 en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo es perceptual: inventa textura plausible y puede obtener peor PSNR que bicubico (24,55 dB frente a 28,35 dB). No es adecuado cuando se exige fidelidad pixel a pixel.
- El build int8 anade ruido de cuantizacion en los bordes: su energia de borde (66,4) supera la de la imagen original (62,3). Solo debe usarse cuando la ganancia de velocidad (1,6x) compense ese ruido.
- Entrada en rango 0..255: el modelo divide por 255 internamente. Si el llamante normaliza antes a 0..1 obtendra una imagen oscura e incorrecta. El riesgo solo afecta a quien use `Engine` directamente en lugar de `SuperResolver`.
- Dependencia de hardware: solo funciona en NPU de Rockchip RK3588/RK3588S; no hay rutas de ejecucion en GPU o CPU documentadas.
- Tile fijo de 128x128: las imagenes grandes requieren troceado y fusion, con coste lineal en el numero de tiles (480x270 a 1920x1080 son 15 tiles y 1237 ms en fp16).
- Licencia: los pesos y los ficheros compilados son BSD-3-Clause y permiten redistribucion y uso comercial; RCDL, la libreria de ejecucion, es Apache-2.0 y tiene terminos independientes.
- No hay informacion sobre sesgos del modelo, idiomas (no aplica) ni resultados de benchmarks frente a otros modelos de superresolucion.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, por lo que la validacion por parte de la comunidad es practicamente inexistente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ruisv/rcdl-superres
- Repositorio de RCDL: https://github.com/ruisv/rcdl
- Documentacion del runtime de NPU propio de RCDL: https://github.com/ruisv/rcdl/blob/main/docs/OPEN_NPU.md
- Resultados de benchmarks de RCDL: https://github.com/ruisv/rcdl/blob/main/benchmarks/RESULTS.md
- Real-ESRGAN (proyecto original): https://github.com/xinntao/Real-ESRGAN
- Descarga directa del build fp16 `.rnpu`: https://huggingface.co/ruisv/rcdl-superres/resolve/main/realesr_general_x4v3_128_fp16_rk3588.rnpu
