# skkyshine/handoff

## Resumen

`skkyshine/handoff` es un paquete de modelos para robótica de manipulación publicado en Hugging Face, orientado a una tarea concreta de relé (hand-off) sobre un brazo Franka Panda real: recoger una taza transparente y depositarla sobre una lámina amarilla. No es un modelo de lenguaje ni un VLA generalista, sino la combinación de dos componentes entrenados de forma independiente: un ensemble de modelos de flow matching condicional que predicen la pose de la mano poco antes del agarre y poco antes de la colocación, y un checkpoint de pi0.5 (PaliGemma) afinado con LoRA que ejecuta el contacto final de extremo a extremo.

La propuesta técnica es un esquema híbrido entre planificación aprendida y control de extremo a extremo: el modelo de hand-off predice una pose objetivo en el frame `panda_link0`, un movimiento scriptado lleva la mano hasta ella y la política pi0.5 se encarga del tramo de contacto. El repositorio ocupa 19,2 GB, de los cuales unos 18 GB corresponden a los tres checkpoints de pi0.5 (6 GB cada uno) y solo 156 MB a los tres ensembles de hand-off (52 MB cada uno).

Es relevante ahora porque documenta con detalle inusual los datos, las métricas de validación y los límites de un sistema de manipulación real, incluyendo errores de validación cruzada con intervalos bootstrap. Conviene subrayar que, según la propia model card, ninguno de los modelos se ha ejecutado todavía sobre el robot: todas las cifras son offline.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Híbrida: ensemble de 10 modelos de flow matching condicional (hand-off) + pi0.5 (PaliGemma: SigLIP + Gemma) con LoRA para la política de contacto |
| Parámetros totales | 467 M parámetros entrenables en el fine-tuning de pi0.5 (LoRA rank 16 y 32 en ambas torres Gemma, encoder SigLIP completo y proyecciones de acción y tiempo); total del checkpoint base no disponible |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de contexto textual; la política usa horizonte de acción de 10 pasos) |
| Tipos de cuantización | No disponible; pesos en PyTorch (`.pt`) y checkpoints openpi (sin GGUF ni cuantizaciones publicadas) |
| Idiomas soportados | No disponible (la entrada es un prompt de texto fijo en inglés: `pick the transparent cup and put it completely on the yellow plane`) |
| Licencia | No disponible en el repositorio; los pesos de pi0.5 derivan del checkpoint base openpi pi0.5 (PaliGemma), por lo que aplican sus términos, incluidos los Términos de Uso de Gemma |
| Formato de pesos | PyTorch (`.pt` para los flow matching; `params/` y `assets/norm_stats/` para pi0.5) |

## Arquitectura y entrenamiento

El componente de hand-off es un ensemble de 10 modelos de flow matching condicional (`flow_s0.pt` a `flow_s9.pt`), variante `align_none+griprel+foot`, con 800 épocas por miembro. Cada miembro recibe, a partir de una única captura RGB-D tomada antes de que el robot se mueva: la nube de puntos del objeto (para agarre) o del receptor (para colocación) en el frame `panda_link0`, su centroide y la huella de la silueta, la distancia antes del contacto (entrenada con 4, 6, 8, 10 y 12 cm) y, en el caso de colocación, la pose de la mano en el momento del cierre del gripper. La detección de objeto y receptor se hace con Grounding DINO base y SAM 2.1 small; no se lee pose explícita del objeto. La salida es la pose de `panda_hand_tcp` en `panda_link0` a esa distancia antes del cierre o apertura: cada miembro genera 64 muestras y se toma la media del modo más denso; para colocación se elige el modo denso que requiere menos giro de muñeca respecto al agarre.

Los datos de entrenamiento son 40 demostraciones teleoperadas a 10 Hz: 10 de la tarea de la taza grabadas en 2026-11 con la D455 y calibraciones mano-ojo registradas, y 30 de una grabación anterior (taza, grapadora y rotulador, 10 cada una; solo cámara frontal y calibración estimada). Las claves cubren `grasp|cup`, `grasp|stapler`, `grasp|highlighter`, `place|cup>yellow_sheet`, `place|stapler>yellow_sheet` y `place|highlighter>turquoise_cup`.

