# ThalisAI/solstice-popeye-lora

## Resumen
Solstice Popeye LoRA es un adaptador de bajo rango (LoRA) de tipo personaje desarrollado por ThalisAI (thalismind) para el modelo generador de imágenes Solstice 62M, especializado en pixel art de 32×32 píxeles. El adaptador permite introducir el personaje de Popeye el marino —antebrazos prominentes, mentón saliente, mirada entrecerrada y pipa— mediante la palabra clave `popeye` en el prompt, sin necesidad de reentrenar el modelo base.

El LoRA se entrenó con un conjunto reducido de sprites convertidos de dibujos animados de dominio público de los años 50, y funciona con los tres codificadores de texto compatibles con Solstice (Prism 60M, Prism 140M y T5Gemma 2B). Su relevancia reside en que, con solo 2,51 millones de parámetros adicionales (rango 16) y un formato compatible con el pipeline de arte pixelado de Solstice, permite añadir un personaje concreto a un modelo de 62M de parámetros sin degradar el comportamiento en prompts sin disparador.

La versión actual es la d62-1224 (2026-12-30), pensada para Solstice 62M 1.0, y está licenciada bajo Apache 2.0 en lo relativo a los pesos, con advertencias específicas sobre los derechos del personaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre un modelo base text-to-image de arte pixelado (Solstice 62M); rango 16 |
| Parametros totales | 2,51 M (parámetros del adaptador LoRA) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible; los pesos se distribuyen en fp32 (`popeye.safetensors`) y bf16 (`popeye.bf16.safetensors`) |
| Idiomas soportados | No disponible |
| Licencia | Apache License 2.0 para los pesos; ver sección de derechos del personaje en la model card |
| Formato de pesos | Safetensors (`popeye.safetensors`, fp32; `popeye.bf16.safetensors`, bf16) |
| Modelo base | ThalisAI/solstice-62m-pixel-art (release d62-1224, 1.0) |
| Pipeline | text-to-image |
| Codificadores de texto compatibles | Prism 60M, Prism 140M y T5Gemma 2B |
| Tamaño del repo | 0,1 GB |
| Versión | d62-1224 (2026-12-30); la versión beta para d62-1211 está en `d62-1211/` |

## Arquitectura y entrenamiento
El adaptador es un LoRA de rango 16 que se inyecta sobre el modelo base Solstice 62M, un generador text-to-image especializado en sprites de pixel art de 32×32 píxeles. El LoRA se entrenó con un conjunto pequeño de sprites derivados de caricaturas de dominio público de los años 50, y fue entrenado simultáneamente para funcionar con tres codificadores de texto distintos: Prism 60M, Prism 140M y T5Gemma 2B.

Las leyendas de entrenamiento siguen un patrón consistente: empiezan por `popeye`, indican la ropa (seis atuendos distintos), la acción y la vista (frontal, lateral, tres cuartos o retrato). El conjunto de entrenamiento no contiene vistas de espaldas ni palabras clave de proporción, lo que explica que las filas "rear" se resuelvan como vistas frontales y laterales y que las variantes de juego y cine se parezcan entre sí. No se ha informado del número exacto de tokens de entrenamiento ni de si hubo etapas de RLHF o DPO, datos que no están disponibles.

## Capacidades
- Generación de sprites de pixel art de 32×32 píxeles del personaje Popeye mediante la palabra clave `popeye`.
- Control de seis atuendos: uniforme blanco de marinero con gorra, chaqueta marrón con gorra blanca, gaita y abrigo oscuro de peregrino, camiseta blanca con pantalón oscuro, sombrero vaquero con camisa roja y pañuelo azul, y traje negro con bombín.
- Vistas soportadas: frontal, lateral (mirando a izquierda o derecha), tres cuartos y retrato de cabeza y hombros. No soporta vistas de espaldas.
- Funciona con los tres codificadores de texto compatibles (Prism 60M, Prism 140M y T5Gemma 2B), lo que permite combinar calidad y velocidad.
- Compatibilidad con ComfyUI a través del nodo LoRA de Pixel Art Nodes.
- Los prompts sin la palabra `popeye` apenas se ven afectados, por lo que el adaptador puede permanecer cargado mientras se generan otros sprites.
- Compatible con los modelos Regular y Turbo de Solstice 62M; en Turbo el efecto puede ser más intenso, en cuyo caso debe reducirse la fuerza del LoRA.
- No dispone de soporte de tool calling, agentes, visión ni audio, al tratarse de un modelo puramente text-to-image.

