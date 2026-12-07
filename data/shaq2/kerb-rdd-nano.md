# Shaq2/kerb-rdd-nano

## Resumen

Kerb RDD Nano es un detector de objetos especializado en daños en la calzada, desarrollado por el usuario Shaq2 como parte del sistema Kerb de inspección vial con preservación de privacidad. Se trata de un ajuste fino de RF-DETR Nano (Roboflow, Apache-2.0) sobre RDD2022, el conjunto de datos multi-país de daños en carretera publicado por Arya et al. en IEEE Big Data 2022. El modelo se distribuye exclusivamente en formato ExecuTorch (`.pte`) con delegación XNNPACK, pensado para inferencia en dispositivo mediante `react-native-executorch`.

El problema que resuelve es la detección de daños estructurales en el asfalto (grietas longitudinales, transversales, de cocodrilo, baches, desgaste de líneas y marcas viales, tapas de registro y reparaciones) directamente en el teléfono, de modo que solo los recortes de las regiones dañadas abandonan el dispositivo. Es relevante para despliegues de inspección vial a escala en los que el coste de subir fotogramas completos a la nube o los requisitos de privacidad hacen inviable un pipeline centralizado.

El modelo ocupa 0,5 GB de repositorio y exporta dos artefactos: uno canónico de 112 MB con contrato envuelto de tres salidas y otro crudo de 108 MB con la salida original de RF-DETR. No se publican parámetros totales ni longitud de contexto, ya que no es un modelo de lenguaje sino un detector de objetos con entrada fija de 512×512 píxeles.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RF-DETR Nano (transformer detector, ajuste fino) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada fija de imagen 1×3×512×512) |
| Tipos de cuantizacion | no disponible (exportación XNNPACK, sin cuantización declarada) |
| Idiomas soportados | no disponible (modelo de visión, sin procesamiento de lenguaje) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | ExecuTorch `.pte` (XNNPACK); dos variantes: envuelta y cruda |
| Tarea | Detección de objetos (9 clases de daño vial) |
| Entrada | Tensor f32 `[1, 3, 512, 512]` con normalización ImageNet |
| Salidas (envuelta) | `boxes[N,4]` xyxy normalizado, `scores[N]`, `classes[N]` f32 0-indexado |
| Salidas (cruda) | `dets[1,300,4]` cxcywh, `labels[1,300,10]` logits |
| Tamaño de artefactos | 112 MB (envuelta), 108 MB (cruda) |
| Runtime verificado | ExecuTorch portable + XNNPACK |

## Arquitectura y entrenamiento

El modelo parte de RF-DETR Nano, un detector basado en transformer con decodificador DETR que produce un conjunto fijo de 300 consultas de detección. El ajuste fino se realizó sobre la partición de entrenamiento etiquetada de Japón del conjunto RDD2022, que cubre nueve clases de daño vial. La exportación se hizo a ExecuTorch con delegación XNNPACK, generando dos artefactos: uno con el contrato envuelto que espera `react-native-executorch` (tres salidas: cajas, puntuaciones y clases) y otro con la salida cruda del exportador RF-DETR (cajas cxcywh y logits de 10 dimensiones para 300 consultas).

No se documentan en la información disponible el número de tokens de entrenamiento (no aplica), la composición exacta del dataset más allá de la partición japonesa, ni si hubo etapas de RLHF o DPO (no aplica a un detector). La innovación técnica destacable es el contrato de exportación envuelto que abstrae las consultas DETR en un esquema de detecciones limpias, verificado end-to-end con un script de humo (`scripts/pte_smoke.py`) sobre el runtime portable de ExecuTorch. El modelo reporta mAP50:95 de 0,3711 sobre la partición de validación japonesa (mejor EMA).

## Capacidades

- Detección de objetos en imágenes de calzada con 9 clases: grieta de bloque, grieta longitudinal D00, grieta transversal D10, grieta de cocodrilo D20, bache D40, desenfoque de paso de cebra D43, desenfoque de línea blanca D44, tapa de registro D50 y reparación.
- Inferencia en dispositivo mediante ExecuTorch con delegación XNNPACK, sin dependencia de servidor.
- Integración con `react-native-executorch` (API legacy basada en URI) para aplicaciones móviles React Native.
- Ejecución en runtime portable de ExecuTorch desde Python para pipelines de validación o servidor.
- Salida con cajas en coordenadas xyxy normalizadas, puntuaciones y clases 0-indexadas en la variante envuelta.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un detector de visión puro.
- No incluye modo thinking, visión general, audio ni generación de texto.

## Casos de uso

