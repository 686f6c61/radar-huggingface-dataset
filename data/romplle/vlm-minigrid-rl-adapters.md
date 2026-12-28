# romplle/vlm-minigrid-rl-adapters

## Resumen

El repositorio `romplle/vlm-minigrid-rl-adapters` contiene un conjunto de adaptadores LoRA para el modelo de vision-lenguaje NanoVLM de 222 millones de parametros (`lusxvr/nanoVLM-222M`), entrenados para resolver la tarea de seleccion de accion en el entorno MiniGrid Empty a partir de una imagen egocentrica. El objetivo es que el modelo elija entre las acciones `left`, `right` y `forward` en cuadriculas de 8x8 y 16x16.

El autor, `romplle`, utiliza estos adaptadores en el proyecto `grpo-vs-sft-ood`, que compara el ajuste supervisado (SFT) sobre trayectorias de un experto BFS con el ajuste posterior mediante GRPO (Group Relative Policy Optimization). El repositorio agrupa multiples variantes: adaptadores SFT en distintas epocas (1, 3, 5, 8 y 9), adaptadores GRPO entrenados sobre distintos puntos de partida SFT, con diferentes semillas y configuraciones de reinicio (por ejemplo, `far-reset` y objetivos con color mixto).

Es relevante como ejemplo reproducible de un pipeline completo de RL sobre un VLM pequeno (222M) en un entorno de control visual, con adaptadores LoRA de rango 64 sobre los modulos de atencion (`q_proj`, `k_proj`, `v_proj`, `out_proj`). El repositorio ocupa 1,1 GB e incluye pesos en formato safetensors compatibles con PEFT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM transformer (NanoVLM) con adaptadores LoRA (PEFT) |
| Parametros totales | 222M (modelo base); parametros del adaptador no disponibles |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (adaptadores PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo base es NanoVLM de 222 millones de parametros (`lusxvr/nanoVLM-222M`), un modelo de vision-lenguaje que procesa una imagen egocentrica del entorno MiniGrid y produce una accion discreta entre `left`, `right` y `forward`. Sobre el se aplican adaptadores LoRA con rango r = 64 y alpha = 64 en los modulos `q_proj`, `k_proj`, `v_proj` y `out_proj`.

El entrenamiento sigue dos fases: primero un ajuste supervisado (SFT) sobre trayectorias generadas por un experto BFS, y despues un ajuste con GRPO. Los adaptadores GRPO se entrenan sobre un adaptador SFT concreto y deben cargarse junto con el (`--sft-adapter-path` y `--grpo-adapter-path`). El repositorio incluye variantes con distintas semillas (123 y 456), con SFT corto (3 epocas) y largo (epocas 1, 5, 8 y 9), con reinicio desde posiciones lejanas (`far-reset`), con color de objetivo mixto y para cuadriculas de 8x8 y 16x16. En diciembre de 2026 se reentrenaron nueve adaptadores GRPO con horizontes de 12 pasos en 8x8 y 40 pasos en 16x16.

## Capacidades

- Seleccion de accion discreta (`left`, `right`, `forward`) en MiniGrid Empty a partir de una imagen egocentrica.
- Procesamiento de entrada visual (imagenes del entorno) combinada con instrucciones de texto.
- Politica entrenada por refuerzo (GRPO) sobre adaptadores SFT previos.
- Evaluacion en cuadriculas de 8x8 (horizonte de 12 pasos) y 16x16 (horizonte de 40 pasos).
- Variantes de ablacion: semillas distintas, SFT corto y largo, reinicio lejano y color de objetivo mixto.
- No se documentan capacidades de tool calling, agentes generales ni multilingues.

## Casos de uso

- Investigacion en RL para VLM: reproducir el pipeline SFT + GRPO sobre un modelo de 222M y comparar metricas de exito en MiniGrid con distintas configuraciones de entrenamiento.
- Ablaciones de diseno de RL: comparar el efecto de semilla, epoca de SFT de partida y horizonte de entrenamiento (12 vs 40 pasos) usando los adaptadores ya entrenados.
- Estudio de generalizacion fuera de distribucion (OOD): el proyecto `grpo-vs-sft-ood` evalua el comportamiento con reinicios lejanos (`far-reset`) y color de objetivo mixto.
- Docencia y prototipado en vision-lenguaje aplicada a control: el modelo cabe en una GPU de consumo y permite experimentar con adaptadores LoRA sin entrenar desde cero.
- Evaluacion de tecnicas de RL fine-tuning: los adaptadores GRPO en formato PEFT pueden cargarse sobre el SFT correspondiente para medir la ganancia de GRPO frente a SFT.
- Reproduccion de entornos discretos de navegacion: usar la politica entrenada como controlador visual en cuadriculas de 8x8 y 16x16 con horizonte limitado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a las metricas y al protocolo de evaluacion del repositorio `romplle/grpo-vs-sft-ood`.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base tiene 222M parametros; en precision completa (fp32) ronda los 0,9 GB de pesos y en fp16/bf16 unos 0,45 GB, mas adaptadores LoRA y cache de activaciones. No se especifican cifras oficiales.
- GPU recomendadas: no disponible; por tamano, el modelo cabe con holgura en GPUs de consumo (por ejemplo RTX 3060 o superiores), pero el autor no publica requisitos.
- Cabe en GPU de consumo: si, segun el tamano del modelo base (222M).
- Opciones de despliegue: inferencia con libreria `peft` sobre el modelo base; los adaptadores se cargan con `hf download romplle/grpo-vs-sft-ood-adapters --local-dir checkpoints` y las rutas replican la carpeta local `checkpoints/`. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| romplle/vlm-minigrid-rl-adapters (sobre nanoVLM-222M) | 222M + LoRA | no disponible | Control en MiniGrid (3 acciones) | MIT | Hugging Face (0 descargas) |
| Alternativas VLM pequenos para control | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada.

## Limitaciones y advertencias

- Es un conjunto de adaptadores para una tarea muy concreta (tres acciones en MiniGrid Empty); no es un modelo generalista.
- Los adaptadores GRPO dependen de su adaptador SFT asociado: cargarlos sin el SFT correspondiente puede dar resultados incorrectos.
- Las rutas internas replican la estructura local `checkpoints/` del proyecto; hay que respetar esa estructura para que los scripts funcionen.
- Repositorio con 0 descargas y 0 likes: no hay validacion externa publica ni confirmacion independiente de resultados.
- No se documentan sesgos, riesgos de alucinacion ni limites de idioma, pero al ser un VLM de 222M entrenado para una tarea de control, su uso fuera de ese dominio no esta garantizado.
- Licencia MIT: permite uso comercial con atribucion, pero el entrenamiento y la evaluacion se han hecho en un entorno simulado propio del proyecto.
- La model card esta en ruso y la documentacion detallada (metricas, protocolo) reside en el repositorio del proyecto, no en la model card.

## Enlaces

- Hugging Face: https://huggingface.co/romplle/vlm-minigrid-rl-adapters
- Modelo base: https://huggingface.co/lusxvr/nanoVLM-222M
- Repositorio del proyecto: https://github.com/romplle/grpo-vs-sft-ood
- Descarga de adaptadores referida en la model card: `hf download romplle/grpo-vs-sft-ood-adapters --local-dir checkpoints`
