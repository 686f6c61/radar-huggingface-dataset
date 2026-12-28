# ThalisAI/solstice-april-oneil-lora

## Resumen
Solstice April O'Neil LoRA es un adaptador de bajo rango (LoRA) entrenado por ThalisAI sobre el modelo base Solstice 62M, un generador de imágenes de texto a imagen especializado en sprites y retratos de pixel art a 32×32 píxeles. El adaptador incorpora el personaje de April O'Neil (Teenage Mutant Ninja Turtles) con seis conjuntos de ropa definidos y proporciones de videojuego o de película. El modelo base tiene 62 millones de parámetros y una arquitectura no detallada en la información disponible.

La relevancia práctica reside en que permite generar sprites y retratos coherentes de un personaje concreto dentro de un pipeline muy ligero (62M de parámetros), adecuado para prototipado rápido de videojuegos o ilustración pixel art, sin necesidad de GPUs de gran tamaño. El adaptador se distribuye en safetensors en fp32 y bf16 y funciona tanto en modo Regular como en modo Turbo del modelo base.

La ficha se basa en la model card del repositorio y en los metadatos de Hugging Face; no hay información sobre licencia de los datos de entrenamiento más allá de que las imágenes son sintéticas generadas con Krea 2.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA (adapter) sobre el modelo base Solstice 62M (arquitectura del base no disponible) |
| Parámetros totales | No disponible para el adaptador; modelo base: 62M |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No especificados; se ofrecen pesos fp32 y bf16 |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 (pesos del adaptador) |
| Formato de pesos | safetensors (fp32 y bf16) |

## Arquitectura y entrenamiento
El adaptador es un LoRA de rango 16 y alpha 16 aplicado a las capas de atención y MLP del modelo base, incluyendo los dos bloques de píxel 32×32 ("all+pix"). Tras el entrenamiento se redujo a rango 8 mediante el comando `reduce` del trainer de la release; las hojas de semillas fijas coinciden visualmente entre rango 16 y rango 8. Se entrenó con preservación previa del 50 % (sprites ordinarios generados por el modelo base 1.0 sin el nombre del personaje), AdamW con tasa 2e-4 (100 pasos de warmup y luego constante), batch 16 y espejo activado.

Los datos de entrenamiento son sprites sintéticos renderizados con Krea 2, el LoRA de pixel art de ThalisAI y adaptadores comunitarios de personajes para Krea 2, con aproximadamente una de cada doce imágenes reservada para validación. La versión 1.0 (d62-1224) se entrenó hasta el paso 5.000 de 5.000; la pérdida de validación pasó de 0,1223 a 0,0742. Sobre 156 sprites ordinarios retenidos, la pérdida cambió un -0,1 % respecto al base (métrica de deriva, no de parecido). Existe una versión beta (d62-1211) con paso 5.000 de 10.000. No se indica el número total de tokens ni la composición detallada del dataset; no consta RLHF ni DPO.

## Capacidades
- Generación de sprites pixel art 32×32 de cuerpo completo y retratos con el personaje April O'Neil.
- Siete variantes de indumentaria definidas por prompt (mono amarillo, gabardina, blazer verde, blusa blanca, chaqueta de cuero, vestido rojo, etc.).
- Control de proporciones mediante los modificadores `game proportions` (cabeza grande, cuerpo corto) y `film proportions` (figura más alta).
- Control de vistas: frontal, lateral, espalda y tres cuartos.
- Funciona en modo Regular y Turbo del modelo base; la fuerza recomendada es 1.0.
- Requiere anteponer `April O'Neil` al prompt para activar el personaje.
- No dispone de tool calling, agentes, razonamiento multi-paso ni capacidades multimodales más allá de la generación de imagen.

