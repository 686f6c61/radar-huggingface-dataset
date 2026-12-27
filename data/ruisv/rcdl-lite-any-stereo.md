# ruisv/rcdl-lite-any-stereo

## Resumen

`ruisv/rcdl-lite-any-stereo` es una compilación del modelo de correspondencia estéreo Lite Any Stereo V2 (variante S) de TomTomTommi, empaquetada en formato `.rnpu` para ejecutarse en la NPU de los SoC Rockchip RK3588 y RK3588S. El artefacto lo produce RCDL, una biblioteca C++17 y Python del mismo autor (ruisv) para visión y voz en placas Rockchip, que compila desde ONNX con su propio compilador y ejecuta el modelo llamando directamente al driver de kernel `rknpu`, sin necesidad de `librknnrt` ni de `rknn-toolkit2`.

La tarea del modelo es el emparejamiento estéreo: recibe un par de imágenes rectificadas de 640×384 píxeles en uint8 RGB y devuelve el mapa de disparidad de la imagen izquierda, en píxeles del ancho de entrada y con un rango de búsqueda de hasta 192 píxeles. La normalización de ImageNet está integrada en el grafo, y el volumen de correlación se ha reescrito en operadores 4-D compatibles con la NPU para que la totalidad del modelo se ejecute en ella. El fichero pesa 24,4 MB en fp16.

Su relevancia radica en que demuestra un flujo de compilación y despliegue completamente abierto sobre aceleradores Rockchip: la licencia MIT de los pesos (Lite Any Stereo) permite redistribución y uso comercial, y el rendimiento medido es de 192-208 ms por par en un solo núcleo NPU (98 ms con los tres núcleos en RK3588). Es un modelo experimental, publicado en diciembre de 2026, con 0 descargas y 0 likes, y verificado únicamente en dos placas y dos kernels.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | red neuronal de correspondencia estéreo (Lite Any Stereo V2, variante S) compilada a `.rnpu` para NPU Rockchip; arquitectura interna no detallada en la informacion disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada fija de 640×384 píxeles, par estéreo) |
| Tipos de cuantizacion | fp16 (construcción única publicada); no se ofrecen otras precisiones |
| Idiomas soportados | no disponible (entrada y salida son imágenes y mapas de disparidad, no texto) |
| Licencia | MIT (código y pesos de Lite Any Stereo, Copyright 2025 Junpeng Jing); RCDL es Apache-2.0 y se distribuye aparte |
| Formato de pesos | `.rnpu` (24,4 MB), generado desde ONNX por el compilador de RCDL; no existe build `.rknn` |

## Arquitectura y entrenamiento

El modelo es la variante S de Lite Any Stereo V2 (repositorio upstream `TomTomTommi/LiteAnyStereo`), un emparejador estéreo que, dado un par rectificado, predice la disparidad de la imagen izquierda, es decir, cuántos píxeles a la izquierda se encuentra cada punto de la imagen izquierda en la derecha. La model card no documenta número de parámetros, composición del dataset ni si hubo fases de ajuste por refuerzo o preferencias; tampoco detalla la arquitectura interna de la red (bloques, mecanismos de atención o tiempo de cómputo del extractor de características).

La innovación técnica relevante está en el proceso de exportación y ejecución: el script `scripts/las2_export.py` de RCDL reescribe el volumen de correlación en operadores 4-D que la NPU admite, de modo que todo el grafo —incluida la normalización de ImageNet— corre en el acelerador. El runtime de RCDL llama directamente a `rknpu` en kernels BSP de Rockchip; no usa la pila propietaria RKNN. El modelo compilado mantiene la precisión del modelo en coma flotante: en Middlebury 2014 (8 escenas a 640 píxeles de ancho) el error de punto extremo es 1,655 px, con una diferencia media de 0,026 px entre ambas disparidades.

## Capacidades

- Estimación de disparidad estéreo densa a partir de un par de imágenes rectificadas, devolviendo un mapa `[1, 1, 384, 640]` de píxeles del ancho de entrada, con búsqueda de hasta 192 píxeles.
- Conversión de disparidad a profundidad métrica mediante `rcdl.disparity_to_depth(disp, focal_px, baseline)`, con constante `f·B/d` y salida en las unidades de la línea de base (0 indica ausencia de correspondencia).
- Aceptación de imágenes de cualquier tamaño y reescalado automático al tamaño de entrada de 640×384, devolviendo la disparidad en el tamaño y píxeles de la fuente.
- Normalización de ImageNet integrada en el modelo, sin preprocesado adicional por parte del usuario.
- Post-procesado auxiliar en RCDL: `rcdl.depth_colorize(disp)` para visualizar la disparidad.
- Inferencia confinada a la NPU de RK3588/RK3588S (y RK3576 desde RCDL 0.12.0), sin librerías RKNN.
- No dispone de capacidades de generación de texto, visión general, razonamiento, tool calling, agentes ni multilingüismo.

