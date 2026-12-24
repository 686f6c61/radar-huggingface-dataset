# ThalisAI/solstice-jinx-lora

## Resumen

Solstice Jinx LoRA es un adaptador LoRA de bajo rango para generación de imágenes de texto a imagen, orientado a la producción de sprites y retratos en estilo pixel art de 32×32 píxeles del personaje Jinx (League of Legends). Lo desarrolla ThalisAI y se publica sobre el modelo base ThalisAI/solstice-62m-pixel-art, un modelo de 62 millones de parámetros de la familia Solstice. El adaptador añade al modelo base la capacidad de reproducir el personaje con cinco conjuntos de ropa distintos, con proporciones de videojuego o de película y desde múltiples vistas.

El adaptador se entrenó con 254 sprites sintéticos generados por Krea 2 (223 para entrenamiento, 70 de ellos retratos, y 31 reservados para validación), con rango y alpha de 16 en capas de atención y MLP, y un 50 % de preservación de conocimiento previo para limitar la deriva sobre indicaciones ajenas al personaje. El archivo se distribuye en safetensors, en fp32 y bf16, y es compatible tanto con el modo Regular como con Turbo del modelo base. La licencia del adaptador es Apache 2.0, aunque el personaje subyacente pertenece a Riot Games y no está cubierto por dicha licencia.

Es relevante porque ejemplifica un flujo de trabajo completo de ajuste fino ligero para un modelo de difusión pequeño (62 M de parámetros), con evaluación explícita de deriva y recursos de inspección (atlas de LoRAs y atlas de embeddings) publicados junto a los pesos, lo que permite auditar el comportamiento del adaptador antes de integrarlo en un pipeline.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (rango 16, alpha 16, capas de atención y MLP) sobre modelo base de difusión text-to-image ThalisAI/solstice-62m-pixel-art |
| Parámetros totales | No disponible (el modelo base tiene 62 M; no se indica el número de parámetros del adaptador) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (generación de imagen; resolución de salida 32×32 píxeles) |
| Tipos de cuantización | fp32 y bf16 (archivos `jinx.safetensors` y `jinx.bf16.safetensors`); no se documentan otras cuantizaciones |
| Idiomas soportados | No disponible (las indicaciones se escriben en inglés según los ejemplos de la model card) |
| Licencia | Apache 2.0 para los pesos del adaptador (el personaje Jinx pertenece a Riot Games y no está cubierto) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 con alpha 16 aplicado sobre capas de atención y MLP del modelo base ThalisAI/solstice-62m-pixel-art, un modelo de difusión de texto a imagen de 62 M de parámetros entrenado para generar pixel art. El entrenamiento se detuvo en el paso 1.750 de 2.000, con una pérdida de validación que bajó de 0,1750 a 0,1095. Se aplicó un 50 % de preservación de conocimiento previo (prior preservation) para reducir la deriva del modelo sobre indicaciones no relacionadas con el personaje: en 256 sprites ordinarios sin la palabra clave, la pérdida aumentó un 3,94 % respecto al modelo base, métrica que el autor presenta explícitamente como medida de deriva y no de fidelidad de parecido.

El conjunto de entrenamiento consta de 254 sprites sintéticos de Krea 2 (223 de entrenamiento, incluidos 70 retratos, y 31 reservados) generados específicamente para esta ejecución; no se incluyen fotogramas de videojuego ni imágenes con derechos de terceros. El adaptador se activa anteponiendo la palabra clave `Jinx` a la indicación, con una fuerza recomendada de 1,0, y funciona tanto con el modo Regular como con Turbo del modelo base. El control de proporciones se realiza mediante las etiquetas `game proportions` (cabeza más grande y cuerpo más corto) y `film proportions` (figura más alta), sin ninguna de las dos para retratos.

## Capacidades

- Generación de sprites de personaje en pixel art de 32×32 píxeles a partir de texto.
- Retratos de cabeza y hombros, incluyendo vistas de tres cuartos.
- Vistas completas del cuerpo en distintas orientaciones (frontal, trasera, lateral).
- Reproducción de cinco conjuntos de ropa predefinidos: top sin mangas negro con tirantes cruzados rosas; chaqueta corta marrón sobre camiseta negra; vestido de escenario magenta con motivos de estrella; chaqueta de motero punk morada sobre camiseta negra; y top de bikini rosa con pantalón vaquero rasgado y botas de combate.
- Control de proporciones mediante etiquetas de indicación (`game proportions` y `film proportions`).
- Compatibilidad con los modos Regular y Turbo del modelo base.
- Integración con el nodo LoRA de Pixel Art Nodes para ComfyUI y con el script `generate.py` del modelo base.
- Sin capacidades documentadas de tool calling, razonamiento multi-paso, agentes, visión agregada al adaptador ni audio.

## Casos de uso

