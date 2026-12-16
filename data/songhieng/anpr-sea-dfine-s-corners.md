# songhieng/anpr-sea-dfine-s-corners

## Resumen

D-FINE-S + 4 plate corners es un modelo de deteccion de matrículas (ANPR) con estimacion de los cuatro vértices de la placa, desarrollado por el usuario songhieng. Se basa en la arquitectura D-FINE (variante "s", la más pequena de la familia) adaptada para producir simultaneamente cajas delimitadoras y keypoints de las cuatro esquinas de cada matrícula (TL, TR, BR, BL). El modelo se ha entrenado sobre un subconjunto de 10.432 imagenes del dataset `songhieng/anpr-sea-license-plates`, que cubre Camboya, Tailandia y Vietnam, ademas de CCPD, Open Images y ejemplos negativos.

El modelo resuelve un problema concreto del pipeline ANPR: la deteccion de la placa no basta cuando la imagen presenta inclinacion o perspectiva, porque el recorte rectangular introduce distorsion antes del OCR. Al predecir las cuatro esquinas se puede aplicar una rectificacion por homografia que mejora la legibilidad de la matrícula. Es relevante como prueba de concepto reproducible (codigo ONNX y PyTorch incluidos) para despliegues regionales en el sudeste asiatico, aunque el propio autor advierte de que no esta listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | D-FINE-S (detector basado en transformer, family D-FINE) con cabeza de keypoints de 4 esquinas |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | no disponible; exportacion ONNX opset 17 disponible |
| Idiomas soportados | no aplica (vision); regiones: Camboya, Tailandia, Vietnam |
| Licencia | Apache 2.0 (codigo y pesos), con caveat sobre licencias de los datasets fuente |
| Formato de pesos | PyTorch (`best_ema.pth`, `last.pth`) y ONNX (opset 17, entrada `images` [1,3,640,640] RGB 0-1) |

## Arquitectura y entrenamiento

El modelo parte de pesos preentrenados en COCO y utiliza la arquitectura D-FINE en su variante "s". La cabeza de deteccion se ha extendido para predecir, ademas de las cajas (salida `boxes` [1,300,4] en formato cxcywh normalizado), cuatro keypoints por instancia (`kpts` [1,300,4,2] en orden TL, TR, BR, BL normalizados). La salida de clasificacion es `logits` [1,300,1]. El autor indica que se necesita el codigo fuente del repositorio de entrenamiento y D-FINE en el commit `956d1709` para reproducir la carga de pesos.

El entrenamiento se realizo durante aproximadamente 1,5-2 horas sobre 10.432 imagenes, con 8 epocas (mejor `best_ema` en la epoca 7, con AP50 de validacion 0,963). La supervision de esquinas cubre 2.224 placas con esquinas anotadas manualmente o procedentes de poligonos del dataset; no se usaron etiquetas generadas con SAM. El dataset mezcla fuentes con licencias heterogeneas (CCPD es solo para investigacion), lo que el autor senala explicitamente como advertencia antes de cualquier uso comercial.

## Capacidades

- Deteccion de placas de matrícula con caja delimitadora y puntuacion de confianza.
- Estimacion de los cuatro vertices (esquinas) de cada placa, en orden TL, TR, BR, BL, lo que permite rectificacion por homografia.
- Deteccion multi-placa en una misma imagen (recall de 0,927 en imagenes con varias placas).
- Funcionamiento en escenarios de trafico del sudeste asiatico: coches, motocicletas y tuk-tuks.
- Robustez simulada frente a noche, deslumbramiento, niebla, compresion JPEG agresiva, baja resolucion, lejania, rotacion e inclinacion de camara.
- Exportacion a ONNX opset 17 verificada frente a PyTorch (diferencia absoluta maxima <= 1,5e-4).
- No dispone de capacidades de texto, razonamiento, tool calling ni agentes: es exclusivamente un modelo de vision para deteccion.

## Casos de uso

