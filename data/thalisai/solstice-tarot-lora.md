# ThalisAI/solstice-tarot-lora

## Resumen

Solstice Tarot LoRA es un adaptador de estilo (LoRA) para el modelo de generación de imágenes text-to-image Solstice 62M, desarrollado por ThalisAI (thalismind). Su funcionamiento es sencillo: al anteponer el disparador `tarot card` a cualquier caption, el sujeto se dibuja dentro de una carta de tarot enmarcada, con fondo crema y borde dorado, conservando sus colores originales y reescalándose para caber en la carta. Es un adaptador de rango 16 con 2,5 millones de parámetros, publicado en formato safetensors y bajo licencia Apache 2.0.

El adaptador se entrenó exclusivamente con sprites generados por el propio modelo base (156 pares validados de 253 sujetos), lo que lo convierte en un caso de estudio de ajuste estilístico de bajo coste sobre un modelo pequeño. La versión publicada es d62-1211 (14 de diciembre de 2026) y solo es compatible con los pesos d62-1211 de Solstice 62M.

Su relevancia actual reside en que demuestra cómo un LoRA de 2,5 M de parámetros puede imponer un estilo gráfico concreto sin degradar las generaciones sin disparador, y en que el ecosistema incluye un atlas de LoRA, un atlas de embeddings y nodos propios para ComfyUI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre el modelo base Solstice 62M (adaptador en capas de atención, MLP y capas de píxel) |
| Parametros totales | 2,5 M (solo el adaptador; el modelo base tiene 62 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo text-to-image) |
| Tipos de cuantizacion | no disponible (pesos publicados en fp32 y bf16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`tarot.safetensors` en fp32, `tarot.bf16.safetensors` en bf16) |

## Arquitectura y entrenamiento

El LoRA opera con rango 16 en todas las capas lineales de atención y MLP, además de las capas de píxel del modelo base, y se aplica sobre los pesos d62-1211 de Solstice 62M (versión Regular; también funciona sobre las versiones Turbo, donde el efecto puede ser más intenso). El entrenamiento utilizó AdamW con tasa de aprendizaje 2e-4, batch de 16, 750 pasos efectivos (tomados de una ejecución de 1.500 pasos con guardados cada 250) y espejado (mirroring) activado.

Los datos son sprites generados por el propio modelo base: 253 sujetos dibujados dos veces con la misma semilla, una con caption plano y otra con el formato «<caption> on a framed tarot card». Una comprobación automática y una revisión visual filtraron los 156 pares donde la segunda generación era una carta clara. El adaptador se entrenó con el sprite de carta bajo el caption plano con el disparador antepuesto; los sprites planos bajo el mismo caption sin disparador constituyen el conjunto previo (prior set), que ocupa la mitad de cada batch para preservar el comportamiento del modelo base. Se reservaron 16 pares para validación y ninguno de los 16 sujetos de las imágenes mostradas forma parte del conjunto de entrenamiento. La pérdida de validación bajó de 0,1361 (modelo base) a 0,1148 en el paso 750 y ascendió lentamente después, motivo por el que se publica ese punto de guardado.

## Capacidades

- Generación de imágenes text-to-image con estética de carta de tarot: fondo crema o tostado, borde dorado y sujeto centrado y reescalado.
- El sujeto conserva sus colores originales al ser redibujado dentro de la carta.
- El disparador `tarot card` activa el estilo; los prompts sin el disparador quedan prácticamente inalterados respecto al modelo base, por lo que el LoRA puede permanecer cargado para otros sprites.
- Intensidad ajustable: a 1,0 se obtiene el estilo completo; fuerzas menores producen un efecto parcial (aproximadamente la mitad de los sujetos se enmarcan a 0,25 y la mayoría a 0,5).
- Inferencia con 30 pasos Heun y guía 4,0; el script `generate.py` añade automáticamente el prefijo `pixel art, 32px, `.
- Compatible con ComfyUI mediante el nodo LoRA de Pixel Art Nodes.
- Opción de ejecución con el codificador de texto alternativo Solstice Prism 60M (`--text-encoder prism-60m`), que evita la descarga restringida del codificador por defecto y permite inferir en 1,0–1,4 GB de memoria de GPU.
- No hay soporte de tool calling, agentes ni capacidades multilingües documentadas; es un adaptador estrictamente estilístico de imagen.

## Casos de uso

