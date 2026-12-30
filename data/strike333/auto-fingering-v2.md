# strike333/auto-fingering-v2

## Resumen

Auto-Fingering V4.5 (`V4.5-UlnarCond3`) es un sistema de etiquetado secuencial desarrollado por el usuario de Hugging Face strike333 que asigna digitaciones de piano (que dedo pulsa cada nota) a partituras, condicionado por la anatomía de la mano y por un modelo físico 3D. Resuelve un problema clásico de música computacional: generar digitaciones ergonómicamente plausibles y coherentes de forma automática, en lugar de depender de anotaciones manuales o de reglas heurísticas.

La versión V4.5 parte de la arquitectura V4 basada en CRF de cadena lineal de segundo orden sobre MuJoCo con 28 grados de libertad, y añade una capa `HandAnatomyFiLM` centrada en cero, un atlas 2D bilineal 3x3 de acoplamiento tendinoso ulnar (`mujoco_physics_atlas_ulnar.npz`) y una métrica de tensión oscilatoria de trigramas (`ulnar_osc_strain`). El conjunto es un ensemble de tres checkpoints que suman 22,9 M de parámetros (88,7 MiB en FP32 PyTorch, 89,7 MiB en FP32 ONNX) y se sirve mediante un servidor de streaming con ONNX Runtime sin dependencia de PyTorch.

