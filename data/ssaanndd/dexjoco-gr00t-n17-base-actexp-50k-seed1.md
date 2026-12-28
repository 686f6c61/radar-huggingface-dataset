# ssaanndd/dexjoco-gr00t-n17-base-actexp-50k-seed1

## Resumen

`dexjoco-gr00t-n17-base-actexp-50k-seed1` es un ajuste fino (fine-tuning) del modelo fundacional de robótica **NVIDIA GR00T-N1.7-3B**, publicado por el usuario `ssaanndd`. El modelo está especializado en manipulación diestra sobre el benchmark **DexJoCo**, con la mano Allegro y seis tareas de brazo único con un espacio de acción de 22 dimensiones. El pipeline declarado en el Hub es `robotics`, lo que lo orienta a inferencia de políticas de control robótico y no a generación de texto genérica.

Con 3.144.016.000 parámetros y un repositorio de 12,6 GB en formato safetensors, es un checkpoint de tamaño 3B, manejable en GPU de gama alta de consumo si se cuantiza. La receta corresponde a una ejecución de 50.000 pasos acumulados desde el modelo base, con un batch global de 128 y la etapa de experto de acción entrenada durante 30.000 pasos con semilla 1. Es relevante para investigadores que replican o comparan variantes de ajuste fino sobre GR00T-N1.7 en tareas de destreza, y forma parte de una colección con baselines emparejados.

El checkpoint es el estado final de su ejecución (`checkpoint-30000`), e incluye backbone y cabecera de acción completos. Su licencia es la NVIDIA Open Model License, con restricciones para uso comercial que deben revisarse antes de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Gr00tN1d7; backbone de GR00T-N1.7-3B con cabecera de acción) |
| Parametros totales | 3.144.016.000 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors sin cuantizar) |
| Idiomas soportados | no disponibles |
| Licencia | nvidia-open-model-license (otra, con términos específicos) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo deriva de `nvidia/GR00T-N1.7-3B`, un modelo fundacional de robótica de NVIDIA. La ficha del autor identifica la arquitectura como Gr00tN1d7 y describe el ajuste como un fine-tuning directo ("base", sin el módulo SaND) sobre DexJoCo, con la mano Allegro y seis tareas de brazo único y acciones de 22 dimensiones. El checkpoint contiene la totalidad del modelo: backbone más cabecera de acción.

El entrenamiento acumula 50.000 pasos desde GR00T-N1.7-3B; este checkpoint corresponde al paso 30.000 de su propia ejecución, partiendo de un estado `base-ddp-20k`. El batch global fue de 128. El repositorio incluye `experiment_cfg/` y `processor/`, que contienen las configuraciones de GR00T y las estadísticas de normalización usadas durante el entrenamiento (con rutas locales convertidas a relativas). No se documenta en la información disponible el número de tokens, la composición del dataset, ni si se emplearon RLHF o DPO. Tampoco se detallan innovaciones técnicas específicas del ajuste.

## Capacidades

- Control robótico de manipulación diestra en seis tareas de brazo único (DexJoCo) con mano Allegro.
- Generación de acciones continuas en un espacio de 22 dimensiones a partir de observaciones.
- Inferencia de política de control (pipeline `robotics`).
- Integración con las configuraciones y normalizaciones de GR00T (`experiment_cfg/`, `processor/`).
- No se declaran capacidades de texto, visión, audio, tool calling, agentes o multilingüismo en la información disponible.

## Casos de uso

- **Evaluación comparativa de fine-tuning en robótica**: sirve como baseline "base" emparejado frente a variantes con SaND y frente a otras semillas, al compartir receta, paso acumulado y batch global.
- **Reproducción de experimentos de destreza**: el checkpoint documenta receta, semilla y pasos, lo que permite reproducir el paso 30.000 con el mismo `base-ddp-20k` como punto de partida.
- **Investigación en manipulación con mano Allegro**: aplicable a las seis tareas de DexJoCo con acciones de 22 dimensiones, siendo el modelo directamente entrenado para ese dominio.
- **Punto de partida para ajustes posteriores**: al contener backbone y cabecera completos, puede reutilizarse como inicialización para nuevas tareas de manipulación.
- **Validación de configuraciones de GR00T**: los directorios `experiment_cfg/` y `processor/` permiten reproducir las estadísticas de normalización y la configuración de inferencia en otro entorno.
- **Banco de pruebas en simulación robótica**: útil para medir degradación o mejora frente a GR00T-N1.7 sin ajustar antes de desplegar políticas en entornos simulados más complejos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 3,14B parámetros los pesos en safetensors ocupan del orden de 6-7 GB en bf16/fp16, a lo que se suma el coste de las observaciones y el estado de la política.
- GPU recomendadas: no disponibles en la información proporcionada.
- Compatibilidad con GPU de consumo: no confirmada; por tamaño, los checkpoints de 3B suelen requerir GPU de gama alta de consumo en fp16 y permiten cuantización para reducir memoria.
- Opciones de despliegue: no disponibles; el pipeline es `robotics` y no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Benchmark | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ssaanndd/dexjoco-gr00t-n17-base-actexp-50k-seed1` | 3,14B | no disponible | no disponible | nvidia-open-model-license | Hub |
| `ssaanndd/dexjoco-gr00t-n17-*-50k` (baselines de la colección, semillas y variantes SaND) | no disponible en esta ficha | no disponible | no disponible | nvidia-open-model-license | Hub (colección) |
| `nvidia/GR00T-N1.7-3B` (modelo base) | ~3B (no confirmado exacto) | no disponible | no disponible | nvidia-open-model-license | Hub |

No se dispone de datos de benchmarks ni de contexto para estas comparaciones; la colección del autor ofrece baselines emparejados, pero sus resultados no están en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles.
- Riesgo de alucinación: no aplica de forma directa en una política de control, pero no se documenta robustez frente a distribuciones fuera del dominio DexJoCo.
- Dominio limitado: entrenado específicamente en seis tareas de brazo único con mano Allegro y acciones de 22 dimensiones; se espera degradación fuera de ese dominio.
- Idioma y contexto: no aplican ni están disponibles.
- Licencia: NVIDIA Open Model License con términos de "licencia otra" que pueden restringir uso comercial; debe revisarse el enlace oficial antes de cualquier despliegue.
- **Advertencia de carga**: las variantes SaND requieren código de cabecera de acción que se publicará con el paper; este checkpoint es "base", pero la colección contiene variantes que no son cargables sin ese código.
- No se documentan requisitos de hardware ni el coste de inferencia, lo que dificulta estimar latencias para producción.

## Enlaces

- Hugging Face: https://huggingface.co/ssaanndd/dexjoco-gr00t-n17-base-actexp-50k-seed1
- Modelo base: https://huggingface.co/nvidia/GR00T-N1.7-3B
- Licencia: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
- Paper de SaND: no disponible en la información proporcionada.
