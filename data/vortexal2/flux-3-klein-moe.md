# Vortexal2/flux-3-klein-moe

## Resumen

FLUX 3 Image Klein · Mixture of Experts es un proyecto de investigación no oficial que reconstruye el modelo de difusión texto-a-imagen FLUX 3 Image Klein de Black Forest Labs como una mezcla de expertos enrutada por tiempo. Lo desarrolla el usuario Vortexal2 y no está afiliado ni validado por Black Forest Labs. El objetivo no es mejorar la calidad de generación, sino reducir coste de cómputo sustituyendo bloques completos del transformer de difusión por "expertos ligeros" en los pasos de denoising donde esos bloques aportan menos.

La innovación clave es que el enrutador no es una red de gating que opera sobre tokens, sino el propio paso de denoising, que se conoce antes de empezar. Así se evita el coste de reordenar tokens que lastra las arquitecturas MoE clásicas en este hardware. Los expertos se construyen a partir de los propios pesos del bloque original y se entrenan para imitar la salida del modelo sin modificar, con todos los pesos originales congelados.

El repositorio contiene únicamente los pesos de los expertos añadidos (`moe.safetensors`, 106 M parámetros, 212 MB), la tabla de enrutamiento (`spec.json`) y el código de inferencia. Para funcionar requiere el modelo base original y el código de referencia de BFL. Es un proof of concept de uso exclusivamente no comercial bajo la FLUX Kommunity License.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion transformer (FLUX 3 Image Klein) con mezcla de expertos enrutada por paso de denoising; los expertos sustituyen bloques completos (atención + MLP + overhead) |
| Parametros totales | No disponible para el modelo base; los expertos añadidos suman 106 M parámetros (212 MB) |
| Parametros activos | No aplica en el sentido MoE clásico: se sustituyen 41 de 528 block-steps (7,8 %) por expertos ligeros |
| Longitud de contexto | No disponible (modelo texto-a-imagen; el "contexto" es la longitud del prompt, no especificada) |
| Tipos de cuantizacion | No disponible; los pesos de los expertos se distribuyen en bf16 (según la evaluación reportada) |
| Idiomas soportados | No disponible; los prompts de evaluación están en inglés |
| Licencia | FLUX Kommunity License (uso no comercial únicamente) |
| Formato de pesos | `moe.safetensors` (expertos) + `spec.json` (tabla de enrutamiento); requiere los pesos originales del modelo base |

## Arquitectura y entrenamiento

El modelo base es un diffusion transformer de FLUX 3 Image Klein. Sobre él se añaden expertos ligeros que reemplazan bloques completos en fases concretas del proceso de denoising. El perfilado mostró que en cada bloque solo el 38 % del tiempo es cálculo de MLP, mientras que el 41 % es trabajo elemento a elemento (QK-norm, RoPE, modulación) que adelgazar un MLP nunca elimina; por eso se optó por sustituir bloques enteros en lugar de solo las capas MLP. Los swaps se eligieron de forma greedy teniendo en cuenta su interacción: cada candidato (bloque, fase) se conservaba solo si el error conjunto de salida en sus pasos quedaba por debajo del 1 %. El resultado son 8 bloques con expertos ligeros a lo largo de 10 fases, reemplazando 41 de 528 block-steps (7,8 %).

Los expertos parten de piezas del modelo original (sin inicialización aleatoria) y se entrenaron para igualar las salidas del modelo original en cada paso, sobre las trayectorias de prompts de entrenamiento (nunca los de test), a tamaños mixtos de 512, 768 y 1024, durante 8.741 iteraciones. Solo se entrenan los expertos; todos los pesos originales permanecen congelados. Se probó previamente un diseño Dense2MoE con experto compartido y 12 expertos enrutados por tokens, pero el coste de reordenar tokens consumía casi todo el ahorro (1,06× en su porción) y las imágenes divergían mucho.

## Capacidades

- Generación de imágenes texto-a-imagen a 1024×1024 con 16 pasos de denoising y sin guidance, con los mismos ajustes que el modelo original.
- Funciona mejor con descripciones de escena completas; BFL recomienda ejecutar antes su prompt upsampler.
- Calidad de imagen prácticamente idéntica a la del modelo original (diferencias en texturas finas y algún detalle pequeño).
- Mayor velocidad de inferencia que el original (1,07× en la medición reportada).
- No soporta edición de imagen (image-to-image): no fue probado.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión ni audio (es un modelo puramente generativo de imagen).

## Casos de uso

