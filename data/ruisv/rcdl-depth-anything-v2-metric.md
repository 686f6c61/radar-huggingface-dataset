# ruisv/rcdl-depth-anything-v2-metric

## Resumen

El modelo `ruisv/rcdl-depth-anything-v2-metric` es una compilación de los pesos métricos de Depth-Anything-V2, en su variante Small (encoder ViT-S), empaquetados en formato `.rnpu` para la NPU del SoC Rockchip RK3588 / RK3588S. Lo publica el autor ruisv dentro del ecosistema RCDL, una biblioteca en C++17 y Python para visión y voz en placas Rockchip. El modelo resuelve estimación de profundidad métrica (en metros) a partir de una única imagen RGB, con dos variantes: una para interiores (entrenada sobre Hypersim, hasta 20 m) y otra para exteriores (entrenada sobre Virtual KITTI, hasta 80 m).

La relevancia de esta ficha es práctica: se trata de un artefacto listo para ejecutar en hardware de borde, sin necesidad de librknnrt ni rknn-toolkit2, ya que la pila de RCDL compila desde ONNX y ejecuta directamente sobre el driver rknpu del kernel. Cada archivo ocupa 81,5 MB en fp16 y procesa entradas de 518×518 píxeles uint8, devolviendo un mapa de profundidad `[1, 1, 518, 518]` en metros. La licencia Apache-2.0 de los pesos Small permite redistribución, incluido uso comercial, a diferencia de las variantes Base y Large, que son no comerciales y no se incluyen.

