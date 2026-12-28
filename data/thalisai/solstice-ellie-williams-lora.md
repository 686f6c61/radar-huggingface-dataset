# ThalisAI/solstice-ellie-williams-lora

## Resumen

Solstice Ellie Williams LoRA es un adaptador LoRA para generación de imágenes de pixel art, desarrollado por ThalisAI y publicado el 19 de diciembre de 2026. Se monta sobre el modelo base Solstice 62M (ThalisAI/solstice-62m-pixel-art), un modelo generador de sprites de 62 millones de parámetros. El adaptador reproduce la apariencia de la personaje Ellie Williams (de *The Last of Us*) como sprite de 32×32 píxeles y como retrato, con seis conjuntos de ropa y distintas vistas y poses.

El problema que resuelve es la consistencia de personaje en pixel art a baja resolución: el modelo base genera sprites genéricos, y este LoRA añade un personaje fijo con peinado, rasgos faciales y vestuario reproduables a partir de un texto desencadenante. Es relevante porque demuestra cómo un adaptador ligero (rank 6 tras reducción) puede inyectar un concepto de personaje en un modelo de 62M, con un coste de inferencia mínimo y un formato de pesos estándar (safetensors) compatible con nodos de pixel art para ComfyUI.

El LoRA funciona tanto en la variante Regular (normal) como en la variante Turbo del modelo base, con fuerza recomendada de 1.0 y colocando "Ellie Williams" al principio del prompt. El repositorio no incluye imágenes de origen del juego ni pesos de otros adaptadores; todo el entrenamiento se realizó con sprites sintéticos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre un modelo de difusión text-to-image de 62M |
| Parametros totales | No disponible (solo el adaptador, formato LoRA de rank 6 tras reducción desde rank 16; el modelo base tiene 62M) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No aplica (modelo de imagen text-to-image) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (solo pesos del adaptador) |
| Formato de pesos | Safetensors (fp32 y bf16) |

## Arquitectura y entrenamiento

El adaptador es un LoRA aplicado a las capas de atención y MLP del modelo base Solstice 62M. Se entrenó con rank 16 y alpha 16, con un 50 % de preservación de conocimiento previo (sprites ordinarios generados por el propio modelo base sin el nombre desencadenante, para limitar el drift), optimizador AdamW a 2e-4 con 100 pasos de warmup y tasa constante, batch de 16 y aumentación por espejo horizontal. Posteriormente se redujo a rank 6 mediante el comando `reduce` del entrenador de la release; las hojas de pruebas con semilla fija coinciden visualmente con el fichero rank 16. El entrenamiento se realizó con sprites sintéticos generados con Krea 2 y el pixel-art LoRA de ThalisAI, sin adaptadores de personaje fusionados ni incluidos.

El objetivo entrenado para el adaptador es el checkpoint final: paso 5.000 de 5.000, con pérdida de validación de 0,1051 a 0,0671 (mínimo 0,0618 en el paso 2.500). Sobre 156 sprites ordinarios generados por el modelo base sin el nombre, la pérdida cambió un +0,6 % frente al modelo base, métrica que mide estabilidad de conocimiento previo, no parecido facial. Existe además una versión beta (d62-1211) en el subdirectorio correspondiente, entrenada hasta el paso 750 de 2.000.

## Capacidades

- Generación de sprites pixel art de 32×32 píxeles de Ellie Williams a partir de texto.
- Reproducción de seis conjuntos de ropa: camisa vaquera con pantalón oscuro y mochila, sudadera gris, abrigo verde de invierno con botas de nieve, camiseta gris con pantalón cargo, chaqueta de cuadros rojos y camisa western bordada.
- Soporte de poses y vistas: cuerpo completo de frente, perfil, tres cuartos, espalda, pose de guitarra acústica, sentada y corriendo.
- Retratos de cabeza y hombros con vistas de frente, tres cuartos y perfil.
- Control de proporciones mediante etiquetas: "game proportions" (cabeza más grande y cuerpo más corto), "film proportions" (figura más alta) y ninguna de ellas para retratos.
- Compatible con variantes Regular y Turbo del modelo base, con nodo LoRA en Pixel Art Nodes (ComfyUI) y con el script `generate.py`.
- No incluye tool calling, capacidades de agente, visión, audio ni razonamiento multilingüe, al no ser un modelo de texto.

## Casos de uso

