# WeiChow/Rethink-Model

## Resumen

Rethink-Model es un repositorio de checkpoints publicado por WeiChow que acompaña al artículo "Rethinking On-Policy Distillation in Diffusion Models: Phenomenology and Insights" (PrefixOPD). No es un modelo generativo independiente, sino una colección de 78 paquetes de adaptadores LoRA y edit-adapter (7,188 GB, 218 archivos) organizados por rol, backbone, ruta de tarea y variante de entrenamiento, pensados para reproducir experimentos de destilación on-policy en modelos de difusión.

Los adaptadores se montan sobre dos backbones fijados: SD3.5-Medium de Stability AI (44 checkpoints) y la versión original no-Turbo de Z-Image de Tongyi-MAI (34 checkpoints). Incluye profesores especialistas de SFT y de RL, estudiantes de destilación on-policy multi-profesor (DanceOPD, DiffusionOPD, Flow-OPD) y políticas de recompensa y RL conjunto dentro y entre interfaces.

Su relevancia radica en que PrefixOPD reduce el coste de entrenamiento entre un 40,8 % y un 44,5 % en GPU-horas frente a DanceOPD con rollout completo, manteniendo o mejorando las métricas de edición y texto-a-imagen en las 13 rutas del benchmark Rethink-Bench. Todo el material se publica bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores LoRA y edit-adapter sobre modelos de difusión con flow matching (SD3.5-Medium y Z-Image) |
| Parametros totales | No disponible (depende del backbone; los adaptadores son LoRA de rango 32, 64 o 96) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de imagen) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (etiqueta `en` en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | `pytorch_lora_weights.safetensors` y `EDIT_ADAPTER.safetensors` (safetensors); librería `diffusers` |

## Arquitectura y entrenamiento

El repositorio contiene 78 bundles descomprimidos de LoRA y edit-adapter. Cada bundle incluye `pytorch_lora_weights.safetensors`, un `TEACHER_CARD.json` y, en las rutas I2I y MI2I, un `EDIT_ADAPTER.safetensors`. Un `MODEL_INDEX.json` mapea identificadores de checkpoint a directorios y backbones, en correspondencia con `src/resources/model_registry.json` del repositorio de código.

La distribución por categoría es la siguiente: 26 profesores especialistas de SFT (2,66 GB, rango 32, 13 por backbone: `general-i2i`, `general-mi2i` y 11 especialistas de tarea); 22 profesores especialistas de RL (2,36 GB, rango 64, 11 por backbone repartidos en 5 rutas T2I, 3 I2I y 3 MI2I); 20 estudiantes OPD consolidados (1,05 GB, rango 32, con variantes `final` y `time-matched`); y 10 políticas de recompensa y RL conjunto (1,13 GB, incluyendo `e5/E5-B/UR2B/edit-r2` con rango 96).

Los backbones están fijados a commits concretos: SD3.5-Medium en `b940f670` (40 pasos, CFG 4.5, 512×512) y Z-Image no-Turbo en `04cc4abb` (50 pasos, CFG 4.0, 512×512). El entrenamiento se realizó con 8 GPU NVIDIA H100-80GB y los datos de entrenamiento son 33.000 pares del dataset `WeiChow/Rethink-Train`. La innovación principal es PrefixOPD, una variante de destilación on-policy que reduce el coste de rollout completo manteniendo las métricas de edición y generación.

## Capacidades

- Generación de texto a imagen (T2I) mediante adaptadores sobre SD3.5-Medium y Z-Image.
- Edición de imagen (I2I) con edit-adapter dedicado.
- Composición multi-imagen (MI2I) en las rutas específicas del repositorio.
- Destilación on-policy multi-profesor con tres variantes de estudiante: DanceOPD, DiffusionOPD y Flow-OPD.
- Mezclas de tareas `TI` y `TIM` para estudiantes consolidados.
- Políticas de recompensa dentro de interfaz (E5-A: pickscore, clipscore, hpsv2.1, direct) y entre interfaces (E5-B: UR2B, EC4).
- Soporte de flow matching como paradigma de difusión.
- No dispone de tool calling, agentes, razonamiento multi-paso ni capacidades de audio o vídeo.

## Casos de uso

- Reproducción de experimentos de destilación on-policy: cargar los checkpoints de profesores SFT y RL junto con los estudiantes OPD para replicar las tablas del artículo PrefixOPD sobre Rethink-Bench, usando los backbones fijados a los commits indicados.
- Investigación en destilación multi-profesor: combinar los 26 profesores SFT y 22 profesores RL por backbone para estudiar cómo afecta la mezcla de profesores al estudiante consolidado en las rutas TI y TIM.
- Edición de imagen con adaptadores especializados: aplicar los bundles `general-i2i` o los 11 especialistas de tarea sobre SD3.5-Medium o Z-Image para tareas de edición concretas, con el edit-adapter incluido en cada bundle.
- Composición multi-imagen: usar los bundles MI2I con `EDIT_ADAPTER.safetensors` para combinar varias imágenes de entrada en una salida coherente, evaluando con las métricas de estructura y edición mínima del benchmark.
- Fine-tuning con recompensa: emplear las políticas E5-A (pickscore, clipscore, hpsv2.1, direct) como señal de recompensa dentro de interfaz para ajustar generadores T2I, o E5-B (UR2B, EC4) para recompensas entre interfaces.
- Estudio de eficiencia computacional: comparar el coste en GPU-horas de PrefixOPD frente a DanceOPD con rollout completo usando los checkpoints `final` y `time-matched` de los estudiantes, con los datos de entrenamiento de 33.000 pares.
- Base para desarrollo de pipelines de difusión personalizados: integrar los LoRA en `diffusers` sobre los backbones SD3.5-Medium o Z-Image para construir flujos de edición y generación reproducibles con versiones fijadas.

## Benchmarks y rendimiento

Resultados de la Tabla 3 del artículo (PrefixOPD), entrenados con 8 GPU H100-80GB y evaluados en `WeiChow/Rethink-Bench`:

| Setting | Method | GPU-h ↓ | Edit (3-rt) ↑ | Structure ↑ | Edit Min ↑ | T2I Mean ↑ |
|---|---:|---:|---:|---:|---:|---:|
| SD3.5-M TI | DanceOPD (full rollout) | 15,5 | 1,811 | 1,423 | 0,870 | 0,694 |
| SD3.5-M TI | PrefixOPD | 8,6 (−44,5 %) | 2,091 (+15,5 %) | 1,759 (+23,6 %) | 1,120 (+28,7 %) | 0,719 (+3,7 %) |
| SD3.5-M TIM | DanceOPD (full rollout) | 23,3 | 3,191 | 2,864 | 1,790 | 0,722 |
| SD3.5-M TIM | PrefixOPD | 13,8 (−40,8 %) | 3,512 (+10,1 %) | 3,248 (+13,4 %) | 2,090 (+16,8 %) | 0,741 (+2,6 %) |
| Z-Image TI | DanceOPD (full rollout) | 17,8 | 3,623 | 3,184 | 2,110 | 0,978 |
| Z-Image TI | PrefixOPD | 9,9 (−44,4 %) | 4,052 (+11,8 %) | 3,772 (+18,5 %) | 2,570 (+21,8 %) | 0,989 (+1,1 %) |

Según la model card, en las 13 rutas de SD3.5-M TI, PrefixOPD eleva el T2I Mean un +3,7 %, el I2I Mean entrenado un +16,2 % y el Editing Mean global de ocho rutas un +9,3 %, superando hasta un +17,4 % a baselines con el mismo cómputo.

## Requisitos de hardware

- No se indica VRAM específica para inferencia en la información disponible; depende del backbone (SD3.5-Medium o Z-Image) y del pipeline de difusión empleado.
- Entrenamiento de referencia: 8 GPU NVIDIA H100-80GB.
- No se especifican GPU consumer compatibles; el tamaño de los LoRA (rango 32 a 96) es reducido, pero la inferencia requiere cargar el backbone completo.
- Despliegue: los pesos están en formato `safetensors` y la librería declarada es `diffusers`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Rethink-Model (este) | Colección de LoRA y edit-adapter sobre SD3.5-M y Z-Image | No disponible (adaptadores rango 32-96) | No aplica | Apache 2.0 | Hugging Face |
| SD3.5-Medium | Modelo de difusión texto-a-imagen | No disponible | No aplica | No disponible en la información | Hugging Face (`stabilityai/stable-diffusion-3.5-medium`) |
| Z-Image | Modelo de difusión texto-a-imagen | No disponible | No aplica | No disponible en la información | Hugging Face (`Tongyi-MAI/Z-Image`) |

No se dispone de datos de benchmarks comparativos con otros modelos de destilación on-policy fuera de los proporcionados en la model card.

## Limitaciones y advertencias

- No es un modelo autónomo: requiere cargar el backbone SD3.5-Medium o Z-Image en los commits fijados; usar otras versiones puede romper la reproducibilidad.
- Los backbones están fijados a commits concretos (`b940f670` y `04cc4abb`), lo que limita la actualización a versiones posteriores.
- La model card solo declara inglés como idioma; no hay información sobre otros idiomas.
- El repositorio tiene 0 descargas y 2 likes en el momento de la consulta, lo que indica una validación comunitaria muy limitada.
- Riesgo de alucinación y sesgos: no se documentan en la información disponible; al tratarse de modelos de difusión, aplican los sesgos heredados de los backbones y de los datos de entrenamiento.
- La licencia Apache 2.0 se declara para el repositorio, pero no se detallan restricciones adicionales de los backbones subyacentes en la información proporcionada.
- Los resultados de benchmarks provienen del propio artículo de los autores; no hay evaluación independiente publicada en la información disponible.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/WeiChow/Rethink-Model
- Artículo arXiv: https://arxiv.org/abs/2611.39838
- Página del proyecto: https://worldbench.github.io/Rethinking-OPD-DM/
- Código en GitHub: https://github.com/worldbench/Rethinking-OPD-DM
- Dataset de entrenamiento: https://huggingface.co/datasets/WeiChow/Rethink-Train
- Benchmark: https://huggingface.co/datasets/WeiChow/Rethink-Bench
- Licencia: https://github.com/worldbench/Rethinking-OPD-DM/blob/main/LICENSE
- Backbone SD3.5-Medium: https://huggingface.co/stabilityai/stable-diffusion-3.5-medium/tree/b940f670f0eda2d07fbb75229e779da1ad11eb80
- Backbone Z-Image: https://huggingface.co/Tongyi-MAI/Z-Image/tree/04cc4abb7c5069926f75c9bfde9ef43d49423021
