# ThalisAI/solstice-sarah-kerrigan-lora

## Resumen
Solstice Sarah Kerrigan LoRA v2 es un adaptador de bajo rango (LoRA) para generación de imágenes de pixel art a 32×32, entrenado sobre el modelo base ThalisAI/solstice-62m-pixel-art. Lo desarrolla ThalisAI y permite incorporar la identidad visual de Sarah Kerrigan, personaje de StarCraft, en cinco atuendos distintos: armadura zerg completa como Reina de las Cuchillas, mono Ghost gris azulado con coleta roja, chaqueta de fatiga militar terran, mono de cuero negro y conjunto con top morado y placas de caparazón zerg.

El adaptador se distribuye en safetensors (fp32 y bf16) y funciona tanto en modo Regular como Turbo del modelo base, con una fuerza recomendada de 1.0. El entrenamiento se realizó con sprites sintéticos generados con Krea 2 y un esquema de preservación previa del 50% para reducir el olvido de capacidades del modelo base, con una deriva medida de solo +0.6% en sprites ordinarios no condicionados por el nombre del personaje.

La relevancia del adaptador reside en su enfoque de bajo coste: un modelo base de 62 millones de parámetros más un LoRA de rango 6 que aporta un personaje concreto sin necesidad de reentrenar el modelo completo, lo que facilita el despliegue en entornos con recursos limitados y flujos de trabajo de pixel art en ComfyUI o scripts de generación.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelo base de difusión text-to-image de 62M de parámetros |
| Parametros totales | No disponible (adaptador LoRA; rango final 6 tras reducción desde rango 16) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo text-to-image; sin contexto de texto definido en la información) |
| Tipos de cuantizacion | fp32 y bf16 en los pesos del adaptador; el modelo base soporta sus propias cuantizaciones |
| Idiomas soportados | No disponible (prompts en inglés según los ejemplos de la model card) |
| Licencia | Apache-2.0 (sobre los pesos del adaptador; no otorga derechos sobre el personaje) |
| Formato de pesos | safetensors (`sarah-kerrigan.safetensors` en fp32 y `sarah-kerrigan.bf16.safetensors` en bf16) |

## Arquitectura y entrenamiento
El adaptador es un LoRA entrenado sobre las capas de atención y MLP del modelo base Solstice 62M 1.0 (d62-1224). El entrenamiento partió de rango y alpha 16 con un 50% de preservación previa (sprites ordinarios generados por el modelo base sin el nombre del personaje), optimizador AdamW con tasa de aprendizaje 2e-4 (100 pasos de calentamiento y luego constante), batch de 16 y aumento por espejo. Posteriormente, los pesos se redujeron a rango 6 mediante el comando `reduce` del entrenador de la release, verificando que las hojas de muestra con semilla fija coincidían visualmente con el archivo de rango 16.

Los datos de entrenamiento consistieron en sprites sintéticos generados con Krea 2, con aproximadamente una octava parte reservada para validación. El entrenamiento alcanzó el paso 5.000 de 5.000, con una pérdida de validación que descendió de 0.1108 a 0.0756 (mínimo de 0.0733 en el paso 4.250). En sprites ordinarios retenidos generados por el modelo base 1.0 sin el nombre, la pérdida cambió un +0.6% respecto al base, lo que mide deriva y no fidelidad de parecido. Existe también una versión beta (d62-1211) en el paso 1.750 de 2.000, con su propia configuración en `d62-1211/train-config.json`.

## Capacidades
- Generación de sprites y retratos en pixel art a resolución 32×32 con la identidad de Sarah Kerrigan.
- Cinco atuendos diferenciados: armadura zerg completa (Reina de las Cuchillas), mono Ghost gris azulado con coleta roja, chaqueta de fatiga militar terran, mono de cuero negro y conjunto con top morado y placas de caparazón.
- Control de proporciones mediante las etiquetas `game proportions` (cabeza más grande y cuerpo más corto), `film proportions` (figura más alta) o ninguna para retratos.
- Soporte de vistas: cuerpo completo de pie, vista frontal o trasera, retrato de cabeza y hombros, vista de tres cuartos.
- Funciona con los modos Regular (normal) y Turbo del modelo base.
- Disparador de prompt: el nombre `Sarah Kerrigan` al inicio del prompt activa el personaje.
- Integración con el nodo LoRA de Pixel Art Nodes para ComfyUI y con el script `generate.py` del modelo base.
- No se dispone de información sobre tool calling, agentes, capacidades multilingües ni otras modalidades (audio, vídeo) en la información proporcionada.