## Casos de uso
- Generación de sprites de personajes para videojuegos retro: el LoRA produce sprites de 32×32 de Popeye en varias vistas y atuendos listos para integrar en hojas de sprites de un juego 2D.
- Prototipado rápido de assets para juegos independientes: con el modelo Turbo 20-step y Prism 60M se pueden generar variantes del personaje en segundos para iterar sobre el diseño visual antes de encargar el arte final.
- Creación de contenido fan y homenajes a dibujos animados clásicos: el adaptador reconstruye la estética de los cortos de los años 50 en formato de pixel art para proyectos creativos o educativos sobre dominio público.
- Pruebas de evaluación de LoRA en modelos pequeños: sirve como caso de estudio de cómo un adaptador de 2,51 M de parámetros puede inyectar un personaje específico en un modelo de 62M sin degradar los prompts no condicionados.
- Flujos de trabajo en ComfyUI: integración del LoRA en grafos de nodos para generar hojas de personaje completas (distintos atuendos y vistas) en una sola ejecución.
- Demostraciones interactivas en aplicaciones web: el tamaño reducido del adaptador (0,1 GB en el repo) y la compatibilidad con el modelo Turbo permiten desplegar la generación de sprites en entornos con recursos limitados.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explícita; el adaptador ocupa 0,1 GB en el repositorio y los pesos son de 2,51 M de parámetros, por lo que el modelo base Solstice 62M (62 millones de parámetros) cabe con holgura en GPU de consumo. La memoria final depende del codificador de texto elegido: Prism 60M es el más ligero; T5Gemma 2B es el más pesado y su descarga está restringida.
- GPU recomendadas: al tratarse de un modelo de 62M de parámetros, no se requiere una GPU de datacenter; cualquier GPU de consumo moderna debería ser suficiente, aunque no se proporcionan modelos concretos ni cifras de VRAM.
- Cabe en GPU de consumo: sí, según el tamaño del modelo base; no se especifican modelos concretos.
- Opciones de despliegue: `generate.py` del repositorio de Solstice 62M, y ComfyUI mediante el nodo LoRA de Pixel Art Nodes. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de modelo.
- Latencia y throughput estimados: no disponibles. La model card indica que el modo Regular con T5Gemma 2B es más lento que el modo Turbo 20-step con Prism 60M, sin cifras concretas.

## Comparativa con modelos similares
No disponible. La información proporcionada no incluye otros LoRA de personaje para Solstice 62M con datos comparativos, aunque la model card enlaza al listado completo de LoRA para el modelo base.

## Limitaciones y advertencias
- Solo se han entrenado vistas frontales, laterales, tres cuartos y retratos; no hay vistas de espaldas, por lo que las solicitudes de vista trasera se resuelven como frontales o laterales.
- Los antebrazos desnudos permanecen en todos los atuendos, de modo que las mangas largas salen cortas.
- El efecto del LoRA puede amplificarse sobre los modelos Turbo de Solstice, donde conviene reducir la fuerza del adaptador.
- Los archivos de esta versión (d62-1224) solo encajan con los pesos de Solstice 62M 1.0; la versión beta requiere los archivos de `d62-1211/`.
- La licencia Apache 2.0 cubre los pesos, pero la model card remite a la sección de derechos del personaje: el uso comercial del personaje Popeye puede estar sujeto a derechos de propiedad intelectual ajenos al modelo.
- Se recuerda que el modelo base y el entrenamiento parten de material de dominio público de los años 50; no se ha informado de sesgos del modelo base ni de evaluaciones de alucinación.
- No se dispone de información sobre idiomas soportados, cuantizaciones adicionales ni resultados de benchmarks.

## Enlaces
- Hugging Face: https://huggingface.co/ThalisAI/solstice-popeye-lora
- Modelo base Solstice 62M: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Codificador de texto Solstice Prism 60M: https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- LoRA Atlas de Solstice: https://thalismind.github.io/solstice-lora-atlas/#lora=popeye
- Embedding Atlas de Solstice: https://thalismind.github.io/solstice-embedding-atlas/
- Repositorio de nodos para ComfyUI: https://github.com/thalismind/comfyui-pixel-art-nodes
- Perfil del autor en GitHub: https://github.com/thalismind
- Listado de todos los LoRA para Solstice 62M: https://huggingface.co/models?other=base_model:adapter:ThalisAI/solstice-62m-pixel-art
