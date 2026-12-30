# ThalisAI/solstice-celestial-body-lora

## Resumen

Solstice Celestial Body LoRA es un adaptador LoRA de bajo rango (rank 4) desarrollado por ThalisAI para su modelo base de generacion de imagenes pixel art Solstice 62M. Su proposito es especializar al modelo base en la generacion de sprites transparentes de 32x32 pixeles de objetos espaciales: planetas clasificados por tamano, tipo, superficie y atmosfera, lunas y sus fases, estrellas por color y tamano, manchas solares, etapas de la vida estelar, cometas, meteoros, asteroides y agujeros negros.

El adaptador anade al modelo base la capacidad de responder a vocabulario fisico descriptivo (lado iluminado, fase, presencia de anillos o atmosfera) y produce sprites con fondo transparente listos para insertar en escenas o interfaces. Es relevante para desarrolladores de videojuegos, herramientas de pixel art y pipelines generativos que necesiten assets espaciales coherentes sin reentrenar un modelo completo: el adaptador tiene solo 0,64 millones de parametros y se publica bajo licencia Apache 2.0.

La version actual es d62-1224 (2026-12-27), compatible con Solstice 62M 1.0 (d62-1224), y existe una version beta previa en el subdirectorio `d62-1211/` para la release d62-1211. El repo incluye los pesos en safetensors (fp32) y una variante en bf16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rank 4) sobre el modelo base Solstice 62M (text-to-image, pixel art) |
| Parametros totales | 0,64M parametros (solo el adaptador); el modelo base tiene 62M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp32 y bf16 (pesos del adaptador) |
| Idiomas soportados | no disponible (el modelo es text-to-image; los prompts de la model card estan en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`celestial-body.safetensors` en fp32 y `celestial-body.bf16.safetensors` en bf16) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rank 4 de 0,64M parametros aplicable sobre el modelo base Solstice 62M, un modelo text-to-image de pixel art de 62M parametros. La model card no detalla la arquitectura interna del modelo base (tipo de transformer o difusion), los datos exactos de entrenamiento (tokens, composicion del dataset, uso de RLHF o DPO) ni la innovacion tecnica subyacente.

Los prompts de entrenamiento se construyeron con vocabulario fisico y descriptivo: clase de objeto, tamano, atmosfera, anillos y lunas, fase y direccion de la luz. La captura de entrenamiento cubre dieciseis clases de objetos espaciales con atributos descriptivos en ingles. La version beta se encuentra en `d62-1211/` y la version estable d62-1224 esta pensada para los pesos de Solstice 62M 1.0.

## Capacidades

- Generacion de sprites pixel art transparentes de 32x32 de dieciseis clases de objetos espaciales: planetas (barren, desert, ocean, ice, lava, green, city, destroyed, toxic), gigantes gaseosos y de hielo, lunas, estrellas (enanas rojas, naranjas, amarillas, blancas, gigantes azules, supergigantes, enanas blancas, binarias, pulsares, estrellas de neutrones), protostrellas, secuencia principal, nebulosas planetarias, supernovas y restos, agujeros negros, cometas, meteoros, estrellas fugaces, asteroides y cinturones de asteroides.
- Control de atributos fisicos mediante lenguaje natural: tamano (tiny, small, medium, large, huge), atmosfera (ausencia, neblina, nubes densas, atmosfera azul brillante, neblina toxica amarilla, smog marron), anillos y lunas, fase (llena, gibosa, media, creciente; fases lunares completas de ocho estados) y direccion de iluminacion (izquierda, derecha, superior izquierda, superior derecha).
- Generacion de sprites con fondo transparente directamente insertables sobre cualquier escena o interfaz.
- Compatibilidad con ComfyUI mediante el nodo LoRA de Pixel Art Nodes.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo thinking.
- El adaptador no modifica el idioma de los prompts: los ejemplos de la model card estan en ingles.

## Casos de uso