## Casos de uso
- Generación de hojas de personaje para videojuegos retro: el adaptador produce sprites de 32×32 en cinco atuendos y múltiples vistas, lo que permite montar hojas de animación o retratos para prototipos de juegos con estética pixel art sin dibujar manualmente cada variante.
- Prototipado rápido de personajes en ComfyUI: mediante el nodo LoRA de Pixel Art Nodes se puede integrar el adaptador en un flujo de trabajo existente para iterar sobre prompts y semillas y obtener variantes de vestuario de forma reproducible.
- Creación de contenido fan art con control de estilo: al fijar la semilla y cambiar el atuendo en el prompt se obtienen comparativas consistentes entre el traje Ghost y el caparazón zerg, útil para ilustraciones o material promocional no oficial.
- Generación por lotes en scripts: el script `generate.py` del modelo base acepta `--lora` y `--seed`, lo que permite automatizar la producción de conjuntos de sprites para documentación, wikis o catálogos internos.
- Evaluación de adaptadores LoRA de bajo rango: el repositorio incluye configuraciones de entrenamiento y métricas de deriva, lo que lo convierte en un caso práctico para estudiar preservación previa y reducción de rango en modelos pequeños.
- Docencia y experimentación con modelos de 62M: al requerir recursos muy reducidos, el adaptador sirve para demostrar el flujo completo de entrenamiento, reducción y despliegue de un LoRA sobre un modelo de difusión pequeño en equipos de laboratorio o aula.
- Comparación de proporciones game frente a film: útil para diseñadores que necesitan decidir el estilo de silueta de un personaje antes de escalar a un pipeline de producción mayor.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta métricas de entrenamiento: pérdida de validación de 0.1108 a 0.0756 (mínimo 0.0733 en el paso 4.250) y un cambio de +0.6% en la pérdida sobre sprites ordinarios retenidos respecto al modelo base, métrica que mide deriva y no fidelidad de parecido.

## Requisitos de hardware
- VRAM estimada: no disponible de forma explícita; el adaptador ocupa 0.1 GB en el repositorio y el modelo base tiene 62M de parámetros, por lo que el conjunto completo es muy ligero y cabe en GPUs de gama baja.
- GPU recomendadas: no se especifican en la información; por el tamaño del modelo base (62M) y del adaptador (rango 6, fp32 o bf16), cualquier GPU consumer con unos pocos GB de VRAM debería ser suficiente.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU consumer moderna; no se detallan modelos concretos.
- Opciones de despliegue: nodo LoRA de Pixel Art Nodes para ComfyUI y script `generate.py` del modelo base con el flag `--lora`; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de difusión text-to-image de este tipo.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares
No se dispone de información sobre modelos comparables en la documentación proporcionada. El adaptador pertenece a la categoría de LoRA de personaje sobre un modelo base de pixel art de 62M; no se han encontrado en la información referencias a alternativas de la misma categoría, tamaño o tarea.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Solstice Sarah Kerrigan LoRA (este) | LoRA rango 6 sobre base de 62M | No disponible | Sin benchmarks publicados; deriva +0.6% en sprites ordinarios | Apache-2.0 (adaptador) | Hugging Face, 0 descargas, 0 likes |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias
- Sesgos conocidos: no se documentan sesgos específicos en la información proporcionada; al tratarse de un personaje ficticio concreto, el adaptador está sesgado hacia esa identidad y sus cinco atuendos.
- Riesgo de alucinación: no aplica en el sentido de texto, pero sí existe riesgo de que el modelo base genere rasgos del personaje en prompts no relacionados con el nombre; la model card indica que sin el nombre, el control de traje morado tiende a producir rostros humanos similares a la forma de caparazón de Kerrigan, mientras que músico, caballero y manzana apenas cambian.
- Limitaciones de contexto o idioma: los prompts de ejemplo están en inglés y no se especifican idiomas soportados; la resolución está fijada a 32×32 sprites y retratos, lo que limita el detalle.
- Restricciones de licencia: la licencia Apache-2.0 se aplica únicamente a los pesos del adaptador y no otorga derechos sobre el personaje, el nombre ni la imagen de Sarah Kerrigan, que pertenece a Blizzard Entertainment; el repositorio no está afiliado ni respaldado por Blizzard. Es necesario revisar las normas aplicables antes de usar el personaje comercialmente.
- Caveat de producción: la versión v2 requiere los pesos 1.0 del modelo base (d62-1224); los archivos beta para d62-1211 están en el subdirectorio `d62-1211/` y no son compatibles con la versión 1.0. Al actualizar un flujo existente hay que volver a seleccionar el adaptador en el nodo LoRA, ya que el nombre completo del archivo es `sarah-kerrigan`.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria publicada.

## Enlaces
- Hugging Face: https://huggingface.co/ThalisAI/solstice-sarah-kerrigan-lora
- Modelo base: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- LoRA Atlas: https://thalismind.github.io/solstice-lora-atlas/
- Embedding Atlas: https://thalismind.github.io/solstice-embedding-atlas/
- Pixel Art Nodes (ComfyUI): https://github.com/thalismind/comfyui-pixel-art-nodes
