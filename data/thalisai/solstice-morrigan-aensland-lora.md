# ThalisAI/solstice-morrigan-aensland-lora

## Resumen

Solstice Morrigan Aensland es un LoRA de bajo rango (rank 6 tras reducción) entrenado sobre el modelo base Solstice 62M Pixel Art de ThalisAI, un generador de texto a imagen especializado en sprites y retratos en pixel art a resolución 32x32. El LoRA incorpora el personaje Morrigan Aensland con cinco conjuntos de ropa predefinidos y dos proporciones corporales ("game proportions" y "film proportions"), funcionando tanto con la variante Regular como con la variante Turbo del modelo base.

El problema que resuelve es la incorporación consistente de un personaje concreto en un generador de pixel art de muy bajo presupuesto paramétrico (62 millones de parámetros), algo poco habitual en modelos de difusión de texto a imagen, que suelen estar en el orden de miles de millones. Su relevancia radica en que demuestra que adaptadores LoRA de rank bajo (16 durante entrenamiento, reducido a 6) permiten especializar modelos pequeños con pérdida mínima de deriva sobre prompts no relacionados (+0.4% de variación de pérdida en 156 sprites de validación sin el nombre del personaje).

La ficha se publica sin datos de idiomas, benchmarks estándar ni requisitos de hardware documentados por el autor, por lo que varias celdas quedan marcadas como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre el modelo base Solstice 62M Pixel Art, pipeline text-to-image |
| Parametros totales | No disponible (adaptador LoRA de rank 6; el modelo base tiene 62 millones de parámetros) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | fp32 y bf16 (archivos `morrigan-aensland.safetensors` y `morrigan-aensland.bf16.safetensors`) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El adaptador se aplica sobre capas de atención y MLP del modelo base Solstice 62M Pixel Art, con rank 16 y alpha 16 durante el entrenamiento, y posteriormente se reduce a rank 6 mediante el comando `reduce` del trainer de la versión publicada. El entrenamiento usa AdamW con tasa de aprendizaje 2e-4 (100 pasos de warmup y después constante), batch de 16, espejado activado y un 50% de preservación de conocimiento previo (prior preservation) con sprites ordinarios generados por el modelo base 1.0 sin el nombre del personaje.

Se entrenó hasta el paso 5.000 de 5.000 sobre sprites sintéticos generados con Krea 2, con aproximadamente un octavo reservado para validación. La pérdida de validación pasó de 0.2254 (modelo base) a 0.1221 con el guardado publicado, con mínimo de 0.1103 en el paso 2.000. Sobre 156 sprites ordinarios de validación sin el trigger, la pérdida cambió solo un +0.4% respecto al base, lo que indica deriva mínima. Existe también una versión beta (`d62-1211`) entrenada hasta el paso 1.500 de 2.000 con configuración propia en su subdirectorio.

## Capacidades

- Generación de texto a imagen especializada en pixel art a 32x32 píxeles, tanto sprites de cuerpo completo como retratos.
- Representación de un personaje concreto (Morrigan Aensland) con rasgos consistentes entre generaciones cuando el nombre aparece primero en el prompt.
- Cinco conjuntos de ropa documentados (bodysuit negro, vestido morado, blazer marfil, cazadora roja de moto, top azul medianoche), cada uno con prompts de cuerpo completo y de retrato.
- Dos proporciones corporales seleccionables por prompt: "game proportions" (cabeza más grande y cuerpo más corto) y "film proportions" (figura más alta).
- Generación de alas por defecto en todas las ropas, cuyo color sigue al conjunto de ropa; en el caso del top azul, el pelo verde también cambia a azul.
- Compatibilidad con variantes Regular y Turbo del modelo base, con strength recomendado de 1.0.
- No dispone de: tool calling, capacidades de agente, razonamiento multi-paso, visión de entrada, audio o modo thinking.

## Casos de uso

