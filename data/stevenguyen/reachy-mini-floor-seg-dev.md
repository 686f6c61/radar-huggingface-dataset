# SteveNguyen/reachy-mini-floor-seg-dev

## Resumen

`SteveNguyen/reachy-mini-floor-seg-dev` es un repositorio de modelos de segmentación de suelo en desarrollo para el robot Reachy Mini, publicado por el usuario SteveNguyen. No es un modelo de lenguaje ni un modelo fundacional: es un conjunto de checkpoints de un segmentador semántico binario (suelo / no suelo) pensado para navegación robótica, con una salida auxiliar que detecta "suelo bajo obstáculos" (la etiqueta `under`).

La arquitectura es LR-ASPP con backbone MobileNetV3 y entrada de 320 x 192 píxeles, exportada a ONNX para inferencia en el robot. El entrenamiento se realiza sobre renders sintéticos de casas ProcTHOR-10K (conjuntos `thor_v1`, `thor_v2` y `thor_v3`) y se valida tanto en validación sintética como en dos conjuntos reales privados de 50 y 75 fotogramas etiquetados a mano.

El repositorio se describe explícitamente como versiones de trabajo, no como una release. El autor indica que la versión recomendada para navegación es `v10c_crossdoor`, publicada en el repositorio `pollen-robotics/floor_seg`, y que este repositorio debe usarse solo como referencia de desarrollo. Su relevancia es acotada: es un caso práctico de segmentación de suelo de bajo coste computacional para robótica móvil, no un modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LR-ASPP con backbone MobileNetV3 (variantes Small y Large) |
| Parametros totales | 3,2 M en la variante MobileNetV3-Large (`v6_mix_large`); no disponible para el resto |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, no de texto) |
| Tipos de cuantizacion | no disponible (exportación a ONNX; no se documentan cuantizaciones) |
| Idiomas soportados | no disponible (modelo de segmentación de imagen) |
| Licencia | Apache 2.0 |
| Formato de pesos | `best.pt` y `last.pt` (state dict de PyTorch), `floor.onnx` (exportación de `best.pt`), `metrics.jsonl` |
| Entrada | Imagen de 320 x 192 píxeles |
| Salidas | 3 canales de logits: 0-1 suelo (softmax sobre estos dos), 2 `under` (sigmoid, significativo en píxeles de suelo) |
| Regla de decisión | Drivable = floor > 0,7 y not under > 0,5 |
| Tamano del repo | 0,1 GB |

## Arquitectura y entrenamiento

El modelo es un segmentador semántico ligero basado en LR-ASPP (Low-Resolution ASPP) con backbone MobileNetV3, diseñado para inferencia en tiempo real en hardware de robot. La entrada es de 320 x 192 píxeles y la salida tiene tres canales de logits: dos para la clasificación binaria suelo / no suelo (softmax) y un tercero para la etiqueta `under` (sigmoid), que marca suelo con algo a menos de 0,45 m por encima, obtenido a partir de un render de profundidad ascendente de la escena.

El entrenamiento usa renders sintéticos de casas ProcTHOR-10K generados con `floor_seg.thor_render`. El conjunto `thor_v1` contiene 9.929 vistas de cámara baja con etiquetas suelo / no suelo. `thor_v2` añadió vistas de tablero de mesa y la regla "suelo bajo mueble bajo = no suelo", pero se abandonó porque el modelo empezó a dudar del suelo abierto. `thor_v3` añade escenas nuevas, desorden sobre el suelo, vistas de tablero y el mapa `_under.png`. La validación usa casas con índice % 10 == 0, nunca vistas en entrenamiento. Todos los modelos se entrenaron 30 épocas con retexturizado de suelo (`--tex`). El comando de entrenamiento documentado para `v7_floor_under` es:

```bash
python -m floor_seg.train --data data/synth/thor_v1 data/synth/thor_v3 --kinds floor \
    --out models/floor_v7_floor_under --tex data/textures/ambientcg --under
```

## Capacidades

