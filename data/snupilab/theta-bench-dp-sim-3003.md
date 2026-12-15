# snupilab/theta-bench-dp-sim-3003

## Resumen

`snupilab/theta-bench-dp-sim-3003` es un checkpoint de política de difusión (diffusion policy, DP) entrenado en simulación para el benchmark de robótica humanoide HumanoidToolBench, desarrollado por el grupo SNU-PI. El repositorio no contiene un modelo de lenguaje ni una red neuronal genérica: es el resultado de entrenamiento de una política visuomotora que controla un robot humanoide en MuJoCo para ejecutar 18 tareas con herramientas, condicionada por instrucciones en lenguaje natural.

El modelo se entrenó sobre 3.003 segmentos extraídos del dataset `snupilab/humanoidtoolbench-teleop` (1.200 demostraciones exitosas de nivel L1/L2 y 1.803 prefijos L0), con 40.000 actualizaciones de optimizador, batch global de 128 y 18 condiciones por batch. Es relevante porque constituye la política DP de referencia reportada en el paper arXiv:2610.02089 y permite reproducir los resultados del benchmark con el toolkit oficial.

El checkpoint publicado corresponde al paso 40.000 (`ckpt_40000`) y se sirve con el adaptador nativo de HumanoidToolBench, que selecciona los pesos EMA (`ema_net.pth`). No es compatible con cargadores genéricos de Transformers ni con pipelines estándar de simulación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de difusión (diffusion policy) para control robótico; backbone de visión CLIP ViT-L/14 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (condicionada por instrucción de lenguaje y observaciones; sin ventana de contexto de LLM) |
| Tipos de cuantizacion | no disponible (pesos en safetensors y `ema_net.pth`) |
| Idiomas soportados | en |
| Licencia | no disponible |
| Formato de pesos | safetensors (`model.safetensors`, para descubrimiento del launcher) y `ema_net.pth` (pesos EMA usados en serving nativo) |

## Arquitectura y entrenamiento

Se trata de una política de difusión condicionada por lenguaje para control de un humanoide en MuJoCo. La condición de lenguaje se procesa con `openai/clip-vit-large-patch14` (revisión fijada `32bd64288804d66eefd0ccbe215aa642df71cc41`), y el adaptador nativo de HumanoidToolBench carga los pesos EMA (`ema_net.pth`) desde el directorio `run/checkpoints/ckpt_40000`. El repositorio retiene `model.safetensors` únicamente para el descubrimiento del launcher; el autor advierte explícitamente de no sustituir los pesos EMA por los no-EMA.

El entrenamiento se realizó en etapa de simulación con 3.003 segmentos, objetivo de 40.000 actualizaciones de optimizador, batch por GPU de 16, 8 GPU y batch global de 128, sin acumulación de gradientes y con 18 condiciones por batch global. Los segmentos provienen de un pool de simulación con 1.200 demostraciones exitosas L1/L2 y 1.803 prefijos L0 extraídos, sobre 18 condiciones; el autor aclara que los 3.003 segmentos no son 3.003 demostraciones independientes. El entrenamiento usa optimizadores independientes por modelo y ejecución compartida de GPU mediante MPS, con publicación desde un uploader de CPU tras la validación final del checkpoint. No se detallan en la información disponible datos sobre RLHF, DPO ni número de tokens de entrenamiento.

## Capacidades

- Control visuomotor de un robot humanoide simulado en MuJoCo para tareas con herramientas (18 condiciones del benchmark).
- Condicionamiento por instrucciones en lenguaje natural en inglés mediante CLIP ViT-L/14.
- Ejecución de políticas de difusión con pesos EMA para inferencia estable.
- Evaluación reproducible mediante el toolkit oficial (`uv run htb-eval --model snupilab/humanoidtoolbench-dp-sim-3003`).
- No dispone de generación de texto, razonamiento, código, matemáticas, visión general, tool calling, agentes ni capacidades multilingües: es exclusivamente una política de control robótico.

## Casos de uso

