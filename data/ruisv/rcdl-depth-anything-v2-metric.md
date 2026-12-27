# ruisv/rcdl-depth-anything-v2-metric

## Resumen
Este repositorio contiene dos builds compilados en formato `.rnpu` del modelo Depth Anything V2 Metric en su variante Small (encoder ViT-S) para la NPU del SoC Rockchip RK3588 y RK3588S. Lo publica el autor ruisv dentro del ecosistema RCDL, una biblioteca en C++17 y Python para visión y voz en placas Rockchip. El modelo resuelve la estimación de profundidad métrica (en metros) a partir de una única imagen RGB, diferenciando dos variantes según escena: interior (hasta 20 m, entrenada con Hypersim) y exterior (hasta 80 m, entrenada con Virtual KITTI). La relevancia ahora mismo reside en que permite desplegar profundidad métrica en hardware edge sin GPU, sin librknnrt ni rknn-toolkit2, únicamente con el driver rknpu que ya incluye la imagen de la placa. Los ficheros compilados ocupan 81,5 MB cada uno, en fp16, y aceptan entradas de 518×518 píxeles. Al estar construidos sobre los pesos Small (Apache-2.0), son redistribuibles comercialmente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ViT-S (Depth Anything V2 Metric, variante Small) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada fija de 518×518) |
| Tipos de cuantizacion | fp16 (compilado a `.rnpu`); el modelo admite entrada uint8 RGB 518×518 |
| Idiomas soportados | no disponible (modelo de visión, no de lenguaje) |
| Licencia | Apache-2.0 (código Depth-Anything-V2 y pesos Small metric) |
| Formato de pesos | `.rnpu` (formato propietario de RCDL); no hay build `.rknn` |

## Arquitectura y entrenamiento
Se trata de la variante metric de Depth Anything V2 con encoder ViT-Small. El modelo toma una imagen RGB uint8 de 518×518 y produce un mapa de profundidad de forma `[1, 1, 518, 518]` expresado en metros. La normalización ImageNet (media y desviación estándar) va integrada en el propio modelo, de modo que la NPU recibe bytes crudos. Existen dos builds: `indoor`, entrenada con Hypersim y limitada a 20 m de rango, y `outdoor`, entrenada con Virtual KITTI y con rango hasta 80 m. La compilación desde ONNX a `.rnpu` la realiza el compilador propio de RCDL, y la ejecución usa el runtime de RCDL que interactúa directamente con el kernel driver `rknpu` de Rockchip.

No hay información disponible sobre el número de tokens o iteraciones de entrenamiento, la composición completa del dataset ni si se aplicó RLHF o DPO. La información publicada indica únicamente las fuentes de datos de las dos variantes (Hypersim y Virtual KITTI). Tampoco se documentan innovaciones adicionales más allá de la integración de la normalización dentro del grafo y la compilación directa a NPU sin dependencia de rknn-toolkit2.

## Capacidades
- Estimación de profundidad métrica en metros a partir de una única imagen RGB.
- Dos variantes especializadas por escena: interior (0–20 m) y exterior (0–80 m).
- Entrada fija de 518×518 píxeles en uint8; salida `[1, 1, 518, 518]` en metros.
- Salida escalable al tamaño original de la imagen mediante `depth_estimator(normalize=False)` y `rcdl.estimate_depth`, manteniendo las unidades en metros.
- Visualización opcional mediante recoloreado (`rcdl.depth_colorize`).
- Ejecución sobre NPU de RK3588 / RK3588S (y RK3576 desde RCDL 0.12.0) sin necessidade de librknnrt.
- No soporta tool calling, agentes ni capacidades de lenguaje: es un modelo puramente visual.

## Casos de uso
- Navegación de robots móviles en interiores: la variante `indoor` (hasta 20 m) permite obtener distancia absoluta a obstáculos en pasillos y habitaciones sin LiDAR, usando la NPU de la placa para mantener el consumo y la latencia acotados.
- Detección de obstáculos en vehículos o drones en exteriores: la variante `outdoor` (hasta 80 m) proporciona un mapa métrico adecuado para planificación de trayectorias a media distancia sobre un RK3588 embarcado.
- Monitorización de aforo y distancias interpersonales: al devolver metros por píxel, permite medir la distancia real entre personas detectadas en una imagen fija o en vídeo de baja cadencia, útil en aplicaciones de seguridad en edge.
- Control de accesos y presencia con cámara única: combinado con un detector de personas, el modelo permite estimar a qué distancia está el sujeto antes de activar actuadores, sin necesidad de cámara estéreo calibrada.
- Realidad aumentada y superposición de objetos en dispositivos empotrados: la profundidad en metros facilita la inclusión correcta de elementos virtuales en la escena con un único sensor RGB y cómputo local en NPU.
- Automoción y logística en interiores: estimación de distancia a estanterías, palets o vehículos en almacenes mediante cámaras IP conectadas a placas RK3588, aprovechando que la licencia Apache-2.0 permite redistribución comercial.
- Análisis de escenas de vídeo en placas con presupuesto térmico limitado: el modelo corre en fp16 en NPU con ~570 ms por imagen, suficiente para aplicaciones de baja frecuencia (1–2 fps) sin calentar la CPU.

## Benchmarks y rendimiento
La información proporcionada incluye métricas de fidelidad frente al ONNX en coma flotante y medidas de latencia en placa:

