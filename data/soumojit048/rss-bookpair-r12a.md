# Soumojit048/rss-bookpair-r12a

## Resumen

`Soumojit048/rss-bookpair-r12a` es un repositorio de checkpoints de robótica que contiene diez fine-tunes del modelo de politica visuomotora `pi05_droid` (familia openpi), desarrollados por el usuario Soumojit048. El objetivo es comparar dos estrategias de generacion de datos de entrenamiento —un brazo "planner" con episodios generados por un planificador y un brazo "steered" con episodios guiados— sobre las mismas seis tareas de manipulacion de libros y bolsas de papel, con 12 episodios por celda.

Cada brazo se entrena con un tronco de learning rate constante y despues se bifurca en ramas de cooldown que decaen el LR hasta cero entre el paso N y el paso 1,2N, con N en {4000, 8000, 12000, 16000, 20000}. El repositorio ocupa 71,6 GB y esta pensado para evaluacion en simulacion mediante el framework openpi, no para despliegue generico de texto.

Su relevancia es metodologica: permite estudiar el efecto del tipo de datos (planner frente a steered) y del momento de cooldown sobre el rendimiento de una politica de imitacion basada en VLM, manteniendo constantes el resto de hiperparametros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Politica visuomotora pi0.5 (VLM PaliGemma + action expert), configuracion `pi05_droid` |
| Parametros totales | No disponible (VLM `gemma_2b_lora` + action expert `gemma_300m`; el total exacto no se indica) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (se distribuyen pesos EMA en `params/`, sin cuantizaciones publicadas) |
| Idiomas soportados | No disponible (prompts de tarea en ingles) |
| Licencia | other |
| Formato de pesos | Estructura openpi (`params/` con pesos EMA, `assets/droid/norm_stats.json`, `_CHECKPOINT_METADATA`) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura pi0.5 de openpi: un VLM PaliGemma de aproximadamente 2B parametros adaptado con LoRA (`gemma_2b_lora`) que procesa la observacion visual y el prompt de tarea, acoplado a un action expert de aproximadamente 300M parametros (`gemma_300m`) completamente fine-tuneado que genera secuencias de acciones. El horizonte de accion es de 15 pasos.

El entrenamiento parte de `pi05_droid` y se realiza sobre una mezcla de 90 % simulacion y 10 % datos reales de DROID, con batch de 32, EMA de 0,999 y learning rate constante de 5e-5 en el tronco. Se cubren seis tareas: `bag_pick`, `book_pick`, `book_box_1`, `book_box_2`, `book_platform_1` y `book_platform_2`, cada una con 12 episodios por celda y dos brazos (planner y steered). Las ramas de cooldown se bifurcan del tronco en el paso N y se entrenan hasta 1,2N con el LR decayendo a cero, lo que permite comparar ambos brazos en el mismo N y estudiar el efecto del cooldown.

## Capacidades

- Control roboticos visuomotor: genera acciones de manipulacion (pick, slide, push, grasp) condicionadas a observacion visual y prompt textual.
- Ejecucion de tareas de picking y desplazamiento de objetos rigidos (libros, bolsas de papel) sobre superficies (caja, plataforma).
- Seguimiento de instrucciones en lenguaje natural en ingles mediante prompts de tarea predefinidos.
- Integracion con el pipeline de openpi (`policy_config.create_trained_policy`) para evaluacion en simulacion.
- No soporta generacion de texto libre, razonamiento conversacional, tool calling, agentes multi-paso ni capacidades multilingues: es una politica de accion, no un LLM de proposito general.
- No dispone de modo thinking, vision general ni audio fuera del uso previsto como entrada visual para la politica.

## Casos de uso