- Reproducción de resultados del paper: cargar el checkpoint con el adaptador nativo de HumanoidToolBench y evaluar las tasas de éxito en las 18 tareas para contrastar con la página de resultados del proyecto.
- Línea base para comparación de políticas: usar esta DP entrenada en simulación como referencia frente a otras políticas (por ejemplo, Psi0 u otros adaptadores) en el mismo benchmark y con las mismas condiciones.
- Investigación en aprendizaje por imitación con condicionamiento de lenguaje: emplear el pipeline de entrenamiento (3.003 segmentos, 40.000 pasos, batch global 128) como configuración reproducible para estudiar el efecto de prefijos L0 frente a demostraciones L1/L2.
- Desarrollo de adaptadores y tooling: validar el adaptador nativo, la resolución de `dataset_statistics.json` y los límites de normalización serializados al exportar el directorio `run`.
- Evaluación de robustez de políticas de difusión: analizar el comportamiento de los pesos EMA frente a los no-EMA en las 18 condiciones, dado que el autor exige servir `ema_net.pth`.
- Integración en pipelines de simulación MuJoCo: desplegar la política dentro del entorno de simulación para generar trayectorias y datos adicionales de teleoperación o evaluación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que las tasas de éxito en las 18 tareas están en la página del proyecto (https://snu-pi.github.io/HumanoidToolBench/#results), pero no se incluyen cifras en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamaño del repositorio es de 0,7 GB, lo que da una cota inferior del espacio en disco; la VRAM real depende del backbone CLIP ViT-L/14 y del adaptador nativo.
- GPU recomendadas: no disponible. El entrenamiento usó 8 GPU con batch por GPU de 16, pero no se especifica el modelo de GPU.
- Cabe en GPU de consumo: no disponible; no se confirma compatibilidad con GPUs consumer.
- Opciones de despliegue: únicamente el adaptador nativo de HumanoidToolBench con sus dependencias fijadas (fuente Psi0 pineada y `openai/clip-vit-large-patch14` precargado en la revisión indicada). No se declara compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| snupilab/theta-bench-dp-sim-3003 | Política de difusión para humanoide (HumanoidToolBench) | no disponible | no disponible | no disponible | Hugging Face (repo de 0,7 GB) |
| Otras políticas de HumanoidToolBench (p. ej. Psi0) | Políticas robóticas del mismo benchmark | no disponible | no disponible | no disponible | Referenciadas en el paper y el toolkit |

No se dispone de datos suficientes en la información proporcionada para comparar parámetros, contexto ni rendimiento con alternativas concretas. El único punto de comparación explícito es que este checkpoint es la política DP reportada en el paper, frente a otras políticas evaluadas en el mismo benchmark.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar el uso comercial ni las restricciones de redistribución.
- Solo entrenado y validado en simulación (MuJoCo); no hay evidencia de transferencia a robot real en la información disponible.
- Idioma único: las instrucciones de lenguaje están en inglés.
- No es compatible con cargadores arbitrarios de Transformers ni con pipelines genéricos de simulación; requiere el adaptador nativo y dependencias exactas (Psi0 pineado y CLIP ViT-L/14 en revisión concreta).
- Debe servirse con los pesos EMA (`ema_net.pth`); el autor prohíbe sustituirlos por los no-EMA.
- Requiere mantener la estructura `run/checkpoints/ckpt_40000` y ejecutar desde el directorio `run` exportado para resolver `dataset_statistics.json`.
- Los 3.003 segmentos no son demostraciones independientes (1.200 L1/L2 y 1.803 prefijos L0), lo que puede introducir sesgo hacia las condiciones sobrerrepresentadas.
- Riesgo de sobreajuste a las 18 condiciones del benchmark; el rendimiento fuera de esas tareas no está documentado.
- No se han publicado cifras de benchmarks en la información disponible, por lo que no se puede verificar el rendimiento sin ejecutar la evaluación.

## Enlaces

- Hugging Face: https://huggingface.co/snupilab/theta-bench-dp-sim-3003
- Paper: https://arxiv.org/abs/2610.02089
- Toolkit: https://github.com/SNU-PI/HumanoidToolBench
- Página del proyecto y resultados: https://snu-pi.github.io/HumanoidToolBench/#results
- Dataset: https://huggingface.co/datasets/snupilab/humanoidtoolbench-teleop/tree/8b2cd31e107b64cb13f812ea217a63a20845c78a/raw
- Backbone de visión: https://huggingface.co/openai/clip-vit-large-patch14 (revisión 32bd64288804d66eefd0ccbe215aa642df71cc41)