- Segmentación binaria de suelo en imágenes RGB de 320 x 192 píxeles.
- Salida auxiliar `under` para detectar suelo con obstáculos por encima (mesas, muebles bajos).
- Regla de decisión configurable: `drivable = floor > 0,7 and not under > 0,5`.
- Exportación a ONNX (`floor.onnx`) para despliegue en el robot.
- Evaluación integrada mediante `floor_seg.eval_real --groups` sobre conjuntos reales agrupados por dificultad.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo de visión puro.
- No dispone de modo de razonamiento ni de etiquetas think.

## Casos de uso

- Navegación autónoma del robot Reachy Mini: el modelo segmenta el suelo transitable en cada fotograma y, combinado con la regla `drivable = floor > 0,7 and not under > 0,5`, permite al planificador de movimiento evitar obstáculos bajos como patas de cama o marcos de puerta. En simulación en bucle cerrado (16 casas, misma semilla), `v7_floor_under` recorrió 4,19 m de media frente a 3,43 m de la versión B y esquivó el marco de cama con el que B colisionó.
- Detección de umbrales y escalones en interiores: la versión `v8` con aumentos de estructura mejoró el IoU en puertas (`doorstep`: 0,932 -> 0,955) y en zonas bloqueadas (0,931 -> 0,957), lo que la hace útil para robots que deben cruzar umbrales sin confundirlos con obstáculos.
- Evitación de suelo bajo muebles: la salida `under` permite marcar como no transitable el suelo que queda bajo mesas o camas, aunque el modelo tiene un coste de ~0,005 de IoU en la tarea principal por incluir esta cabeza.
- Validación de pipelines de percepción en robótica: el repositorio incluye `metrics.jsonl` por época y scripts de evaluación agrupada por dificultad, útil para comparar recetas de entrenamiento antes de publicar una release.
- Prototipado de segmentación de suelo con datos sintéticos: el flujo `thor_render` + `floor_seg.train` permite generar y entrenar modelos nuevos sin necesidad de etiquetar fotogramas reales.
- Investigación sobre brecha sim-a-real: el repositorio documenta explícitamente qué aumentos ayudan (franjas de umbral) y cuáles perjudican (cambios de nivel pequeños, sol y brillos especulares), lo que lo convierte en un caso de estudio para diseño de aumentos en segmentación robótica.

## Benchmarks y rendimiento

Resultados de validación sintética y real documentados en la model card:

| Carpeta | Datos | Salidas | IoU suelo val sintética | IoU suelo real, cutoff 0,5 / 0,7 |
|---|---|---|---|---|
| B (`floor_v3_neg`, solo local) | thor_v1 | floor | 0,947 | 0,911 / 0,896 |
| `v5_under` | thor_v3 | floor + under | 0,933 | 0,822 / 0,773 |
| `v6_mix_small` | thor_v1 + thor_v3 | floor + under | 0,940 | 0,870 / 0,829 |
| `v6_mix_large` (MobileNetV3-Large, 3,2 M) | thor_v1 + thor_v3 | floor + under | 0,953 | 0,875 / 0,839 |
| `v7_floor_under` | thor_v1 + thor_v3 (sin vistas de mesa) | floor + under | 0,946 | 0,889 / 0,877 |
| `v7_floor_only` | igual que `v7_floor_under` | floor | 0,951 | 0,895 / 0,873 |

Conjunto real de 75 fotogramas agrupados por dificultad (cutoff 0,5), comparativa `v7` frente a `v8`:

| Grupo (fotogramas) | v7 IoU (falso suelo / suelo perdido) | v8 IoU (falso suelo / suelo perdido) |
|---|---|---|
| Todos (75) | 0,946 (2,7 / 2,9 %) | 0,930 (3,2 / 4,1 %) |
| doorstep (7) | 0,932 (1,8 / 5,0 %) | 0,955 (1,8 / 2,7 %) |
| blocked (5) | 0,931 (1,0 / 5,7 %) | 0,957 (1,7 / 2,2 %) |
| doorstep_rough (3) | 0,869 (0,5 / 12,7 %) | 0,749 (0,3 / 24,8 %) |
| plinth (3) | 0,743 (14,2 / 3,3 %) | 0,713 (16,1 / 4,3 %) |
| ordinary (15) | 0,973 (2,2 / 0,9 %) | 0,954 (3,8 / 1,5 %) |
| passage (26) | 0,962 (2,3 / 1,8 %) | 0,951 (2,6 / 2,7 %) |

