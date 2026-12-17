# ThalisAI/solstice-jill-valentine-lora

## Resumen

Solstice Jill Valentine LoRA es un adaptador LoRA de bajo rango entrenado sobre el modelo base ThalisAI/solstice-62m-pixel-art, un generador de texto a imagen especializado en pixel art de 62 millones de parámetros. El adaptador lo publica ThalisAI y permite generar sprites y retratos de 32×32 píxeles del personaje Jill Valentine (Resident Evil, Capcom) en cinco atuaciones distintas, con proporciones de videojuego o de película y en vistas de cuerpo completo, tres cuartos o retrato.

El modelo resuelve un problema muy concreto: incorporar un personaje concreto con coherencia visual a un pipeline de generación de pixel art pequeño y ligero, sin necesidad de modelos de difusión de miles de millones de parámetros. Al ser un LoRA de rango 16 sobre un backbone de 62M, el coste de inferencia y de almacenamiento es mínimo (el repositorio ocupa 0,0 GB según Hugging Face), lo que lo hace adecuado para prototipado de videojuegos, generación de assets y experimentación con adaptadores de personaje.

Es relevante ahora porque demuestra que los adaptadores de personaje pueden entrenarse con datos completamente sintéticos (120 sprites generados con Krea 2) y publicarse bajo Apache 2.0, aunque con la advertencia explícita de que la licencia no cubre los derechos del personaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (Low-Rank Adaptation) sobre el modelo base ThalisAI/solstice-62m-pixel-art; rango 16, alpha 16, aplicado a capas de atención y MLP |
| Parametros totales | No disponible (el adaptador LoRA se describe por rango 16; el modelo base tiene 62M parámetros) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo texto a imagen) |
| Tipos de cuantizacion | Pesos publicados en fp32 y bf16 (archivo bf16 con la mitad de tamaño) |
| Idiomas soportados | No disponible (el prompt se redacta en inglés según los ejemplos de la model card) |
| Licencia | Apache 2.0 para los pesos del adaptador; la licencia no otorga derechos sobre el personaje, nombre o imagen de Jill Valentine |
| Formato de pesos | safetensors (fp32 y bf16) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 y alpha 16 aplicado sobre las capas de atención y MLP del modelo base Solstice 62M, un generador texto a imagen de pixel art. El entrenamiento se realizó con 120 sprites sintéticos generados con Krea 2: 105 sprites de entrenamiento (incluidos 35 retratos) y 15 reservados para validación. Se aplicó un 50 % de preservación previa (prior preservation) para reducir el olvido catastrófico del modelo base.

El entrenamiento se detuvo en el paso 1.750 de 2.000. La pérdida de validación descendió de 0,1319 a 0,0803. Sobre 256 sprites ordinarios sin el nombre del personaje, la pérdida cambió un +4,41 % respecto al modelo base, métrica que el autor presenta como medida de deriva y no de parecido. La configuración de entrenamiento está publicada en el repositorio (train-config.json).

## Capacidades

- Generación de sprites y retratos de pixel art de 32×32 píxeles del personaje Jill Valentine.
- Cinco atuaciones predefinidas: camiseta azul sin mangas sobre camiseta interior blanca con pantalón cargo, uniforme S.T.A.R.S. con boina azul, top azul sin tirantes con minifalda negra y jersey blanco atado a la cintura, traje de buceo táctico azul marino con ribete plateado y top color burdeos con pantalón corto negro.
- Control de proporciones mediante las etiquetas de prompt `game proportions` (cabeza más grande y cuerpo más corto) y `film proportions` (figura más alta); sin etiqueta se generan retratos.
- Control de encuadre: cuerpo completo, retrato de cabeza y hombros, vista frontal, tres cuartos, vista trasera, de pie o en pose de carrera (esta última varía según la semilla).
- Compatibilidad con las variantes Regular (normal) y Turbo del modelo base.
- No dispone de tool calling, razonamiento multi-paso, capacidades de agente, visión ni audio: es un modelo texto a imagen puro.

## Casos de uso

