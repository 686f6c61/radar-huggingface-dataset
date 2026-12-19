# YiChuLau/paxini-tacnet-91hz

## Resumen

TacNet-91Hz es un clasificador táctil de materiales y tipos de pan desarrollado por YiChuLau para los guantes táctiles PaXini PX-6AX GEN4 (4 dedos × 85 taxeles triaxiales a 91 Hz). El modelo resuelve un problema concreto de robótica: identificar el contenido de una bolsa de papel opaca sin ninguna entrada de visión, rechazando señuelos que no son pan, en el contexto de "The Paper Bag Challenge".

La propuesta destaca por su extrema ligereza: 34 KB en la generación 1 y 39 KB en la generación 2, con una latencia de inferencia de 0,26 ms en dispositivos edge y sin dependencias de PyTorch (implementación pura en NumPy). Combina una rama de características físicas interpretables (MLP sobre 28 descriptores de compliance, histéresis, fricción y rugosidad) con una rama temporal de CNN 1D sobre las señales de 91 Hz, más fusión con compuerta OOD de Mahalanobis y aprendizaje online de nuevos objetos en menos de 5 ms.

Es relevante porque demuestra que una arquitectura de menos de 40 KB puede superar a modelos de 29–63 MB (TabPFN-v2, Chronos-T5-tiny) en una tarea táctil real de clasificación con rechazo open-set, lo que la hace viable para robótica de bajo coste y edge computing.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida de dos ramas: MLP de características físicas + CNN 1D sobre series temporales, con fusión y compuerta OOD |
| Parametros totales | No disponible (tamaño de fichero: 34 KB Gen 1, 39 KB Gen 2) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (entrada de 64 muestras temporales por ventana) |
| Tipos de cuantizacion | No aplica (pesos en formato NumPy `.npz`) |
| Idiomas soportados | No disponible (modelo táctil, sin entrada de texto) |
| Licencia | MIT |
| Formato de pesos | NumPy (`.npz`) + metadatos JSON (`paper_bag_tacnet_meta.json`) |

## Arquitectura y entrenamiento

El modelo tiene dos ramas que procesan información complementaria del guante táctil. La rama A es un MLP sobre 28 características físicas invariantes a escala: compliance temprana y de pico (mm²/N), rigidez en 5 etapas según Yuan, microfracturas de corteza en fase de carga a 91 Hz con bandpower FFT en 15–45 Hz, histéresis viscoelástica, relajación, fricción tangencial μ con inversiones stick-slip y rugosidad/coeficiente de variación de los 85 taxeles. La generación 2 enmascara atajos de temporización del colector (`rise_time_s`, `duration_s`, `active_finger_count`) para evitar que el modelo aprenda sesgos del operador. La rama B es una CNN 1D sobre ventanas de (6, 64) normalizadas por pico: `Conv1d(6→24, k=5) → ReLU → Conv1d(24→32, k=3) → ReLU → [GlobalAvgPool, GlobalMaxPool]`.

La fusión concatena las dos ramas (96 dimensiones) y proyecta a un embedding de 32 dimensiones mediante `Linear(96→32) → ReLU`. Sobre ese embedding se aplica una softmax calibrada por temperatura (T=1,74) y una compuerta OOD basada en distancia de Mahalanobis (umbral 9,12) para rechazar objetos fuera de distribución. Además, incorpora aprendizaje online de nivel 1 que permite enrolar un objeto nuevo con 3 toques en menos de 5 ms. El entrenamiento se realizó sobre el dataset `YiChuLau/paxini-paper-bag-tactile-91hz` de 391 episodios, con una validación cruzada entre colectores de 105 episodios bloqueados.

## Capacidades

- Clasificación de tipos de pan y rechazo de señuelos no-pan a partir exclusivamente de señal táctil, sin visión.
- Extracción de características físicas interpretables (compliance, rigidez, histéresis, fricción, rugosidad).
- Procesamiento de series temporales de 91 Hz sobre 4 dedos × 85 taxeles triaxiales.
- Detección open-set de objetos fuera de distribución mediante compuerta de Mahalanobis.
- Aprendizaje online de nuevos objetos con 3 toques en menos de 5 ms.
- Inferencia en edge sin dependencias de PyTorch (solo NumPy).
- Salida con nombre de clase, confianza, estado de QA y texto hablado (`display_name`, `confidence`, `qa_status`, `spoken_text`).
- No soporta tool calling, agentes multi-paso ni capacidades multilingües (no aplica).

## Casos de uso