- Prototipado rápido de pipelines texto-a-imagen: al requerir los mismos ajustes que el original (16 pasos, sin guidance) y ofrecer una ligera mejora de velocidad, sirve para iterar sobre prompts y semillas en entornos de investigación con la misma calidad visual.
- Investigación sobre eficiencia en diffusion transformers: el diseño de enrutamiento por tiempo y la sustitución de bloques completos son un banco de pruebas para estudiar compromisos entre velocidad y fidelidad en modelos de difusión.
- Generación de imágenes para experimentos académicos no comerciales: al estar bajo FLUX Kommunity License, encaja en trabajos de investigación que no persigan explotación comercial.
- Evaluación comparativa de arquitecturas MoE: permite contrastar el enrutamiento por tiempo frente al enrutamiento por tokens (Dense2MoE) en tareas de generación de imagen.
- Generación de ilustraciones conceptuales con descripciones de escena largas: el modelo rinde mejor con captions detalladas, útil para moodboards y material de referencia interno.
- Reproducción de experimentos con semilla fija: el script `generate.py` admite `--original` para ejecutar el modelo sin modificar con la misma semilla, lo que facilita comparaciones controladas lado a lado.

## Benchmarks y rendimiento

Datos reportados por el autor, medidos sobre 60 prompts fijos (48 de GenEval, 12 de DPG-Bench) con la misma semilla para ambos modelos, en una NVIDIA DGX Spark (GB10), bf16, código de referencia de BFL y sin `torch.compile`:

| Metrica | Original | MoE (este repo) |
|---|---|---|
| Segundos por imagen 1024×1024 (16 pasos) | 19,5 s | 18,2 s (1,07× más rápido) |
| ImageReward ↑ | 1,250 | 1,260 |
| GenEval ↑ | 0,854 | 0,896 |
| DPG (juez sustituto) ↑ | 0,928 | 0,922 |
| Memoria GPU pico | 23,0 GB | 23,2 GB |
| Pesos extra | — | 106 M parámetros (212 MB) |

En un checkpoint anterior (iteración 2.275) con los 250 prompts completos: ImageReward 1,161 vs 1,156, GenEval 0,873 vs 0,853, DPG 0,927 vs 0,936. El autor advierte que estas cifras sirven para comparar ambos modelos entre sí, no con leaderboards publicados, y que con 12 prompts de DPG una diferencia de 0,006 está dentro del ruido. El juez de DPG es Qwen3-VL-4B como sustituto del juez oficial mPLUG; un control con imágenes barajadas puntuó 0,07.

## Requisitos de hardware

- VRAM estimada: aproximadamente 23,2 GB de pico en bf16 para 1024×1024 (frente a 23,0 GB del original), medido en DGX Spark (GB10).
- GPU recomendadas: el autor solo reporta mediciones en NVIDIA DGX Spark (GB10); no se documentan resultados en A100, H100 ni RTX 4090.
- No cabe en GPUs de consumo con menos de 24 GB de VRAM en bf16; no se documentan opciones de cuantización para reducir requisitos.
- Opciones de despliegue: código de referencia de BFL (`flux3`) y script propio `generate.py`; no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 18,2 s por imagen de 1024×1024 a 16 pasos en DGX Spark (GB10), mediana de 8 imágenes tras warm-up; el original tarda 19,5 s en el mismo equipo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FLUX 3 Image Klein · MoE (este repo) | Base no disponible + 106 M expertos | No disponible | 18,2 s/imagen; ImageReward 1,260; GenEval 0,896; DPG 0,922 | FLUX Kommunity (no comercial) | Hugging Face |
| FLUX 3 Image Klein (original) | No disponible | No disponible | 19,5 s/imagen; ImageReward 1,250; GenEval 0,854; DPG 0,928 | FLUX Kommunity (no comercial) | Hugging Face (gated) |
| Dense2MoE (variante descartada por el autor) | No disponible | No disponible | 1,06× en su porción; divergencia de imagen alta | No disponible | No publicada |

No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Es un proof of concept: la mejora de velocidad es modesta (aproximadamente 7 %) porque solo se sustituye el 7,8 % de los block-steps. Una versión más agresiva (25 % de block-steps) era 1,2× más rápida pero puntuaba peor en DPG.
- Mediciones realizadas solo en una máquina (DGX Spark, GB10); otros GPUs darán resultados distintos y `torch.compile` acelera ambos modelos.
- Solo texto-a-imagen; la edición (image-to-image) no fue probada.
- Los prompts densos y detallados (DPG) son el punto más débil: el MoE a veces omite algún detalle pequeño.
- Licencia FLUX Kommunity: uso exclusivamente no comercial; los pesos de los expertos son derivados de FLUX 3 Image Klein y quedan cubiertos por dicha licencia.
- Riesgo de sesgos y alucinaciones visuales inherente al modelo base; no se documentan análisis específicos de sesgo en la información disponible.
- Requiere descargar el modelo base original (gated) y aceptar su licencia; el repositorio por sí solo no es ejecutable.
- No hay datos sobre cuantización, por lo que no se puede reducir el requisito de VRAM de forma documentada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Vortexal2/flux-3-klein-moe
- Modelo base: https://huggingface.co/black-forest-labs/flux-3-image-klein
- Código de referencia de BFL (Apache 2.0): https://github.com/black-forest-labs/flux-3-image-klein
