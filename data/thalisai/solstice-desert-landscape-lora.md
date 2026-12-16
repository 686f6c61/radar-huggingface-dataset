# ThalisAI/solstice-desert-landscape-lora

## Resumen

Solstice Desert Landscape LoRA es un adaptador de bajo rango (LoRA) de tipo estilo para el modelo de generacion de imagenes pixel art Solstice 62M, desarrollado por ThalisAI (thalismind). Su funcion es anadir un fondo de escena desertica completa (dunas de arena, cactus saguaro, mesetas rojas u oasis de palmeras bajo cielos azules o de atardecer) detras del sujeto descrito en el prompt, manteniendo el sujeto centrado con su forma y colores originales.

El adaptador tiene rango 16, 2,5 millones de parametros en fp32 (con version bf16 de la mitad de tamano) y se aplica sobre los pesos de la release d62-1211 de Solstice 62M, un modelo de difusion de 62 millones de parametros que genera tiles opacos de 32x32 pixeles. La activacion se controla mediante el prefijo textual "desert landscape" en el prompt, con una fuerza recomendada de 0,75 a 1,0.

Es relevante porque demuestra un flujo de entrenamiento sintetico completo: los datos se generaron redibujando los sprites del propio modelo base con un modelo de imagen superior (Krea 2 con LoRA pixel-art) y se destila la escena de vuelta al tile de 32x32. La licencia Apache 2.0 permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelo de difusion text-to-image Solstice 62M |
| Parametros totales | 2,5 millones (adaptador); modelo base: 62 millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de imagen; no hay ventana de contexto textual) |
| Tipos de cuantizacion | No disponible; pesos en fp32 y bf16 |
| Idiomas soportados | No disponibles (prompts en ingles segun los ejemplos de la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (fp32 y bf16) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 aplicado a todas las capas lineales de atencion y MLP del modelo base, ademas de las capas de pixeles. Se entreno con AdamW a tasa 2e-4, batch 16, durante 1.500 pasos, con mirroring activado. La mitad de cada batch corresponde al conjunto prior: los sprites planos sin el trigger, para preservar el comportamiento del modelo base cuando no se usa la palabra clave.

Los datos de entrenamiento se construyeron a partir de los propios sprites del modelo base, redibujados por Krea 2 con un LoRA pixel-art propio mediante image-to-image a fuerza 0,9. Cada sprite se prompteo como su caption original situado frente a un paisaje desertico (dunas, cactus saguaro, mesetas rojas u oasis) bajo distintos cielos (azul, atardecer naranja, manana palida), y luego se releyo como tile de 32x32. El LoRA se entreno sobre el sprite redibujado con el caption plano y el trigger delante. Un 10% de los pares se reservo para validacion. El checkpoint de 750 pasos dejaba franjas magenta en el borde superior a fuerza 0,75 y solo llenaba el tile a 1,0; el de 1.500 pasos llena desde 0,75 sin franjas y se eligio por inspeccion visual. Sobre sprites held-out sin trigger, la perdida es un 3,5% superior a la del modelo base.

## Capacidades

- Generacion text-to-image de tiles pixel art de 32x32 pixeles con fondo de escena desertica.
- Activacion por trigger textual: el prefijo "desert landscape" delante del caption original.
- Control de intensidad mediante fuerza del LoRA (0,75 a 1,0 para escena completa; por debajo, el efecto se reduce).
- Variacion de fondo segun el sujeto: dunas, cactus saguaro, mesetas rojas u oasis de palmeras, con cielos azules, de amanecer o de atardecer.
- Preservacion del sujeto: el sprite mantiene su tamano, forma y colores originales, centrado sobre la escena.
- Compatibilidad con los modelos Regular y Turbo de Solstice 62M (en Turbo el efecto puede ser mas fuerte y conviene bajar la fuerza).
- Integracion con ComfyUI mediante el nodo LoRA de Pixel Art Nodes.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues (es un modelo de imagen).

## Casos de uso

- Generacion de fondos para videojuegos pixel art: el LoRA convierte cualquier sprite de personaje u objeto en una tarjeta de escena con fondo desertico completo de 32x32, util para tiles de mapa, iconos de inventario o pantallas de carga.
- Creacion de assets para prototipado rapido: con 30 pasos Heun y guidance 4,0 se generan sprites ambientados en un desierto en segundos, lo que permite iterar sobre variaciones de cielo y terreno sin entrenar un modelo nuevo.
- Ilustracion de escenas para narrativa o RPG: al mantener el sujeto centrado con su forma original, el LoRA sirve para ambientar personajes concretos (un anciano con baston, un gato naranja) en un escenario desertico coherente.
- Generacion de iconos y avatares con fondo opaco: a fuerza 0,75 o superior el tile es completamente opaco, adecuado para iconos de interfaz o avatares que requieren fondo lleno en lugar de recorte transparente.
- Demostracion de destilacion sintetica: el flujo de entrenamiento (redibujar con un modelo mayor y destilar al tile 32x32) es replicable para otros estilos y sirve como caso de estudio de generacion de datos sinteticos para modelos pequenos.
- Despliegue en entornos con recursos limitados: con el text encoder alternativo Prism 60M el pipeline completo cabe en 1,0 a 1,4 GB de VRAM, lo que permite generar assets en GPUs consumer o en portatiles.
- Integracion en pipelines ComfyUI: el nodo LoRA de Pixel Art Nodes permite encadenar el adaptador con otros LoRAs de Solstice 62M en flujos de generacion por lotes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta una metrica interna: sobre sprites held-out sin trigger, la perdida del LoRA es un 3,5% superior a la del modelo base. Las muestras de la model card se generaron con 30 pasos Heun, guidance 4,0 y seeds 42 y 43.

## Requisitos de hardware

- VRAM estimada: 1,0 a 1,4 GB de GPU con el text encoder Prism 60M; el text encoder por defecto es gated y requiere descarga adicional.
- GPU recomendadas: cualquier GPU consumer con al menos 2 GB de VRAM es suficiente dado el tamano del modelo base (62M) y del adaptador (2,5M).
- Cabe en GPU consumer: si, incluidas GPUs de gama baja y portatiles.
- Opciones de despliegue: script `generate.py` del repositorio de Solstice 62M; ComfyUI mediante Pixel Art Nodes; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de difusion de este tipo).
- Latencia y throughput: no disponibles; la model card indica 30 pasos Heun por imagen pero no reporta tiempos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Solstice Desert Landscape LoRA | 2,5M (adaptador) + 62M (base) | No aplica (imagen) | Sin benchmarks publicados; perdida +3,5% en held-out sin trigger | Apache 2.0 | Hugging Face, 0 descargas, 0 likes |
| Otros LoRAs de Solstice 62M | No disponible | No aplica | No disponible | Apache 2.0 (segun el autor) | Listados en Hugging Face bajo el filtro base_model:adapter:ThalisAI/solstice-62m-pixel-art |
| Krea 2 con LoRA pixel-art de ThalisAI | No disponible | No aplica | No disponible | No disponible | Hugging Face (ThalisAI/Krea-2-Pixel-Art-LoRAs) |