## Casos de uso

- **Medición de distancia en robótica móvil de interior**: con una pareja de cámaras calibradas y una línea de base fija, el modelo entrega disparidad por píxel y la conversión `f·B/d` produce profundidad en metros a 98-208 ms por par, suficiente para detección de obstáculos a baja velocidad en un robot de bajo coste.
- **Navegación de drones de corto alcance y bajo consumo**: la ejecución íntegra en la NPU libera la CPU para el control de vuelo y reduce el consumo frente a una ejecución en CPU o GPU embebida.
- **Sensor de profundidad en cámaras IP y videoporteros**: la licencia MIT permite empotrar los pesos en productos comerciales de videovigilancia o domótica para segmentar personas u objetos y activar alertas por distancia.
- **Digitalización 3D de corto alcance en placas embebidas**: reconstrucción de nubes de puntos a partir de pares rectificados en un RK3588, aprovechando que la disparidad devuelta está en píxeles de la fuente y es consistente con la calibración original.
- **Automatización de inspección industrial**: estimación de altura o volumen de piezas sobre una cinta transportadora con dos cámaras fijas, usando la salida de disparidad y la ausencia de coincidencia como criterio de rechazo.
- **Control de calidad de documentos y superficies planas**: la disparidad máxima de 192 píxeles sobre el campo de 640 permite detectar abultamientos o deformaciones hasta unos 17,4 píxeles de rango típico en el par de muestra del repositorio, útil para comprobar la planitud de piezas.
- **Investigación comparativa de pila NPU abierta**: el modelo sirve de referencia reproducible para medir el coste de la compilación propia de RCDL frente a RKNN, con cifras de error de punto extremo (1,655 px en Middlebury) y latencia publicadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. Los únicos datos de calidad y rendimiento publicados son los siguientes.

| Metrica | Valor | Condiciones |
|---|---|---|
| Error de punto extremo (Middlebury 2014) | 1,655 px | 8 escenas a 640 píxeles de ancho, igual al modelo en coma flotante |
| Diferencia media de disparidad frente al modelo float | 0,026 px | Middlebury 2014 |
| Latencia del modelo, RK3588S | 207,59 ms | Un núcleo NPU, driver 0.9.8, gobernador CPU `performance`, mediana de 9 ejecuciones |
| Latencia del modelo, RK3588 | 192,41 ms | Mismas condiciones |
| Par completo a disparidad, RK3588S | 211,9 ms | Incluye pre/post-procesado |
| Par completo a disparidad, RK3588 | 196,6 ms | Incluye pre/post-procesado |
| Par completo a disparidad, RK3588 con 3 núcleos NPU | 98 ms | Configuración `rcdl.NpuCore.ALL` |
| Rango 1-99% de disparidad (par de muestra de RCDL) | 0,3-17,4 px | Par de muestra del repositorio |

## Requisitos de hardware

- **Plataforma obligatoria**: SoC Rockchip RK3588 o RK3588S con el driver `rknpu` 0.9.8 de los kernels BSP de Rockchip (verificado en 6.1.118 y 6.1.141). Desde RCDL 0.12.0 también funciona en RK3576. No se admite el driver `rocket` de los kernels mainline.
- **VRAM**: no hay VRAM discreta; el modelo (24,4 MB en fp16) y sus activaciones se alojan en la memoria del sistema compartida con la NPU. No se publica el consumo exacto de memoria NPU.
- **GPU recomendadas**: no aplica; el artefacto `.rnpu` solo se ejecuta en la NPU Rockchip. No existe un modelo GGUF ni safetensors publicados en este repositorio para usar en GPU NVIDIA o AMD.
- **Compatibilidad con GPU de consumo**: no disponible; no hay soporte de tarjetas gráficas en este artefacto.
- **Opciones de despliegue**: paquete `rcdl` >= 0.3.1 por el canal conda del autor (`mirrors.ruis.ai/conda`) con `conda-forge`, y, desde 0.12.0, en RK3576. La API es `rcdl.Engine("las2_s_640x384_fp16.rnpu").stereo_matcher()` y `rcdl.match_stereo(m, left, right)`. No se admiten vLLM, llama.cpp, Ollama ni TGI.
- **Latencia y rendimiento**: 192-208 ms por par con un núcleo NPU y 98 ms con tres núcleos en RK3588; 211,9 ms y 196,6 ms de extremo a extremo en RK3588S y RK3588 respectivamente.
- **Reescalado**: por defecto el reescalado se hace en CPU; con RGA la disparidad se desvía unos 0,10 px frente a 0,06 px con CPU en pares escalados a twice el tamaño de entrada. La opción `stereo_matcher(backend="auto")` permite usar RGA.

