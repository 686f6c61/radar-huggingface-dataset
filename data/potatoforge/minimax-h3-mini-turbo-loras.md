# PotatoForge/minimax-h3-mini-turbo-loras

## Resumen

MiniMax H3 Mini Turbo LoRAs es un paquete de adaptadores LoRA compactos para el modelo base MiniMax H3 (variante FL2VA), publicados por el usuario PotatoForge. Incluye versiones reducidas de cuatro LoRA "turbo" de terceros (lightx2v, Silver Dareties, larryvrh y Pika H3 Flex Turbo) que permiten generar vídeo con audio en pocos pasos de inferencia (4 u 8 pasos) sobre el modelo base.

El aporte principal es la reducción drástica del tamaño de los archivos LoRA: el adaptador de lightx2v pasa de 1,96 GB a 15 MB (127 veces más pequeño) conservando el 97,5% de la actualización de pesos, mientras que el resto de variantes se reducen entre 10 y 64 veces. Todos los archivos están en formato safetensors y se cargan con el nodo estándar `LoraLoaderModelOnly` de ComfyUI en flujos de trabajo de MiniMax H3.

Es relevante para desarrolladores y creadores que despliegan MiniMax H3 en entornos con VRAM o almacenamiento limitados, o que quieren acelerar la generación de vídeo con audio reduciendo el número de pasos sin cambiar el modelo base ni el pipeline. El paquete no es un modelo independiente: es un conjunto de adaptadores auxiliares.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptadores de bajo rango) sobre MiniMax H3 FL2VA (generación de vídeo con audio) |
| Parametros totales | No disponible (adaptadores LoRA; rango 1, 4 u 8 según fichero) |
| Parametros activos | No aplica |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | No disponibles |
| Licencia | minimax-h3-community-license-agreement (licencia "other") |
| Formato de pesos | safetensors |

Detalle de ficheros incluidos:

| Fichero | Rango | Tamaño | Original | Reducción | Actualización mantenida |
|---|---|---|---|---|---|
| lightx2v v1.3 rank 1 | 1 | 15 MB | 1,96 GB | 127x | 97,5% |
| Silver Dareties v3.1 rank 4 | 4 | 79 MB | 0,98 GB | 12x | 96,2% |
| Silver Dareties rank 4 (modelos podados) | 4 | 39 MB | 0,98 GB | 25x | no indicado (omite capas `adaln_proj`) |
| larryvrh v4 rank 4 | 4 | 79 MB | 0,78 GB | 10x | 96,8% |
| larryvrh rank 4 (modelos podados) | 4 | 39 MB | 0,78 GB | 20x | no indicado (omite capas `adaln_proj`) |
| Pika H3 Flex Turbo 8-step HD rank 8 | 8 | 122 MB | 3,91 GB | 32x | 95,2% |
| Pika H3 Flex Turbo 8-step HD rank 4 | 4 | 61 MB | 3,91 GB | 64x | 92,4% |

## Arquitectura y entrenamiento

Los ficheros son adaptadores LoRA de bajo rango (rank 1, 4 u 8) que modifican los pesos del modelo base MiniMax H3 (FL2VA) para permitir inferencia "turbo" en 4 u 8 pasos. No se trata de un modelo entrenado desde cero, sino de destilaciones y podas de adaptadores existentes. El proceso de reducción comprime la actualización de pesos original a un rango menor, conservando entre el 92,4% y el 97,5% de la actualización de pesos original (según fichero), lo que se traduce en un comportamiento visual casi idéntico al adaptador original según los vídeos comparativos del autor.

La innovación técnica principal es la poda de rango: los archivos de 39 MB para Silver y larryvrh omiten las capas `adaln_proj`, que no encajan en modelos H3 podados y se saltan de todas formas. El autor indica que en una prueba con Silver sobre un modelo podado ambos ficheros produjeron exactamente el mismo vídeo y sonido. Para el modelo H3 completo deben usarse los ficheros de 79 MB. Los adaptadores de lightx2v y Pika nunca tuvieron esas capas, por lo que no necesitan versión podada.

## Capacidades

- Generación de vídeo con audio (FL2VA) mediante adaptadores turbo de pocos pasos: 4 pasos para lightx2v, Silver Dareties y larryvrh (6-8 recomendados en larryvrh), y 8 pasos para Pika.
- Integración directa en ComfyUI con el nodo `LoraLoaderModelOnly`.
- Compatibilidad con modelos H3 completos y podados (ficheros dedicados de 39 MB para los dos adaptadores que lo requieren).
- Configuración de shifts de vídeo/audio mediante el nodo `MiniMaxH3SigmaShift`.
- No soporta por sí mismo generación de texto, razonamiento, código, tool calling ni capacidades lingüísticas: es un adaptador de vídeo.

## Casos de uso

