# nhatcm/hitbench-dreamzero

## Resumen

DreamZero (prewired) es un repositorio de código de entrenamiento para un modelo de robótica basado en flow matching causal de vídeo y acción, inicializado a partir de Wan2.2-TI2V-5B, un modelo de generación de vídeo de 5B parámetros. Lo publica el usuario nhatcm en Hugging Face y está diseñado para entrenar políticas de control robótico nativo sobre tres bancos de datos HITBench (Panda, FR3 y SO101), cada uno con 700 episodios divididos en 630/70 para entrenamiento y validación.

El repositorio no contiene un checkpoint entrenado de DreamZero: incluye únicamente el código fuente, los contratos de datos y acción, los scripts de configuración y un lanzador para dos GPU. La arquitectura concreta de DreamZero, el empaquetado temporal de vídeo y el currículo de 40k actualizaciones viven en este repositorio (COTRAINING.md y el contrato de entrenamiento), mientras que los contratos de acción y datos de cada robot son agnósticos al modelo.

Es relevante porque propone un enfoque de co-entrenamiento vídeo-acción con recurrencia KV sobre observaciones reales y replanificación por paso de control, sobre un backbone de difusión de vídeo preentrenado. El modelo resultante, una vez entrenado, predeciría acciones nativas directamente desde RGB-D y propiocepción, sin necesidad de conversión intermedia.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Flow matching causal de vídeo/acción (DiT) inicializado desde Wan2.2-TI2V-5B; LoRA rank 4 más proyectores de acción/estado |
| Parámetros totales | 5B (backbone base Wan2.2-TI2V-5B); pesos entrenables: LoRA rank 4 + proyectores |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (prefijos KV de observación real reconstruidos por ejemplo, stride 3) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (modelo de robótica, no de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (el repositorio contiene código; los checkpoints se generan al entrenar) |

## Arquitectura y entrenamiento

DreamZero es un modelo de flow matching causal que combina generación de vídeo y predicción de acciones sobre una arquitectura DiT (diffusion transformer) inicializada desde Wan2.2-TI2V-5B. El entrenamiento se hace con LoRA de rango 4 más proyectores de acción y estado, en dos fases: 20k actualizaciones con observación única y 20k actualizaciones recurrentes, dentro de un currículo total de 40k pasos con schedule coseno continuo y checkpoints en 10k, 20k, 30k y 40k.

Los prefijos KV de observación real se reconstruyen por ejemplo muestreado con stride 3 y se desconectan entre bloques; solo el chunk de predicción actual recibe gradientes. Los objetivos se detienen en el siguiente límite de prompt o evento. La aumentación de color es solo sobre RGB (brillo/contraste/saturación 0.2, tono 0.05), sin recorte ni jitter de profundidad. El batch global es 8, con LR 1e-5, una GPU por ejemplo y cuatro microbatches de acumulación. El empaquetado temporal, el enmascaramiento y los detalles de memoria se documentan en COTRAINING.md.

## Capacidades

- Predicción de acciones robóticas nativas: Panda emite comandos EEF de 7 dimensiones; FR3 emite seis controles cartesianos más un evento de gripper y ocho flags de presencia de kwargs opcionales; SO101 emite seis objetivos articulares absolutos, incluido el gripper.
- Control desde RGB-D y propiocepción, con máscaras de interacción y carga de observaciones reales.
- Recurrencia KV sobre observaciones reales desconectadas entre bloques (detached real-observation KV recurrence).
- Replanificación de la primera acción en cada paso de control (first-action replanning): se ejecuta una acción nativa y se replanifica.
- Co-entrenamiento vídeo-acción con empaquetado temporal de vídeo.
- Integración con tooling de entrenamiento: descarga de checkpoints, validación en CPU, tests con pytest, lanzador para dos GPU.
- No se documentan capacidades de texto, razonamiento, código, matemáticas, visión general, tool calling ni agentes conversacionales.

## Casos de uso

- Manipulación robótica con Panda: entrenar una política que prediga comandos EEF de 7 dimensiones a partir de RGB-D y propiocepción, usando el banco hitbench-panda-700 y el contrato de acción nativo ya cableado.
- Control cartesiano con FR3: entrenar políticas que emitan controles cartesianos y eventos de gripper, reconstruyendo los kwargs nativos exactos mediante el decodificador incluido, útil en entornos de investigación con Franka Research 3.
- Manipulación con SO101: entrenar políticas de objetivos articulares absolutos (incluido gripper) para el robot SO101, con unidades nativas preservadas y normalización solo de entrenamiento.
- Investigación en co-entrenamiento vídeo-acción: usar el currículo de 40k actualizaciones y el empaquetado temporal para estudiar cómo el preentrenamiento de vídeo transfiere a control robótico.
- Replanificación por paso de control: desplegar ReplanningPolicy para ejecutar una acción nativa y recalcular el plan en cada paso, adecuado para tareas que requieren corrección frecuente ante observaciones reales.
- Reproducción de experimentos: el repositorio fija el código oficial de DreamZero (commit ab790c1), los checkpoints y los hashes SHA256SUMS, lo que permite reproducir el pipeline en otro servidor siguiendo AGENTS.md.
- Desarrollo de contratos de datos multi-robot: reutilizar los contratos agnósticos al modelo de Panda, FR3 y SO101 para adaptar el pipeline a nuevos bancos de datos con mínimos cambios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Entrenamiento previsto para dos GPU (DREAMZERO_GPUS=2), con una GPU por ejemplo y cuatro microbatches de acumulación para batch global 8.
- El setup fija un entorno Python 3.11 con PyTorch 2.8, puede compilar FlashAttention y comprueba CUDA/NCCL; se puede omitir la comprobación de runtime en hosts sin GPU con --skip-runtime-check.
- VRAM estimada para inferencia: no disponible.
- GPU recomendadas: no disponible (el repositorio no especifica modelos concretos).
- ¿Cabe en GPU de consumo? no disponible.
- Opciones de despliegue: inferencia mediante dreamzero_native.cotraining_policy.CausalFlowPolicy.from_checkpoint y ReplanningPolicy, con integración Euler de flujo de 16 pasos por defecto; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el autor advierte que la velocidad de la etapa recurrente puede diferir sustancialmente de la de observación única porque cada ejemplo reconstruye todo su prefijo.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada. El modelo base Wan2.2-TI2V-5B (Wan-AI) es el punto de partida del que se inicializa, pero no es un modelo de control robótico comparable directamente.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| DreamZero (prewired) | 5B (backbone) + LoRA rank 4 | no disponible | Apache 2.0 | Código en HF; sin checkpoint entrenado |
| Wan2.2-TI2V-5B | 5B | no disponible | no disponible | Modelo base en HF |
| Alternativas robóticas | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El repositorio no incluye ningún checkpoint entrenado de DreamZero; solo contiene código de entrenamiento.
- No se ha ejecutado una validación completa con GPU sobre el modelo preentrenado de 5B; los tests en CPU usan un DiT causal pequeño con fixtures deterministas y no constituyen una prueba de entrenamiento real.
- Los tests de backbone nativo requieren el código oficial de DreamZero, diffusers, hydra-core y peft, además de la variable HITBENCH_DREAMZERO_SOURCE.
- Los encoders nativos de Wan, los pesos del backbone preentrenado y los kernels CUDA requieren un setup y assets separados.
- La continuación exacta de un entrenamiento exige el mismo data, world size, batch, currículo y learning rate, además de un directorio de salida nuevo y --resume con la ruta del checkpoint.
- La velocidad de la etapa recurrente puede variar mucho respecto a la de observación única.
- No se documentan sesgos, riesgos de alucinación ni limitaciones idiomáticas, al no ser un modelo de lenguaje.
- Licencia Apache 2.0: permite uso comercial, pero debe verificarse el cumplimiento de las licencias del código oficial de DreamZero y de Wan2.2-TI2V-5B, que se descargan por separado y no se incluyen en el repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nhatcm/hitbench-dreamzero
- Dataset Panda: https://huggingface.co/datasets/nhatcm/hitbench-panda-700/tree/main/training
- Dataset FR3: https://huggingface.co/datasets/nhatcm/hitbench-fr3-700/tree/main/training
- Dataset SO101: https://huggingface.co/datasets/nhatcm/hitbench-so101-700/tree/main/training
- Modelo base Wan2.2-TI2V-5B: https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B
- Código oficial de DreamZero: https://github.com/dreamzero0/dreamzero (commit ab790c198fbce33503358efbbd4187ce9a89adf3)