- Creación de sprites de personaje para juegos 2D: permite generar variantes de vestuario y poses de un personaje fijo sin reentrenar, con sprites de 32×32 listos para atlas de animación o prototipado.
- Prototipado visual de personajes en flujos indie: diseñadores pueden explorar propuestas de ropa y expresiones a partir de prompts de texto antes de encargar arte final.
- Generación de retratos para diálogos y sistema de misiones: el modelo permite crear retratos de cabeza y hombros con vistas de perfil y tres cuartos para cuadros de retrato de interfaz.
- Ilustración de hojas de personaje y referencias: con las seis combinaciones de ropa y varias vistas se pueden generar hojas de muestra coherentes para comunicar el diseño al equipo.
- Integración en pipelines de Pixel Art Nodes para ComfyUI: el nodo LoRA permite encadenar el adaptador con el modelo base, la variante Turbo y el prefijo de pixel art dentro de un grafo de generación automatizado.
- Documentación y contenido para proyectos de fan art con licencia Apache 2.0 en el adaptador: sirve para ilustrar tutoriales de personalización de LoRA sobre modelos de 62M.
- Generación de poses específicas: la pose de guitarra acústica, sentada, corriendo y de espalda funcionan de forma consistente y se pueden usar para variantes de contenido de personaje.

## Benchmarks y rendimiento

La model card no reporta benchmarks estándar de generación de imágenes (FID, CLIP score, etc.). Las únicas métricas disponibles son las de entrenamiento:

| Metrica | Valor |
|---|---|
| Paso final de entrenamiento (v1.0) | 5.000 de 5.000 |
| Pérdida de validación (inicio → final) | 0,1051 → 0,0671 |
| Pérdida mínima de validación | 0,0618 (paso 2.500) |
| Drift sobre 156 sprites ordinarios | +0,6 % frente al modelo base |
| Rank del adaptador | 16 entrenado, reducido a 6 |
| Alpha | 16 |
| Tasa de aprendizaje | 2e-4 (AdamW, 100 pasos de warmup) |
| Batch size | 16 |
| Preservación de conocimiento previo | 50 % |

No se han publicado resultados de benchmarks comparativos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; al tratarse de un adaptador LoRA sobre un modelo base de 62M, la VRAM viene determinada por el modelo base más la activación del adaptador, no por el LoRA.
- El adaptador se distribuye en dos ficheros: `ellie-williams.safetensors` (fp32) y `ellie-williams.bf16.safetensors` (mitad de tamaño).
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no se indica en la documentación; el tamaño de 62M del modelo base sugiere que puede caber en la mayoría de GPU actuales, pero no hay datos confirmados.
- Opciones de despliegue: nodo LoRA de Pixel Art Nodes (ComfyUI) y script `generate.py` del modelo base, con las opciones `--lora`, `--prompt`, `--seed` y `--output`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Tipo | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Solstice Ellie Williams LoRA (este) | LoRA rank 6 sobre base 62M | Text-to-image pixel art, personaje | No aplica | Apache 2.0 (adaptador) | Hugging Face, 0 descargas |
| ThalisAI/solstice-62m-pixel-art | 62M | Text-to-image pixel art | No aplica | No disponible en la información | Hugging Face (modelo base) |
| Pixel-art LoRA de Krea 2 | No disponible | LoRA de estilo pixel art | No aplica | No disponible | Hugging Face |
| Adaptadores comunitarios de personaje para Krea 2 | No disponible | LoRA de personaje | No aplica | No disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo (imágenes, métricas o evaluaciones humanas) entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Derechos de personaje: Ellie Williams pertenece a Naughty Dog y Sony Interactive Entertainment; el repositorio no está afiliado ni respaldado por ellos, y la licencia Apache 2.0 sobre los pesos del adaptador no concede derechos sobre el personaje, el nombre ni su imagen. Es necesario revisar las normas aplicables, en especial para uso comercial.
- El +0,6 % de drift sobre sprites ordinarios mide estabilidad del conocimiento previo, no fidelidad de parecido facial; la calidad del personaje se evaluó visualmente en hojas de semilla fija.
- Con el adaptador activo, algunos prompts sin el nombre (por ejemplo, camisa vaquera y mochila) captan rasgos faciales y pelo castaño del personaje; es un efecto de contaminación de concepto.
- El adaptador solo se ha evaluado en sprites de 32×32 y retratos; no hay datos de resolución superior ni de otros estilos.
- El repositorio no incluye imágenes de origen del juego ni pesos de Krea 2 ni del pixel-art LoRA; las licencias de esas herramientas aplican por separado.
- El modelo base es de 62M de parámetros, por lo que no se dispone de información sobre calidad frente a generadores de difusión de mayor tamaño.
- La versión beta (d62-1211) está entrenada hasta el paso 750 de 2.000 y es experimental.
- El repositorio figura con 0 descargas y 0 likes; no hay evidencia comunitaria de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/ThalisAI/solstice-ellie-williams-lora
- Modelo base: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Explorador de LoRA (Solstice LoRA Atlas): https://thalismind.github.io/solstice-lora-atlas/#lora=ellie-williams
- Explorador de embeddings (Solstice Embedding Atlas): https://thalismind.github.io/solstice-embedding-atlas/
- Nodos de ComfyUI (Pixel Art Nodes): https://github.com/thalismind/comfyui-pixel-art-nodes
- LoRA de pixel art (Krea 2): https://huggingface.co/ThalisAI/Krea-2-Pixel-Art-LoRAs
