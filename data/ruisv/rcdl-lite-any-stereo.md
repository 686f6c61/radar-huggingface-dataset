# ruisv/rcdl-lite-any-stereo

## Resumen

`ruisv/rcdl-lite-any-stereo` es un modelo de emparejamiento estéreo (stereo matching) compilado para la NPU de los SoC Rockchip RK3588 y RK3588S. Lo publica el desarrollador ruisv como parte de RCDL, una librería C++17 y Python para visión y voz en estas placas. El modelo resuelve un problema concreto: dado un par de imágenes rectificadas (izquierda y derecha), devuelve el mapa de disparidad de la imagen izquierda, es decir, cuántos píxeles se desplaza cada punto hacia la izquierda en la imagen derecha. A partir de esa disparidad, con la focal en píxeles y la línea base de la cámara, se obtiene profundidad métrica real, sin la ambigüedad de escala de los modelos monoculares.

El modelo es un fine-tune/compilación del modelo base `tomtomtommi/LiteAnyStereoV2`, en su variante de tamaño S, procesado por el compilador propio de RCDL a partir de ONNX y empaquetado en formato `.rnpu` (fp16). No existe versión `.rknn` de este modelo. La relevancia ahora mismo está en que evita la dependencia de `librknnrt` y `rknn-toolkit2`: el runtime de RCDL conduce directamente el driver del kernel `rknpu` que ya viene en la imagen de la placa, lo que simplifica el despliegue en producción sobre hardware de borde.

La entrada es un par de imágenes de 640×384 en uint8 RGB y la salida es un tensor de disparidad `[1,1,384,640]` en píxeles de la entrada de 640 de ancho, con un alcance máximo de 192 píxeles. El fichero pesa 24,4 MB y la licencia es MIT tanto en el código como en los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de emparejamiento estéreo (stereo matching) basada en Lite Any Stereo V2, tamaño S; compilada para NPU Rockchip |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | fp16 (única variante publicada, `.rnpu`) |
| Idiomas soportados | no disponible (modelo de visión, sin procesamiento de lenguaje) |
| Licencia | MIT (código y pesos, Copyright (c) 2025 Junpeng Jing); RCDL es Apache-2.0 y es independiente |
| Formato de pesos | `.rnpu` (formato propio de RCDL, compilado desde ONNX); no hay `.rknn` |
| Entrada | par de imágenes rectificadas 640×384 uint8 RGB (izquierda, derecha) |
| Salida | disparidad `[1,1,384,640]` en píxeles de la entrada de 640 de ancho, hasta 192 px |
| Normalización | ImageNet, incluida dentro del modelo |
| Tamaño del fichero | 24,4 MB (`las2_s_640x384_fp16.rnpu`) |
| Hardware objetivo | Rockchip RK3588 / RK3588S, driver rknpu 0.9.8, kernels BSP 6.1.118 y 6.1.141 |

## Arquitectura y entrenamiento

El modelo es una red de emparejamiento estéreo de la familia Lite Any Stereo V2 (variante S), diseñada para calcular disparidad densa a partir de un par rectificado. La arquitectura concreta no se detalla en la información disponible; lo que sí se documenta es el proceso de compilación: RCDL exporta el modelo desde ONNX y reescribe el volumen de correlación en operadores de 4 dimensiones que la NPU puede ejecutar, de modo que el modelo completo corre en la NPU sin fragmentación hacia CPU. La normalización ImageNet está embebida en el grafo.

No se dispone de datos sobre el número de tokens de entrenamiento, composición del dataset, ni si hubo RLHF o DPO (no aplica a un modelo de visión). La información de entrenamiento del modelo base no está incluida en la model card proporcionada. La innovación técnica destacable es el propio stack de compilación y ejecución de RCDL: compilador propio desde ONNX, runtime que conduce directamente el driver `rknpu`, y soporte de reparto entre los tres núcleos NPU del RK3588.

## Capacidades

