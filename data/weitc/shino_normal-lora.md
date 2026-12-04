# WeiTC/shino_normal-lora

## Resumen

`shino_normal-lora` es un adaptador LoRA de personaje publicado por el usuario WeiTC en Hugging Face. Está diseñado para inyectar en un modelo de difusión de imágenes el aspecto del personaje "Shino" (identificado en la model card como 小鸟游星野, Takanashi Hoshino), mediante una palabra de activación concreta: `shino_normal`. El repositorio es de tipo LoRA, con un tamaño de 0,1 GB, lo que es coherente con un adaptador de bajo rango y no con un modelo completo.

El adaptador se entrena sobre la base Anima 2B (`anima-base-v1.0.safetensors`), un modelo de difusión de 2.000 millones de parámetros que utiliza Qwen3 como codificador de texto. La model card especifica la red `networks.lora_anima` con dimensión 32 y alpha 16, resolución de entrenamiento de 1024×1024 y un esquema de flow-matching con `discrete_flow_shift` de 3.0.

La relevancia de esta ficha es acotada: se trata de un LoRA de personaje para generación de imágenes anime, sin métricas publicadas, sin pipeline declarado y sin descargas ni valoraciones en el momento de la consulta. Es útil para quien ya trabaje con la familia Anima 2B y quiera reproducir el personaje, pero no aporta capacidades de texto, razonamiento o código.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelo de difusión Anima 2B; red `networks.lora_anima`, dim 32 / alpha 16 |
| Parametros totales | no disponible (adaptador LoRA; el repositorio ocupa 0,1 GB) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible (modelo de imagen; el codificador de texto es Qwen3) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (la palabra de activación es `shino_normal`; la model card está en chino e inglés) |
| Licencia | creativeml-openrail-m |
| Formato de pesos | no disponible (repo de 0,1 GB; la model card no detalla safetensors ni GGUF) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de bajo rango aplicado sobre el modelo base Anima 2B, que según la model card utiliza Qwen3 como codificador de texto. La configuración declarada es `networks.lora_anima` con dimensión 32 y alpha 16, lo que da una escala efectiva de 0,5 si se aplica la relación alpha/dim habitual. El entrenamiento se realizó a resolución 1024×1024 y con un esquema de flow-matching, con `discrete_flow_shift` fijado en 3.0.

No se especifican en la información disponible el número de imágenes de entrenamiento, el número de pasos, el optimizador, la composición del dataset ni si hubo regularización o captions automáticos. Tampoco se documenta el proceso de selección de checkpoints ni el método de validación. No hay información sobre innovaciones técnicas adicionales más allá del uso de flow-matching en el entrenamiento.

## Capacidades

- Generación de imágenes de personaje: inyecta el aspecto de "Shino" en el modelo base Anima 2B cuando se incluye la palabra de activación `shino_normal` en el prompt positivo.
- Composición de escenas: la model card sugiere prompts del tipo `shino_normal, 1girl, solo, full body, ...`, lo que indica soporte para control de plano y encuadre mediante prompting.
- Ajuste de intensidad: la model card recomienda una fuerza de LoRA entre 0,8 y 1,0, lo que permite modular la influencia del personaje sobre la salida.
- Integración con el ecosistema Anima: al ser un LoRA sobre `anima-base-v1.0`, se puede combinar con otros adaptadores y con el pipeline de inferencia propio de ese modelo base.
- No hay evidencia de soporte de tool calling, agentes, razonamiento multi-paso, visión, audio ni capacidades multilingües más allá del prompt en el codificador de texto Qwen3.

## Casos de uso

- Ilustración de personaje consistente: usar `shino_normal` como palabra de activación junto a la base Anima 2B para generar variaciones del personaje manteniendo su identidad visual en una serie de ilustraciones.
- Creación de hojas de personaje: generar vistas de cuerpo completo (`full body`) con distintos encuadres y poses para documentar el diseño del personaje.
- Prototipado de fan art: producir bocetos rápidos a 1024×1024 para validar composiciones antes de un render final de mayor calidad.
- Integración en flujos de trabajo con ComfyUI o similares: cargar el LoRA sobre el checkpoint Anima 2B y encadenarlo con otros nodos de control (pose, depth) para escenas más dirigidas.
- Pruebas de consistencia de estilo: comparar salidas con fuerza 0,8 frente a 1,0 para calibrar cuánto del personaje se conserva frente a la estética del modelo base.
- Material de referencia para proyectos derivados: servir como base para entrenar variantes del personaje con otros atuendos o expresiones, partiendo de este adaptador como punto de partida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; depende del modelo base Anima 2B y de la precisión de carga, no del adaptador LoRA, que ocupa 0,1 GB.
- GPU recomendadas: no disponible; la model card no especifica requisitos de hardware.
- Compatibilidad con GPU de consumo: no confirmada; el entrenamiento se hizo a 1024×1024, lo que sugiere que la inferencia a esa resolución requiere una GPU con VRAM suficiente para el modelo base completo.
- Opciones de despliegue: no se documentan en la model card; el adaptador está pensado para cargarse sobre `anima-base-v1.0.safetensors` en el pipeline de inferencia de Anima.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre otros LoRA de personaje para la base Anima 2B en la documentación proporcionada, por lo que no es posible establecer una comparativa con datos verificables.

| Modelo | Base | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| shino_normal-lora | Anima 2B | LoRA dim 32 / alpha 16 | no aplica | creativeml-openrail-m | Hugging Face |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No hay métricas de calidad, descargas ni valoraciones que permitan estimar la fidelidad del personaje o la estabilidad del adaptador.
- La model card no documenta el dataset de entrenamiento, por lo que se desconocen posibles sesgos de composición, iluminación o estilo heredados de las imágenes usadas.
- Riesgo de sobreajuste al personaje: con fuerza 1,0 puede imponer rasgos del personaje incluso cuando el prompt pide otra cosa; conviene validar con 0,8.
- La palabra de activación `shino_normal` es obligatoria; sin ella el adaptador puede tener poco o ningún efecto.
- Licencia CreativeML OpenRAIL-M: permite uso comercial con restricciones de uso responsable, pero conviene revisar las cláusulas de redistribución y de uso prohibido antes de integrarlo en un producto.
- El repositorio no declara pipeline ni idiomas, y la documentación está en chino e inglés; no hay garantías de soporte del autor.
- Al depender de Anima 2B y de Qwen3 como codificador de texto, cualquier limitación de esos modelos base (resolución, sesgos del codificador, idiomas del prompt) se traslada al adaptador.

## Enlaces

- Hugging Face: https://huggingface.co/WeiTC/shino_normal-lora
- Modelo base referenciado en la model card: `anima-base-v1.0.safetensors` (sin URL directa en la información disponible)
- Codificador de texto referenciado: Qwen3 (sin URL directa en la información disponible)
- Licencia CreativeML OpenRAIL-M: https://huggingface.co/spaces/CompVis/stable-diffusion-license