- Clasificación de pan en líneas de envasado opaco: el modelo identifica el tipo de pan dentro de una bolsa de papel cerrada usando solo el guante táctil, lo que permite inspección sin abrir el envase ni añadir cámaras.
- Rechazo de señuelos en control de calidad: la compuerta OOD de Mahalanobis (umbral 9,12) descarta objetos que no son pan sin necesidad de reentrenar el clasificador, útil en líneas con productos heterogéneos.
- Enrolamiento rápido de nuevos productos: con 3 toques y menos de 5 ms, un operador puede añadir un tipo de pan nuevo al catálogo en producción sin reentrenamiento offline.
- Robótica de manipulación con guantes PaXini PX-6AX GEN4: el modelo se ejecuta en el propio controlador edge (0,26 ms de latencia) y alimenta la política de agarre con la clase identificada.
- Investigación en percepción táctil: al ser puro NumPy y de 34–39 KB, es reproducible en cualquier entorno sin GPU, adecuado para experimentos académicos sobre "The Paper Bag Challenge".
- Sistemas de asistencia con feedback hablado: la salida `spoken_text` permite integrar el clasificador en interfaces de voz para operarios con discapacidad visual o en entornos manos libres.
- Benchmarking de modelos táctiles: sirve como línea base ligera frente a modelos genéricos de series temporales (Chronos-T5-tiny, TabPFN-v2) en tareas de clasificación táctil.

## Benchmarks y rendimiento

| Modelo | Tamaño | Holdout Acc | Macro-F1 | Latencia edge |
|---|---|---|---|---|
| Cámara / VLM (dentro de la bolsa) | — | 0,0% | 0,0% | ~1.200 ms |
| 1-Axis Load Cell (solo Fz) | Baseline | 37,1% | 26,6% | — |
| 3-Axis Resultant Wrench | Baseline | 36,2% | 28,5% | — |
| `amazon/chronos-t5-tiny` + Physics | 34 MB | 38,1% | 27,3% | ~15 ms |
| `Prior-Labs/TabPFN-v2-clf` | 29 MB | 48,6% | 36,4% | 6,8 ms |
| `TabPFN-v2` + `Chronos-T5-Tiny` | 63 MB | 49,5% | 36,0% | ~22 ms |
| `TacNet-91Hz` (Gen 1) | 34 KB | 50,5% | 37,5% | 0,26 ms |
| `TacNet-91Hz` (Gen 2, invariante a colector) | 39 KB | 49,5% (64,0% limpio) | 34,9% (42,9% limpio) | 0,26 ms |

Evaluación sobre 391 episodios con holdout cruzado entre colectores de 105 episodios bloqueados.

## Requisitos de hardware

- VRAM estimada: no aplica; el modelo pesa 34–39 KB y se ejecuta en CPU.
- GPU recomendadas: no requiere GPU; funciona en CPU de cualquier dispositivo edge.
- Cabe en cualquier dispositivo, incluidos microcontroladores con soporte NumPy.
- Opciones de despliegue: Python con NumPy y `huggingface_hub` para descarga; paquete `paxini_grip` (`TacNet91Hz`, `OnlineRecursiveAdapter`, `extract_episode_from_npz`).
- Latencia: 0,26 ms por inferencia en edge; enrolamiento online en menos de 5 ms.

## Comparativa con modelos similares

| Modelo | Tamaño | Holdout Acc | Latencia edge | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TacNet-91Hz (Gen 1) | 34 KB | 50,5% | 0,26 ms | MIT | Hugging Face |
| TacNet-91Hz (Gen 2) | 39 KB | 49,5% (64,0% limpio) | 0,26 ms | MIT | Hugging Face |
| TabPFN-v2-clf | 29 MB | 48,6% | 6,8 ms | No disponible | Hugging Face |
| Chronos-T5-tiny + Physics | 34 MB | 38,1% | ~15 ms | No disponible | Hugging Face |
| TabPFN-v2 + Chronos-T5-tiny | 63 MB | 49,5% | ~22 ms | No disponible | Hugging Face |

TacNet-91Hz ofrece precisión comparable o superior a modelos 700–1.800 veces más grandes, con latencia 26–85 veces menor, a cambio de estar especializado en la tarea táctil concreta.

## Limitaciones y advertencias

- Modelo altamente especializado: entrena y evalúa sobre un único dataset (391 episodios, guantes PaXini PX-6AX GEN4, tarea "The Paper Bag Challenge"); no se ha validado en otros dominios táctiles.
- Precisión absoluta moderada: 49,5–50,5% de exactitud en holdout cruzado entre colectores (64,0% en subconjunto limpio); no es un clasificador de alta fiabilidad para producción sin validación adicional.
- Dependencia del hardware: las características físicas y las ventanas de 91 Hz asumen el guante PX-6AX GEN4; otros sensores requieren recalibración.
- Riesgo de sobreajuste al colector: la generación 1 no enmascara atajos de temporización; la generación 2 los corrige pero reduce la exactitud global.
- Sin datos de sesgo demográfico ni de idioma (no aplica entrada de texto).
- Licencia MIT: permite uso comercial sin restricciones, pero el autor no ofrece garantías ni soporte.
- Repositorio con 0 descargas y 0 likes en el momento de la ficha: ecosistema y validación externa muy limitados.
- El código de inferencia depende del paquete `paxini_grip`, no incluido en el repositorio de Hugging Face.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/YiChuLau/paxini-tacnet-91hz
- Dataset de entrenamiento: https://huggingface.co/datasets/YiChuLau/paxini-paper-bag-tactile-91hz
- Repositorio GitHub: https://github.com/yichulau/paxini-grip