- Cálculo de disparidad densa a partir de un par de imágenes estéreo rectificadas.
- Conversión de disparidad a profundidad métrica mediante `disparity_to_depth(disp, focal_px, baseline)`, con resultado en las unidades de la línea base y valor 0 donde no hay correspondencia.
- Acepta cualquier resolución de entrada: las imágenes se reescalan internamente a 640×384 y la disparidad se devuelve en píxeles y tamaño de la fuente.
- Ejecución íntegra en NPU (RK3588 / RK3588S), con opción de usar uno o los tres núcleos NPU.
- Colorización de disparidad para inspección visual (`rcdl.depth_colorize`).
- Selección de backend de reescalado: CPU (por defecto, más preciso) o RGA (`backend="auto"`).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente de visión geométrica.

## Casos de uso

- Robótica móvil de bajo consumo: un robot con par estéreo calibrado sobre RK3588 puede obtener mapas de profundidad a ~200 ms por par (o ~98 ms con los tres núcleos NPU), suficiente para evitación de obstáculos en tiempo casi real sin GPU dedicada.
- Drones y vehículos no tripulados ligeros: la profundidad métrica real (f·B/d) permite planificación de trayectorias con distancias absolutas, algo que la profundidad monocular no ofrece sin calibración adicional.
- Inspección industrial y metrología de proximidad: con la cámara calibrada, el modelo mide desplazamientos sub-píxel (error de punto final de 1,655 px en Middlebury 2014) y sirve para verificar dimensiones o posiciones en cadena de montaje.
- Visión 3D en dispositivos de borde con restricciones térmicas y de potencia: el consumo del RK3588 con NPU es muy inferior al de una GPU, y el fichero de 24,4 MB cabe en almacenamiento flash reducido.
- Realidad aumentada y captura de escena: reconstrucción de profundidad por par estéreo en gafas o cámaras de acción basadas en Rockchip, con salida directamente consumible por pipelines de malla o nube de puntos.
- Investigación y prototipado en visión estéreo: al ser MIT y redistribuible comercialmente, sirve como bloque de referencia para comparar algoritmos de matching o para integrarse en sistemas empotrados de bajo coste.
- Automatización agrícola o logística: navegación de vehículos autónomos en invernadero o almacén con pares estéreo y profundidad calibrada, sin depender de servicios en la nube.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Error de punto final (Middlebury 2014, 8 escenas a 640 de ancho) | 1,655 px (idéntico al modelo en float) |
| Diferencia media frente al modelo float | 0,026 px |
| Tiempo de ejecución del modelo, RK3588S (1 núcleo NPU) | 207,59 ms |
| Par completo → disparidad, RK3588S (1 núcleo NPU) | 211,9 ms |
| Tiempo de ejecución del modelo, RK3588 (1 núcleo NPU) | 192,41 ms |
| Par completo → disparidad, RK3588 (1 núcleo NPU) | 196,6 ms |
| Par completo → disparidad, RK3588 (3 núcleos NPU) | 98 ms |
| Rango 1–99% de disparidad en el par de muestra de RCDL | 0,3–17,4 px |
| Desviación por reescalado CPU vs. float (par a doble tamaño) | 0,06 px (CPU) / 0,10 px (RGA) |

Las mediciones se tomaron con paquetes RCDL 0.3.0 sobre su runtime NPU propio, con un núcleo NPU y driver 0.9.8 (kernels BSP 6.1.118 y 6.1.141), gobernador de CPU en `performance`, y mediana sobre nueve ejecuciones. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K y similares no aplican a este tipo de modelo).

## Requisitos de hardware

- Hardware objetivo: Rockchip RK3588 o RK3588S con driver `rknpu` 0.9.8 sobre kernels BSP 6.1.118 o 6.1.141. El driver `rocket` de kernels mainline no está soportado.
- No requiere GPU dedicada; la inferencia ocurre en la NPU integrada del SoC.
- Memoria: el fichero de pesos pesa 24,4 MB en fp16; el consumo de RAM del runtime no se detalla en la información disponible.
- Despliegue: runtime de RCDL 0.3.1 o superior, instalable vía conda desde `https://mirrors.ruis.ai/conda` junto con conda-forge. No requiere `librknnrt` ni `rknn-toolkit2`.
- No es compatible con vLLM, llama.cpp, Ollama ni TGI: es un modelo de visión compilado para un runtime específico.
- Latencia: 196,6 ms por par en RK3588 con un núcleo NPU y 98 ms con los tres núcleos; 211,9 ms en RK3588S con un núcleo.
- El reescalado se ejecuta en CPU por defecto; puede delegarse en RGA con `stereo_matcher(backend="auto")`, a costa de una pequeña pérdida de precisión (0,10 px frente a 0,06 px).

