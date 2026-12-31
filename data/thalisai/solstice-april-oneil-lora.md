# ThalisAI/solstice-april-oneil-lora

## Resumen
Solstice April O'Neil LoRA es un adaptador de bajo rango (LoRA) para generación de imágenes de pixel art, desarrollado por ThalisAI sobre el modelo base Solstice 62M Pixel Art. Su propósito es inyectar un personaje concreto (April O'Neil) en el espacio latente del modelo base, permitiendo generar sprites de 32×32 píxeles y retratos del personaje en varias vistas (frontal, trasera, lateral) y seis conjuntos de ropa distintos, activados mediante la inclusión del nombre "April O'Neil" al inicio del prompt.

El modelo es relevante dentro del ecosistema de generación de pixel art de código abierto porque demuestra un flujo de entrenamiento LoRA especializado sobre un modelo de difusión de bajo parámetro (62M), con compatibilidad cruzada entre múltiples text encoders (Prism 60M, Prism 140M, T5Gemma 2B) y modos Regular y Turbo. Esto permite a artistas y desarrolladores de videojuegos generar sprites consistentes de un personaje con muy pocos recursos de cómputo.

El repositorio contiene únicamente los pesos del adaptador (tamaño total aproximado de 0,1 GB) en dos formatos: fp32 y bf16. La licencia Apache 2.0 permite uso comercial sin restricciones significativas.

## Especificaciones técnicas
| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA (Low-Rank Adaptation) sobre modelo de difusión Solstice 62M Pixel Art |
| Parámetros totales | No disponible (el adaptador tiene rango y alpha 16; el modelo base tiene 62M) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | fp32 y bf16 (pesos safetensors) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
El adaptador se entrena sobre el modelo base Solstice 62M Pixel Art, un modelo de difusión de texto a imagen especializado en pixel art de 32×32 píxeles. El LoRA tiene rango 16 y alpha 16 y se aplica a las capas de atención y MLP, incluyendo los dos bloques de píxeles de 32×32 (configuración "all+pix"). Se utilizó un 50 % de preservación previa (prior preservation) con sprites ordinarios generados por el modelo base sin el nombre del personaje, para evitar que el adaptador degrade la generación de contenido no relacionado.

El entrenamiento se realizó con AdamW a una tasa de aprendizaje de 2e-4 (100 pasos de warmup, luego constante), batch de 16 y mirroring activado. Los datos de entrenamiento consisten en sprites sintéticos de Krea 2, de cuerpo completo y retratos, con aproximadamente uno de cada doce reservado para validación. Cada caption de entrenamiento fue codificada por uno de tres text encoders elegidos aleatoriamente: T5Gemma 2B (50 % de las filas), Prism 60M (25 %) y Prism 140M (25 %). Se alcanzaron 5.000 pasos totales, con una pérdida de validación que descendió de 0,1223 a 0,0749 (mínimo en el paso 5.000). No se reporta uso de RLHF ni DPO.

## Capacidades
- Generación de sprites de pixel art de 32×32 píxeles y retratos de April O'Neil con consistencia de personaje.
- Activación del personaje mediante el nombre "April O'Neil" al inicio del prompt.
- Generación de seis conjuntos de ropa predefinidos: mono amarillo y botas blancas, gabardina y botas oscuras, blazer verde y pantalón negro, blusa blanca y falda lápiz azul marino, chaqueta de cuero negra y medias oscuras, vestido rojo con hombros descubiertos y tacones.
- Soporte de vistas frontal, trasera y lateral, con proporciones de juego ("game proportions") y de película ("film proportions").
- Compatibilidad con los modos Regular (normal) y Turbo (20 pasos), y con tres text encoders (Prism 60M, Prism 140M, T5Gemma 2B).
- Generación de retratos de busto (head-and-shoulders) y figuras de cuerpo completo.
- No se menciona soporte de tool calling, agentes, capacidades multilingües ni otras modalidades (audio, vídeo).

