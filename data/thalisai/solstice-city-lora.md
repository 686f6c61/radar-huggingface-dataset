# ThalisAI/solstice-city-lora

## Resumen

Solstice City Background LoRA es un adaptador de estilo (LoRA) de rango 16 para el modelo de generacion de imagenes pixel art Solstice 62M, desarrollado por ThalisAI (thalismind). Su funcion es anadir fondos de ciudad a los sprites generados por el modelo base: con el disparador `city background` y una etiqueta de epoca en el prompt, el sujeto aparece delante de un skyline, una calle lluviosa, una plaza de mercado, un puerto o unos tejados que ocupan el tile completo de 32x32 pixeles.

El adaptador pesa 2,5 millones de parametros en fp32 (con una variante bf16 de la mitad de tamano) y se distribuye en formato safetensors, compatible con el script `generate.py` del modelo base y con el nodo LoRA de Pixel Art Nodes para ComfyUI. Es relevante porque demuestra un flujo de trabajo de bajo coste computacional (1,0 a 1,4 GB de VRAM con el text encoder Prism 60M) para generar fondos tematicos coherentes por epoca historica dentro de un pipeline de pixel art de 62M de parametros.

La version es d62-1211 (17 de diciembre de 2026), entrenada sobre el release d62-1211 Regular de Solstice 62M, y se publica bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelo de difusion text-to-image Solstice 62M |
| Parametros totales | 2,5M (adaptador); rank 16 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagenes; no aplica ventana de contexto textual) |
| Tipos de cuantizacion | fp32 (archivo principal) y bf16 (variante `city-background.bf16.safetensors`) |
| Idiomas soportados | no disponible (prompts en ingles segun los ejemplos de la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 acoplado a los pesos del modelo base Solstice 62M (release d62-1211, variante Regular). El archivo principal `city-background.safetensors` almacena 2,5M de parametros en fp32 con el mismo formato que los LoRAs propios del release; existe una version bf16 equivalente. El LoRA solo es compatible con los pesos d62-1211 y tambien funciona sobre las variantes Turbo, donde el efecto puede ser mas fuerte y conviene reducir la fuerza.

Los datos de entrenamiento proceden de los propios sprites del modelo base, redibujados por un modelo de imagenes: sprites simples generados a partir de captions simples, ampliados y redibujados con Krea 2 usando un LoRA de pixel art del propio autor. La model card menciona un checkpoint intermedio de 750 pasos y el guardado final de 1.500 pasos. No se detallan en la informacion disponible el numero total de tokens, la composicion exacta del dataset ni si se aplico RLHF o DPO.

## Capacidades

- Generacion text-to-image de fondos de ciudad en pixel art de 32x32 pixeles integrados en el tile del sprite.
- Control de epoca historica mediante etiquetas: ancient classical era, medieval 13th century, renaissance 16th century, 18th century, victorian 19th century, 1920s, 1950s, modern 21st century y futuristic.
- Control de escena mediante etiquetas: city skyline in daylight / at dusk / at night, rainy street, market square, harbour, rooftops y neon downtown at night (desde 1920).
- Ajuste de intensidad del efecto con `--lora-strength` (0,75 a 1,0 para escena completa; 0,5 para unos pocos edificios; 1,25 reduce el sujeto y densifica el fondo).
- Mantenimiento del sujeto centrado con sus propios colores.
- Compatibilidad con ComfyUI mediante el nodo LoRA de Pixel Art Nodes.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues verificadas.

## Casos de uso

- Generacion de fondos para videojuegos pixel art: con `city background, <epoca>, <escena>, <caption>` y fuerza 0,75-1,0 se obtiene un tile opaco de 32x32 con skyline o calle que sirve como escena de fondo para un sprite concreto, sin necesidad de componer capas manualmente.
- Creacion de tarjetas de escena o iconos con fondo: al no haber fondo transparente a fuerza 0,75 o superior, el resultado funciona directamente como scene card o icono relleno, util para menus, inventarios o fichas de personaje.
- Ambientacion por epoca historica en prototipos: las etiquetas de era permiten generar variantes de una misma escena (templos de arenisca, ladrillo victoriano, torres de vidrio azul) para prototipar niveles o narrativas sin arte adicional.
- Generacion de assets para juegos retro en pipelines automatizados: el LoRA se integra en `generate.py` o en ComfyUI, de modo que un script puede producir lotes de sprites con fondo de ciudad usando semillas fijas y captions parametrizadas.
- Exploracion de prompts y embeddings: los atlases de LoRA y de embeddings del autor permiten inspeccionar el efecto del adaptador y comparar prompts antes de integrarlos en produccion.
- Educacion y demostracion de tecnicas LoRA: el caso es un ejemplo reproducible de adaptador de bajo rango (2,5M de parametros) sobre un modelo de 62M, util para ensenar fine-tuning eficiente en pixel art.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 1,0 a 1,4 GB de GPU usando el text encoder Prism 60M (`--text-encoder prism-60m`); el text encoder por defecto es gated y no se detalla su consumo.
- GPU recomendadas: no disponible de forma explicita; por el rango de VRAM, cabe en GPUs consumer de gama media y baja.
- Cabe en GPU consumer: si, segun el rango de 1,0 a 1,4 GB indicado para el flujo con Prism 60M.
- Opciones de despliegue: `generate.py` del modelo base, ComfyUI con Pixel Art Nodes; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de difusion de imagenes).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (LoRA de fondos de ciudad para pixel art de 62M).

## Limitaciones y advertencias

- El LoRA solo es compatible con los pesos d62-1211 de Solstice 62M; no funciona con otras versiones.
- A fuerza 0,75 o superior no hay fondo transparente: el tile es completamente opaco, por lo que no sirve como sprite recortado.
- De noche las distintas epocas se parecen mucho (bloques oscuros con ventanas iluminadas); el control por era es claro sobre todo en skyline diurno.
- Sin etiqueta de era, el fondo es un skyline moderno azul y concurrido.
- A fuerza 1,25 el sujeto se reduce y los edificios se densifican.
- Sin el disparador `city background`, el resultado se mantiene cercano al modelo base.
- Las notas de comportamiento se basan en las semillas 42 y 43; no hay evaluacion sistematica publicada.
- Riesgo de sesgos y de alucinacion: no disponible en la informacion proporcionada.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base y del text encoder gated por defecto.

## Enlaces

- Hugging Face: https://huggingface.co/ThalisAI/solstice-city-lora
- Modelo base: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Text encoder Prism 60M: https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- LoRA Atlas: https://thalismind.github.io/solstice-lora-atlas/#lora=city
- Embedding Atlas: https://thalismind.github.io/solstice-embedding-atlas/
- ComfyUI Pixel Art Nodes: https://github.com/thalismind/comfyui-pixel-art-nodes
- Perfil del autor: https://github.com/thalismind
- Todos los LoRAs para Solstice 62M: https://huggingface.co/models?other=base_model:adapter:ThalisAI/solstice-62m-pixel-art
