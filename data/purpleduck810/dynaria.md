# PurpleDuck810/Dynaria

## Resumen

Dynaria (V1.1.5) es un conjunto de pesos preentrenados para la generación automática de chartas (ai-charting) en el juego de ritmo Dynamix/Dynamite, desarrollado por PurpleDuck810. El proyecto se presenta como un marco unificado de tres vistas para asistencia de escritura de chartas, junto con una metodología abierta de extracción de audio, colocación de notas y alineamiento por DPO que puede transferirse a otras comunidades de juegos rítmicos.

El repositorio incluye cuatro ficheros de pesos: un modelo base de etapa uno (`v11_unified_best.pt`, 14,06 M de parámetros), una especialización para niveles altos GIGA 14–15 (`v11_unified_giga1415.pt`), un modelo de etapa dos para colocación de notas con alineamiento DPO (`v11_layout_best.pt`, 5,00 M) y un regresor auxiliar para estimación de constante (`reb_diff_estimator.pt`, 0,12 M). Los pesos están pensados para inferencia sobre audio y exportación a `.xml` compatible con el editor DyNode.

Su relevancia actual es acotada: se trata de un proyecto de nicho, con cero descargas y cero likes en el momento de la ficha, orientado a la comunidad china de Dynamix. No obstante, la publicación de la metodología de entrenamiento (incluyendo DPO sobre preferencias de colocación de notas) y de los modelos base de código abierto (Demucs, MERT-v1-95M, Basic Pitch) lo convierte en una referencia útil para quien quiera replicar un pipeline de charting en otro juego rítmico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TCN + BiGRU con CFG real para etapa uno (`UnifiedOnsetV11`); transformer autorregresivo para etapa dos (`FrontLayoutTransformer V1.1`, sin pistas y con condición de panel lateral de 8 dimensiones) |
| Parametros totales | 14,06 M (etapa uno) + 5,00 M (etapa dos) + 0,12 M (regresor de constante) |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en `.pt` de PyTorch) |
| Idiomas soportados | Chino (`zh`) en la documentación y metadatos; el modelo opera sobre audio, no sobre texto |
| Licencia | MIT |
| Formato de pesos | PyTorch (`.pt`); ficheros `v11_unified_best.pt` (53,7 MB), `v11_unified_giga1415.pt` (53,7 MB), `v11_layout_best.pt` (19,1 MB), `reb_diff_estimator.pt` (0,12 MB) |

## Arquitectura y entrenamiento

La etapa uno (`UnifiedOnsetV11`) combina una red convolucional temporal (TCN) con una BiGRU y una implementación de classifier-free guidance real, con salida conjunta para las tres vistas del charting. Produce la detección de eventos rítmicos y su ubicación temporal. La variante `v11_unified_giga1415.pt` añade una cabeza específica de notas rojas deslizantes con división `+1/32` y se activa automáticamente cuando `difficulty >= 13.5`, un enrutado por constante de dificultad.

La etapa dos (`FrontLayoutTransformer V1.1`, 5,00 M de parámetros) es un modelo autorregresivo y "sin pistas" (trackless) que se encarga de la colocación de notas y del reparto entre manos, inyectando una condición en tiempo real de 8 dimensiones correspondiente al panel lateral (side panel). Sobre este modelo se ha aplicado un alineamiento por DPO (Direct Preference Optimization) para ajustar la preferencia de colocación. El `reb_diff_estimator.pt` es un regresor auxiliar de 0,12 MB que estima la constante decimal de referencia tipo Reb/Explode. No se detalla en la información disponible el número de tokens ni la composición del dataset de audio; se mencionan **176, 74 y 173 chartas** en los conjuntos de validación de los distintos cabezales, con deduplicación por huella de audio MERT y tolerancia estricta de ±22 ms en las métricas de detección.

## Capacidades

- Generación automática de chartas para Dynamix/Dynamite a partir de audio (`.mp3`), con parámetros de BPM, dificultad, región izquierda y región derecha (`--left-region`, `--right-region`).
- Detección de eventos rítmicos con tolerancia de ±22 ms y salida conjunta de tres vistas.
- Reparto de notas entre mano izquierda y derecha con condición de panel lateral de 8 dimensiones y evitación de solapamiento.
- Etiquetas de dificultad y enrutado automático a la cabeza especializada GIGA cuando la constante es ≥ 13,5.
- Soporte de exportación a `.xml` (compatible con DyNode) y, según el ejemplo de la model card, opción `--enable-midi`.
- Alineamiento por DPO sobre preferencias de colocación de notas.
- Regresor auxiliar de estimación de constante decimal (`reb_diff_estimator.pt`).
- No dispone de capacidades de tool calling, agentes, visión ni audio-texto general; no es un modelo de lenguaje.

## Casos de uso

