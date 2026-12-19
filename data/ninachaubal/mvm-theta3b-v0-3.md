# ninachaubal/mvm-theta3b-v0.3

## Resumen

`mvm-theta3b-v0.3` es un checkpoint de investigación experimental del proyecto Model Vending Machine (`mvm`), desarrollado por ninachaubal. No es un modelo de lenguaje en el sentido convencional: es un generador de pesos en espacio latente (hypernetwork) que, a partir de una especificación en Markdown o de un prompt de una línea, sintetiza directorios de pesos estándar de Hugging Face `transformers` o `peft` listos para cargar sin necesidad de instalar `mvm`. El checkpoint unifica un `LapeFlowTransformer` guiado por evaluación y una cabeza `LatentEvalHead`, y se apoya en el modelo base `weightspacelabs/theta-3B` como espacio de pesos acoplado y en `google/embeddinggemma-2` como codificador de especificaciones de hasta 8.192 tokens en una sola pasada nativa.

La propuesta es relevante porque ataca un problema distinto al de la inferencia habitual: en lugar de servir un modelo entrenado, permite "vender" modelos nuevos (LLM causales de clase 1B, clasificadores de visión, texto y audio, o adaptadores LoRA PEFT) sin dataset externo de entrenamiento, usando flow matching rectificado y decodificación ODE guiada por gradiente. El repositorio ocupa 2,4 GB y la licencia es MIT.

Se trata de un prototipo temprano con interfaces en evolución, orientado a investigadores en espacio de pesos y síntesis de redes, no a despliegue en producción como modelo de chat.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `LapeFlowTransformer` + `LatentEvalHead` (hypernetwork en espacio de pesos, flow matching rectificado) |
| Parametros totales | no disponible (el repo pesa 2,4 GB; no se declara el conteo del checkpoint) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens para el codificador de especificaciones (`google/embeddinggemma-2`); el contexto de los modelos sintetizados varía según la familia |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | MIT |
| Formato de pesos | safetensors de `transformers` / `peft` generados (carpetas `AutoModel` o `AutoLoRA`), librería `model-vending-machine` |
| Modelo base | `weightspacelabs/theta-3B`, `google/embeddinggemma-2` |
| Descargas | 137 |
| Likes | 0 |
| Fecha de creacion | 2026-12-10 |
| Ultima actualizacion | 2026-12-17 |

## Arquitectura y entrenamiento

El núcleo es un `LapeFlowTransformer` con una cabeza `LatentEvalHead` que opera sobre el espacio latente de `weightspacelabs/theta-3B`. El condicionamiento viene de `google/embeddinggemma-2`, que codifica especificaciones de hasta 8.192 tokens en una única pasada nativa. La síntesis se realiza mediante flow matching rectificado con decodificación ODE guiada por gradiente (`--optimize-for`, `--pure-flow` para flujo latente puro de 0 pasos), y la selección de tronco se hace con `--arch auto` en menos de 50 ms entre las familias `llama`, `gemma`, `qwen` y `olmo`.

Según la model card, el entrenamiento se realizó sobre 71 fine-tunes "wild" de clase 1B perfilados en 7 ejes, repartidos entre `Llama-3.2-1B` (1,24B), `Gemma-3-1B` (1,00B), `Qwen3-0.6B` (0,60B) y `OLMo-2-1B` (1,48B). No se detalla el número de tokens de entrenamiento ni la composición del dataset, ni si hubo RLHF o DPO. Entre las innovaciones declaradas están el deslizamiento continuo de profundidad (`--layers` con particionado recursivo de capas intersticiales), el ensanchamiento ortogonal de la anchura oculta (`--hidden-size`, de 1,24B a 1,85B/2,58B en Llama y de 1,48B a 2,19B/3,03B en OLMo-2 sobre cortes Haar-rotados de $P_\perp$), la absorción recursiva de ficheros de referencia (`--docs`) y la compresión de anchura preservando el 100 % de las cabezas de atención preentrenadas mediante `head_dim` desacoplado y empaquetado residual progresivo.