- Generacion de assets para videojuegos espaciales: crear sprites de planetas, lunas, estrellas y cometas con fondo transparente y atributos controlados por prompt, reduciendo el trabajo manual de pixel art o artistas de assets.
- Sistemas de galaxias procedurales: usar la direccion de iluminacion y la fase para generar variantes consistentes de un mismo cuerpo celeste en distintos estados orbitales o de iluminacion.
- Interfaces de astronomia educativa o simuladores: generar iconos estelares o planetas con tamano, atmosfera y color tipificados para representar categorias en UI de baja resolucion.
- Extensiones creativas en ComfyUI: encadenar el LoRA con LoRAs de escena para poblar fondos espaciales con objetos generados a medida.
- Generacion de avatares o iconos pixel art para foros, herramientas de escritorio o emojis de tematica espacial.
- Prototipado rapido de conceptos de sistema estelar: iterar sobre clases de estrella y planetas con seeds y prompts fisicos antes de encargar arte final.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador es minimo (0,64M parametros, 0,0 GB en repo); el requisito real lo marca el modelo base Solstice 62M.
- El quickstart de la model card indica que, usando `--text-encoder prism-60m` en lugar del text encoder gated por defecto, el modelo se ejecuta en 1,0 a 1,4 GB de memoria GPU.
- Cabe en GPU consumer de gama baja o media (cualquier GPU con al menos ~2 GB de VRAM efectiva para el rango indicado, segun el quickstart). No se especifican modelos concretos de GPU.
- Opciones de despliegue: script `generate.py` del repo base, ComfyUI con Pixel Art Nodes, PyTorch (archivos safetensors). No se documentan vLLM, llama.cpp, Ollama ni TGI (son para LLMs).
- No se proporcionan cifras de latencia ni throughput.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. El unico relacionado explicitamente es el modelo base Solstice 62M (mismo autor, licencia y formato), sobre el que este LoRA actua como especializacion.

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Solstice Celestial Body LoRA | LoRA sobre Solstice 62M | 0,64M (adaptador) | no disponible | Apache 2.0 | Hugging Face |
| Solstice 62M | Modelo base text-to-image pixel art | 62M | no disponible | no disponible | Hugging Face |
| Solstice Prism 60M | Text encoder alternativo | 60M | no disponible | no disponible | Hugging Face |
| Otros modelos comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El adaptador solo es compatible con los pesos de Solstice 62M 1.0 (d62-1224); los archivos de `d62-1211/` corresponden a la beta y no son intercambiables.
- En el modelo base 1.0 el cambio es pequeno: segun la model card, Solstice 1.0 ya dibuja las dieciseis clases y el LoRA a 0.75 mejora detalles; en los modelos Turbo el efecto puede ser mas fuerte y requerir bajar la fuerza.
- La fuerza recomendada es 0.75 (segun los ejemplos); no hay datos sistematicos de otras fuerzas.
- El prompt debe seguir el formato `celestial body, ` seguido de la clase de objeto y los atributos en orden; fuera de ese esquema el soporte puede degradarse. Los prompts de entrenamiento estan en ingles.
- El text encoder por defecto esta gated; sin `--text-encoder prism-60m` el despliegue requiere acceso al encoder gateado.
- Riesgo de alucinacion en detalles finos propio de un modelo generativo de 62M; no hay datos publicados de evaluacion.
- No se documentan sesgos conocidos ni limitaciones de contexto o idioma mas alla de lo indicado.
- Licencia Apache 2.0 permite uso comercial del adaptador; no se detallan restricciones adicionales. El modelo base debe cumplir su propia licencia (no disponible en la informacion proporcionada).
- Los archivos de la version beta y la version estable no son compatibles entre si.

## Enlaces

- Hugging Face: https://huggingface.co/ThalisAI/solstice-celestial-body-lora
- Modelo base Solstice 62M: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Text encoder Solstice Prism 60M: https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- LoRA Atlas: https://thalismind.github.io/solstice-lora-atlas/#lora=celestial-body
- Embedding Atlas: https://thalismind.github.io/solstice-embedding-atlas/
- Autor (GitHub): https://github.com/thalismind
- ComfyUI Pixel Art Nodes: https://github.com/thalismind/comfyui-pixel-art-nodes
- Todos los LoRA para Solstice 62M: https://huggingface.co/models?other=base_model:adapter:ThalisAI/solstice-62m-pixel-art