- Generación de vídeo corto con audio en ComfyUI: sustituir el LoRA original de 1,96 GB por el de 15 MB (lightx2v) en el flujo de trabajo existente, acelerando la carga y reduciendo el consumo de disco y VRAM.
- Prototipado rápido de ideas visuales: usar los 4 pasos de lightx2v o Silver Dareties para iterar prompts con menor coste por generación antes de lanzar renders finales de mayor calidad.
- Despliegue en entornos con almacenamiento o VRAM limitados: los ficheros de 15-79 MB permiten mantener varios estilos turbo en disco sin saturar el entorno.
- Flujos con modelos H3 podados: usar las versiones de 39 MB de Silver o larryvrh para evitar cargar capas `adaln_proj` incompatibles.
- Producción de vídeo con audio de alta fidelidad en 8 pasos: usar Pika H3 Flex Turbo (122 MB, rank 8) cuando se prioriza la proximidad al resultado original sobre la velocidad.
- Comparación y selección de estilos visuales: el paquete ofrece tres estilos (lightx2v más probado y compacto, Silver más nítido y rico, larryvrh más suave) para elegir según el proyecto.
- Integración en pipelines de generación automatizada en ComfyUI: los adaptadores se cargan con nodos estándar y permiten construir pipelines reproducibles con parámetros fijos (sampler, scheduler, shifts).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas cuantitativas de calidad (FVD, CLIP score, etc.); solo vídeos comparativos cualitativos original vs. reducido y el porcentaje de actualización de pesos mantenida.

## Requisitos de hardware

- VRAM estimada: no disponible en la model card; depende completamente del modelo base MiniMax H3 FL2VA (no documentado aquí). Los LoRA añaden solo el tamaño del adaptador (15-122 MB).
- GPU recomendadas: no disponibles.
- Cabe en GPU consumer: no disponible (depende del modelo base H3, no del adaptador).
- Opciones de despliegue: ComfyUI (nodo `LoraLoaderModelOnly` + `MiniMaxH3SigmaShift`). No se documentan vLLM, llama.cpp, Ollama ni TGI para este paquete.
- Latencia y throughput: no documentados; el autor indica que Pika (8 pasos) tarda aproximadamente el doble que los LoRA de 4 pasos con el mismo tamaño y longitud.
- Repo total: 0,7 GB (incluye los siete ficheros safetensors y vídeos comparativos).

## Comparativa con modelos similares

| Adaptador | Pasos | Tamaño | Reducción vs. original | Actualización mantenida | Licencia |
|---|---|---|---|---|---|
| lightx2v v1.3 (este repo) | 4 | 15 MB | 127x | 97,5% | minimax-h3-community-license-agreement |
| lightx2v v1.3 original | 4 | 1,96 GB | 1x | 100% | no indicada en la fuente |
| Silver Dareties v3.1 (este repo) | 4 | 79 / 39 MB | 12x / 25x | 96,2% / no indicado | minimax-h3-community-license-agreement |
| Silver Dareties v3.1 original | 4 | 0,98 GB | 1x | 100% | no indicada en la fuente |
| larryvrh v4 (este repo) | 6-8 | 79 / 39 MB | 10x / 20x | 96,8% / no indicado | minimax-h3-community-license-agreement |
| larryvrh v4 original | 6-8 | 0,78 GB | 1x | 100% | no indicada en la fuente |
| Pika H3 Flex Turbo (este repo) | 8 | 122 / 61 MB | 32x / 64x | 95,2% / 92,4% | minimax-h3-community-license-agreement |
| Pika H3 Flex Turbo original | 8 | 3,91 GB | 1x | 100% | no indicada en la fuente |

## Limitaciones y advertencias

- No es un modelo autónomo: requiere MiniMax H3 (FL2VA) como modelo base y un flujo de ComfyUI configurado.
- Riesgo de artefactos visuales: el autor señala que con larryvrh a 4 pasos el movimiento rápido puede emborronarse; la recommendation es usar 6-8 pasos.
- Configuración sensible: los shifts de vídeo/audio deben ajustarse por adaptador (lightx2v y Pika usan shift de vídeo 6; Silver y larryvrh usan 12). Usar el valor incorrecto degrada el resultado.
- Resolución: usar dimensiones divisibles por 32 para evitar franjas de píxeles espurios en el borde.
- Las versiones podadas (39 MB) solo deben usarse con modelos H3 podados; con el modelo completo hay que usar los ficheros de 79 MB.
- Licencia: minimax-h3-community-license-agreement, de tipo "other"; deben revisarse las restricciones de uso comercial del texto de la licencia antes de desplegar en producción.
- Idiomas no documentados; la generación de audio podría tener sesgos o limitaciones de idioma no informadas.
- El porcentaje de "actualización de pesos mantenida" describe los pesos, no la calidad visual resultante.
- Sin datos cuantitativos de benchmarks; la validación es únicamente cualitativa mediante vídeos comparativos del autor.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/PotatoForge/minimax-h3-mini-turbo-loras
- Modelo base MiniMax H3: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Adaptador original lightx2v: https://huggingface.co/lightx2v/Minimax-h3-Turbo
- Adaptador base silveroxides: https://huggingface.co/silveroxides/MiniMax-H3_tests
- Adaptador original larryvrh: https://huggingface.co/larryvrh/MiniMax-H3-Turbo-Lora
- Adaptador original Pika H3 Flex Turbo: https://huggingface.co/Pika-Labs/Pika-H3-Flex-Turbo-LoRA
- LoRAs de 4 pasos en Civitai: https://civitai.com/models/3098149
- Pika H3 Flex Turbo en Civitai: https://civitai.com/models/3100251
- Perfil del colaborador ParLaBas: https://github.com/ParLaBas
