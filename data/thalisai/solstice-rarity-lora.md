# ThalisAI/solstice-rarity-lora

## Resumen

Solstice Rarity LoRA es un adaptador de bajo rango (rank 16, 2,5 millones de parametros en fp32) desarrollado por ThalisAI que se aplica sobre el modelo de generacion de imagenes pixel art Solstice 62M (release d62-1211). Su funcion es anadir un efecto de contorno luminoso (glow) a los sprites generados, con cuatro niveles de rareza diferenciados por color: blanco-gris para `common rarity glow`, azul para `rare rarity glow`, morado para `epic rarity glow` y naranja-dorado para `legendary rarity glow`. El sprite subyacente no se modifica: solo se anade el halo exterior.

El adaptador resuelve un problema muy concreto en pipelines de generacion de assets para videojuegos: incorporar variantes visuales de rareza sobre un mismo sprite sin reentrenar el modelo base ni editar las imagenes a mano. Al ser un LoRA de 2,5 M de parametros en formato safetensors, se carga sobre el modelo base en ComfyUI mediante el nodo LoRA de Pixel Art Nodes, o por linea de comandos con `generate.py`, y puede convivir cargado con prompts sin trigger, ya que los prompts sin nivel de rareza apenas se ven afectados.

La relevancia actual es limitada pero clara para el nicho de pixel art procedural: el modelo base tiene solo 62 M de parametros y puede ejecutarse en 1,0-1,4 GB de VRAM usando el text encoder opcional Solstice Prism 60M, lo que permite generar sprites con variantes de rareza en hardware de consumo. La licencia Apache 2.0 facilita su integracion comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelo base de difusion text-to-image Solstice 62M |
| Parametros totales | 2,5 M (adaptador); modelo base: 62 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo text-to-image, no aplica ventana de contexto de texto) |
| Tipos de cuantizacion | No disponible; el adaptador se distribuye en fp32 |
| Idiomas soportados | No disponible (prompts en ingles segun los ejemplos de la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`rarity.safetensors`, rank 16, fp32) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 aplicado sobre todas las capas lineales de atencion y MLP del modelo base, ademas de las capas de pixel. El modelo base Solstice 62M es un generador text-to-image de pixel art de 62 M de parametros con un text encoder por defecto gated y un text encoder opcional (Solstice Prism 60M, basado en T5Gemma 2B) que permite ejecutar la inferencia en 1,0-1,4 GB de GPU. El LoRA esta ajustado exclusivamente a los pesos de la release d62-1211.

El entrenamiento se realizo sobre 225 sujetos generados por el propio modelo base a partir de captions planas. Cada sprite se copio cuatro veces con un glow de dos pixeles fuera del contorno, una copia por color de tier, totalizando 900 sprites. Los sprites demasiado grandes para dejar espacio al glow se excluyeron. Cada copia se etiqueto con su tier y la caption original, sin trigger unico. Se reservaron 90 sprites para validacion y ninguno de los 16 sujetos mostrados en las imagenes de ejemplo pertenece al conjunto de entrenamiento. La receta emplea AdamW con learning rate 2e-4, batch 16, 3.000 pasos y mirroring activado; la mitad de cada batch corresponde al conjunto prior (los 225 sprites planos sin trigger) para preservar el comportamiento del modelo base en prompts sin tier. La perdida de validacion bajo de 0,1980 en el modelo base a 0,0967 en el paso 3.000 y seguia descendiendo.

## Capacidades

- Generacion text-to-image de sprites en pixel art a 32 px (el prefijo `pixel art, 32px, ` lo anade `generate.py` automaticamente).
- Aplicacion de cuatro efectos de glow de rareza diferenciados por color mediante trigger en el prompt: `common rarity glow` (blanco-gris), `rare rarity glow` (azul), `epic rarity glow` (morado) y `legendary rarity glow` (naranja-dorado).
- Preservacion del sprite subyacente: colores, sombreado y contorno oscuro del modelo base se mantienen; la pose puede variar ligeramente con la misma semilla.
- El glow sigue el contorno del sprite, incluidos huecos entre piernas y alrededor de objetos sostenidos.
- Compatibilidad con prompts sin tier: el LoRA puede permanecer cargado sin afectar sustancialmente a sprites sin trigger.
- Compatibilidad con los modelos Turbo de Solstice 62M, donde el efecto puede ser mas intenso y requiere reducir la fuerza.
- No dispone de tool calling, soporte de agentes, razonamiento multi-paso ni capacidades multilingues documentadas (es un adaptador de estilo para difusion).

## Casos de uso

