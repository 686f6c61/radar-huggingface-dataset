# psukhopompos/pingo-v3

## Resumen

Pingo v3 es un pack de pesos de vision por computador para inventario de bebidas en neveras de bar, publicado por el usuario psukhopompos bajo licencia AGPL-3.0. Se compone de dos etapas: un detector de objetos basado en YOLO26s (familia Ultralytics) y una cabeza de proyeccion Sub-Center ArcFace para identificar 28 SKUs concretos. El proyecto se presenta explicitamente como una prueba de concepto construida en 48 horas, no como un modelo validado a escala de produccion.

El modelo resuelve el problema de contar y reconocer botellas, latas y packs en fotos de neveras tomadas con movil, en el contexto del idioma portugues de Brasil (etiqueta pt-br, clase `fardo_12x`). Su relevancia actual es limitada pero practica: libera pesos abiertos para que desarrolladores puedan probarlos en neveras reales y construir una evaluacion ciega honesta de cara a una hipotetica version V4.

El repositorio ocupa menos de 1 MB en disco segun Hugging Face (los pesos suman aproximadamente 22 MB) y acumula 221 descargas. No dispone de model card con datos de arquitectura detallados mas alla de lo indicado, y no se han publicado resultados de benchmarks comparativos frente a otros modelos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de dos etapas: detector YOLO26s (NMS-free + STAL) y cabeza de proyeccion Sub-Center ArcFace (DINOv3 384d + SigLIP2 768d + histograma de color 64d a 256d) |
| Parametros totales | No disponible (tamano de pesos: ~19 MB etapa 1 + ~2.9 MB etapa 2) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles (etiqueta pt-br en metadatos, sin evaluacion linguistica) |
| Licencia | AGPL-3.0 (licenciamiento comercial via Discord segun el autor) |
| Formato de pesos | `.pt` (PyTorch, libreria Ultralytics) + `sku_arcface_v3_metrics.json` |
| Pipeline HF | object-detection |
| Libreria | ultralytics |
| Clases detectadas | `bottle`, `can`, `pack_6x`, `fardo_12x` |
| SKUs reconocidos | 28 |

## Arquitectura y entrenamiento

La etapa 1 es un YOLO26s ajustado con NMS-free y STAL, con cuatro clases de inventario (`bottle`, `can`, `pack_6x`, `fardo_12x`). Se entrenó sobre 1.278 imagenes (1.200 sinteticas + 26 reales etiquetadas por teacher y multiplicadas por 3), lo que suma 44.084 instancias etiquetadas: 21.655 botellas, 20.528 latas, 1.158 packs de 6 y 743 fardos de 12. La validacion se reporta en el epoch 14 (Precision 0.613, Recall 0.614, mAP@50 0.657, mAP@50-95 0.412) y en el epoch 18 final (Precision 0.694, Recall 0.560, mAP@50 0.635, mAP@50-95 0.395).

La etapa 2 es una cabeza de proyeccion Sub-Center ArcFace que fusiona caracteristicas de DINOv3 (384d) y SigLIP2 (768d) con un histograma de color de 64d, proyectando a un espacio de 256 dimensiones para clasificar 28 SKUs. Se entreno con 1.100 crops de entrenamiento y 253 de validacion, donde se reporta top1=1.0 y macro_f1=1.0, aunque el propio autor advierte que esta evaluacion es in-distribution (mismas marcas, iluminacion y pool de origen que el entrenamiento) y con el rechazo fuera de catalogo desactivado (`include_reject: false`).

No hay informacion sobre uso de RLHF, DPO u otras tecnicas de alineacion. El autor lista como pendientes: benchmark ciego con 100+ fotos de neveras no vistas, evaluacion del rechazo fuera de catalogo, benchmark controlado de latencia frio-vs-caliente y calibracion en campo.

## Capacidades

- Deteccion de objetos sobre fotos de neveras de bar: botellas, latas, packs de 6 y fardos de 12.
- Reconocimiento de SKU en 28 marcas concretas de bebida mediante la cabeza ArcFace.
- Extraccion de caracteristicas combinadas (DINOv3 + SigLIP2 + histograma de color) para distinguir productos.
- Descarga reproducida via `huggingface_hub` desde los scripts `detector.py` y `sku_engine.py` del repositorio GitHub.
- Integracion en una PWA y un prototipo movil (codigo en `psukhopompos/pingo`).
- No se reportan capacidades de generacion de texto, codigo, matematicas, tool calling ni agentes.
- No se reportan capacidades multilingues evaluadas.
- No hay thinking mode, vision generativa ni audio.

## Casos de uso

- Auditoria de inventario en neveras de bar: capturar foto con movil y obtener conteos de botellas, latas y packs junto con el SKU, aprovechando que el pipeline cubre deteccion y clasificacion en una sola pasada.
- Comercio minorista (retail) en Brasil: uso con etiquetas pt-br y 28 SKUs de bebida local para reposicion automatica.
- Prototipado de aplicaciones de control de stock con PWA: el codigo publico en GitHub incluye una PWA que descarga los pesos automaticamente via `huggingface_hub`.
- Investigacion sobre deteccion visual de inventario: pesos abiertos utiles para replicar entrenamientos sinteticos con 1.200 imagenes sinteticas y 26 reales.
- Evaluacion ciega de modelos: el autor invita explicitamente a usar estos pesos para construir una evaluacion honesta de cara a V4.
- Integracion en pipelines de computer vision basados en Ultralytics: `.pt` compatible con la libreria, con clases y SKUs documentados en `sku_arcface_v3_metrics.json`.
- Despliegue en dispositivo local: latencia medida de ~1.3 s por foto en Apple M2 con MPS, adecuada para un prototipo offline sin GPU dedicada.