El modelo está pensado para despliegues embebidos en robótica, visión industrial o vehículos no tripulados ligeros donde se necesita una estimación absoluta de distancia con latencias por debajo del segundo en una NPU de bajo consumo. No es un modelo de lenguaje: no genera texto ni soporta tool calling. Su ámbito es exclusivamente la estimación de profundidad densa.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer ViT-S (encoder) con cabecera de profundidad métrica; Depth-Anything-V2 Metric Small |
| Parámetros totales | no disponible (ViT-S, del orden de decenas de millones; no se especifica en la model card) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; entrada fija de 518×518 píxeles RGB |
| Tipos de cuantización | fp16 (compilado para NPU RK3588) |
| Idiomas soportados | no aplica (modelo de visión) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.rnpu` (formato propietario de RCDL para NPU Rockchip); no hay `.rknn` ni safetensors/GGUF |
| Tamaño de archivo | 81,5 MB por variante (indoor y outdoor) |
| Resolución de entrada | 518×518 uint8 RGB |
| Resolución de salida | `[1, 1, 518, 518]` float, profundidad en metros |
| Rango de profundidad | indoor hasta 20 m; outdoor hasta 80 m |
| Normalización | media y std de ImageNet embebidas en el modelo |
| Hardware objetivo | Rockchip RK3588 / RK3588S (NPU) |
| Driver requerido | rknpu 0.9.8 (kernels BSP 6.1.118 y 6.1.141) |
| Librería | RCDL 0.3.1 o superior |

## Arquitectura y entrenamiento

El modelo subyacente es Depth-Anything-V2 en su variante métrica Small. El encoder es un Vision Transformer Small (ViT-S), que produce características densas que una cabecera de profundidad transforma en un mapa métrico. La particularidad de la versión métrica frente a la relativa es que la salida está calibrada en metros absolutos, no en profundidad inversa relativa. Los pesos se entrenaron sobre Hypersim (interiores, hasta 20 m) y Virtual KITTI (exteriores, hasta 80 m), según indica la model card al referenciar el repositorio upstream de Depth-Anything-V2.

La innovación técnica relevante aquí no está en el entrenamiento, sino en el empaquetado. RCDL compila el grafo ONNX a su propio formato `.rnpu` y lo ejecuta sobre el driver rknpu del kernel, sin depender de librknnrt ni de rknn-toolkit2. La normalización de ImageNet (media y std) está embebida en el modelo, de modo que la NPU acepta bytes crudos. El autor reporta que la build outdoor, comparada con el ONNX float sobre la misma entrada 518×518, alcanza un coseno de 0,999999 y una diferencia relativa mediana de aproximadamente el 0,1 %, lo que indica una fidelidad numérica muy alta respecto al modelo original en fp32.

No se detalla en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset más allá de Hypersim y Virtual KITTI, ni si hubo etapas de RLHF o DPO (poco habituales en modelos de profundidad). Tampoco se especifica el número exacto de parámetros del ViT-S.

## Capacidades

- Estimación de profundidad métrica densa a partir de una única imagen RGB, con salida en metros.
- Dos modos de escena: interior (hasta 20 m) y exterior (hasta 80 m), seleccionables cambiando el archivo del modelo.
- Salida a la resolución de la imagen de origen cuando se usa `normalize=False`, conservando los metros.
- Modo de visualización con `normalize=True`, que reescala el mapa para representación y pierde la escala métrica.
- Procesamiento en NPU con precisión fp16, sin necesidad de GPU dedicada.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni generación de texto.
- No tiene capacidades multilingües ni de audio; es exclusivamente visual.
- No dispone de modo "thinking" ni etiquetas think; no es un modelo generativo de lenguaje.

## Casos de uso

- Robótica móvil de interior: el modelo indoor (hasta 20 m) permite a un robot estimar distancias a obstáculos y paredes en tiempo real sobre la NPU del RK3588, con latencias de unos 570 ms por fotograma, suficiente para navegación a baja velocidad sin depender de un sensor LiDAR.
- Vehículos autónomos ligeros o AGV en exterior: la variante outdoor (hasta 80 m) estima la distancia a peatones, vehículos y mobiliario urbano; en la imagen de ejemplo `bus.jpg`, el peatón más cercano se lee a 9,6 m y el autobús a 12,5 m, lo que da una idea de la escala útil para planificación de trayectorias.
- Detección de obstáculos en drones o robots de reparto: al ejecutarse en una NPU de bajo consumo, el modelo cabe en plataformas con presupuesto energético reducido y permite generar mapas de profundidad a bordo sin enviar vídeo a la nube.
- Realidad aumentada y medición de distancias: con `normalize=False` se obtienen metros reales, lo que permite superponer mediciones o anclajes virtuales en aplicaciones de inspección técnica o arquitectura.
- Control de calidad industrial: estimación de la distancia de piezas o personas a la cámara en cadenas de montaje, usando la salida métrica para verificar posiciones dentro de tolerancias.
- Segmentación y recorte asistido por profundidad: el mapa métrico sirve como señal auxiliar para separar primer plano y fondo en pipelines de visión clásica (OpenCV) sobre la propia placa.
- Prototipado en borde con RCDL: al integrarse en la biblioteca RCDL, se puede combinar con otros modelos del zoo (detección, estéreo) en el mismo runtime y sobre el mismo driver, simplificando el despliegue en producción.

## Benchmarks y rendimiento

La model card reporta mediciones de latencia y fidelidad numérica, no benchmarks estándar de profundidad (como AbsRel o RMSE sobre datasets públicos). Se presentan los datos disponibles:

| Métrica | Valor |
|---|---|
| Coseno vs ONNX float (outdoor, `bus.jpg`) | 0,999999 |
| Diferencia relativa mediana vs ONNX float | ~0,1 % |
| Latencia modelo (RK3588S) | 574,69 ms |
| Latencia modelo (RK3588) | 565,32 ms |
| Foto a mapa de profundidad (RK3588S) | 579,5 ms |
| Foto a mapa de profundidad (RK3588) | 570,0 ms |
| Rango de profundidad medido en `bus.jpg` | 4,2 a 38,1 m |
| Peatón más cercano en `bus.jpg` | 9,6 m |
| Autobús en `bus.jpg` | 12,5 m |

Las latencias son medianas de nueve ejecuciones, con un núcleo NPU, driver 0.9.8, kernels BSP 6.1.118 y 6.1.141, y gobernador de CPU en `performance`. No se han publicado resultados de benchmarks estándar (AbsRel, RMSE, δ1) en la información disponible.

## Requisitos de hardware

- Hardware objetivo: SoC Rockchip RK3588 o RK3588S con NPU integrada; no se ejecuta en GPU convencional ni en CPU x86 con este formato.
- VRAM: no aplica; el modelo usa la NPU y memoria del sistema. Cada archivo pesa 81,5 MB en fp16.
- GPU recomendadas: no aplica; el despliegue es sobre NPU Rockchip. Para inferencia en GPU habría que usar los pesos originales de Depth-Anything-V2 en otro formato (no incluidos aquí).
- ¿Cabe en GPU de consumo? No en este formato; requiere la NPU del RK3588. Los pesos originales Small sí caben en GPUs de consumo, pero no se distribuyen en este repositorio.
- Opciones de despliegue: RCDL 0.3.1 o superior, instalable vía conda desde `https://mirrors.ruis.ai/conda` y conda-forge. No compatible con vLLM, llama.cpp, Ollama ni TGI (no es un modelo de lenguaje).
- Driver: rknpu 0.9.8 sobre kernels BSP 6.1.118 o 6.1.141. El driver `rocket` de kernels mainline no está soportado.
- Latencia y throughput: aproximadamente 570 ms por fotograma a 518×518 en un núcleo NPU, lo que equivale a menos de 2 fotogramas por segundo en configuración de un solo núcleo. No se reportan cifras con varios núcleos NPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto/entrada | Salida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rcdl-depth-anything-v2-metric (este) | ViT-S (no especificado) | 518×518 RGB | Profundidad métrica en metros (20 m indoor / 80 m outdoor) | Apache-2.0 | `.rnpu` para RK3588 |
| rcdl-depth-anything-v2-small | ViT-S | 518×518 RGB | Profundidad inversa relativa | Apache-2.0 (según model card del autor) | `.rnpu` para RK3588 |
| rcdl-lite-any-stereo | no disponible | par estéreo calibrado | Profundidad métrica por geometría (focal y baseline) | no disponible | `.rnpu` para RK3588 |
| Depth-Anything-V2 Metric Base/Large (upstream) | ViT-B / ViT-L | 518×518 RGB | Profundidad métrica | No comercial | Pesos originales, no en este repo |