## Comparativa con modelos similares

| Modelo | Tipo | Salida | Licencia | Hardware | Notas |
|---|---|---|---|---|---|
| rcdl-lite-any-stereo (este) | Estéreo, compilado `.rnpu` | Disparidad y profundidad métrica | MIT | NPU RK3588 / RK3588S | 24,4 MB, fp16, ~196 ms por par en RK3588 (1 núcleo) |
| LiteAnyStereoV2 (modelo base) | Estéreo, ONNX/PyTorch | Disparidad | MIT | GPU/CPU genérica | Referencia en float; este modelo reproduce su precisión (1,655 px) con 0,026 px de diferencia media |
| Modelos de profundidad monocular (p. ej. MiDaS, Depth Anything) | Monocular | Profundidad relativa (escala ambigua) | Varía | GPU/CPU/NPU | No requieren calibración estéreo, pero no dan profundidad métrica sin escala adicional |
| Stéreo matching clásico (SGBM de OpenCV) | Algorítmico | Disparidad | Apache-2.0 (OpenCV) | CPU | Sin entrenamiento; menor robustez en texturas repetitivas y regiones sin textura |

No se dispone de datos de benchmarks comparativos directos entre este modelo y las alternativas monocular o clásica en la información proporcionada.

## Limitaciones y advertencias

- Solo acepta pares rectificados y del mismo tamaño; `match_stereo` rechaza dos imágenes de dimensiones distintas. Es obligatorio rectificar con la calibración de la cámara antes de usar el modelo.
- El alcance de búsqueda es de 192 píxeles sobre la entrada de 640 de ancho: un objeto lo bastante cercano como para desplazarse más de ese límite no se puede emparejar.
- La profundidad depende de la focal en píxeles y la línea base reales de la cámara; usar valores de ejemplo produce distancias incorrectas. La salida de profundidad vale 0 donde no hay correspondencia.
- El reescalado en CPU desplaza la imagen aproximadamente un píxel de la fuente; RGA introduce un error algo mayor (0,10 px frente a 0,06 px en un par a doble tamaño). Para medición sub-píxel, preferir CPU.
- El fichero `.rnpu` requiere el stack NPU de RCDL y el driver `rknpu` del kernel BSP de Rockchip; no funciona con el driver `rocket` de mainline. El stack está marcado como experimental y el formato `.rnpu` puede cambiar.
- Verificado solo en dos placas y dos kernels (6.1.118 y 6.1.141); otros entornos no están garantizados.
- No se dispone de información sobre sesgos del modelo base ni sobre su comportamiento en escenas de baja textura, superficies reflectantes o iluminación adversa.
- Licencia MIT permite uso comercial y redistribución de estos pesos y del fichero compilado; la licencia de RCDL (Apache-2.0) es independiente y no se extiende a estos pesos.
- No es un modelo de lenguaje: no admite prompts, tool calling ni razonamiento textual.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ruisv/rcdl-lite-any-stereo
- Repositorio RCDL: https://github.com/ruisv/rcdl
- Documentación del stack NPU de RCDL: https://github.com/ruisv/rcdl/blob/main/docs/OPEN_NPU.md
- Documentación del stack NPU (chino): https://github.com/ruisv/rcdl/blob/main/docs/OPEN_NPU.zh.md
- Contrato de entrada de modelos RCDL: https://github.com/ruisv/rcdl/blob/main/docs/MODELS.md
- Zoo de modelos verificados y estado de licencias: https://github.com/ruisv/rcdl/tree/main/model_zoo
- Par de muestra rectificado: https://github.com/ruisv/rcdl/tree/main/data/stereo
- Modelo base: https://huggingface.co/tomtomtommi/LiteAnyStereoV2
- Repositorio upstream Lite Any Stereo: https://github.com/TomTomTommi/LiteAnyStereo
- Fichero de pesos: https://huggingface.co/ruisv/rcdl-lite-any-stereo/resolve/main/las2_s_640x384_fp16.rnpu
