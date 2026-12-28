# Rhine-AI/basil-1b-checkpoints

## Resumen

Rhine-AI/basil-1b-checkpoints es un repositorio de checkpoints intermedios del modelo Basil-1B, un modelo de lenguaje de 1.000 millones de parametros basado en difusion con un esquema de block-diffusion, desarrollado por Rhine-AI (autoria del paper: Andrea Miele, Riccardo Tripodi, Robin Faro, Kimon Protopapas, Aurelien Lucchi e Ilija Bogunovic). El repositorio no contiene un modelo final: agrupa los pesos EMA (media movil exponencial) de las etapas de preentrenamiento y de ajuste supervisado (SFT) que sirvieron para entrenar los modelos publicados Rhine-AI/basil-1b y Rhine-AI/basil-1b-tsd.

El interes practico de este repositorio es de investigacion: permite analizar la curva de entrenamiento del modelo, reanudar una etapa desde los pesos de un paso concreto o iniciar nuevos entrenamientos desde un checkpoint determinado. Incluye 10 checkpoints de preentrenamiento (desde 4.860 hasta 41.700 pasos, con 5,10B a 43,73B tokens) y 10 de SFT (desde 4.880 hasta 39.400 pasos, con 5,12B a 41,31B tokens), de los cuales cuatro incluyen el estado completo del entrenador para reanudar de forma exacta.

Los checkpoints se distribuyen en bf16 con formato safetensors, bajo licencia Apache 2.0, y el repositorio completo ocupa 90,4 GB. El modelo final que se obtiene tras las etapas posteriores de postentrenamiento no forma parte de este repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion con block-diffusion (segun tags y model card) |
| Parametros totales | 1B (según el nombre Basil-1B y el paper) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en bf16) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16, EMA); tokenizer incluido en cada carpeta de paso |

## Arquitectura y entrenamiento

Basil-1B es un modelo de lenguaje de difusion con block-diffusion, segun los tags del repositorio y el titulo del paper asociado (arXiv:2612.37545, "Basil 1B: Building a Reasoning Diffusion Language Model with Resource-Efficient Training"). A diferencia de los transformers autorregresivos clasicos, un modelo de difusion genera tokens mediante un proceso de denoising, y la variante block-diffusion restringe ese proceso a bloques, combinando paralelismo dentro del bloque con generacion secuencial entre bloques. La model card no detalla la configuracion interna (número de capas, dimensiones, cabezas, ventana de contexto ni mecanismo de atencion concreto), por lo que esos datos quedan como no disponibles en esta ficha.

El repositorio documenta dos etapas de entrenamiento con sus recuentos de tokens y pasos. El preentrenamiento comprende 10 checkpoints entre 4.860 y 41.700 pasos, equivalentes a 5,10B y 43,73B tokens respectivamente. El SFT comprende 10 checkpoints entre 4.880 y 39.400 pasos, equivalentes a 5,12B y 41,31B tokens. La decadencia del learning rate continua la numeracion de pasos de cada etapa: el preentrenamiento decae desde el paso 33.940 y el SFT desde el paso 34.120. Los cuatro pasos con directorio `training-state/` (pretrain 33.940 y 41.700; SFT 34.120 y 39.400) almacenan pesos, EMA, optimizador, planificador de LR, contador de pasos y la posicion del data loader. El entrenamiento se realizo con el codigo de `src/basil_train` del repositorio GitHub Rhine-AI-Lab/basil, sobre 8 rangos de paralelismo de datos con 4 workers de carga por rango. La receta de SFT incluye una fuente denominada violetto cuyas respuestas se regeneran en lugar de descargarse, lo que impide reanudar el SFT sobre el mismo flujo de datos; el preentrenamiento se reconstruye byte a byte y sí permite reanudacion exacta.

## Capacidades

- Generacion de texto mediante decodificacion por difusion por bloques, con el modo de inferencia `gated_of` documentado en el ejemplo de la model card.
- Razonamiento: el paper se titula "Building a Reasoning Diffusion Language Model", si bien la model card no detalla capacidades concretas de razonamiento por checkpoint.
- Los checkpoints de SFT estan ajustados al formato de chat; los de preentrenamiento son modelos base y no fueron entrenados con el formato de conversacion.
- Reanudacion de entrenamiento: los checkpoints con `training-state/` permiten continuar exactamente desde el estado guardado.
- Inicializacion de nuevas ejecuciones desde los pesos EMA de cualquier paso mediante `init_from`.
- No se documentan en la informacion disponible capacidades de tool calling, agentes, vision, audio, multilingueismo ni modo de pensamiento explicito.

## Casos de uso