El componente pi0.5 (`pi05_relay_cup/2999`) se afina desde el modelo base openpi pi0.5 sobre las 10 demostraciones de taza de 2026-11 (2.053 frames). Se entrenan adaptadores LoRA en ambas torres Gemma (rank 16 y 32), el encoder de imagen SigLIP completo y las proyecciones de acción y tiempo, 467 M parámetros en total, manteniendo congelados los pesos de Gemma. Hiperparámetros: horizonte de acción 10, estado continuo, batch 24, 3.000 pasos, AdamW con schedule coseno (200 pasos de warm-up, pico 5e-5, bajada a 1e-6), sin EMA. Las entradas son la imagen frontal D435i recortada a las columnas 240:960, la imagen de muñeca, el estado `[x y z qx qy qz qw width]` de `panda_hand_tcp` en `panda_link0` (con qx >= 0) y el prompt fijo. La salida son 10 acciones de 7 valores: delta en frame base (`p += a[:3]`, `R = exp(a[3:6]) R`) y comando absoluto de gripper (> 0,5 cerrado).

## Capacidades

- Predicción de pose de pre-agarre y pre-colocación de la mano a partir de una sola captura RGB-D, con distancias antes del contacto de 4 a 12 cm.
- Agarre de objetos y colocación sobre superficies o receptores, con selección del modo de muestreo que minimiza el giro de muñeca en colocación.
- Detección de objetos y receptores mediante Grounding DINO base y SAM 2.1 small (sin pose explícita del objeto).
- Política visomotora de extremo a extremo para el tramo de contacto, con entrada de imagen frontal, imagen de muñeca, estado propioceptivo y prompt textual.
- Salida de acciones cartesianas delta con comando de gripper, en horizonte de 10 pasos.
- Generalización limitada a las categorías de objeto incluidas en entrenamiento: taza, grapadora y rotulador.
- No dispone de tool calling, function calling, razonamiento multi-paso textual, capacidades multilingües ni modo de pensamiento; no es un modelo de lenguaje.

## Casos de uso

- Recogida y depósito de piezas en una celda robotizada: el ensemble de hand-off predice la pose de pre-agarre a 4-12 cm del objeto y un movimiento scriptado lleva la mano hasta ahí, reduciendo la necesidad de planificación geométrica precisa en el tramo de aproximación.
- Manipulación de objetos transparentes: la taza del caso de referencia es transparente, un escenario donde la percepción geométrica clásica suele fallar; el uso de nube de puntos más detección semántica con Grounding DINO y SAM 2.1 aporta robustez.
- Relé entre estaciones (hand-off relay): el sistema está diseñado para encadenar agarre, transporte y colocación en una misma secuencia, con la política pi0.5 gestionando el contacto final en cada extremo.
- Investigación en políticas VLA con presupuesto de cómputo reducido: el fine-tuning de solo 467 M parámetros sobre un base congelado permite reproducir el ajuste con 10 demostraciones y 2.053 frames en hardware modesto.
- Prototipado de esquemas híbridos aprendido-scriptado: sirve como referencia para evaluar cuánto aporta un predictor de waypoints frente a un control puramente de extremo a extremo en tareas de contacto.
- Evaluación de calibración mano-ojo y de configuración de cámaras: el repositorio incluye tres variantes del mismo modelo (cámara lateral D455, frontal D435i y ambas), lo que permite comparar el efecto de la disposición de sensores en la precisión de la pose predicha.
- Docencia y reproducción de experimentos de robótica: los documentos `TRAINING.md` y `REAL_EXPERIMENT.md` detallan datos y ajustes, lo que facilita la replicación del pipeline en un laboratorio con un Franka Panda.

## Benchmarks y rendimiento

Los únicos datos publicados son errores de validación cruzada de 5 folds sobre los 20 hand-offs de taza de la grabación de 2026-11, medidos como distancia mediana a la mano del demostrador. No hay resultados de MMLU, HumanEval ni GSM8K, ya que no es un modelo de lenguaje.

| Modelo | 4 cm antes del contacto | 8 cm antes del contacto |
|---|---|---|
| D455 (`secondary`) | 3,4 cm [2,7; 5,9] | 4,5 cm [3,7; 7,1] |
| Frontal (`main`) | 3,6 cm [3,0; 5,4] | 4,6 cm [3,9; 6,4] |
| Ambas cámaras | 3,6 cm [2,9; 5,1] | 4,8 cm [3,9; 6,2] |
| Media por clave, D455 (sin aprendizaje) | 3,9 cm | 6,2 cm |