- Generación de sprites de personaje para juegos 2D pixel art: el LoRA produce sprites de 32x32 en vistas frontal y trasera, con proporciones de juego, integrables directamente en pipelines de arte de videojuego retro.
- Creación de retratos de diálogo para personajes no jugadores: el prompt de retrato a tres cuartos con cualquiera de las cinco ropas permite poblar cajas de diálogo con un personaje consistente.
- Variación de vestuario en un mismo personaje: los cinco conjuntos documentados permiten cambios de ropa sin perder la identidad del personaje, útil para escenas o estados de juego.
- Prototipado rápido de assets en Game Jams: al ser un modelo de 62M con LoRA de rank 6, la generación puede ejecutarse en equipos modestos, y el strength de 1.0 reduce la curva de ajuste.
- Comparación de proporciones "game" vs "film": útil para decidir la estética del proyecto antes de encargar arte final o para generar variantes estilísticas de un mismo personaje.
- Investigación sobre adaptación de modelos de difusión pequeños: la documentación de métricas (pérdida de validación, deriva sobre prompts no relacionados, reducción de rank) sirve como referencia para experimentos de LoRA en modelos de bajo presupuesto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, etc.) en la información disponible. Las métricas de entrenamiento publicadas por el autor son:

| Metric | Value |
|---|---|
| Published save | 5,000 steps of a 5,000-step run |
| LoRA size | rank 6 (entrenado a rank 16, alpha 16 y luego reducido) |
| Learning rate, batch | 2e-4, batch 16 |
| Prior images | 0.5 of every batch (sprites ordinarios del mismo modelo base) |
| Validation loss | 0.2254 para el modelo base, 0.1221 con el guardado publicado (mínimo 0.1103 en el paso 2.000) |
| Drift without trigger | +0.4% (pérdida sobre 156 sprites ordinarios de validación generados por el base 1.0 sin el nombre del personaje) |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el adaptador LoRA de rank 6 es muy pequeño, y el requisito dominante corresponde al modelo base de 62 millones de parámetros (no documentado aquí).
- GPU recomendadas: no disponibles; por tamaño del modelo base (62M), es previsible que funcione en GPU consumer, pero el autor no publica requisitos.
- Cabe en GPU consumer: previsiblemente sí (modelo base de 62M), pero sin confirmación del autor.
- Opciones de despliegue: nodo LoRA en Pixel Art Nodes (extensión de ComfyUI, `comfyui-pixel-art-nodes`) y el script `generate.py` del repositorio del modelo base con el flag `--lora`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de modelos comparables de la misma categoría (LoRA de personaje sobre generadores de pixel art de 62M); el único punto de referencia documentado es el propio modelo base Solstice 62M Pixel Art sin adaptador, frente al cual se reporta la comparación de deriva (+0.4%) y pérdida de validación.

## Limitaciones y advertencias

- Las poses de caminar y sentarse a veces se generan como poses de pie, según advierte el propio autor.
- La aparición de alas es por defecto en todas las ropas; no se documenta cómo desactivarlas salvo por la variación de color que introduce cada conjunto.
- El trigger ("Morrigan Aensland") debe ir primero en el prompt; el autor no detalla el comportamiento con el trigger en otra posición.
- Sesgos conocidos: no documentados.
- Riesgo de alucinación: no aplica como en modelos de lenguaje, pero sí existe riesgo de generar rasgos del personaje fuera de las cinco ropas documentadas.
- Restricciones de licencia: licencia Apache 2.0 declarada en la metadata y el README, sin caveat adicional visible; conviene revisar la licencia del modelo base y de las imágenes sintéticas (Krea 2) usadas en el entrenamiento, no detallada aquí.
- Producción: el autor advierte que la métrica de drift mide deriva, no parecido; el parecido del personaje se validó por inspección visual de hojas fijas de semillas, no mediante métrica objetiva. La versión publicada es el paso 5.000 aunque la pérdida mínima fue en el paso 2.000.
- Idiomas soportados no disponibles; el prompt de ejemplo está en inglés y no hay indicación de soporte multilingüe.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/ThalisAI/solstice-morrigan-aensland-lora)
- [Modelo base Solstice 62M Pixel Art](https://huggingface.co/ThalisAI/solstice-62m-pixel-art)
- [Solstice LoRA Atlas (explorador de LoRAs)](https://thalismind.github.io/solstice-lora-atlas/#lora=morrigan-aensland)
- [Solstice Embedding Atlas](https://thalismind.github.io/solstice-embedding-atlas/)
- [Pixel Art Nodes para ComfyUI](https://github.com/thalismind/comfyui-pixel-art-nodes)
- Configuración de entrenamiento del LoRA: `train-config.json` (en el repositorio)
- Versión beta: subdirectorio `d62-1211/` con su `train-config.json` (en el repositorio)
- Prompts exactos de las hojas de comparación: `prompts.txt` (en el repositorio)
- Archivos de pesos: `morrigan-aensland.safetensors` (fp32) y `morrigan-aensland.bf16.safetensors` (bf16)