- **Trazabilidad de trafico en Camboya, Tailandia y Vietnam**: el modelo detecta la placa y sus cuatro esquinas en imagenes de camaras de carretera, permitiendo rectificar el recorte antes de pasarlo a un motor OCR. Su AP50 regional (0,976-0,986) lo hace adecuado para pilotos en esos paises.
- **Control de accesos en parkings y peajes**: con imagenes de 640x640 y deteccion en tiempo casi real, se puede integrar en un pipeline que identifique la placa y su geometria para abrir la barrera o registrar la entrada.
- **Analisis forense de imagenes de CCTV**: el modelo mantiene un recall de 0,895 en condiciones nocturnas tipo CCTV, lo que permite procesar grabaciones de baja calidad para localizar y rectificar matrículas.
- **Rectificacion previa a OCR en pipelines ANPR**: al predecir las esquinas, se puede aplicar una homografia que endereza la placa antes de la lectura, reduciendo errores en placas inclinadas o con perspectiva (condicion `tilt_perspective` con recall 0,986).
- **Deteccion de motocicletas y tuk-tuks**: a diferencia de muchos modelos entrenados solo con coches, este cubre motocicletas (recall 0,956) y tuk-tuks (1,0), relevante en el sudeste asiatico.
- **Filtrado de imagenes sin placa en grandes volumenes**: con umbral 0,7 la tasa de falsos positivos en imagenes negativas baja a 0,095, util para descartar rapidamente imagenes de camaras sin trafico relevante.
- **Prototipado de sistemas de multas o peajes automaticos**: el formato ONNX y la licencia Apache 2.0 permiten integrarlo en prototipos sobre CPU o GPU sin depender de frameworks propietarios.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card:

| Metrica | Valor |
|---|---|
| Test AP / AP50 | 0,713 / 0,950 |
| AR@100 | 0,819 |
| AP50 Camboya / Tailandia / Vietnam | 0,976 / 0,986 / 0,984 |
| AP50 internacional | 0,817 |
| Tasa de falsos positivos en imagenes negativas | 0,180 |
| Error mediano / p95 de esquinas | 2,6% / 7,0% |
| Placas con error de esquina <= 5% | 87,6% |
| Epocas | 8 (mejor EMA en epoca 7, val AP50 0,963) |

Prueba de estres con degradaciones simuladas (620 imagenes de Camboya, 647 placas, confianza >= 0,5):

| Condicion | Recall | Deriva de esquina mediana / <=5% |
|---|---|---|
| clean | 0,994 | no aplica |
| night | 0,985 | 0,02 / 0,929 |
| night_cctv | 0,895 | 0,038 / 0,696 |
| motion_blur | 0,872 | 0,069 / 0,282 |
| defocus | 0,539 | 0,077 / 0,226 |
| low_res | 0,963 | 0,03 / 0,838 |
| far_35pct | 0,951 | 0,045 / 0,561 |
| jpeg_q8 | 0,955 | 0,024 / 0,871 |
| rain | 0,957 | 0,027 / 0,84 |
| fog | 0,995 | 0,01 / 0,975 |
| glare | 0,91 | 0,022 / 0,791 |
| tilt_perspective | 0,986 | 0,027 / 0,857 |
| rotate_10_20 | 0,952 | 0,044 / 0,619 |
| occlude_35pct | 0,839 | 0,341 / 0,002 |

Recall por segmento en imagenes limpias: multi-placa 0,927 (41 placas), placa >= 40 px a 640 0,998 (622), placa unica 0,998 (606), placa pequena < 40 px 0,88 (25), split `regional_eval` 0,998 (562), split `test` 0,965 (85), coche 0,972 (36), motocicleta 0,956 (45), tuk-tuk 1,0 (4).