Los corchetes son intervalos bootstrap del 95 %. Los errores de rotación están entre 1 y 5 grados. Con solo 20 hand-offs, las cámaras no se distinguen estadísticamente. Parte del error proviene de las demostraciones: en 2 de 10 demos la mano cerró en el lado lejano del borde de la taza y las trayectorias de aproximación varían.

Para pi0.5, en los frames de entrenamiento, el chunk predicho a 1 s del paso 2999 termina a 3,6 mm del registrado y su comando de gripper coincide en el 99,7 % de los pasos. Los pasos 1000 y 2000 no se verificaron offline.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. Los tres checkpoints de pi0.5 ocupan 6 GB cada uno en disco (sin estado del optimizador); el ensemble de hand-off, 52 MB por variante. La inferencia de pi0.5 requiere cargar el modelo base PaliGemma más los adaptadores, por lo que el consumo de VRAM supera el tamaño del checkpoint.
- GPU recomendadas: no especificadas por el autor. Por el tamaño del base PaliGemma y el uso de SigLIP, es razonable esperar GPUs de datacenter (A100, H100) para despliegue, aunque no hay medición publicada.
- ¿Cabe en GPU de consumo? No disponible; no se han publicado requisitos ni pruebas en RTX 4090 u otras consumer.
- Opciones de despliegue: el código de servicio no está en este repositorio; vive en el repositorio de despliegue del laboratorio (`vla_panda_project`, rama `feat/handoff-waypoints`), con `src/handoff/` para el servidor de hand-off y `src/deployment/episode_manager.py --handoff-url` para el relé. Los checkpoints de pi0.5 se sirven con la configuración openpi `pi05_relay_cup_lora`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos en la información disponible. Como referencias conceptuales de la misma categoría podrían citarse políticas VLA como openpi pi0.5 (del que este checkpoint deriva por fine-tuning) o modelos de difusión para generación de poses de agarre, pero no hay datos comparativos en el repositorio que permitan una tabla rigurosa.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `skkyshine/handoff` | 467 M entrenables en pi0.5 + ensemble de 10 flow matching | No aplica | Error de pose 3,4-4,8 cm (CV 5 folds) | No disponible; aplican términos de Gemma | Hugging Face |
| openpi pi0.5 (base) | No disponible | No aplica | No disponible | Términos de Gemma | Repositorio openpi |
| Otros modelos de agarre | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Ninguno de los modelos se ha ejecutado sobre el robot: todas las métricas son offline y no hay validación en hardware real.
- Solo la tarea de la taza cuenta con datos de la cámara nueva, y proceden de 10 demostraciones, un volumen muy reducido.
- Los modelos de hand-off asumen que las cámaras están donde estaban en las grabaciones; el detector solo acepta cajas en la parte de la imagen correspondiente a la mesa de trabajo.
- El error de pose de 3,4-4,8 cm es del orden del tamaño de un objeto pequeño; en 2 de 10 demos el agarre se produjo en el lado lejano del borde de la taza, lo que sugiere sensibilidad a la variabilidad de las demostraciones.
- El alcance de objetos está limitado a taza, grapadora y rotulador, y el de receptores a la lámina amarilla y la taza turquesa.
- Riesgo de alucinación en el sentido de predicciones de pose plausibles pero incorrectas: el ensemble devuelve una media del modo más denso, sin garantía de factibilidad cinemática.
- Restricciones de licencia: el repositorio no declara licencia; los pesos de pi0.5 derivan del checkpoint base openpi pi0.5 (PaliGemma), por lo que se aplican sus términos, incluidos los Términos de Uso de Gemma. Verificar antes de cualquier uso comercial.
- El código de servicio y despliegue no está en este repositorio, lo que dificulta la reproducibilidad sin acceso al repositorio del laboratorio.
- El prompt de la política es fijo en inglés; no hay soporte multilingüe documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/skkyshine/handoff
- Documento de entrenamiento: `TRAINING.md` (en el repositorio de Hugging Face)
- Documento del experimento real: `REAL_EXPERIMENT.md` (en el repositorio de Hugging Face)
- Repositorio de despliegue del laboratorio: `vla_panda_project`, rama `feat/handoff-waypoints` (no se proporciona URL)
- openpi (base pi0.5 y configuración `pi05_relay_cup_lora`): no se proporciona URL en la información disponible
- Grounding DINO base y SAM 2.1 small: no se proporcionan URL en la información disponible
- Paper, blog o demo adicionales: no disponibles
