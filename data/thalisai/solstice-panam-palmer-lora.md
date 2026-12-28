# ThalisAI/solstice-panam-palmer-lora

## Resumen

Solstice Panam Palmer LoRA es un adaptador de peso ligero (LoRA) para el modelo de generación de imágenes Solstice 62M en su variante de pixel art, desarrollado por ThalisAI. Su función es especializar al modelo base en la generación de sprites y retratos de Panam Palmer, personaje de *Cyberpunk 2077*, a resoluciones de 32x32 píxeles, con seis conjuntos de vestuario definidos mediante prompts descriptivos.

El adaptador se publica como archivos safetensors (fp32 y bf16) y se integra sobre el modelo base sin modificar sus pesos originales. Es compatible tanto con la variante Regular (normal) como con Turbo del modelo base, con una fuerza recomendada inicial de 1.0 y la etiqueta de activación `Panam Palmer` al principio del prompt.

Su relevancia actual es acotada pero técnica: ejemplifica un flujo completo de entrenamiento LoRA sobre un modelo de difusión pequeño (62M de parámetros) orientado a pixel art, con datos sintéticos, preservación previa del 50% para limitar el olvido y una reducción posterior de rango de 16 a 8. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre modelo de difusion de 62M de parametros (Solstice 62M Pixel Art); rank 8 tras reduccion (entrenado a rank y alpha 16) |
| Parametros totales | No disponible (adaptador LoRA; el modelo base tiene 62M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de imagen) |
| Tipos de cuantizacion | No disponible; pesos en fp32 y bf16 |
| Idiomas soportados | No disponible (prompts en ingles) |
| Licencia | Apache 2.0 (cubre los pesos del adaptador) |
| Formato de pesos | safetensors (fp32 y bf16) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Solstice 62M Pixel Art, un modelo de difusión para generación de imágenes de 32x32 píxeles. El LoRA afecta a las capas de atención y MLP, incluidas dos bloques de píxeles de 32x32 (configuración `all+pix`). Se entrenó a rank y alpha 16 con preservación previa del 50% (sprites ordinarios generados por el modelo base 1.0 sin la etiqueta del personaje), optimizador AdamW con tasa de aprendizaje 2e-4, 100 pasos de calentamiento y después constante, batch 16 y espejado activado. Posteriormente se redujo a rank 8 mediante el comando `reduce` del entrenador de publicación.

La versión 1.0 (d62-1224) se entrenó durante 5.000 pasos sobre sprites sintéticos de Krea 2, de cuerpo completo y retratos, con aproximadamente una décima parte reservada para validación. La pérdida de validación pasó de 0,1337 a 0,0785 (mínimo de 0,0772 en el paso 4.000). Sobre 156 sprites ordinarios retenidos generados por el modelo base 1.0 sin la etiqueta, la pérdida cambió un +0,1 % frente al base, lo que mide deriva y no parecido. Existe también una versión beta (d62-1211) correspondiente al paso 3.750 de 5.000.

## Capacidades

- Generación de sprites de pixel art a 32x32 píxeles de un personaje concreto (Panam Palmer) a partir de prompts en inglés.
- Generación de retratos y figuras de cuerpo completo, con control mediante descriptores de proporciones (`game proportions`, `film proportions`).
- Seis conjuntos de vestuario controlables por prompt: chaqueta roja y carbon con pantalón cargo gris; mono oliva con pantalón táctico; abrigo marrón de montar; mono azul de trabajo; chaqueta de carreras negra con pantalón corto rojo; bañador rojo de dos piezas.
- Control de vistas y poses mediante texto: frontal, perfil, caminando, tres cuartos trasero (aproximado), saludo (funcionó en una de dos semillas).
- Compatibilidad con las variantes Regular y Turbo del modelo base.
- No dispone de tool calling, modo de razonamiento ni capacidades multimodales de entrada.

## Casos de uso

- Producción de sprites para videojuegos indie en 2D: el adaptador genera conjuntos coherentes de cuerpo completo y retratos a 32x32 con vestuarios intercambiables, listos para integrar en hojas de sprites de un prototipo.
- Creación de retratos de diálogo para RPG: los prompts de retrato producen bustos con hombros que encajan en cajas de diálogo de 32x32 sin retoque manual.
- Exploración de variantes de vestuario para un personaje: los seis conjuntos predefinidos permiten generar hojas comparativas con la misma semilla para elegir dirección artística.
- Generación de material promocional o fan art en pixel art: el adaptador reproduce la silueta y los rasgos del personaje en estilo retro para ilustraciones de comunidad.
- Evaluación de técnicas LoRA sobre modelos de difusión pequeños: el repositorio documenta configuración de entrenamiento, pérdida de validación y prueba de deriva, siendo útil como referencia reproducible en investigación.
- Integración en flujos de ComfyUI: mediante el nodo LoRA de Pixel Art Nodes se puede encadenar el adaptador con el modelo base dentro de un grafo de generación por lotes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente reporta métricas de entrenamiento: pérdida de validación 0,1337 → 0,0785 (mínimo 0,0772 en el paso 4.000) y variación de pérdida de +0,1 % sobre 156 sprites retenidos del modelo base sin la etiqueta.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; al tratarse de un adaptador LoRA sobre un modelo base de 62M de parámetros, la huella es muy reducida y la VRAM vendrá determinada por el modelo base y la resolución de 32x32.
- GPU recomendadas: no disponibles en la información proporcionada; por el tamaño del modelo base (62M) es esperable que funcione en GPU de consumo, aunque no se confirma en la model card.
- Opciones de despliegue: script `generate.py` del repositorio del modelo base con el parámetro `--lora`, o el nodo LoRA de Pixel Art Nodes para ComfyUI. vLLM, llama.cpp, Ollama y TGI no aplican a un modelo de difusión de imagen.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han proporcionado modelos comparables de la misma categoría (LoRA de personaje para pixel art sobre modelos de difusión de 62M) en la información disponible.

## Limitaciones y advertencias

- El adaptador está especializado en un único personaje; su uso en prompts sin `Panam Palmer` puede alterar ligeramente la generación (deriva medida de +0,1 % en sprites retenidos).
- Fiabilidad variable en algunas poses: la vista tres cuartos trasera se aproxima a una vista lateral, la pose de saludo solo funcionó en una de dos semillas y un busto puede recortar el moño del personaje.
- Los prompts están en inglés; no se documenta soporte multilingüe.
- Los datos de entrenamiento son imágenes sintéticas generadas con Krea 2 y adaptadores comunitarios; la calidad depende de esas fuentes.
- Licencia: Apache 2.0 cubre únicamente los pesos del adaptador. Panam Palmer es un personaje de *Cyberpunk 2077* propiedad de CD PROJEKT RED; el repositorio no está afiliado ni respaldado por la empresa y la licencia no concede derechos sobre el personaje, el nombre ni la imagen. Debe revisarse el uso comercial.
- Las licencias de Krea 2 y del LoRA de pixel art aplican por separado a esas herramientas.
- Riesgo de alucinación visual y de artefactos propios de modelos de difusión de 62M a resolución 32x32.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validación de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/ThalisAI/solstice-panam-palmer-lora
- Modelo base: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- LoRA Atlas: https://thalismind.github.io/solstice-lora-atlas/#lora=panam-palmer
- Embedding Atlas: https://thalismind.github.io/solstice-embedding-atlas/
- Nodo ComfyUI (Pixel Art Nodes): https://github.com/thalismind/comfyui-pixel-art-nodes
- LoRA de pixel art para Krea 2: https://huggingface.co/ThalisAI/Krea-2-Pixel-Art-LoRAs