- Auto-charting para la comunidad de Dynamix/Dynamite: a partir de una canción en `.mp3`, la pipeline `scripts/generate_v11.py` genera un `.xml` con BPM, dificultad y regiones indicadas, utilizable como borrador para que un chartista lo refine en DyNode.
- Prototipado de niveles GIGA de dificultad 14–15: la ruta `--difficulty 14.5` enruta automáticamente a `v11_unified_giga1415.pt`, que añade la cabeza de notas rojas deslizantes y obtiene F1 de 78,13% en validación de 74 chartas de constante media 14,71.
- Revisión de placement y reparto de manos: `v11_layout_best.pt` puede utilizarse para evaluar o sustituir la colocación de notas de una charta existente, con Chain F1 de 99,2% y 88,1% de tasa de preferencia frente al baseline sin DPO.
- Estimación de constante de dificultad: `reb_diff_estimator.pt` permite obtener una estimación decimal de referencia de Reb/Explode para comparar con la constante asignada por el autor de la charta.
- Transferencia de la metodología a otros juegos rítmicos: el repositorio documenta un pipeline de dos etapas (detección de eventos + colocación) con DPO, replicable sobre datasets de audio y chartas de otros juegos, partiendo de bases abiertas como Demucs, MERT-v1-95M y Basic Pitch.
- Generación de datasets sintéticos de entrenamiento: las chartas generadas por la pipeline pueden servir como datos de arranque o augmentación para entrenar o afinar modelos de charting en una comunidad concreta.
- Integración futura con el editor DyNode: la model card indica que la integración como herramienta y el flujo de trabajo con DyNode será responsabilidad de jerry1031; mientras tanto, el uso actual es por línea de comandos o vía `app.py`.

## Benchmarks y rendimiento

La model card publica los siguientes resultados de "blind test" (deduplicado por huella MERT, tolerancia estricta de ±22 ms):

| Modelo / peso | Conjunto de validación | Métrica principal | P / R | Métrica complementaria |
|---|---|---|---|---|
| `v11_unified_best.pt` | 176 chartas | F1 frontal 74,45% | P 68,6% / R 81,3% | F1 unión de tres vistas 80,14%; anchura de panel lateral ±1: 88,35% |
| `v11_unified_giga1415.pt` | 74 chartas (constante media 14,71) | F1 frontal 78,13% | P 73,4% / R 83,5% | F1 unión de tres vistas 82,40% |
| `v11_layout_best.pt` | 173 chartas | Precisión izquierda/derecha 82,9% | No disponible | Chain F1 99,2%; tasa de victoria DPO 88,1%; tasa de evitación nativa de panel lateral 90,1% |

No se han publicado resultados comparativos con otros modelos de charting ni métricas de benchmarks generales (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Los tamaños de peso son reducidos (53,7 MB para etapa uno, 19,1 MB para etapa dos y 0,12 MB para el regresor), por lo que el modelo cabe con holgura en cualquier GPU consumidora de 4 GB o menos; no obstante, la model card no publica cifras de VRAM.
- GPU recomendadas: no disponible. El autor distribuye un "Windows 一键绿色整合包" (paquete todo-en-uno verde para Windows) en el repositorio, lo que sugiere uso en equipos de consumo, pero no se detalla hardware.
- Cabe en GPU consumidora: sí con certeza dado el tamaño de los pesos; no se especifican modelos concretos (RTX 4090, etc.) en la información disponible.
- Opciones de despliegue: inferencia vía PyTorch con `scripts/generate_v11.py` o `app.py`; descarga automática de pesos desde el repositorio de Hugging Face al ejecutar; soporte de espejo `HF_ENDPOINT=https://hf-mirror.com` para usuarios en China.
- Latencia y throughput: no disponible.
- Dependencias de terceros: Demucs (MIT), MERT-v1-95M (MIT), Basic Pitch (Apache-2.0), DynaChartView (MIT), instaladas vía `pip install -r requirements.txt`.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de charting de Dynamix/Dynamite ni de otros juegos rítmicos con los que contrastar parámetros, contexto, rendimiento, licencia y disponibilidad.

## Limitaciones y advertencias

- Posicionamiento explícito del autor como "herramienta de apoyo para un punto de partida de alta calidad" (高质量 AI 打底辅助工具), no como generador de chartas finales; recomienda exportar a `.xml` e importar en DyNode para una segunda revisión manual.
- Mejor rendimiento en el rango `Lv.14–15` GIGA; los conjuntos de validación de niveles medios y bajos son relativamente escasos.
- Soporte nativo únicamente de BPM constante y compás `4/4` habitual.
- Errores aún presentes en mezclas extremadamente distorsionadas y en líneas melódicas legato.
- Los metadatos declaran únicamente chino (`zh`); no se documenta soporte multilingüe de la interfaz o de la documentación.
- Licencia MIT: permite uso comercial, pero el autor no ofrece garantías explícitas sobre las chartas generadas ni sobre la exactitud de las constantes estimadas.
- No es un modelo de propósito general: no tiene capacidades de texto, código, visión ni razonamiento; no debe evaluarse con benchmarks de LLM.
- Proyecto joven (creado y actualizado en 2026-12-27, cero descargas y cero likes): no hay validación externa de la comunidad que respalde las métricas publicadas.
- La integración con el editor DyNode está anunciada pero no completada en el momento de la ficha.

## Enlaces

- Hugging Face: https://huggingface.co/PurpleDuck810/Dynaria
- GitHub (código, metodología y paquete Windows): https://github.com/PurpleDuck810/Dynaria
- Repositorio de peso `v11_unified_best.pt`: incluido en el repositorio de Hugging Face PurpleDuck810/Dynaria
- Repositorio de peso `v11_unified_giga1415.pt`: incluido en el repositorio de Hugging Face PurpleDuck810/Dynaria
- Repositorio de peso `v11_layout_best.pt`: incluido en el repositorio de Hugging Face PurpleDuck810/Dynaria
- Repositorio de peso `reb_diff_estimator.pt`: incluido en el repositorio de Hugging Face PurpleDuck810/Dynaria
- Bases de terceros citadas: Demucs (MIT), MERT-v1-95M (MIT), Basic Pitch (Apache-2.0), DynaChartView (MIT)