Es relevante ahora porque demuestra que un modelo compacto de ~23 M de parámetros, con física incorporada y condicionamiento anatómico explícito, mejora la precisión estándar sobre la versión anterior (+0,59 pp marginal en `sequence-test.json`) y reduce la energía tendinosa media un 71 % en el escenario de mano con movilidad ulnar reducida, manteniendo el 100 % de retención del dedo 4 en digitaciones suaves.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensemble de 3 modelos de etiquetado secuencial con CRF de cadena lineal de segundo orden (celosía de trigramas de 125 estados): `HierarchicalSliceNoteNet`, `HybridConformerGraph` y `PhysicsSliceBiLSTM` |
| Parametros totales | 22,9 M en el ensemble (8,10 M + 9,52 M + 5,26 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (etiquetado por piezas; ventana no especificada en la model card) |
| Tipos de cuantizacion | No disponible (se publican pesos FP32: 88,7 MiB PyTorch y 89,7 MiB ONNX) |
| Idiomas soportados | No disponible (dominio musical, no lingüístico) |
| Licencia | other |
| Formato de pesos | PyTorch (`.pt`) y ONNX (FP32) |

## Arquitectura y entrenamiento

El sistema combina tres redes neuronales de etiquetado secuencial con un CRF de segundo orden (`crf_order = 2`, 125 estados de trigrama). El primer checkpoint, `v4_ulnar_hier_ctrig.pt`, usa `HierarchicalSliceNoteNet` con `d_model` 320/256, 2 ciclos y trigramas de acorde; el segundo, `v4_ulnar_hybrid_conf.pt`, emplea `HybridConformerGraph` con `d_model` 288, 4 capas y trigramas de acorde; el tercero, `v4_ulnar_bilstm.pt`, usa `PhysicsSliceBiLSTM` con `d_model` 256, 2 capas y sin trigramas de acorde. Los tres incorporan el modelo físico MuJoCo 3D de 28 DoF, el atlas de delta ulnar 3x3, una barrera nativa de monotonicidad de acordes (`same_slice_barrier = 4.0`), bordes explícitos de polifonía con solapamiento sostenido, `StyleHandFiLM` con `style_id = 0`, `HandAnatomyFiLM` con soporte de anatomía activado, `motif_pool = 0.15` y pesos de ensemble uniformes de 1,0.

La innovación principal es el condicionamiento anatómico: el modelo acepta un vector 3D por mano `anatomy = [span_scale, flex34, flex45]` cuantizado en pasos de 0,05. En el valor estándar `[1.0, 1.0, 1.0]`, `HandAnatomyFiLM` y todas las capas de delta ulnar colapsan a identidad matemática estricta, de modo que el comportamiento por defecto es idéntico al de un modelo no condicionado. Los pesos calibrados del solucionador (`structured_weights` en `manifest.json`) son: unary 1.0, transition 0.0, intraChord 0.25, chordTuple 0.0 y ergonomic 0.008. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Asignación automática de digitación de piano a secuencias de notas y acordes.
- Modelado explícito de polifonía con bordes de solapamiento sostenido entre notas.
- Barrera de monotonicidad para acordes en el mismo instante (`same_slice_barrier = 4.0`).
- Condicionamiento por anatomía de mano mediante vector `[span_scale, flex34, flex45]` cuantizado a 0,05.
- Simulación física 3D de la mano con MuJoCo (28 DoF) integrada en el cálculo de coste.
- Modelado de acoplamiento tendinoso ulnar mediante atlas 2D bilineal 3x3.
- Métrica de tensión oscilatoria de trigramas (`ulnar_osc_strain`) para penalizar alternancias rápidas entre dedos 3-4 y 4-5.
- Condicionamiento de estilo de mano mediante `StyleHandFiLM` (`style_id = 0`).
- Inferencia en streaming mediante servidor ONNX Runtime (`server/fingering_service.py`) y alternativa en PyTorch.
- No se documentan capacidades de texto, código, visión, audio, tool calling, agentes ni multilingüismo.

## Casos de uso

- Generación de digitaciones para bibliotecas de partituras digitalizadas: el sistema puede procesar piezas MIDI o simbolizadas y asignar dedos nota a nota, sustituyendo anotaciones manuales costosas en volúmenes antiguos o autoeditados.
- Asistencia a pianistas con limitaciones de flexibilidad ulnar: con un vector `anatomy` ajustado, por ejemplo `[1.0, 0.2, 0.3]`, el modelo reduce la energía tendinosa media de 0,1276 a 0,0370 (-71 %) y las alternancias rápidas 3-4/4-5 de 14 a 3, lo que permite generar digitaciones adaptadas a patologías de la mano.
- Enseñanza de escala y técnica: el modelo puede generar variantes de digitación para un mismo pasaje y compararlas según coste ergonómico, útil en plataformas de prácticas con retroalimentación.
- Investigación en música computacional: el CRF de segundo orden con física MuJoCo sirve como base reproducible para estudios de ergonomía, coste biomecánico y comparación con anotaciones de expertos.
- Edición y transcripción asistida: integrado en un editor de partituras, asigna digitaciones provisionales al importar MIDI o MusicXML y permite al usuario corregir sobre un punto de partida consistente.
- Servicios ligeros de streaming sin GPU: el servidor basado en ONNX Runtime, con pesos de 89,7 MiB en FP32 y paridad numérica verificada frente a PyTorch (`max_unary_diff = 1.0e-5`), permite desplegar la digitación en CPU dentro de herramientas web o de escritorio.
- Benchmarking interno de modelos de digitación: sirve como referencia de precisión marginal y Viterbi sobre `sequence-test.json` y `test_v2.json` para evaluar alternativas.

## Benchmarks y rendimiento

Datos de evaluación publicados en la model card (modo estándar, `anatomy = [1.0, 1.0, 1.0]`, `style_id = 0`, `motif_pool = 0.15`):

| Conjunto de retención (7.994 notas) | V4.0 Prod (4 modelos) | V4.5 UlnarCond3 (3 modelos) | Delta |
|---|---|---|---|
| `sequence-test.json` (54 piezas) | marg 71,40 % / vit 70,77 % / NLL 0,7356 | marg 71,99 % / vit 71,25 % / NLL 0,7397 | +0,59 pp / +0,48 pp |
| `test_v2.json` | marg 71,74 % / vit 71,10 % / NLL 0,7289 | marg 72,32 % / vit 71,50 % / NLL 0,7332 | +0,58 pp / +0,40 pp |

Benchmark 3D MuJoCo con movilidad ulnar reducida (`flex34 = 0.20`, `flex45 = 0.30`):

| Configuración | Energía tendinosa media | Porción de alto esfuerzo | Oscilaciones rápidas 3-4 / 4-5 | Bloqueos ulnares retenidos | Retención gentil F4 | Desplazamiento medio de muñeca |
|---|---:|---:|---:|---:|---:|---:|
| `v4_prod_std` (V4.0) | 0,1275 | 14,5 % | 14 | 1 | 100,0 % | 6,7 mm |
| `v4_ulnar_std [1.0, 1.0, 1.0]` | 0,1276 | 14,5 % | 14 | 1 | 100,0 % | 6,9 mm |
| `v4_ulnar_dev [1.0, 0.6, 0.7]` | 0,0462 (-63,8 %) | 5,1 % | 3 | 1 | 100,0 % | 8,0 mm |
| `v4_ulnar_beg [1.0, 0.2, 0.3]` | 0,0370 (-71,0 %) | 5,1 % | 3 | 0 | 100,0 % | 8,1 mm |

Paridad ONNX FP32 verificada en tres sondas de anatomía (`[1.0, 1.0, 1.0]`, `[1.0, 0.2, 0.3]`, `[0.85, 0.6, 0.2]`): `lg_diff <= 5.72e-6`, `h_diff <= 4.77e-6`, `pair_diff <= 3.81e-6`. Paridad extremo a extremo del servidor ONNX frente a PyTorch: `max_unary_diff = 1.0e-5`.

No se han publicado resultados de MMLU, HumanEval, GSM8K ni benchmarks de propósito general, por no aplicarse a este dominio.

## Requisitos de hardware

- VRAM estimada para inferencia: muy reducida, con pesos de 88,7 MiB en FP32 PyTorch y 89,7 MiB en ONNX FP32, más el grafo de MuJoCo y buffers de estados; la model card no proporciona cifras exactas de pico de memoria.
- GPU recomendadas: cualquier GPU consumer con unos pocos cientos de MiB libres es suficiente en la práctica; no se especifican modelos concretos como A100, H100 o RTX 4090.
- Cabe en GPU consumer: sí, por tamaño del ensemble (22,9 M de parámetros). También en CPU mediante ONNX Runtime.
- Opciones de despliegue: servidor de streaming ONNX Runtime (`server/fingering_service.py`) o alternativa PyTorch. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la información publicada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Auto-Fingering V4.5 (este) | 22,9 M en ensemble (3 modelos) | No disponible | marg 71,99 % en `sequence-test.json`; marg 72,32 % en `test_v2.json` | other | Hugging Face, checkpoints PyTorch y ONNX |
| Auto-Fingering V4.0 | No disponible | No disponible | marg 71,40 % en `sequence-test.json`; marg 71,74 % en `test_v2.json` | other | Tags `v4.0` del repo y GitHub Releases (`weights-v4.0-onnx`) |
| Auto-Fingering V2.9 | No disponible | No disponible | No disponible | other | Tags `v2.9` del repo y GitHub Releases (`weights-v2.9-onnx`) |

No se han identificado en la información proporcionada sistemas externos comparables de digitación de piano automática; la comparativa se limita a versiones anteriores del mismo autor.

## Limitaciones y advertencias

- Dominio estrecho: solo cubre digitación de piano; no es un modelo de propósito general ni soporta texto, código, visión o audio.
- Licencia `other`: la model card no detalla los términos exactos, por lo que el uso comercial debe verificarse antes de producción.
- Sesgos de datos: no se documenta la composición del dataset de entrenamiento, su procedencia ni la distribución de estilos musicales y niveles de dificultad.
- Riesgo de alucinación en el sentido de digitaciones plausibles por coste pero no idiomáticas: el modelo optimiza costes físicos y de CRF, sin garantía de coincidencia con digitaciones de referencia de expertos.
- Precisión marginal: alrededor del 72 % en los conjuntos de retención; el 28 % restante requiere revisión humana en usos críticos.
- Modo estándar (`[1.0, 1.0, 1.0]`): las capas de anatomía colapsan a identidad, por lo que sin configuración explícita no se aprovecha la adaptación ergonómica.
- Valores de anatomía cuantizados a 0,05: cambios por debajo de ese paso no tienen efecto.
- NLL ligeramente peor en V4.5 que en V4.0 (0,7397 frente a 0,7356 en `sequence-test.json` y 0,7332 frente a 0,7289 en `test_v2.json`), pese a la mejora en precisión marginal y Viterbi.
- Desplazamiento medio de muñeca ligeramente mayor en modos con movilidad reducida (8,1 mm frente a 6,7 mm), un compromiso a considerar en estudios ergonómicos.
- Repositorio sin descargas ni likes en el momento de la consulta, y tamaño de repositorio de 0,3 GB: conviene validar la reproducibilidad de los checkpoints en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/strike333/auto-fingering-v2
- Tags de versiones anteriores en el mismo repositorio: `v4.0` y `v2.9`
- Releases de pesos ONNX: `weights-v4.0-onnx` y `weights-v2.9-onnx` (GitHub Releases del proyecto)
- No se proporcionan enlaces a papers, blogs, repositorios de código ni demos en la información disponible.