## Casos de uso
- Prototipado de personajes para videojuegos 2D: generar hojas de sprites 32×32 coherentes de un personaje concreto en minutos, con varias poses y vistas, usando un modelo base de solo 62M de parámetros.
- Creación de retratos para fichas de personaje o diálogos de RPG: usar el modo retrato con las variantes de ropa para obtener avatares consistentes.
- Diseño de atuendos alternativos: aprovechar las seis combinaciones predefinidas de ropa para explorar variantes visuales sin reentrenar.
- Generación de assets para prototipos de game jams: el tamaño reducido del modelo permite iterar en local con hardware de consumo.
- Pruebas de integración en pipelines ComfyUI: el LoRA se integra con el nodo de la extensión Pixel Art Nodes para flujos de generación por lotes.
- Evaluación comparativa de adaptadores LoRA sobre un mismo modelo base: la model card incluye comparaciones base vs. adaptador para medir deriva en prompts no relacionados.
- Investigación sobre drift de LoRA a pequeña escala: el autor publica métricas de pérdida y comparativas visuales que sirven como referencia metodológica.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. La única métrica reportada es la pérdida de validación (0,1223 → 0,0742) y la deriva de -0,1 % frente al modelo base en 156 sprites retenidos, que mide deriva y no parecido visual.

## Requisitos de hardware
- VRAM estimada: no disponible de forma explícita; el modelo base tiene 62M de parámetros, por lo que la inferencia debería caber sobradamente en GPUs de consumo (estimación orientativa, no confirmada en la información).
- GPU recomendadas: no indicadas; por tamaño, sería ejecutable en GPUs de consumo tipo RTX 3060 o superior, pero no hay datos de latencia ni throughput.
- Despliegue: pipeline `text-to-image` de Hugging Face; integración con ComfyUI mediante la extensión Pixel Art Nodes; los propios gráficos usan un script `generate.py` del checkout del modelo base.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
No se dispone de información sobre modelos comparables en la búsqueda proporcionada. Por tamaño y categoría (modelos de imagen muy pequeños para pixel art), podría compararse con otros modelos de diffusion de menos de 100M de parámetros, pero faltan datos concretos para establecer una comparativa fiable.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Solstice April O'Neil LoRA (base 62M) | 62M (base) | No disponible | Apache-2.0 (adapter) | Hugging Face |
| Alternativas | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias
- Sesgos conocidos: la model card indica que, con prompts no relacionados, el pelo rojizo de April se propaga a personas no nombradas que llevan el mono amarillo y también al propio mono; no es una evaluación sistemática de sesgos.
- Riesgo de alucinación: las imágenes generadas son sintéticas y pueden no corresponder al personaje original; el adaptador puede introducir artefactos en proporciones o detalles cuando el prompt se aleja de las configuraciones entrenadas.
- Vista de tres cuartos trasera: la model card advierte de que la vista trasera de tres cuartos se asemeja más a una vista lateral que a una trasera.
- Licencia: la licencia Apache-2.0 cubre los pesos del adaptador, pero no otorga derechos sobre April O'Neil, su nombre ni su imagen. El repositorio no está afiliado ni respaldado por Nickelodeon o Paramount. Antes de cualquier uso comercial hay que verificar las reglas aplicables al personaje.
- Restricción de atribución: no se incluyen fotogramas de juegos, imágenes de películas ni otras imágenes fuente en el repositorio.
- Idioma: los prompts están en inglés; no hay información sobre soporte multilingüe.
- Repo de tamaño 0.0 GB reportado en metadatos, lo que puede deberse a redondeo o a una subida incompleta; conviene verificar la integridad de los archivos antes de usarlo en producción.
- Modelo con 0 descargas y 0 likes en el momento de la ficha: no hay validación comunitaria independiente.

## Enlaces
- Hugging Face: https://huggingface.co/ThalisAI/solstice-april-oneil-lora
- Modelo base Solstice 62M: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- LoRA Atlas: https://thalismind.github.io/solstice-lora-atlas/#lora=april-oneil
- Embedding Atlas: https://thalismind.github.io/solstice-embedding-atlas/
- Extensión Pixel Art Nodes: https://github.com/thalismind/comfyui-pixel-art-nodes
- LoRA de pixel art para Krea 2: https://huggingface.co/ThalisAI/Krea-2-Pixel-Art-LoRAs
- Licencia: https://huggingface.co/ThalisAI/solstice-april-oneil-lora/blob/main/LICENSE
- Configuración de entrenamiento: https://huggingface.co/ThalisAI/solstice-april-oneil-lora/blob/main/train-config.json
- Configuración de beta: https://huggingface.co/ThalisAI/solstice-april-oneil-lora/blob/main/d62-1211/train-config.json
- Prompts de showcase: https://huggingface.co/ThalisAI/solstice-april-oneil-lora/blob/main/prompts.txt