## Comparativa con modelos similares

| Modelo | Formato / plataforma | Entrada | Calidad publicada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ruisv/rcdl-lite-any-stereo` | `.rnpu` compilado para NPU Rockchip RK3588/RK3588S | Par rectificado 640×384, disparidad hasta 192 px | EPE 1,655 px en Middlebury 2014 | MIT (pesos y código upstream) | 24,4 MB en este repositorio, 0 descargas |
| Lite Any Stereo V2 S upstream (`tomtomtommi/LiteAnyStereo`) | Modelo sin compilar; el repositorio describe exportación a ONNX/RKNN | Par rectificado estéreo | No disponible en la información proporcionada | MIT | Repositorio GitHub público |
| Build RKNN equivalente | `.rknn` para RK3588 | Par rectificado estéreo | No disponible | No disponible | La model card indica que no existe un build `.rknn` de este modelo |

No se dispone de cifras comparativas con otros emparejadores estéreo (por ejemplo, redes de estimación de disparidad para GPU) en la información proporcionada. Observación práctica: el binario `.rknn` no se ofrece, de modo que la única vía de despliegue sobre RK3588 con este modelo es la pila cargada por RCDL.

## Limitaciones y advertencias

- **Solo pares rectificados**: es obligatorio rectificar ambas imágenes con la calibración de la cámara antes de la inferencia. `match_stereo` rechaza imágenes de distinto tamaño.
- **Tamaño y rango de búsqueda fijos**: toda entrada se estira a 640×384; la búsqueda llega a 192 píxeles del ancho de entrada, por lo que un objeto demasiado cercano que supere ese desplazamiento no se emparejará.
- **Escala de profundidad dependiente de la cámara**: la profundidad requiere `focal_px` y `baseline` reales; los 500,0 px y 0,12 m del ejemplo son marcadores de posición, no los parámetros de la cámara del par de muestra. Un valor 0 en la salida significa ausencia de coincidencia.
- **Caveat de reescalado**: RGA en la NPU desplaza la imagen alrededor de un píxel de la fuente, lo que degrade el subpíxel de la disparidad; la CPU es la opción predeterminada y más precisa.
- **Experimentalidad del formato**: RCDL marca la pila NPU como experimental y el formato `.rnpu` puede cambiar; los números de latencia corresponden a RCDL 0.3.0 sobre dos placas y dos kernels, por lo que deben tratarse como orientativos en otras configuraciones.
- **Dependencia del kernel BSP**: exige el driver `rknpu` 0.9.8 de Rockchip; el driver `rocket` de mainline no está soportado. No hay build `.rknn` como alternativa.
- **Sesgos y alucinación**: no aplica al sesgo lingüístico y no hay datos sobre sesgos en escenas, iluminación, texturas o materiales; tampoco se publican advertencias sobre falsos emparejamientos en superficies repetitivas ni en zonas oclusas.
- **Licencia**: los pesos y el código de Lite Any Stereo son MIT y permiten redistribución, incluido uso comercial (Copyright (c) 2025 Junpeng Jing). RCDL se distribuye bajo Apache-2.0 y sus términos no se extienden a estos pesos; el binario `.rnpu` queda sujeto al MIT upstream.
- **Madurez**: 0 descargas, 0 likes, ficha creada el 3 de diciembre de 2026 y actualizada el 22 de diciembre de 2026, con 0,0 GB de tamaño de repositorio y verificación limitada a dos placas y dos kernels.

## Enlaces

- Ficha de Hugging Face: https://huggingface.co/ruisv/rcdl-lite-any-stereo
- Fichero del modelo: https://huggingface.co/ruisv/rcdl-lite-any-stereo/resolve/main/las2_s_640x384_fp16.rnpu
- Repositorio RCDL: https://github.com/ruisv/rcdl
- Documentación de la pila NPU abierta: https://github.com/ruisv/rcdl/blob/main/docs/OPEN_NPU.md
- Versión en chino de la misma documentación: https://github.com/ruisv/rcdl/blob/main/docs/OPEN_NPU.zh.md
- Contrato de entrada de modelos: https://github.com/ruisv/rcdl/blob/main/docs/MODELS.md
- Catálogo de modelos verificados y sus licencias: https://github.com/ruisv/rcdl/tree/main/model_zoo
- Par de muestra rectificado: https://github.com/ruisv/rcdl/tree/main/data/stereo
- Proyecto upstream Lite Any Stereo: https://github.com/TomTomTommi/LiteAnyStereo
- Repositorio de modelos del autor de Lite Any Stereo V2: https://huggingface.co/tomtomtommi/LiteAnyStereoV2
