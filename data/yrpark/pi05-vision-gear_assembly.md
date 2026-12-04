# yrpark/pi05-vision-gear_assembly

## Resumen

`pi05_vision_gear_assembly` es un checkpoint de política robótica (vision-language-action, VLA) derivado de pi0.5 y ajustado mediante LoRA para la tarea de ensamblaje de engranajes (`gear_assembly`) en simulación. Lo publica el usuario `yrpark` como *baseline* de ablación del modelo base OpenVTLA `yrpark/openvtla-gear_assembly`: misma arquitectura, mismos datos y mismos hiperparámetros, pero sin las entradas táctiles de AnyTouch2. El objetivo es aislar la contribución de la modalidad táctil frente a la puramente visual.

El modelo recibe imágenes de cámara de cabeza y de muñeca, el estado del robot y un prompt textual, y produce acciones de horizonte 50. Se entrenó sobre el dataset `openvitac/gear_assembly_gelsight` (100 demostraciones en simulación con sensor GelSight Mini) durante 20 000 pasos con batch efectivo de 64 sobre una NVIDIA B200. El repositorio ocupa 6,3 GB y contiene únicamente el checkpoint final de openpi (pesos de inferencia y estadísticas de normalización).

Es relevante como referencia reproducible para investigación en manipulación con contacto: permite comparar directamente el rendimiento de una política viso-táctil frente a una solo-visión bajo condiciones controladas. La evaluación en simulador del *baseline* está pendiente; el modelo OpenVTLA completo obtuvo 17/20.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | pi0.5 (VLA basada en modelo preentrenado `pi05_base`), ajuste LoRA (gemma_2b_lora + gemma_300m_lora), horizonte de acción 50 |
| Parametros totales | no disponible (repo de 6,3 GB; el modelo base pi0.5 no especifica cifra en la información) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoint openpi en precisión de entrenamiento; no se documentan GGUF ni otras) |
| Idiomas soportados | no disponible (prompts textuales; no se declara cobertura lingüística) |
| Licencia | other |
| Formato de pesos | checkpoint openpi (`19999/params/` para inferencia, `assets/` con estadísticas de normalización; `train_state/` no incluido) |

## Arquitectura y entrenamiento

El modelo es un ajuste LoRA de pi0.5, una política vision-language-action que combina un codificador visual (cámaras de cabeza y muñeca), el estado del robot y un prompt textual para predecir secuencias de acciones con horizonte 50. En esta variante se eliminan por completo los tokens táctiles de AnyTouch2 presentes en el modelo OpenVTLA base; la única diferencia respecto a este es la ausencia de esa modalidad, manteniendo idénticos datos, modelo e hiperparámetros.

El entrenamiento se realizó durante 20 000 pasos con batch 64 (`--grad-accum-steps 1`; el modelo base usó 16 x 4 en una RTX 3090, con el mismo batch efectivo), semilla 42, scheduler coseno con LR de 5e-5 a 5e-6 y warmup de 1 000 pasos. Se empleó una NVIDIA B200 con un tiempo total de aproximadamente 12,5 horas (2026-11-28 10:13 a 22:46 KST). La pérdida final de entrenamiento se situó en 0,0003-0,0004 en los últimos pasos registrados (hasta el paso 19 950). Las estadísticas de normalización son idénticas a las del modelo OpenVTLA base.

## Capacidades

- Predicción de acciones robóticas de horizonte 50 a partir de observaciones visuales (cámara de cabeza y de muñeca).
- Condicionamiento por prompt textual para especificar la tarea.
- Integración del estado del robot como entrada adicional.
- Ejecución mediante el servidor de políticas de openpi (`scripts/serve_policy.py`) con configuración `pi05_vision_gear_assembly`.
- Diseñado específicamente para la tarea de ensamblaje de engranajes en simulación con sensor GelSight Mini.
- No incorpora entrada táctil (a diferencia del modelo OpenVTLA base).
- No se documentan capacidades de tool calling, razonamiento multi-paso, multilingüismo ni otras modalidades.

## Casos de uso