- Analisis de curvas de entrenamiento en investigacion: comparar los 20 checkpoints intermedios para estudiar la evolucion de la perdida, la estabilidad del EMA y el efecto del learning rate decay a lo largo de 43,73B tokens de preentrenamiento y 41,31B de SFT.
- Reanudacion exacta de un entrenamiento: descargar `pretrain/step-33940/training-state/*`, reconstruir el dataset con Rhine-AI/basil-1b-data y relanzar la etapa con `configs/stages/pretrain.toml` sobre 8 rangos de datos para continuar desde el paso 33.940 sin perder el estado del optimizador ni la posicion del data loader.
- Inicializacion de nuevas etapas desde pesos intermedios: usar `init_from = "pretrain/step-41700"` con `init_weights = "ema"` en un archivo TOML de etapa para lanzar, por ejemplo, un SFT propio desde el checkpoint de preentrenamiento final.
- Evaluacion de checkpoints base frente a SFT: cargar con `basil-infer --mode gated_of --precision bf16` distintos pasos de `pretrain/` y `sft/` para medir el efecto del ajuste supervisado en tareas concretas.
- Reproduccion de ablaciones de eficiencia: el paper aborda entrenamiento resource-efficient, y los checkpoints con estado completo permiten repetir desde un punto intermedio con distinto numero de rangos o workers para cuantificar el impacto en la convergencia.
- Investigacion sobre modelos de lenguaje de difusion: usar los pesos bf16 en safetensors como punto de partida para estudiar la block-diffusion, comparar el proceso de denoising con modelos autorregresivos de 1B o investigar estrategias de decodificacion paralela.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 1B parametros en bf16, aproximadamente 2 GB para los pesos mas memoria para KV/estado de activaciones; no se documenta el pico real de inferencia en modo de difusion.
- GPU recomendadas: no disponible en la model card; por tamano, cabe en cualquier GPU consumer reciente (p. ej., RTX 3060 de 12 GB o superiores) y en aceleradores de datacenter (A100, H100) para entrenamiento.
- Cabe en GPU consumer: sí, con los pesos en bf16 (alrededor de 2 GB).
- Opciones de despliegue documentadas: el paquete `basil_infer` del proyecto (comando `uv run basil-infer --ckpt ... --mode gated_of --precision bf16` y funcion `load_basil_checkpoint`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Requisitos de entrenamiento: 8 rangos de paralelismo de datos con 4 workers de carga por rango segun la receta oficial; el hardware exacto (tipo y número de GPU) no se detalla.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Rhine-AI/basil-1b-checkpoints | 1B | No disponible | Difusion block-diffusion (checkpoints intermedios) | Apache 2.0 | Hugging Face |
| Rhine-AI/basil-1b | 1B | No disponible | Difusion block-diffusion (modelo final) | No disponible en esta ficha | Hugging Face |
| Rhine-AI/basil-1b-tsd | 1B | No disponible | Difusion block-diffusion (variante postentrenada) | No disponible en esta ficha | Hugging Face |
| Modelos autorregresivos de 1B (p. ej., familia Llama 3.2 1B, Qwen2.5 1.5B) | 1B–1,5B | No disponible | Transformer autorregresivo | Licencias propias | Hugging Face |

La comparacion cuantitativa de rendimiento no es posible porque la informacion disponible no incluye benchmarks. Frente a los modelos autorregresivos de tamano similar, Basil-1B se distingue por su paradigma de generacion por difusion por bloques y por la publicacion de checkpoints intermedios con estado de entrenamiento, algo poco habitual en modelos cerrados de esa escala.

## Limitaciones y advertencias

- Este repositorio contiene checkpoints intermedios, no el modelo publicado: el ultimo paso de SFT no es Rhine-AI/basil-1b; los modelos finales provienen de etapas posteriores de postentrenamiento no incluidas.
- Los checkpoints de preentrenamiento son modelos base sin ajuste al formato de chat; su uso en conversacion dara resultados pobres.
- Los estados de SFT no permiten reanudacion exacta sobre el mismo flujo de datos porque las respuestas de la fuente violetto se regeneran, lo que altera longitudes de documentos y elimina entradas del orden de datos; deben usarse como referencia o como punto de partida desde los pesos.
- La reanudacion exacta del preentrenamiento exige el dataset reconstruido byte a byte, el mismo numero de rangos (8) y workers (4) y los ajustes de carga documentados; en otra configuracion debe usarse `init_from`.
- Licencia Apache 2.0: permite uso comercial y modificacion con atribucion; no se indican restricciones adicionales, pero tampoco se documentan condiciones de uso responsable.
- Sesgos y riesgo de alucinacion: no disponible en la informacion proporcionada; al ser un modelo de 1B, la fidelidad factual y la coherencia en contexto largo estan limitadas por escala, aunque no hay mediciones publicadas.
- Longitud de contexto e idiomas soportados no disponibles; no debe asumirse soporte multilingue ni ventanas largas.
- Toda verificacion en produccion requiere ejecutar evaluaciones propias: no existen benchmark públicos listados en esta ficha.
- El peso total del repositorio es de 90,4 GB; descargar el conjunto completo consume una cantidad considerable de almacenamiento, por lo que conviene seleccionar pasos concretos con `--include`.

## Enlaces

- Hugging Face: https://huggingface.co/Rhine-AI/basil-1b-checkpoints
- Modelo final: https://huggingface.co/Rhine-AI/basil-1b
- Modelo final (variante TSD): https://huggingface.co/Rhine-AI/basil-1b-tsd
- Dataset de entrenamiento: https://huggingface.co/Rhine-AI/basil-1b-data
- Repositorio de codigo: https://github.com/Rhine-AI-Lab/basil
- Paper: https://arxiv.org/abs/2612.37545
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