- Generacion de assets con variantes de rareza para videojuegos: un mismo sprite (espada, teapot, seta) puede producirse en cuatro niveles de rareza cambiando solo el trigger del prompt, lo que permite poblar tablas de loot sin edicion manual de imagenes.
- Pipelines de contenido para juegos indie en ComfyUI: el LoRA se carga con el nodo LoRA de Pixel Art Nodes y se encadena con el modelo base para generar lotes de sprites con glow consistente a 32 px.
- Prototipado rapido de UI de inventario: generar iconos con halo de rareza para maquetas de interfaz antes de producir el arte final.
- Generacion por lotes en hardware de consumo: con el text encoder Prism 60M la inferencia cabe en 1,0-1,4 GB de VRAM, lo que permite ejecutar el pipeline en GPUs consumer para producir cientos de sprites.
- Automatizacion de variantes cromaticas de un catalogo: a partir de captions planas, anadir el tier deseado sin regenerar el sprite desde cero, manteniendo coherencia estilistica entre rarezas.
- Integracion en herramientas de diseno de niveles: generar sprites con glow para distinguir objetos interactivos o coleccionables en escenas de pixel art.
- Experimentacion con LoRAs de estilo sobre modelos pequenos: el adaptador sirve como referencia de receta (rank 16, 3.000 pasos, conjunto prior) para entrenar otros efectos de estilo sobre Solstice 62M.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta perdida de validacion: 0,1980 para el modelo base y 0,0967 en el paso 3.000 del entrenamiento del LoRA, con tendencia descendente. No hay datos de FID, CLIP score ni metricas comparativas con otros adaptadores.

## Requisitos de hardware

- VRAM estimada para inferencia: 1,0-1,4 GB de GPU usando el text encoder opcional Solstice Prism 60M (`--text-encoder prism-60m`); con el text encoder por defecto (gated) el requisito es mayor pero no se especifica en la informacion disponible.
- GPU recomendadas: no se especifican modelos concretos; por el rango de VRAM, cabe en GPUs consumer de gama media y baja.
- Cabe en consumer GPU: si, segun el rango de 1,0-1,4 GB indicado por el autor.
- Opciones de despliegue: `generate.py` del repositorio de Solstice 62M con `--lora` y `--lora-strength`; ComfyUI mediante el nodo LoRA de Pixel Art Nodes; no se documentan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de difusion de este tipo).
- Latencia y throughput estimados: no disponibles.
- Parametros de muestreo recomendados para las imagenes de ejemplo: 30 pasos Heun, guidance 4.0, seeds 42 y 43.
- Fuerza del LoRA recomendada: 0,75 a 1,0; a 0,5 el glow es mas fino y un tier puede adoptar el color de otro.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (LoRAs de estilo para pixel art sobre modelos de difusion de ~62 M de parametros). El unico punto de referencia es el propio modelo base Solstice 62M sin el adaptador, que no aplica glow.

## Limitaciones y advertencias

- El LoRA solo encaja con los pesos de la release d62-1211 de Solstice 62M; no es compatible con otras versiones.
- En los modelos Turbo el efecto puede ser mas fuerte de lo esperado y requiere bajar la fuerza.
- A fuerza 0,5 el glow es mas fino y un tier puede recoger el color de otro; se recomienda 0,75-1,0.
- Solo se ha probado un tier por prompt; la combinacion de tiers no fue testeada.
- Los sujetos que llenan el encuadre tienen menos espacio para el glow, que puede quedar recortado.
- La pose del sprite puede variar ligeramente con la misma semilla respecto al modelo base.
- No hay datos de sesgos, tasas de alucinacion ni evaluaciones de calidad fuera de las hojas de muestra con seeds 42 y 43.
- El text encoder por defecto esta gated; para evitar la descarga gated hay que usar el text encoder opcional Prism 60M.
- Licencia Apache 2.0: permite uso comercial, pero el adaptador depende del modelo base y de su text encoder, cuyas condiciones deben verificarse por separado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el tamano del repo figura como 0.0 GB, lo que sugiere que los pesos pueden no estar subidos o que la metadata no esta actualizada; conviene verificar la disponibilidad real de `rarity.safetensors` antes de integrarlo en produccion.

## Enlaces

- Hugging Face del LoRA: https://huggingface.co/ThalisAI/solstice-rarity-lora
- Modelo base Solstice 62M: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Text encoder opcional Solstice Prism 60M: https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- Repositorio del autor: https://github.com/thalismind
- Nodos ComfyUI para pixel art: https://github.com/thalismind/comfyui-pixel-art-nodes
- Listado de LoRAs para Solstice 62M: https://huggingface.co/models?other=base_model:adapter:ThalisAI/solstice-62m-pixel-art