- Ablación controlada en investigación: sirve como referencia solo-visión para cuantificar la aportación de la modalidad táctil comparando sus resultados con los de `yrpark/openvtla-gear_assembly` (17/20) bajo datos e hiperparámetros idénticos.
- Reproducción de experimentos: el checkpoint y el log completo de entrenamiento (`train_log.txt`) permiten replicar el ajuste con el código `tactile_base` en el commit 515e189.
- Desarrollo de políticas de ensamblaje en simulación: desplegable con `deploy_pi05_vision_gear_assembly.yml` (`send_tactile: false`) para probar el pipeline de inferencia antes de incorporar sensores táctiles.
- Punto de partida para ajuste fino: al ser un LoRA sobre `pi05_base`, puede reutilizarse como inicialización para otras tareas de manipulación con cámaras de cabeza y muñeca.
- Evaluación de infraestructura de serving: útil para medir latencia y throughput del servidor openpi en hardware concreto antes de escalar a modelos más pesados.
- Docencia y divulgación: ejemplo minimalista de pipeline VLA completo (datos, entrenamiento, checkpoint, serving) para explicar arquitecturas de políticas robóticas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La evaluación en simulador del *baseline* está pendiente según la model card; el modelo OpenVTLA base, con entrada táctil, obtuvo 17/20 en la misma tarea.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el repo de 6,3 GB incluye pesos de inferencia y estadísticas, pero no se documenta el consumo en GPU.
- GPU de entrenamiento documentada: 1x NVIDIA B200 (aproximadamente 12,5 horas para 20 000 pasos).
- GPU de referencia del modelo base: el OpenVTLA base se entrenó con 16 x 4 de acumulación en una RTX 3090, lo que sugiere que el ajuste LoRA es viable en GPUs de consumo, aunque no se confirma para esta variante.
- Despliegue: servidor de políticas de openpi mediante `uv run scripts/serve_policy.py policy:checkpoint`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de política).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Modalidad | Datos | Resultado simulación | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `yrpark/pi05-vision-gear_assembly` (este) | Solo visión (cabeza + muñeca) + estado + prompt | `openvitac/gear_assembly_gelsight`, 100 demos | Pendiente | other | Hugging Face |
| `yrpark/openvtla-gear_assembly` | Visión + táctil (AnyTouch2) + estado + prompt | Mismos datos e hiperparámetros | 17/20 | other | Hugging Face |
| pi0.5 (`pi05_base`) | Visión + lenguaje + acciones | Preentrenamiento no detallado | no disponible | no disponible | Referenciado como base |

La comparación directa entre este modelo y el OpenVTLA base es la más informativa, ya que comparten datos, arquitectura e hiperparámetros y solo difieren en la presencia de tokens táctiles.

## Limitaciones y advertencias

- Modelo de investigación sin evaluación publicada: el resultado en simulador está pendiente, por lo que no puede afirmarse su rendimiento real.
- Entrenado exclusivamente en simulación con 100 demostraciones de una única tarea (ensamblaje de engranajes); la generalización a otras tareas o al mundo real no está demostrada.
- La ausencia de entrada táctil limita tareas que requieren control de fuerza o contacto fino, que es precisamente lo que la ablación pretende medir.
- Licencia `other`: no se especifican términos de uso comercial; debe consultarse antes de cualquier despliegue productivo.
- No se documentan sesgos, cobertura idiomática ni comportamiento ante prompts fuera de distribución.
- El checkpoint no incluye `train_state/`, por lo que no es posible reanudar el entrenamiento desde él, solo inferencia o ajuste adicional.
- Riesgo de alucinación no aplicable en el sentido textual, pero sí de acciones erróneas fuera de la distribución de entrenamiento.
- Sin descargas ni validación de la comunidad (0 descargas, 0 likes en el momento de la consulta).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yrpark/pi05-vision-gear_assembly
- Modelo OpenVTLA base: https://huggingface.co/yrpark/openvtla-gear_assembly
- Repositorio de código `tactile_base`: https://github.com/YuriPark0123/tactile_base