- Creación de hojas de sprites para prototipos de videojuego: permitiría generar de forma repetible las vistas frontal, trasera y lateral de Jinx con las cinco ropas, listas para usar en un atlas de animación de un juego 2D de bajo presupuesto.
- Diseño de retratos de diálogo para juegos narrativos: las indicaciones de retrato de cabeza y hombros facilitan variantes por estado emocional o por vestuario, manteniendo el estilo pixel art de 32×32.
- Generación de material promocional con estética retro: artículos de blog, portadas de comunidad o avatares pueden producirse a partir de indicaciones breves con el mismo modelo que usan los sprites, evitando mezclar estilos.
- Banco de pruebas de pipelines de ajuste fino: el adaptador, con su informe de deriva y los atlas publicados, sirve para validar herramientas de entrenamiento LoRA sobre modelos de difusión pequeños antes de escalar a modelos mayores.
- Comparativa de proporciones estilísticas: la alternancia entre `game proportions` y `film proportions` con la misma semilla permite estudiar cómo cambia la silueta del personaje sin reentrenar nada.
- Pruebas de integración en ComfyUI: el nodo LoRA de Pixel Art Nodes permite encadenar el adaptador con otros LoRA de estilo de pixel art y medir la interacción entre ellos sobre indicaciones ajenas al personaje.
- Investigación sobre preservación de conocimiento previo: la métrica de incremento del 3,94 % de pérdida en indicaciones no relacionadas proporciona un punto de referencia para calibrar el porcentaje de prior preservation en otros adaptadores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar en la información disponible. Los únicos datos cuantitativos reportados por el autor son la pérdida de validación durante el entrenamiento (0,1750 → 0,1095 en el paso 1.750 de 2.000) y la variación del 3,94 % en la pérdida sobre 256 sprites ordinarios sin la palabra clave, medida de deriva.

## Requisitos de hardware

- El adaptador se distribuye en fp32 (`jinx.safetensors`) y bf16 (`jinx.bf16.safetensors`, la mitad de tamaño), lo que reduce la huella de memoria frente al primero; no se publican cifras de VRAM del adaptador ni del modelo base de 62 M en la información disponible.
- Al tratarse de un adaptador de un modelo de difusión de 62 M de parámetros a 32×32 píxeles, la huella total en inferencia sería lo que consume el modelo base más el adaptador; no hay estimaciones de VRAM publicadas.
- GPU recomendadas: no disponible; no se especifican modelos de GPU ni se documenta si funciona en tarjeta gráfica de consumo.
- Opciones de despliegue documentadas: nodo LoRA de Pixel Art Nodes en ComfyUI y el script `generate.py` del checkout del modelo base con la bandera `--lora`. No se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un adaptador de difusión de este tipo.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de datos de otros adaptadores LoRA de personaje equivalentes sobre el mismo modelo base ni de especificaciones de modelos comparables en la información proporcionada. El autor relaciona el adaptador con dos recursos propios sobre el mismo modelo base:

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ThalisAI/solstice-62m-pixel-art | Modelo base de difusión text-to-image | 62 M | No aplica | No disponible en la información | Hugging Face |
| ThalisAI/solstice-jinx-lora | LoRA de personaje sobre Solstice 62M | No disponible (rango 16, alpha 16) | No aplica | Apache 2.0 (adaptador) | Hugging Face, Atlas de LoRAs |
| ThalisAI/Krea-2-Pixel-Art-LoRAs | LoRA de estilo pixel art sobre Krea 2 | No disponible | No aplica | No disponible en la información | Hugging Face |

## Limitaciones y advertencias

- Advertencia de derechos: Jinx es un personaje de League of Legends propiedad de Riot Games; el repositorio no está afiliado ni respaldado por Riot Games y la licencia Apache 2.0 de los pesos no concede derechos sobre el personaje, su nombre ni su semejanza. El uso comercial debe revisarse caso por caso.
- Licencias de terceros: las condiciones de Krea 2 y del LoRA de pixel art de ThalisAI se aplican por separado; no se indica que este adaptador haya usado algún adaptador de personaje de terceros.
- El entrenamiento es sintético y parcial: 223 sprites de 254 disponibles, con parada en el paso 1.750 de 2.000, por lo que el ajuste no está completo.
- La métrica de deriva del 3,94 % mide el cambio de pérdida en indicaciones no relacionadas, no la fidelidad del parecido con el personaje; la semejanza no está cuantificada en la información disponible.
- Limitación de resolución: a 32×32 píxeles, poses con pliegues (como un vestido sentado) pueden confundirse con una postura de pie; el propio autor recomienda vistas laterales para desambiguar las rodillas y revisar que las trenzas y la armadura se lean por separado en poses de carrera.
- El adaptador está especializado en un único personaje: sin la palabra clave `Jinx` no se activa, y su influencia en indicaciones ajenas se limita al 3,94 % de deriva medido.
- Idiomas: no se documentan indicaciones en idiomas distintos del inglés; los ejemplos de la model card están en inglés.
- Riesgo de alucinación visual y sesgos: no se documentan evaluaciones de sesgo ni de fidelidad anatómica más allá de las notas sobre proporciones y poses.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ThalisAI/solstice-jinx-lora
- Modelo base Solstice 62M: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Atlas de LoRAs Solstice: https://thalismind.github.io/solstice-lora-atlas/#lora=jinx
- Atlas de embeddings Solstice: https://thalismind.github.io/solstice-embedding-atlas/
- Nodo LoRA para ComfyUI (Pixel Art Nodes): https://github.com/thalismind/comfyui-pixel-art-nodes
- LoRAs de pixel art sobre Krea 2: https://huggingface.co/ThalisAI/Krea-2-Pixel-Art-LoRAs
- Licencia Apache 2.0 del repositorio: https://huggingface.co/ThalisAI/solstice-jinx-lora/blob/main/LICENSE
