# ThalisAI/solstice-jessica-rabbit-lora

## Resumen

Solstice Jessica Rabbit LoRA es un adaptador LoRA de bajo rango para generación de imágenes en pixel art, desarrollado por ThalisAI y publicado en Hugging Face el 29 de diciembre de 2026. Se trata de un adaptador entrenado sobre el modelo base ThalisAI/solstice-62m-pixel-art (62 millones de parámetros), especializado en generar sprites y bustos de 32×32 píxeles del personaje Jessica Rabbit con distintos atuendos.

El adaptador resuelve un problema acotado pero bien definido: incorporar un personaje concreto, con una identidad visual consistente (pelo rojo largo cubriendo un ojo, vestidos sin tirantes), a un modelo de difusión de pixel art de tamaño reducido. Su relevancia práctica está en que, pese a ser un LoRA de rango 16 entrenado solo 2.000 pasos de una carrera de 5.000, funciona de forma intercambiable con dos variantes del modelo base (Regular y Turbo) y con tres codificadores de texto distintos (Prism 60M, Prism 140M y T5Gemma 2B).

La licencia Apache 2.0 y el tamaño reducido del modelo base lo sitúan como una opción ligera para inferencia en hardware modesto, aunque el dataset de entrenamiento es sintético (sprites generados por Krea 2) y el adaptador está publicado en un paso intermedio de entrenamiento, no al final de la carrera.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (rank 16, alpha 16) sobre modelo base de difusión text-to-image ThalisAI/solstice-62m-pixel-art |
| Parametros totales | No disponible de forma explícita; el modelo base tiene 62M de parámetros. El LoRA se aplica sobre capas de atención y MLP (`all` blocks) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible; pesos publicados en fp32 y bf16 |
| Idiomas soportados | No disponible (los prompts de la model card están en inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`jessica-rabbit.safetensors` en fp32 y `jessica-rabbit.bf16.safetensors` en bf16) |

## Arquitectura y entrenamiento

El LoRA se inyecta en las capas de atención y MLP (`all` blocks) del modelo base Solstice 62M, un modelo de difusión text-to-image para pixel art con salida de sprites de 32×32 píxeles. El adaptador se entrenó con rango y alpha de 16, AdamW con learning rate 2e-4 (100 pasos de warmup y después constante), batch de 16 y aumento de datos mediante espejado horizontal. Se aplicó un 50 % de preservación de priors usando las propias generaciones del modelo base sobre las mismas leyendas de entrenamiento pero sin el nombre del personaje, técnica orientada a reducir el olvido catastrófico en prompts ajenos al personaje.

El conjunto de datos de entrenamiento se compuso de sprites sintéticos generados por Krea 2 en cuatro encuadres (cuerpo completo, cintura, busto y retrato), con aproximadamente un 10 % reservado para validación. Cada leyenda de entrenamiento se codificó de forma aleatoria con uno de tres codificadores: T5Gemma 2B para la mitad de las filas, Prism 60M para una cuarta parte y Prism 140M para la otra cuarta parte. El archivo publicado corresponde al paso 2.000 de una carrera de 5.000; la pérdida de validación bajó de 0,1550 a 0,0941, con mínimo de 0,0848 en el paso 5.000. Sobre 256 sprites ordinarios mantenidos a un lado y generados por el modelo base 1.0 sin el nombre del personaje, la pérdida cambió un +3,5 %, dentro del umbral aceptable del 5 % definido por el autor (métrica de deriva, no de fidelidad al personaje).

## Capacidades

- Generación de sprites de pixel art de 32×32 píxeles en cuatro encuadres: `portrait` (solo rostro), `bust` (cabeza y hombros), `waist-up` y `full body`.
- Control de proporciones mediante palabras clave: `game proportions` (cabeza más grande y cuerpo más corto) y `film proportions` (figura más estilizada).
- Generación de vistas frontales y traseras del personaje, con variación de atuendos (vestido rojo, vestido morado, vestido negro, traje dorado, vestido rojo con abrigo crema, bañador rojo).
- Consistencia de rasgos identitarios: pelo rojo largo cubriendo un ojo, que se mantiene en todos los atuendos y se ve cayendo por la espalda en las vistas traseras.
- Compatibilidad con las variantes Regular y Turbo del modelo base y con tres codificadores de texto (Prism 60M, Prism 140M y T5Gemma 2B).
- Activación mediante la palabra clave `Jessica`, que debe colocarse al principio del prompt.
- No dispone de tool calling, razonamiento multi-paso, capacidades de agente, visión de entrada ni audio: es exclusivamente text-to-image.

## Casos de uso