- Generación de cartas de tarot personalizadas: anteponiendo `tarot card,` a la descripción de un personaje, animal u objeto se obtiene una carta enmarcada lista para usar en barajas ilustradas o juegos de mesa.
- Creación de sprites temáticos para videojuegos: el mismo pipeline permite producir iconos de estilo carta para inventarios, menús o coleccionables sin reentrenar.
- Ilustración editorial y merchandising: retratos o motivos decorativos con estética de carta esotérica para portadas, tarjetas postales o productos impresos.
- Prototipado rápido de estilos para artistas: el LoRA permite evaluar 16 variantes de un mismo sujeto con una semilla fija y comparar intensidades de 0,25 a 1,0 antes de encargar arte final.
- Integración en ComfyUI para pipelines de generación por lotes: cargando el nodo LoRA en Pixel Art Nodes se pueden producir series completas de cartas para un mismo tema manteniendo el modelo base para otros sprites en la misma sesión.
- Investigación sobre fine-tuning eficiente: el caso documenta un flujo completo (generación sintética de pares, filtrado automático y visual, prior set y selección del checkpoint por pérdida de validación) reproducible en un modelo de 62 M de parámetros y en 1,0–1,4 GB de VRAM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato cuantitativo de evaluación es la pérdida de validación sobre los 16 pares reservados: 0,1361 para el modelo base y 0,1148 en el paso 750 del adaptador.

## Requisitos de hardware

- VRAM estimada: 1,0–1,4 GB de memoria de GPU usando el codificador de texto Solstice Prism 60M; con el codificador por defecto (restringido) el requisito no está especificado.
- GPU recomendadas: no disponible. Con 62 M de parámetros en el modelo base y 2,5 M en el adaptador, cabe en GPU de consumo de gama media y baja.
- Cabe en GPU de consumo: sí, según el dato de 1,0–1,4 GB de VRAM del quickstart.
- Opciones de despliegue: script propio `generate.py` con el repositorio de Solstice 62M (hay que descargar `generate.py`, `model.py`, `config.json`, `configs/` y `pytorch/d62-1211/teacher.safetensors`), y ComfyUI mediante Pixel Art Nodes. No se documentan vLLM, llama.cpp, Ollama ni TGI (no aplican a este adaptador de difusión).
- Latencia y throughput estimados: no disponible. El muestreo de referencia usa 30 pasos Heun con guía 4,0.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Solstice Tarot LoRA | 2,5 M (adaptador) + 62 M (base) | no disponible | no disponible (pérdida de validación 0,1148 frente a 0,1361 del base) | Apache 2.0 | Hugging Face, ComfyUI (Pixel Art Nodes) |
| Solstice 62M (modelo base) | 62 M | no disponible | pérdida de validación 0,1361 | no disponible en la información proporcionada | Hugging Face |
| Otros LoRA para Solstice 62M | no disponible | no disponible | no disponible | no disponible | listado en Hugging Face con el filtro `base_model:adapter:ThalisAI/solstice-62m-pixel-art` |
| Alternativas de estilo tarot en modelos text-to-image de mayor tamaño | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para comparar con alternativas de la misma categoría ajenas al ecosistema Solstice.

## Limitaciones y advertencias

- Compatibilidad restringida: el LoRA solo encaja con los pesos d62-1211 de Solstice 62M; no funciona con otras versiones del modelo base.
- Pérdida de detalle: el sujeto se redibuja más pequeño para caber en la carta, por lo que los detalles finos desaparecen; el arquero y el mago, por ejemplo, ocupan solo unos pocos píxeles dentro de su carta.
- La aparición de la carta es gradual y no determinista: aproximadamente la mitad de los sujetos se enmarcan a fuerza 0,25, la mayoría a 0,5 y todos a 1,0 en las dos semillas evaluadas (42 y 43).
- Variabilidad del fondo: el color de fondo de la carta oscila entre crema y tostado; el borde es siempre dorado.
- El modelo base, por sí solo, ya dibuja una carta en aproximadamente la mitad de los sujetos a partir de las palabras del prompt, de modo que parte del efecto percibido no es atribuible al LoRA.
- En las versiones Turbo el efecto puede ser más fuerte y sobrepasar el estilo deseado; se recomienda reducir la fuerza del adaptador.
- El codificador de texto por defecto está restringido (gated); sin usar `--text-encoder prism-60m` hay que completar el acceso antes de la descarga.
- El ajuste de hiperparámetros se hizo con 156 pares y 16 de validación, un conjunto reducido; el comportamiento en sujetos muy distintos a los de los sprites de entrenamiento no está documentado.
- No se documentan sesgos, riesgo de alucinación ni idiomas soportados para este adaptador.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y el codificador de texto tienen sus propias licencias, que deben verificarse por separado.
- Creado el 14-12-2026 y actualizado el 16-12-2026, con 0 descargas y 1 like en el momento de la consulta: es un artefacto reciente y poco validado por la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ThalisAI/solstice-tarot-lora
- Modelo base Solstice 62M: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Codificador de texto Solstice Prism 60M: https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- Atlas de LoRA de Solstice: https://thalismind.github.io/solstice-lora-atlas/#lora=tarot
- Atlas de embeddings de Solstice: https://thalismind.github.io/solstice-embedding-atlas/
- Nodos de ComfyUI (Pixel Art Nodes): https://github.com/thalismind/comfyui-pixel-art-nodes
- Perfil del autor en GitHub: https://github.com/thalismind
- Resto de LoRA para Solstice 62M: https://huggingface.co/models?other=base_model:adapter:ThalisAI/solstice-62m-pixel-art
