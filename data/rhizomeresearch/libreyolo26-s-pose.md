# RhizomeResearch/libreyolo26-s-pose

## Resumen

`RhizomeResearch/libreyolo26-s-pose` es una conversión a JAX/Equinox del modelo de estimación de pose `LibreYOLO/LibreYOLO26s-pose`, publicada dentro del ecosistema de la librería Meristax. No es un modelo de lenguaje, sino un detector de keypoints para visión por computador: recibe una imagen RGB de 640×640 y devuelve las coordenadas de los puntos clave de las personas detectadas. La arquitectura combina un backbone HGNetv2 con un cuello CSP-PAFPN y una cabeza específica de pose con NMS por clase, siguiendo el diseño de la familia LibreYOLO26.

La relevancia de esta ficha es doble. Por un lado, ofrece una implementación nativa en JAX/Equinox con pesos en safetensors, lo que permite ejecutar inferencia y diferenciación en aceleradores TPU/GPU sin depender de PyTorch. Por otro, conserva las estadísticas de lote sin fusionar y las ramas auxiliares entrenables del modelo original, algo poco habitual en conversiones que suelen plegar capas para optimizar la inferencia.

El modelo cuenta con 11.967.053 parámetros (unos 48 MB en pesos), licencia Apache 2.0 heredada de LibreYOLO26 y una validación numérica frente a la implementación de referencia con un error absoluto máximo de 0,00298 y un error absoluto medio de 5,68e-05.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal convolucional: backbone HGNetv2, cuello CSP-PAFPN y cabeza de estimación de pose con NMS por clase |
| Parametros totales | 11.967.053 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada fija de 3×640×640) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de visión, sin componente lingüístico) |
| Licencia | Apache 2.0 (heredada de LibreYOLO26) |
| Formato de pesos | safetensors (layout de parámetros JAX/Equinox) |

## Arquitectura y entrenamiento

La red es un detector convolucional de una etapa. El backbone HGNetv2 extrae características multiescala; el cuello CSP-PAFPN las fusiona y la cabeza de pose produce mapas de calor de keypoints y cajas delimitadoras por instancia, con supresión no máxima por clase. La entrada esperada es una imagen RGB en float32, con letterboxing a 640×640 y valores normalizados en [0, 1].

No se dispone de datos sobre el número de tokens, la composición del dataset ni si hubo etapas de ajuste fino o refuerzo en el entrenamiento original. La información disponible indica que el modelo base pertenece a la familia LibreYOLO26, que incluye variantes de detección COCO, segmentación de instancias, pose, detección orientada DOTA, clasificación ImageNet y preentrenamiento con Objects365. La conversión a Meristax preserva las estadísticas de lote sin fusionar y las ramas auxiliares entrenables; el `config.json` incluye un registro de validación con repetición en doble precisión de la cabeza y diferencias en float32 frente a la deriva de fusión de PyTorch.

## Capacidades

- Estimación de pose humana: detección de personas y localización de keypoints sobre imágenes RGB de 640×640.
- Detección de instancias: cajas delimitadoras por persona junto con los puntos clave asociados.
- Inferencia en JAX/Equinox: ejecución nativa con `jax.vmap` para procesar lotes.
- Carga verificada: cada archivo descargado se comprueba contra su digest SHA-256 antes de cargarse.
- Control de precisión y dispositivo: carga directa en otro dtype o acelerador mediante los argumentos `dtype=` y `device=`.
- Soporte de ramas auxiliares entrenables y estadísticas de lote sin fusionar, útil para ajuste fino o análisis de sensibilidad numérica.
- No dispone de generación de texto, razonamiento, código, matemáticas, tool calling, capacidades de agente ni procesamiento de audio.

## Casos de uso

- Análisis de vídeo deportivo: extracción de keypoints por fotograma para calcular ángulos articulares, trayectorias y métricas de rendimiento en grabaciones de 640×640.
- Control de calidad ergonómico en puestos de trabajo: detección de posturas y alertas por ángulos fuera de rango en cámaras fijas.
- Seguridad y prevención en entornos industriales: detección de caídas o posturas anómalas mediante la comparación de keypoints entre fotogramas consecutivos.
- Investigación en ciencias del comportamiento: anotación automática de posturas para estudios de interacción social o análisis de marcha.
- Aplicaciones de realidad aumentada: seguimiento de articulaciones para superponer elementos virtuales sobre la persona detectada.
- Pipeline de etiquetado asistido: preanotación de keypoints en datasets propios para reducir el trabajo manual antes de un ajuste fino con las ramas auxiliares preservadas.
- Ejecución en JAX/TPU: integración en flujos de investigación que ya usan JAX y necesitan el modelo en formato Equinox sin dependencias de PyTorch.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Los únicos datos numéricos de rendimiento son los de la validación de la conversión frente a la implementación upstream:

| Metrica | Valor |
|---|---|
| Error absoluto maximo (frente a PyTorch) | 0,00298 |
| Error absoluto medio (frente a PyTorch) | 5,68e-05 |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,2 GB en float32 para los 48 MB de pesos, más el coste de activaciones de una entrada de 3×640×640 (del orden de unos cientos de MB según el lote).
- GPU recomendadas: cualquier GPU con soporte JAX/XLA; no se especifican modelos concretos en la información disponible.
- Cabe en GPU de consumo: sí, por tamaño de pesos; no se detalla una lista de modelos verificados.
- Opciones de despliegue: librería Meristax (`meristax.from_pretrained` o `meristax.vision.models.libreyolo26_s_pose`), con soporte de `jax.vmap` para lotes y selección de `dtype=` y `device=`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| RhizomeResearch/libreyolo26-s-pose | 11.967.053 | 3×640×640 | Apache 2.0 | Hugging Face (conversión Meristax) |
| LibreYOLO/LibreYOLO26s-pose | no disponible | 3×640×640 | Apache 2.0 | Hugging Face (modelo base) |
| Otras variantes de LibreYOLO26 (pose, detección, segmentación) | no disponible | no disponible | Apache 2.0 | Repositorio LibreYOLO26 |

La comparativa se limita a las variantes de la propia familia porque la información proporcionada no incluye datos de otros modelos de estimación de pose.

## Limitaciones y advertencias

- Es una conversión independiente, no una publicación oficial de los autores de LibreYOLO26; no implica respaldo por su parte.
- La licencia Apache 2.0 se hereda del proyecto upstream y puede cambiar; conviene revisar la versión vigente antes de usarlo en producción.
- No hay información sobre sesgos del dataset de entrenamiento ni sobre el rendimiento en dominios distintos de COCO.
- Riesgo de alucinación no aplica en el sentido lingüístico, pero sí existe riesgo de falsos positivos y keypoints mal localizados en oclusiones, poses extremas o resoluciones alejadas de 640×640.
- La entrada está fijada a 3×640×640 con letterboxing; no se documenta soporte para otras resoluciones.
- No se dispone de datos sobre cuantización, latencia ni throughput, por lo que la planificación de producción requiere medirlos directamente.
- El modelo no procesa texto ni idiomas; las etiquetas de idioma del Hub no son aplicables.

## Enlaces

- Hugging Face: https://huggingface.co/RhizomeResearch/libreyolo26-s-pose
- Modelo base: https://huggingface.co/LibreYOLO/LibreYOLO26s-pose
- Repositorio LibreYOLO26: https://github.com/LibreYOLO/libreyolo26
- Paper (DOI): https://doi.org/10.5281/zenodo.25725781
- Repositorio Meristax: https://github.com/RhizomeResearch/meristax
- Licencia upstream: https://github.com/LibreYOLO/libreyolo26/blob/main/LICENSE