## Capacidades

- Síntesis de LLM causales de clase 1B (`AutoModelForCausalLM`) en familias `llama`, `gemma`, `qwen` y `olmo` a partir de un prompt o de una especificación Markdown.
- Enrutado automático de tronco (`--arch auto`) con selección en menos de 50 ms.
- Guiado por evaluación (`--optimize-for`, `--pure-flow`) mediante ODE guiada por gradiente.
- Síntesis de clasificadores sin solapamiento de roster: ViT-Base 224×224 (85,8M), ModernBERT-Base de 8.192 de contexto (149,6M) y Whisper-Small a 16 kHz (88,4M), con listas de clases arbitrarias $K$ mediante `--labels`.
- Deslizamiento continuo de profundidad (`--layers`) y ensanchamiento ortogonal de anchura oculta (`--hidden-size`).
- Absorción recursiva de documentación de referencia (`--docs`) sin ejemplos Q/A en la especificación.
- Compilación de LoRA PEFT de rango $r$ (`--lora`, `AutoLoRA`) para LLM de hasta 26,4B–35B en una sola GPU de menos de 36 GiB.
- Arnés de evaluación en bucle cerrado (`--eval`, `--candidates N`, `--json`) con ranking en `val` y auditoría única en `test` bloqueado.
- Los artefactos generados se cargan en `transformers` estándar con `trust_remote_code=False` y `USE_HUB_KERNELS=0`, sin necesidad de tener `mvm` instalado.

## Casos de uso

- Generación de clasificadores de visión a medida: con `--arch vit --labels` se sintetiza un ViT-Base de 224×224 para un conjunto arbitrario de clases (por ejemplo, vehículos aéreos y marítimos) sin dataset de entrenamiento, útil para prototipado rápido de tareas de clasificación cerrada.
- Clasificación de texto de contexto largo: un ModernBERT-Base de 8.192 tokens sintetizado permite clasificar documentos extensos (contratos, informes) sin troceado agresivo, aprovechando la ventana nativa del codificador.
- Clasificación de audio: un Whisper-Small a 16 kHz sintetizado sirve para etiquetado de eventos sonoros o detección de categorías acústicas personalizadas en pipelines de análisis de audio.
- Adaptación de LLM existentes mediante LoRA sin datos: `--lora --base-model ... --lora-rank r` compila un adaptador PEFT de rango $r$ a partir de una especificación, adecuado para especializar modelos de 26,4B–35B en una GPU de menos de 36 GiB cuando no se dispone de corpus etiquetado.
- Investigación en espacio de pesos: el deslizamiento de profundidad (`--layers`) y el ensanchamiento ortogonal (`--hidden-size`) permiten estudiar cómo varía el comportamiento de un modelo al interpolar o extrapolar arquitecturas en el espacio latente de `theta-3B`.
- Selección automática de arquitectura en pipelines de evaluación: `--arch auto` elige tronco (gemma para código, qwen para matemáticas y tool calling, según la evaluación publicada) y `--eval --candidates N` rankea candidatos en `val` antes de auditar una sola vez en `test`, lo que encaja en flujos de experimentación reproducibles.
- Generación de modelos base de 1B para prototipado: sintetizar un `AutoModelForCausalLM` de clase 1B listo para cargar en `transformers` permite disponer de un punto de partida ajustado a una especificación concreta sin entrenamiento previo.

## Benchmarks y rendimiento

La model card incluye una tabla de evaluación con `split="test"` bloqueado (`zero_shot_report_v7.json`). Los datos disponibles son parciales:

