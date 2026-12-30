# RhizomeResearch/libreyolo26-n-seg

## Resumen

`libreyolo26-n-seg` es la conversión a JAX/Equinox del modelo de segmentación de instancias LibreYOLO26n-seg, publicada por RhizomeResearch dentro de la librería Meristax. El modelo original lo desarrolla LibreYOLO (autor citado: Xuban Ceccon) y pertenece a la familia LibreYOLO26, que empareja un backbone HGNetv2 con cabezas específicas de tarea; en las tareas densas emplea un cuello CSP-PAFPN y NMS por clase.

La relevancia de esta ficha es de nicho: no es un modelo de lenguaje, sino un detector/segmentador de visión por computador de 3.655.255 parámetros (14,7 MB en pesos) con entrada fija de 3 × 640 × 640 en RGB normalizado a [0, 1], pensado para ejecutarse en el ecosistema JAX mediante `jax.vmap` para lotes. La conversión preserva estadísticas de batch sin fusionar y ramas auxiliares entrenables, y valida la fidelidad numérica frente a la implementación PyTorch original.

El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, creado y actualizado el 30 de diciembre de 2026, por lo que debe considerarse un artefacto recién publicado y sin adopción demostrada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LibreYOLO26: backbone HGNetv2 con cuello CSP-PAFPN y cabeza de segmentación de instancias; NMS por clase |
| Parametros totales | 3.655.255 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada fija 3 × 640 × 640) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; la model card menciona carga con `dtype=` para otra precisión) |
| Idiomas soportados | no disponible (modelo de visión, sin componente de texto) |
| Licencia | Apache 2.0 (heredada de LibreYOLO26, no la licencia de Meristax) |
| Formato de pesos | safetensors (14,7 MB), layout de parámetros JAX/Equinox |
| Libreria | meristax |
| Modelo base | LibreYOLO/LibreYOLO26n-seg (revisión c504eff4305be9b75d1416d32e26fbab34e6f3e3) |
| Pipeline | image-segmentation |
| Entrada | `x` de forma 3 × 640 × 640, float32, RGB letterboxed en [0, 1] |
| Framework | JAX / Equinox |

## Arquitectura y entrenamiento

LibreYOLO26 combina un backbone HGNetv2 con cabezas específicas de tarea. Para tareas densas como la segmentación de instancias, el modelo usa un cuello CSP-PAFPN y aplica NMS por clase sobre las predicciones. La familia cubre detección COCO, segmentación de instancias y pose, detección orientada DOTA, clasificación ImageNet y preentrenamiento con Objects365; esta variante concreta corresponde al checkpoint `LibreYOLO26n-seg.pt` del upstream.

La conversión a Meristax traduce los pesos al layout de parámetros de JAX/Equinox y los almacena en safetensors. Según la model card, la conversión preserva las estadísticas de batch sin fusionar y las ramas auxiliares entrenables, y el registro de validación en `config.json` incluye una reproducción en doble precisión de la cabeza sin fusionar, las diferencias en float32 y la deriva de fusión propia de PyTorch. La comparación frente a la implementación upstream reporta un error absoluto máximo de 0,0069 y un error absoluto medio de 0,000169. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de ajuste fino con RLHF o DPO, algo por otra parte ajeno a un modelo de visión de este tipo.

## Capacidades

- Segmentación de instancias sobre imágenes RGB con entrada fija de 640 × 640 píxeles.
- Detección de objetos y generación de máscaras por instancia con NMS por clase.
- Preprocesado integrado mediante `model.preprocessing.preprocess(rgb)` para imágenes HWC uint8.
- Inferencia en JAX/Equinox, con soporte de `jax.vmap` para ejecutar lotes (el modelo procesa un ejemplo sin batch).
- Carga directa a otra precisión o a acelerador mediante los argumentos `dtype=` y `device=`.
- Verificación de integridad de cada fichero descargado mediante SHA-256 al cargar el modelo.
- No dispone de generación de texto, razonamiento, código, tool calling, capacidades de agente ni multilingüismo.

## Casos de uso