## Benchmarks y rendimiento

| Etapa | Epoch | Precision | Recall | mAP@50 | mAP@50-95 |
|---|---|---|---|---|---|
| YOLO26s etap 1 | 14 (peak mAP) | 0.613 | 0.614 | 0.657 | 0.412 |
| YOLO26s etapa 1 | 18 (final) | 0.694 | 0.560 | 0.635 | 0.395 |

| Etapa | Metrica | Valor | Notas |
|---|---|---|---|
| Sub-Center ArcFace | top1 | 1.0 | 253 crops de validacion, 28 SKUs |
| Sub-Center ArcFace | macro_f1 | 1.0 | Evaluacion in-distribution, `include_reject: false` |
| Latencia local | ~1.3 s/foto | Apple M2 MPS, warm | Etapa 1 + etapa 2 |
| Latencia movil extrema a extrema | 5.1 s (y 9.0 s en un escaneo anterior) | Incluye subida/red y estado no caliente; sin benchmark controlado |

No hay tablas comparativas con MMLU, HumanEval o GSM8K porque el modelo no es de lenguaje. No se han publicado resultados de comparacion frente a detectores alternativos (por ejemplo, YOLOv8/V11 con tareas de clasificacion separadas).

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; por tamano de pesos (~22 MB), deberia caber en cualquier GPU consumer con unos pocos cientos de MB de pico, aunque no se ha medido.
- GPU recomendadas: no hay listado del autor; la latencia documentada es en Apple M2 con MPS (~1.3 s/foto caliente).
- Consumer GPU: previsiblemente cabe en GPUs integradas y tarjetas consumer modestas, pero no hay medicion publicada.
- Despliegue: los scripts del autor usan PyTorch y `huggingface_hub`. No se documenta integracion con vLLM, TGI u Ollama (son orientados a modelos de lenguaje). `llama.cpp` no aplica; Ultralytics puede exportar a otros formatos (ONNX, TensorRT), aunque el autor no lo reporta.
- Latencia y throughput: ~1.3 s/foto en M2 MPS caliente; 5.1 s extremo a extremo en movil (9.0 s en una prueba previa). Sin benchmark controlado frio-vs-caliente ni medicion de throughput.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pingo v3 | Detector YOLO26s + ArcFace | No disponible (~22 MB en pesos) | No aplica | AGPL-3.0 | Hugging Face + GitHub |
| YOLO26s (Ultralytics base) | Detector de objetos | No disponible | No aplica | AGPL-3.0 (comercial via Ultralytics) | Ultralytics |
| YOLOv8s / YOLOv11s | Detector de objetos | No disponible | No aplica | AGPL-3.0 (comercial via Ultralytics) | Ultralytics |
| ArcFace estandar (InsightFace) | Reconocimiento facial / metric learning | No disponible | No aplica | MIT (segun la libreria de origen) | InsightFace |

Nota: no hay comparativa de rendimiento publicada frente a estos modelos; la tabla solo recoge categoria, licencia y disponibilidad. El pack Pingo anade un dominio concreto (neveras de bar, 28 SKUs) que no cubren los modelos genericos.

## Limitaciones y advertencias

- Prueba de concepto creada en 48 horas segun el autor; no validada en produccion.
- Set de validacion con solo 11 imagenes reales y 3 instancias de `fardo_12x`: alta varianza, no se puede asumir transferencia a neveras no vistas.
- La etapa 2 reporta 1.0 de precision pero en distribucion, con `include_reject: false`; el rechazo fuera de catalogo no esta evaluado.
- No hay datos de generalizacion a diferentes condiciones de iluminacion, vaho en el cristal o angulos, explicitamente listados como pendientes.
- No se han publicado sesgos conocidos ni evaluacion etnica/geografica.
- Riesgo de alucinacion (falsos positivos) no cuantificado fuera del mAP@50-95 de 0.395 en la etapa 1.
- Restricciones de licencia: AGPL-3.0 obliga a distribuir el codigo fuente de las obras derivadas que se ofrezcan por red; el autor sugiere licencia comercial via Discord.
- El repositorio no incluye fotos de clientes ni de bares.
- No hay evaluacion en cuanto a idioma; la etiqueta pt-br se refiere al dominio de SKUs, no a capacidades linguisticas.
- Sin benchmark controlado de latencia frio-vs-caliente: los 5.1 s / 9.0 s en movil incluyen subida y red.

## Enlaces

- Hugging Face: https://huggingface.co/psukhopompos/pingo-v3
- Codigo y PWA (GitHub): https://github.com/psukhopompos/pingo
- Release v3.0.0: https://github.com/psukhopompos/pingo/releases/tag/v3.0.0
- Discord de builders: https://discord.gg/47StyB2WFs
- Licencia AGPL-3.0: https://www.gnu.org/licenses/agpl-3.0.html