Rendimiento de la salida `under` de `v7_floor_under` en validación `thor_v3` (892 vistas de suelo):

| Metrica | Cutoff 0,3 | Cutoff 0,5 |
|---|---|---|
| IoU estricto / precision / recall | 0,402 / 0,59 / 0,56 | 0,358 / 0,73 / 0,41 |
| IoU laxo / precision (falsa alarma bajo algo < 1 m no cuenta) | 0,437 / 0,67 | 0,373 / 0,80 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) porque el modelo no es de lenguaje.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con 3,2 M de parámetros en la variante Large, el modelo cabe holgadamente en cualquier GPU consumer (por debajo de 1 GB en fp32, y mucho menos en ONNX).
- GPU recomendadas: no se especifican; por tamaño, cualquier GPU consumer (RTX 3060, RTX 4090) o incluso CPU es suficiente para inferencia a 320 x 192.
- Cabe en GPU consumer: sí, en cualquier GPU moderna; también en CPU y en hardware embebido del robot.
- Opciones de despliegue: ONNX Runtime (`floor.onnx`), PyTorch (`best.pt`); no se documentan vLLM, llama.cpp, Ollama ni TGI porque no es un modelo de lenguaje.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se han encontrado modelos comparables en la información proporcionada. El repositorio de release asociado es `pollen-robotics/floor_seg` (versión `v10c_crossdoor`), que el autor recomienda usar en lugar de este repositorio de desarrollo. No hay datos de benchmarks frente a otros segmentadores de suelo robóticos en la información disponible.

## Limitaciones y advertencias

- El repositorio es de desarrollo, no una release: el autor recomienda usar `pollen-robotics/floor_seg` (`v10c_crossdoor`) para navegación.
- Los conjuntos de validación reales (50 y 75 fotogramas) son privados y nunca se publicaron, por lo que los resultados reales no son reproducibles externamente.
- Las columnas de IoU sintético no son comparables entre grupos de versiones (v5 y v6 incluyen vistas de mesa; v7 no).
- Las vistas de tablero de mesa perjudican el rendimiento en suelo real: etiquetan como no suelo el suelo visible bajo la mesa.
- La cabeza `under` cuesta aproximadamente 0,005 de IoU en la tarea principal y no se ha comprobado en fotogramas reales (no hay etiquetas `under` reales).
- Los aumentos de estructura de `v8` introdujeron atajos: los cambios de nivel pequeños (2-8 cm) enseñaron al modelo a rechazar puertas planas (IoU 0,97 -> 0,46 en un caso de terracota tras umbral de baldosa blanca), y el sol y los brillos especulares enseñaron "brillante = suelo", provocando falsos positivos en zócalos blancos.
- Peor rendimiento en zócalos de pared (14 % de falso suelo a cutoff 0,5 en `v7`) y en umbrales (5-13 % de suelo perdido).
- La salida `under` tiene IoU estricto bajo (0,358-0,402) y la mayoría de discrepancias están en contornos (a menos de 6 píxeles del borde de la etiqueta) y en mesas pequeñas (0,45-1 m) clasificadas como `under`.
- Licencia Apache 2.0: permite uso comercial con atribución y sin garantías; el modelo se distribuye "tal cual".
- No hay información sobre sesgos, idiomas ni alucinación porque no es un modelo de texto.

## Enlaces

- Repositorio de desarrollo: https://huggingface.co/SteveNguyen/reachy-mini-floor-seg-dev
- Release recomendada: https://huggingface.co/pollen-robotics/floor_seg
- Repositorio de código `floor_seg`: mencionado en la model card como `floor_seg` repo, sin URL explícita en la información proporcionada.
- No se han encontrado papers, blogs ni demos adicionales en la información proporcionada.