- Evaluacion comparativa de estrategias de datos en robotica: cargar los pares planner/steered en el mismo paso N y medir tasas de exito en simulacion para decidir que tipo de episodios genera mejores politicas.
- Estudio del efecto del cooldown de learning rate: comparar el checkpoint en el paso N con su rama de cooldown en 1,2N para determinar si el decaimiento mejora la estabilidad de la politica.
- Investigacion en imitacion visuomotora sobre DROID: usar los checkpoints como punto de partida o referencia para experimentos de fine-tuning con mezclas sim/real (90/10).
- Benchmark interno de tareas de manipulacion de libros: reproducir las seis tareas (`book_box_1`, `book_platform_2`, etc.) con los prompts documentados para comparar configuraciones.
- Desarrollo de pipelines de evaluacion en openpi: los checkpoints incluyen `norm_stats.json` y metadatos, lo que facilita montar harnesses de evaluacion reproducibles en simulacion.
- Analisis de escalado de pasos de entrenamiento: la rejilla N = 4000, 8000, 12000, 16000 y 20000 permite trazar curvas de rendimiento frente a pasos de tronco.
- Docencia y prototipado en robotica: ejemplo completo de como se estructura un checkpoint openpi (params, assets, metadatos) y como se carga con la variante LoRA del VLM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona evaluaciones en simulacion pero no reporta tasas de exito ni metricas numericas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con un VLM de ~2B en LoRA y un action expert de ~300M, la inferencia en precision completa requiere del orden de varios GB, pero no se documenta la cifra exacta.
- GPU recomendadas: no disponible; el entrenamiento con batch 32 sobre un VLM de 2B sugiere GPUs de datacenter (A100/H100) o, como minimo, GPUs consumer de gama alta con suficiente VRAM.
- Cabe en GPU consumer: no confirmado en la informacion proporcionada.
- Opciones de despliegue: openpi (`policy_config.create_trained_policy` con `paligemma_variant="gemma_2b_lora"` y `action_expert_variant="gemma_300m"`). El script `serve_policy.py` con `--policy.config=pi05_droid` no funciona tal cual porque el arbol de parametros no coincide sin la variante LoRA.
- Latencia y throughput: no disponibles.
- Nota de almacenamiento: el repositorio completo ocupa 71,6 GB; la descarga selectiva de un checkpoint se hace con `huggingface-cli download ... --include "<carpeta>/*"`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Soumojit048/rss-bookpair-r12a` | VLM ~2B (LoRA) + action expert ~300M | No disponible | Sin metricas publicadas | other | Hugging Face (10 checkpoints) |
| `pi05_droid` (openpi, base) | VLM ~2B + action expert ~300M | No disponible | No disponible en esta ficha | No disponible | openpi / Hugging Face |
| `pi0` (openpi) | No disponible | No disponible | No disponible en esta ficha | No disponible | openpi |

No se dispone de datos suficientes en la informacion proporcionada para una comparativa cuantitativa con alternativas.

## Limitaciones y advertencias

- Es una politica de accion especifica para seis tareas de manipulacion; no generaliza a texto, codigo ni otras tareas fuera de su distribucion de entrenamiento.
- Entrenada mayoritariamente en simulacion (90 %) con solo un 10 % de datos reales DROID, lo que puede limitar la transferencia a robot real.
- La licencia es "other" sin texto de licencia incluido en la informacion disponible; es necesario consultar el repositorio antes de cualquier uso comercial.
- Los prompts de tarea estan en ingles y son fijos; no hay soporte multilingue documentado.
- La carga requiere la configuracion exacta (`paligemma_variant="gemma_2b_lora"`, `action_expert_variant="gemma_300m"`); usar la configuracion por defecto de `pi05_droid` provoca desajuste del arbol de parametros.
- Riesgo de sobreajuste a las seis tareas y celdas concretas (12 episodios por celda), con posible sensibilidad a variaciones de posicion, iluminacion o tipo de objeto.
- El repositorio es grande (71,6 GB) y contiene diez checkpoints; conviene descargar solo la carpeta necesaria.
- No hay resultados de benchmarks publicados que permitan estimar fiabilidad en produccion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Soumojit048/rss-bookpair-r12a
- Framework openpi (referenciado en la model card): no se proporciona URL en la informacion disponible.
- Paper de pi0.5 / DROID: no se proporciona URL en la informacion disponible.