- Generación de assets de videojuego retro: el modelo produce sprites de 32×32 en vistas frontal y trasera con proporciones de juego (`game proportions`), listos para usar como frames de personaje en motores 2D sin postprocesado de reescalado.
- Creación de retratos y bustos para diálogos de RPG: con las palabras clave `bust` o `portrait` se obtienen encuadres de cabeza y hombros reutilizables en cuadros de diálogo o fichas de personaje.
- Prototipado rápido de variantes de vestuario: el control por prompt permite generar el mismo personaje con seis atuendos distintos sin reentrenar, útil para explorar paletas y diseños antes de encargar arte definitivo.
- Producción de hojas de referencia (character sheets): combinando columnas de atuendo y filas de vista se pueden generar hojas coherentes para documentar un personaje en un pitch o en una biblia de arte.
- Integración en flujos de ComfyUI: el adaptador es compatible con el nodo LoRA de `comfyui-pixel-art-nodes`, lo que permite encadenarlo con otros nodos de posprocesado, reescalado o paletizado dentro de un pipeline gráfico.
- Educacion y demostracion de LoRA: con 62M de parámetros en el modelo base y pesos en bf16, es un caso práctico para explicar概念的 de fine-tuning ligero, preservación de priors y evaluación de deriva en un taller o asignatura con hardware de consumo.
- Generación de sprites bajo demanda en entornos con recursos limitados: al ser un modelo de 62M con salida de 32×32, cabe en GPUs de consumo y permite inferencia local para herramientas creativas de escritorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El autor sí reporta métricas internas de entrenamiento:

| Metrica | Valor |
|---|---|
| Paso publicado | 2.000 de 5.000 |
| Perdida de validacion (inicio) | 0,1550 |
| Perdida de validacion (paso 2.000) | 0,0941 |
| Perdida de validacion (minima, paso 5.000) | 0,0848 |
| Deriva sobre 256 sprites ajenos al personaje | +3,5 % (umbral aceptable: <5 %) |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El modelo base tiene 62M de parámetros; con pesos en bf16 el modelo base ocupa del orden de 124 MB y el LoRA es de tamaño despreciable. La memoria real vendrá dominada por el codificador de texto (Prism 60M o T5Gemma 2B) y por los búferes de activación del sampler.
- GPU recomendadas: no disponible. Por tamaño, cualquier GPU con al menos 4-8 GB de VRAM debería ser suficiente incluso con T5Gemma 2B como codificador.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU de consumo moderna; el autor no publica requisitos mínimos verificados.
- Opciones de despliegue: script `generate.py` del repositorio del modelo base, y nodo LoRA de `comfyui-pixel-art-nodes` para ComfyUI. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de difusión.
- Latencia y throughput: no disponibles. El autor indica que la configuración Turbo de 20 pasos con Prism 60M es la más rápida y que la combinación Regular con T5Gemma 2B es más lenta pero de mayor calidad.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la informacion disponible. Como referencia interna, el propio autor compara el adaptador frente su modelo base:

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Solstice Jessica Rabbit LoRA | LoRA rank 16 sobre base de 62M | No disponible | Apache 2.0 | Especializado en un personaje; publicado en paso 2.000 de 5.000 |
| ThalisAI/solstice-62m-pixel-art (base) | 62M | No disponible | No disponible en esta ficha | Modelo base sin el personaje; misma arquitectura y pipeline |

## Limitaciones y advertencias

- Sesgos: el adaptador representa un personaje de ficción con una estética muy concreta (pelo rojo, vestidos sin tirantes); puede reproducir estereotipos visuales asociados al personaje original. No hay evaluación de sesgos publicada.
- Riesgo de alucinación visual: en las propias imágenes de muestra el autor señala que una vista trasera del vestido rojo dibuja formas de guante morado adicionales, y que algunas vistas traseras giran ligeramente la cara de lado.
- Deriva sobre prompts ajenos: la evaluación del autor muestra un +3,5 % de cambio de pérdida en sprites sin el nombre del personaje; en una semilla concreta, un caballero pierde la pluma roja y una manzana pierde la hoja. Es un efecto acotado pero real.
- Estado del entrenamiento: el archivo publicado corresponde al paso 2.000 de 5.000. El propio autor indica que la pérdida mínima se alcanzó en el paso 5.000 (0,0848 frente a 0,0941), por lo que existe margen de mejora no publicado.
- Dependencia del codificador de texto: la calidad y el comportamiento varían según el codificador usado (T5Gemma 2B, Prism 60M o Prism 140M); T5Gemma 2B es una descarga con acceso restringido (gated).
- Idioma: la model card solo documenta prompts en inglés; no hay evidencia de soporte multilingüe.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base y de T5Gemma 2B, que pueden imponer condiciones adicionales.
- Resolución fija: la salida es de 32×32 píxeles; no hay soporte documentado para resoluciones mayores sin reescalado externo.
- Estado del repositorio: 0 descargas en el momento de la consulta y tamaño de repo de 0,0 GB, lo que sugiere que los pesos pueden no estar materializados o que el paquete es muy pequeño; conviene comprobar la disponibilidad real de los archivos antes de integrarlo en producción.

## Enlaces

- Hugging Face: https://huggingface.co/ThalisAI/solstice-jessica-rabbit-lora
- Modelo base: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Codificador de texto Prism 60M: https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- Nodos de ComfyUI para pixel art: https://github.com/thalismind/comfyui-pixel-art-nodes
- LoRA Atlas: https://thalismind.github.io/solstice-lora-atlas/#lora=jessica-rabbit
- Embedding Atlas: https://thalismind.github.io/solstice-embedding-atlas/