- Generación de sprites para prototipos de videojuego: el modelo produce sprites de 32×32 píxeles con cinco atuaciones coherentes, lo que permite poblar rápidamente un prototipo de juego con un personaje consistente sin encargar arte manual.
- Creación de retratos de personaje para interfaces: con el prompt `head-and-shoulders portrait` y vistas de tres cuartos se obtienen retratos de 32×32 para cuadros de diálogo o fichas de personaje.
- Exploración de variantes de vestuario: las cinco atuaciones documentadas permiten comparar estilos (uniforme táctico, atuendo casual, traje de buceo) con las mismas semillas y prompts, útil para decidir la dirección artística de un personaje.
- Generación de hojas de personaje (turnarounds): combinando vistas frontal, tres cuartos y trasera con las mismas semillas se obtienen hojas de referencia para animadores o ilustradores.
- Integración en ComfyUI: el nodo LoRA de Pixel Art Nodes permite encadenar el adaptador dentro de un flujo de trabajo de ComfyUI para generar lotes de sprites de forma automatizada.
- Pruebas de concepto de personajes con licencia abierta: al publicarse el adaptador bajo Apache 2.0 y entrenarse con datos sintéticos, sirve como ejemplo reproducible de entrenamiento de LoRA de personaje con un backbone de 62M parámetros.
- Evaluación de deriva de adaptadores: el repositorio incluye comparativas con el modelo base sin el nombre del personaje, útil para estudiar cuánto afecta un LoRA de personaje a prompts no relacionados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta métricas de entrenamiento: pérdida de validación de 0,1319 a 0,0803 y un cambio de pérdida del +4,41 % sobre 256 sprites sin el nombre del personaje respecto al modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; al tratarse de un LoRA sobre un modelo base de 62M parámetros, la huella es muy reducida y cabe con holgura en cualquier GPU de consumo.
- GPU recomendadas: no se especifican; cualquier GPU consumer (por ejemplo, RTX 3060 o superior) debería ser suficiente dado el tamaño del backbone.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU con unos pocos GB de VRAM, aunque el autor no publica cifras concretas.
- Opciones de despliegue: script `generate.py` del repositorio del modelo base con el flag `--lora`; nodo LoRA de Pixel Art Nodes para ComfyUI. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo texto a imagen de este tipo).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Solstice Jill Valentine LoRA | LoRA sobre texto a imagen pixel art | Rango 16 sobre base de 62M | No aplica | Apache 2.0 (adaptador) | Hugging Face |
| ThalisAI/solstice-62m-pixel-art | Modelo base texto a imagen pixel art | 62M | No aplica | No disponible en la informacion | Hugging Face |
| Krea 2 | Generador texto a imagen usado para datos sintéticos | No disponible | No aplica | No disponible en la informacion | No disponible |
| Krea-2-Pixel-Art-LoRAs | LoRA de pixel art sobre Krea 2 | No disponible | No aplica | No disponible en la informacion | Hugging Face |

No se dispone de datos de benchmarks que permitan comparar el rendimiento cuantitativo con estas alternativas.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos; el entrenamiento usa datos sintéticos generados con Krea 2, por lo que hereda los sesgos del generador utilizado.
- Riesgo de alucinación: en generación de imagen se traduce en artefactos y variaciones no controladas; el autor advierte de que las poses de carrera y los objetos en mano varían según la semilla.
- La boina puede hacer que las proporciones de película se parezcan más a las de videojuego; la camiseta azul sin mangas a veces reproduce el corte de pelo bob de Jill sin necesidad de incluir su nombre en el prompt.
- Limitaciones de contexto o idioma: los prompts de ejemplo están en inglés; no se documenta soporte multilingüe.
- Restricciones de licencia: Apache 2.0 cubre únicamente los pesos del adaptador. Jill Valentine es un personaje de Resident Evil propiedad de Capcom; el proyecto no está afiliado ni respaldado por los titulares de derechos y la licencia no otorga derechos sobre el personaje, el nombre ni la imagen. Hay que revisar las normas aplicables, especialmente para uso comercial.
- Las licencias de Krea 2 y del LoRA de pixel art aplican por separado a esas herramientas; no se usó ningún adaptador de personaje de terceros.
- El adaptador se entrenó hasta el paso 1.750 de 2.000, no hasta convergencia completa.
- El repositorio figura con 0 descargas y 0 likes en Hugging Face, por lo que no hay evidencia comunitaria de uso en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ThalisAI/solstice-jill-valentine-lora
- Modelo base: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- LoRA Atlas: https://thalismind.github.io/solstice-lora-atlas/#lora=jill-valentine
- Embedding Atlas: https://thalismind.github.io/solstice-embedding-atlas/
- Nodo ComfyUI (Pixel Art Nodes): https://github.com/thalismind/comfyui-pixel-art-nodes
- LoRA de pixel art sobre Krea 2: https://huggingface.co/ThalisAI/Krea-2-Pixel-Art-LoRAs