- Inspección vial desde el móvil: la aplicación captura fotogramas de la cámara, ejecuta el `.pte` en el dispositivo y solo sube los recortes de las regiones dañadas, reduciendo el ancho de banda y preservando la privacidad de las imágenes completas.
- Mantenimiento municipal con priorización de reparaciones: el modelo clasifica los daños por tipo (bache, grieta de cocodrilo, etc.) y permite generar órdenes de trabajo priorizadas por severidad y localización geográfica.
- Auditoría de flotas de vehículos: integración en dashcams o dispositivos Android/iOS para detectar daños en tiempo real durante rutas rutinarias, aprovechando que el modelo cabe en un artefacto de 112 MB y corre sobre XNNPACK.
- Investigación en visión por computador: el artefacto crudo (`kerb_rdd_nano_raw.pte`) sirve como punto de partida para ajustes finos adicionales o para comparar el rendimiento de RF-DETR Nano frente a otros detectores en RDD2022.
- Evaluación de dominio cruzado: la tabla de mAP@50 por región (JP, US, China, Czech, India, Norway) permite estudiar el desplazamiento de dominio y planificar adaptaciones por país, que el autor marca como hito M4.
- Prototipado rápido en React Native: el contrato envuelto evita tener que parsear las consultas DETR a mano, lo que acelera la integración en aplicaciones móviles existentes con `react-native-executorch ≥ 0.11`.
- Validación de pipelines de exportación: el script de humo y los hashes sha256 documentados permiten verificar la integridad de los artefactos en CI/CD antes de desplegarlos en dispositivos.

## Benchmarks y rendimiento

Los únicos resultados publicados en la información disponible son los del autor. No se han publicado comparaciones con otros detectores en la información proporcionada.

| Metrica | Valor |
|---|---|
| mAP50:95 (validación Japón, mejor EMA) | 0,3711 |
| mAP@50 Japón (JP) | 0,6907 |
| mAP@50 Estados Unidos (US) | 0,6388 |
| mAP@50 China MB | 0,3185 |
| mAP@50 República Checa (Czech) | 0,2618 |
| mAP@50 China Drone | 0,2763 |
| mAP@50 India | 0,2040 |
| mAP@50 Noruega (Norway) | 0,1443 |

No se han publicado resultados de latencia, throughput ni comparaciones con modelos similares en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el artefacto pesa 112 MB y la entrada es 1×3×512×512 f32, por lo que el consumo de memoria es moderado y apto para dispositivos móviles.
- GPU recomendadas: no aplica para el caso de uso principal (inferencia en dispositivo). Para ejecución en servidor con el runtime portable se puede usar cualquier GPU compatible con ExecuTorch, aunque no se documentan requisitos mínimos.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con al menos 2 GB de VRAM, aunque no se publican cifras oficiales.
- Opciones de despliegue: ExecuTorch runtime portable (Python), `react-native-executorch ≥ 0.11` (API legacy `ObjectDetectionModule.fromCustomModel`), delegación XNNPACK. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a un detector de objetos).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks comparativos con otros detectores en la información proporcionada. Como referencia cualitativa, el modelo se basa en RF-DETR Nano (Roboflow, Apache-2.0) y se puede comparar con otros detectores ligeros exportables a ExecuTorch, pero no se han publicado métricas cruzadas.

| Modelo | Base | Parametros | Contexto | mAP | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Kerb RDD Nano | RF-DETR Nano | no disponible | no aplica | 0,3711 (mAP50:95, JP) | CC BY-SA 4.0 | Hugging Face |
| RF-DETR Nano (original) | — | no disponible | no aplica | no disponible | Apache-2.0 | Roboflow |
| Alternativas ligeras tipo YOLO | — | no disponible | no aplica | no disponible | varía | múltiples |

## Limitaciones y advertencias

- Entrenado únicamente con carreteras japonesas: el desplazamiento de dominio es grande en otras regiones (mAP@50 de 0,1443 en Noruega frente a 0,6907 en Japón). La adaptación por región es el hito M4 del proyecto y no está resuelta.
- Las puntuaciones no son probabilidades calibradas: deben tratarse como señal de ranking hasta que se implemente la calibración de Mondrian (también en M4).
- Detecta solo daños en la calzada; no es un modelo de privacidad para caras o matrículas, a pesar de que el sistema Kerb se comercialice como preservador de privacidad.
- Licencia CC BY-SA 4.0: obliga a compartir las obras derivadas bajo la misma licencia y a citar tanto a Arya et al. (RDD2022) como al autor del ajuste fino. Es incompatible con usos comerciales cerrados sin cumplir la cláusula share-alike.
- Riesgo de falsos positivos y negativos en condiciones de iluminación, clima o pavimento no representadas en el conjunto de entrenamiento japonés.
- El artefacto crudo requiere parsear manualmente las consultas DETR (cxcywh + logits), lo que añade complejidad de integración frente al contrato envuelto.
- No se documentan requisitos de idioma porque no procesa texto; la etiqueta "region:us" del repositorio no implica cobertura geográfica de los datos.
- El repositorio tiene 70 descargas y 1 like en el momento de la consulta, por lo que la validación comunitaria es mínima.

## Enlaces

- Hugging Face: https://huggingface.co/Shaq2/kerb-rdd-nano
- Repositorio del proyecto Kerb: https://github.com/MRSHAKILS/Kerb
- Dataset RDD2022 (RoadDamageDetector): https://github.com/sekilab/RoadDamageDetector
- Paper RDD2022: Arya et al., "RDD2022: A Multi-Country Road Damage Dataset", IEEE Big Data 2022
- RF-DETR (Roboflow, modelo base): no disponible en la información proporcionada
- Documentación de ExecuTorch: no disponible en la información proporcionada