| Metrica | Valor |
|---|---|
| Similitud coseno vs ONNX float (outdoor, `bus.jpg`) | 0,999999 |
| Diferencia relativa mediana vs ONNX float | ~0,1 % |
| Tiempo de ejecución del modelo (RK3588S) | 574,69 ms |
| Tiempo de ejecución del modelo (RK3588) | 565,32 ms |
| Foto a mapa de profundidad (RK3588S) | 579,5 ms |
| Foto a mapa de profundidad (RK3588) | 570,0 ms |

Las medidas se obtuvieron con RCDL 0.3.0, un núcleo NPU, driver rknpu 0.9.8 (kernels BSP 6.1.118 y 6.1.141) y governor CPU en `performance`, con mediana de nueve ejecuciones. En el ejemplo `bus.jpg`, el rango de profundidad del mapa es de 4,2 a 38,1 m, con la persona más cercana a 9,6 m y el autobús a 12,5 m. No se han publicado resultados de benchmarks académicos (AbsRel, RMSE, δ1) en la información disponible.

## Requisitos de hardware
- Hardware objetivo: NPU de Rockchip RK3588 o RK3588S; soporte experimental en RK3576 desde RCDL 0.12.0.
- No requiere GPU dedicada: la inferencia se hace íntegramente en la NPU integrada en el SoC.
- Memoria: los ficheros pesan 81,5 MB cada uno en fp16, por lo que el modelo cabe holgadamente en memoria del sistema; no se publica una cifra explícita de VRAM/RAM de inferencia.
- Drivers: kernel con driver rknpu 0.9.8 (BSP 6.1.118 y 6.1.141 verificados). El driver `rocket` de kernels mainline no está soportado.
- Despliegue: runtime y compilador propios de RCDL (no se usa vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato). Instalación vía conda desde el canal de RCDL (`linux-aarch64`).
- Latencia medida: ~570 ms por imagen de 518×518 en fp16 con un núcleo NPU, mediana de nueve ejecuciones; prácticamente todo el tiempo corresponde al modelo ViT-S.
- No se ha publicado throughput para procesamiento por lotes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Formato | Licencia | Ejecución |
|---|---|---|---|---|---|
| Depth Anything V2 Metric Small (este build) | no disponible (ViT-S) | 518×518 | `.rnpu` | Apache-2.0 | NPU RK3588 / RK3588S |
| Depth Anything V2 Metric Base / Large | no disponible | 518×518 | no disponible | no comercial (según model card) | no disponible |
| Depth Anything V2 Small (depth-anything relativo) | no disponible | 518×518 | `.rnpu` (RCDL) | no disponible en la información | NPU RK3588 (RCDL) |
| RCDL Lite Any Stereo | no disponible | par estéreo rectificado | `.rnpu` (RCDL) | no disponible en la información | NPU RK3588 (RCDL) |

La diferencia fundamental entre este modelo y la variante relativa de Depth Anything V2 Small es que el primero devuelve metros (profundidad métrica) y el segundo devuelve profundidad inversa relativa. Respecto a Lite Any Stereo, este último obtiene escala a partir de geometría estéreo calibrada, mientras que el modelo de este repositorio aprende la escala a partir de los datos. Los modelos Base y Large metric no están aquí porque sus pesos son no comerciales.

## Limitaciones y advertencias
- La escala métrica en mono es aprendida, no geométrica: la precisión real depende del dominio de entrenamiento (Hypersim para interior, Virtual KITTI para exterior) y se degrada fuera de esos dominios.
- Las métricas de precisión publicadas corresponden únicamente al build `outdoor` sobre `bus.jpg`; el build `indoor` no tiene referencia float en el repositorio.
- La variante `outdoor` está limitada a 80 m y la `indoor` a 20 m; usar la equivocada para el tipo de escena produce errores sistemáticos de escala.
- Requiere el stack NPU de RCDL; no hay build `.rknn` oficial. El formato `.rnpu` está marcado como experimental y puede cambiar.
- El driver `rocket` de kernels mainline no está soportado; depende del driver rknpu del kernel BSP de Rockchip.
- La información no documenta sesgos conocidos ni riesgos de alucinación concretos (al ser un modelo de visión pura, el riesgo se traduce en mapas de profundidad erróneos en escenas no cubiertas por el dataset).
- La licencia Apache-2.0 cubre los pesos Small y el código de Depth Anyting V2; los pesos Base y Large son no comerciales y no deben mezclarse si se busca redistribución comercial.
- Al ejecutarse en NPU con latencia de ~570 ms, no es adecuado para aplicaciones que requieran más de 1–2 fps.
- El modelo no admite tool calling, agentes ni capacidades de lenguaje; cualquier integración debe combinarlo con detectores o clasificadores externos.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/ruisv/rcdl-depth-anything-v2-metric
- Repositorio GitHub de RCDL: https://github.com/ruisv/rcdl
- Documentación de la pila NPU abierta: https://github.com/ruisv/rcdl/blob/main/docs/OPEN_NPU.md
- Contrato de entrada de modelos: https://github.com/ruisv/rcdl/blob/main/docs/MODELS.md
- Zoo de modelos verificados: https://github.com/ruisv/rcdl/tree/main/model_zoo
- Imágenes de ejemplo (`bus.jpg`): https://github.com/ruisv/rcdl/tree/main/data/images
- Repositorio upstream Depth Anything V2 (metric): https://github.com/DepthAnything/Depth-Anything-V2/tree/main/metric_depth
- Build relativa de Depth Anything V2 Small para RCDL: https://huggingface.co/ruisv/rcdl-depth-anything-v2-small
- Build Lite Any Stereo: https://huggingface.co/ruisv/rcdl-lite-any-stereo