No se dispone de datos suficientes para comparar con alternativas de otras familias (por ejemplo, LoRAs para Stable Diffusion o modelos pixel-art de mayor tamano), ya que la informacion proporcionada solo cubre el ecosistema Solstice.

## Limitaciones y advertencias

- Sujetos pequenos o finos (una brizna de hierba, una ramita) pueden fundirse con la vegetacion desertica del fondo.
- A fuerza 0,75 o superior el tile es completamente opaco: no hay fondo transparente, por lo que no sirve como sprite recortable.
- El LoRA solo encaja con los pesos de la release d62-1211 del modelo base; no es compatible con otras versiones.
- En los modelos Turbo el efecto puede ser mas intenso y sobrepasar la escena; se recomienda reducir la fuerza.
- Sin el trigger "desert landscape" el comportamiento se acerca al modelo base, pero la perdida en held-out sin trigger es un 3,5% superior, lo que indica una ligera degradacion de la fidelidad al caption plano.
- El text encoder por defecto es gated; el uso sin descarga requiere el text encoder alternativo Prism 60M.
- Riesgo de alucinacion: no aplica en el sentido de LLM, pero el modelo puede inventar detalles del fondo no presentes en el prompt (tipo de cielo, vegetacion) segun la seed.
- Sesgos conocidos: no disponibles; la model card no documenta sesgos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion y aviso de cambios.
- Caveat de produccion: el modelo tiene 0 descargas y 0 likes en el momento de la consulta, y la fecha de creacion (2026-12-16) es posterior a la fecha de la consulta, lo que sugiere un lanzamiento muy reciente o no verificado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/ThalisAI/solstice-desert-landscape-lora
- Modelo base Solstice 62M: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Text encoder alternativo Solstice Prism 60M: https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- LoRAs pixel-art para Krea 2: https://huggingface.co/ThalisAI/Krea-2-Pixel-Art-LoRAs
- Repositorio del autor: https://github.com/thalismind
- Nodos ComfyUI: https://github.com/thalismind/comfyui-pixel-art-nodes
- Listado de LoRAs para Solstice 62M: https://huggingface.co/models?other=base_model:adapter:ThalisAI/solstice-62m-pixel-art