La comparativa se limita al ecosistema RCDL y a las variantes upstream citadas en la model card. No se dispone de datos de benchmarks comunes que permitan comparar numéricamente con otros estimadores de profundidad métrica (por ejemplo, ZoeDepth o Metric3D), por lo que no se incluyen cifras comparativas.

## Limitaciones y advertencias

- La escala métrica es aprendida, no geométrica: con una sola cámara, los metros dependen de lo que la red aprendió y no de la geometría del sensor. Para profundidad métrica fiable por geometría se recomienda un par estéreo calibrado (build Lite Any Stereo).
- Hay que elegir el modelo según la escena: el indoor llega a 20 m y el outdoor a 80 m; usar el equivocado degrada la escala.
- Las cifras de precisión reportadas corresponden solo a la build outdoor sobre `bus.jpg`; la build indoor tiene la misma interfaz pero no cuenta con referencia float en el repositorio.
- El stack NPU de RCDL está marcado como experimental y el formato `.rnpu` puede cambiar, lo que supone un riesgo para producción a largo plazo.
- Solo funciona con el driver rknpu 0.9.8 de kernels BSP; el driver `rocket` de mainline no está soportado, lo que limita la portabilidad a otras distribuciones o kernels.
- Verificado únicamente en dos placas y dos kernels (6.1.118 y 6.1.141); no hay garantía en otras configuraciones.
- La licencia Apache-2.0 cubre los pesos Small y el código de Depth-Anything-V2; las variantes Base y Large son no comerciales y no se incluyen, por lo que no se pueden redistribuir con fines comerciales.
- Riesgo de alucinación en el sentido de profundidades plausibles pero incorrectas en escenas fuera de la distribución de entrenamiento (Hypersim y Virtual KITTI), especialmente con iluminación, clima o geometrías no vistas.
- No es un modelo de lenguaje: no genera texto, no soporta agentes ni tool calling, y no tiene capacidades multilingües ni de audio.
- El rendimiento es de menos de 2 fps en un núcleo NPU; para aplicaciones de tiempo real estricto habría que evaluar el uso de varios núcleos o reducir la resolución (no documentado).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ruisv/rcdl-depth-anything-v2-metric
- Repositorio RCDL: https://github.com/ruisv/rcdl
- Documentación de la pila NPU abierta: https://github.com/ruisv/rcdl/blob/main/docs/OPEN_NPU.md
- Contrato de entrada de modelos: https://github.com/ruisv/rcdl/blob/main/docs/MODELS.md
- Zoo de modelos verificados y licencias: https://github.com/ruisv/rcdl/tree/main/model_zoo
- Imágenes de ejemplo (`bus.jpg`): https://github.com/ruisv/rcdl/tree/main/data/images
- Depth-Anything-V2 upstream (metric depth): https://github.com/DepthAnything/Depth-Anything-V2/tree/main/metric_depth
- Build de profundidad relativa Small: https://huggingface.co/ruisv/rcdl-depth-anything-v2-small
- Build estéreo Lite Any Stereo: https://huggingface.co/ruisv/rcdl-lite-any-stereo