| Familia / configuración | Loader | Parametros | Resultado en test bloqueado | $R^2$ de variedad |
|---|---|---|---|---|
| `--arch auto` (código) | `AutoModelForCausalLM` | 0,60B–1,48B | enruta a `gemma` | 0,930 |
| `--arch auto` (matemáticas y tool calling) | `AutoModelForCausalLM` | 0,60B–1,48B | enruta a `qwen` | 0,973 |
| `qwen_0p6b` | `AutoModelForCausalLM` | 0,60B | 47,22 % MBPP; 35,00 % GSM8K (`####`); 64,29 % (métrica truncada en la información disponible) | no disponible |

No se han publicado en la información disponible resultados completos de benchmarks para el resto de familias, para los clasificadores ViT/ModernBERT/Whisper ni para los adaptadores LoRA.

## Requisitos de hardware

- VRAM para inferencia del checkpoint `mvm`: no disponible de forma explícita; el repositorio ocupa 2,4 GB, por lo que la carga del checkpoint requiere al menos ese orden de magnitud en memoria.
- La model card indica que la compilación de LoRA PEFT para LLM de 26,4B–35B cabe en una sola GPU de menos de 36 GiB.
- GPU recomendadas: no disponibles. La instalación requiere PyTorch >= 2.2 para la plataforma elegida (CUDA, ROCm o CPU).
- No se indica si el checkpoint cabe en GPU de consumo; el tamaño del repo (2,4 GB) es compatible con GPUs de consumo de gama alta, pero no hay confirmación en la información disponible.
- Despliegue: los modelos sintetizados se cargan con `transformers` estándar (`AutoModelForCausalLM`, `AutoModelFor*Classification`) y `peft` para LoRA, con `trust_remote_code=False`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles, salvo la selección de tronco `--arch auto` en menos de 50 ms.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables directos (generadores de pesos en espacio latente con flow matching). Como referencia de los modelos base utilizados:

| Modelo | Rol en el proyecto | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ninachaubal/mvm-theta3b-v0.3` | Generador de pesos (hypernetwork) | no disponible | 8.192 (codificador de especificaciones) | MIT | Hugging Face, 137 descargas |
| `weightspacelabs/theta-3B` | Modelo base en espacio de pesos | 3B (según nombre) | no disponible | no disponible | Hugging Face |
| `google/embeddinggemma-2` | Codificador de especificaciones | no disponible | 8.192 | no disponible | Hugging Face |

No hay datos suficientes para comparar rendimiento frente a alternativas de la misma categoría.

## Limitaciones y advertencias

- Prototipo de investigación temprano: la propia model card advierte de interfaces en evolución, asperezas y iteración activa entre versiones.
- Sesgos conocidos: no disponibles.
- Riesgo de alucinación: no evaluado en la información disponible; los modelos sintetizados heredan las características de sus troncos (`Llama`, `Gemma`, `Qwen`, `OLMo`), pero no se documenta su comportamiento.
- Limitaciones de contexto e idioma: el codificador de especificaciones admite 8.192 tokens; los idiomas soportados no están declarados.
- Licencia MIT para el checkpoint, pero las licencias de los modelos base (`theta-3B`, `embeddinggemma-2`) y de los troncos sintetizados deben verificarse por separado antes de uso comercial.
- Los resultados de benchmarks publicados son parciales (solo `qwen_0p6b` y las rutas de `--arch auto`), por lo que no permiten caracterizar el rendimiento global del sistema.
- La evaluación se realiza sobre modelos sintetizados, no sobre el checkpoint `mvm` como modelo de inferencia; usarlo como LLM de chat no es su propósito declarado.

## Enlaces

- Hugging Face: https://huggingface.co/ninachaubal/mvm-theta3b-v0.3
- Repositorio de código y CLI: https://github.com/ninachaubal/mvm
- Recetas y changelog: https://github.com/ninachaubal/mvm/blob/main/RECIPES.md · https://github.com/ninachaubal/mvm/blob/main/CHANGELOG.md
- Modelo base en espacio de pesos: https://huggingface.co/weightspacelabs/theta-3B
- Codificador de especificaciones: https://huggingface.co/google/embeddinggemma-2