## Casos de uso
- Generación de sprites para videojuegos 2D: el adaptador produce sprites de 32×32 con vistas frontal y trasera consistentes, adecuados para hojas de personaje en juegos de rol o plataformas, gracias a la coherencia de ropa y proporciones entre semillas.
- Creación de retratos para diálogos en videojuegos: el modelo genera retratos de busto con detalles consistentes del personaje (pelo rojizo, mono amarillo) para cajas de diálogo y menús de selección.
- Prototipado rápido de personajes: artistas pueden iterar sobre variantes de ropa y proporciones sin redibujar manualmente, usando los seis conjuntos definidos en el prompt.
- Generación de assets para fan games o proyectos derivados: la licencia Apache 2.0 permite uso comercial, y el personaje puede integrarse en proyectos independientes con prompts específicos.
- Herramientas de creación de contenido para pixel art en ComfyUI: mediante el nodo LoRA de Pixel Art Nodes, se puede integrar en flujos de trabajo de generación por lotes con seeds fijos para producir variaciones controladas.
- Educación y demostración de técnicas LoRA: el repositorio incluye configuraciones de entrenamiento, prompts y comparaciones con el modelo base, lo que lo convierte en un caso de estudio para aprender a entrenar adaptadores sobre modelos de difusión pequeños.
- Generación de hojas de personaje para animación: combinando vistas frontal y trasera con seeds 0 y 1, se pueden obtener pares consistentes para animaciones de dos fotogramas o sprites direccionales.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. El autor reporta una pérdida de validación de 0,0749 en el paso 5.000, pero no se proporcionan métricas comparativas como FID, CLIP score ni evaluaciones cuantitativas frente a otros modelos.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible explícitamente, pero al tratarse de un adaptador LoRA sobre un modelo base de 62M parámetros, el requisito es bajo (probablemente inferior a 2 GB en fp32 y menos en bf16).
- GPU recomendadas: no se especifican; cualquier GPU con al menos 4 GB de VRAM debería ser suficiente para el modelo base y el adaptador.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU consumer (RTX 3060, RTX 4060, etc.), aunque no se confirma en la documentación.
- Opciones de despliegue: el autor proporciona un script `generate.py` desde el checkout del modelo base, y un nodo LoRA para ComfyUI (Pixel Art Nodes). No se mencionan vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles. El modo Turbo utiliza 20 pasos, lo que sugiere una generación rápida en comparación con el modo Regular.

## Comparativa con modelos similares
No se dispone de información sobre modelos comparables en la documentación proporcionada. El adaptador es específico para el modelo base Solstice 62M Pixel Art y no se mencionan alternativas de la misma categoría (LoRA de personajes para pixel art) ni sus métricas. Por tanto, la comparativa no está disponible.

## Limitaciones y advertencias
- El adaptador está entrenado específicamente para April O'Neil y puede contaminar la generación de otros prompts: el autor muestra que el pelo rojizo se propaga a personas sin nombre en mono amarillo, y que una manzana gana destellos verdes en ciertos casos.
- La vista trasera en tres cuartos tiende a parecerse a una vista lateral, según el autor.
- No se especifican sesgos conocidos, pero al ser un modelo de difusión entrenado con datos sintéticos de Krea 2, puede heredar sesgos de ese conjunto.
- Riesgo de alucinación: no aplica en el sentido de texto, pero la generación de detalles anatómicos o de vestuario puede ser inconsistente a resoluciones muy bajas (32×32).
- Limitaciones de idioma: no se especifica; los prompts de ejemplo están en inglés, y no hay evidencia de soporte multilingüe.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base (Solstice 62M) y los text encoders (T5Gemma 2B) pueden tener sus propias licencias; el autor indica que T5Gemma 2B es una descarga con acceso restringido (gated).
- En producción, el adaptador debe combinarse con el modelo base correcto y el text encoder adecuado; el uso de un encoder distinto al entrenado puede degradar la calidad.
- El repositorio solo contiene los pesos del adaptador; no incluye el modelo base ni los text encoders, que deben descargarse por separado.

## Enlaces
- Hugging Face: https://huggingface.co/ThalisAI/solstice-april-oneil-lora
- Modelo base: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- LoRA Atlas: https://thalismind.github.io/solstice-lora-atlas/#lora=april-oneil
- Embedding Atlas: https://thalismind.github.io/solstice-embedding-atlas/
- Nodo ComfyUI Pixel Art Nodes: https://github.com/thalismind/comfyui-pixel-art-nodes
- Text encoder Prism 60M: https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- Prompts de ejemplo: https://huggingface.co/ThalisAI/solstice-april-oneil-lora/blob/main/prompts.txt
- Configuración de entrenamiento: https://huggingface.co/ThalisAI/solstice-april-oneil-lora/blob/main/train-config.json