Tasa de imagenes sin placa con falsa deteccion: 0,156 con umbral 0,5 y 0,095 con umbral 0,7.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El modelo es D-FINE-S con entrada 640x640 y salida fija de 300 instancias, por lo que el consumo esperado es bajo (orden de 1-2 GB en FP32 y menos en FP16), pero no hay cifra publicada.
- GPU recomendadas: no disponible. El autor no publica latencias ni recomienda GPU concretas; indica que la latencia medida no era fiable por medirse en un host cargado.
- Cabe en GPU de consumo: no disponible confirmado; por el tamano del repo (0,3 GB) y la arquitectura D-FINE-S es plausible en RTX 3060/4060 o superiores, pero no hay dato verificado.
- Opciones de despliegue: ONNX Runtime (exportacion opset 17 verificada), PyTorch con el codigo fuente del repositorio de entrenamiento y D-FINE en el commit `956d1709`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un detector de vision).
- Latencia y throughput: no disponibles; el autor omite explicitamente la latencia por no ser fiable.

## Comparativa con modelos similares

El autor publica una comparativa con otros dos modelos de la misma ejecucion (D-FINE-N y otro no nombrado en la informacion disponible), pero no se incluyen sus metricas detalladas en el extracto. Comparativa generica:

| Modelo | Tipo | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| D-FINE-S + corners (este) | Detector + keypoints | 640x640 | AP50 0,950; AP 0,713; AR@100 0,819 | Apache 2.0 (con caveat de datasets) | Hugging Face |
| D-FINE-N + corners | Detector + keypoints | 640x640 | Ligeramente mejor en defocus, rotacion y placa bloqueada; resto inferior | Apache 2.0 | Hugging Face (misma ejecucion) |
| Tercer modelo de la comparativa | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de comparacion con otros modelos ANPR publicos (por ejemplo, detectores YOLO especificos de matrículas) en la informacion proporcionada.

## Limitaciones y advertencias

- El autor declara explicitamente que es una prueba de concepto, no lista para produccion.
- Desenfoque fuerte (defocus) es la condicion mas debil: recall 0,539, con deriva de esquina mediana de 0,077.
- Lluvia y desenfoque pueden provocar placas no detectadas; en fotogramas oscuros tipo CCTV aparecen falsos positivos (el ejemplo documentado es el logo del coche con confianza 0,65).
- Con placas parcialmente bloqueadas (35% de oclusion) las esquinas se ajustan solo a la parte visible, con deriva mediana de 0,341.
- Tasa de falsos positivos en imagenes negativas de 0,180 con umbral 0,5; baja a 0,095 con umbral 0,7.
- Las condiciones de estres son degradaciones simuladas, no grabaciones reales de noche o lluvia.
- No hay verdad de referencia de esquinas para Camboya: la deriva de esquina mide estabilidad, no precision absoluta.
- El entrenamiento usa fuentes con licencias propias (CCPD es solo para investigacion); el autor advierte de revisar la licencia del dataset antes de cualquier uso comercial.
- Cobertura regional limitada a Camboya, Tailandia y Vietnam; el rendimiento en placas internacionales baja a AP50 0,817.
- No se publican latencias fiables ni requisitos de hardware verificados.
- El modelo requiere codigo fuente externo (repositorio de entrenamiento y D-FINE en commit concreto) para cargar los pesos PyTorch; el ONNX es la via mas portable.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/songhieng/anpr-sea-dfine-s-corners
- Dataset de entrenamiento: https://huggingface.co/datasets/songhieng/anpr-sea-license-plates
- Demo Space (Camboya): https://huggingface.co/spaces/songhieng/anpr-cambodia-demo
- Demo Space, seccion de casos dificiles: https://huggingface.co/spaces/songhieng/anpr-cambodia-demo#hard
- Fotos de demostracion (Cambodia License Plate Detection, Roboflow Universe, CC BY 4.0): https://universe.roboflow.com/cambodia-license-plate-detection/license-plate-detection-5wzg1
- Repositorio de entrenamiento y D-FINE (commit `956d1709`): no disponible como URL en la informacion proporcionada.