- Segmentación de instancias en pipelines de visión en JAX: el modelo se integra directamente en código JAX/Equinox existente sin necesidad de un puente a PyTorch, lo que simplifica el despliegue en entornos que ya usan `jax.jit` y `jax.vmap`.
- Análisis de imágenes aéreas o de satélite con detección orientada: la familia LibreYOLO26 incluye variantes DOTA, por lo que este checkpoint de segmentación encaja en flujos de conteo y delineado de objetos en ortofotos a resolución 640 × 640.
- Automatización de control de calidad industrial: con 3,65 M de parámetros y 14,7 MB de pesos, el modelo puede ejecutarse en GPU de gama media o incluso CPU para inspección de piezas, generando máscaras por instancia de defectos.
- Prototipado rápido de aplicaciones de visión: al ser un checkpoint pequeño y con licencia Apache 2.0, es adecuado para experimentar con segmentación antes de escalar a modelos mayores.
- Investigación en conversión de modelos: el repositorio documenta el proceso de traducción de pesos PyTorch a JAX/Equinox con validación numérica, por lo que sirve como referencia reproducible para otras conversiones.
- Integración en sistemas de robótica o conducción asistida de bajo coste: la segmentación por instancia a 640 × 640 permite delimitar obstáculos y objetos en tiempo real en plataformas con recursos limitados.
- Evaluación comparativa de frameworks: útil para medir el rendimiento de JAX frente a PyTorch en tareas densas de visión con el mismo checkpoint upstream.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única métrica de rendimiento numérico proporcionada es la fidelidad de la conversión frente a la implementación upstream: error absoluto máximo de 0,0069 y error absoluto medio de 0,000169.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 3,65 M de parámetros y pesos de 14,7 MB en float32, el modelo cabe holgadamente en cualquier GPU moderna e incluso en CPU.
- GPU recomendadas: no disponible; por tamaño, cualquier GPU con soporte JAX (A100, H100, RTX 4090, RTX 3090, T4) es sobrada. No se especifican requisitos mínimos.
- Cabe en GPU de consumo: sí, con gran margen, dado el tamaño del checkpoint (14,7 MB).
- Opciones de despliegue: la librería Meristax (JAX/Equinox) es la vía documentada, con carga mediante `meristax.from_pretrained("RhizomeResearch/libreyolo26-n-seg")` o la función `libreyolo26_n_seg(pretrained=True)`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparativas publicadas en la información proporcionada. Como referencia estructural, el propio upstream `LibreYOLO/LibreYOLO26n-seg` es el modelo equivalente en PyTorch, y la familia LibreYOLO26 incluye variantes de detección COCO, pose, detección orientada DOTA y clasificación ImageNet, pero no se detallan sus métricas.

| Modelo | Parametros | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| RhizomeResearch/libreyolo26-n-seg | 3.655.255 | 3 × 640 × 640 | Apache 2.0 | Hugging Face (JAX/Equinox) |
| LibreYOLO/LibreYOLO26n-seg | no disponible | no disponible | Apache 2.0 | Hugging Face (upstream, PyTorch) |
| Otras variantes LibreYOLO26 (detección, pose, DOTA, clasificación) | no disponible | no disponible | Apache 2.0 | Repositorio LibreYOLO |

## Limitaciones y advertencias

- Es un modelo de visión especializado en segmentación de instancias; no genera texto ni tiene capacidades de razonamiento, tool calling o agentes.
- Entrada fija de 3 × 640 × 640 en RGB normalizado a [0, 1]; no se documenta soporte para otras resoluciones ni para imágenes en otros espacios de color.
- Procesa un único ejemplo por llamada; los lotes requieren `jax.vmap` explícito.
- Licencia Apache 2.0 heredada del upstream LibreYOLO26, no la licencia MIT/Apache-2.0 de Meristax; los términos pueden cambiar en el upstream y conviene verificar la versión vigente antes de uso comercial.
- Es una conversión independiente, no una release oficial de los autores originales, y no implica respaldo por su parte.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; sin evidencia de adopción en producción.
- No se han publicado benchmarks de precisión (mAP, máscaras) en la información disponible, por lo que el rendimiento real en tareas concretas no está cuantificado.
- Riesgo de sesgo y alucinación no evaluado en la información disponible; al ser un modelo de visión, el riesgo relevante es de falsos positivos y falsos negativos en la detección y segmentación.
- La model card indica que la conversión preserva estadísticas de batch sin fusionar y ramas auxiliares entrenables, lo que puede afectar al comportamiento en modo inferencia si no se gestiona correctamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RhizomeResearch/libreyolo26-n-seg
- Modelo upstream: https://huggingface.co/LibreYOLO/LibreYOLO26n-seg
- Repositorio LibreYOLO26: https://github.com/LibreYOLO/libreyolo26
- Paper (DOI): https://doi.org/10.5281/zenodo.25725781
- Librería Meristax: https://github.com/RhizomeResearch/meristax
- Licencia upstream Apache 2.0: https://github.com/LibreYOLO/libreyolo26/blob/main/LICENSE
