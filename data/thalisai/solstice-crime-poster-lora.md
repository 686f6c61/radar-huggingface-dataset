# ThalisAI/solstice-crime-poster-lora

## Resumen

Solstice Crime Poster LoRA es un adaptador de estilo (LoRA) de bajo rango desarrollado por ThalisAI para el modelo de generacion de imagenes pixel art Solstice 62M. Su funcion es anadir un acabado de poster de videojuego de accion a los sprites generados: un gran disco de sol naranja detras del sujeto, iluminacion de contorno en morado y naranja, colores saturados y contornos mas gruesos. Se activa anteponiendo la frase "crime poster" a cualquier caption.

El adaptador tiene rango 16, 2,5 millones de parametros y se distribuye en formato safetensors (fp32 y bf16). No es un modelo autonomo: requiere cargar los pesos base de Solstice 62M (release d62-1211) y aplicar el LoRA con una fuerza recomendada entre 0,75 y 1,0. El efecto es puramente estilistico y no anade capacidades nuevas de generacion.

Es relevante porque muestra un flujo de trabajo de personalizacion ligera sobre un modelo pequeno (62M de parametros), con inferencia que cabe en 1,0-1,4 GB de VRAM usando el text encoder alternativo Solstice Prism 60M, lo que lo hace viable en GPU de consumo y en pipelines de generacion de sprites para videojuegos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelo base de difusion text-to-image Solstice 62M; rango 16 en capas lineales de atencion, MLP y capas de pixel |
| Parametros totales | 2,5 millones (adaptador LoRA); modelo base 62 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo text-to-image, no aplica ventana de contexto textual) |
| Tipos de cuantizacion | no disponible (pesos fp32 y bf16 en safetensors) |
| Idiomas soportados | no disponible (prompts en ingles en los ejemplos de la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (fp32 y bf16) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 aplicado a todas las capas lineales de atencion y MLP del modelo base, ademas de las capas de pixel. Se entreno con AdamW a tasa de aprendizaje 2e-4, batch de 16, durante 1.500 pasos con espejado (mirroring) activado. Cada batch mezclaba al 50% con el conjunto "prior": los 220 sprites planos generados por el modelo base sin el trigger, para reducir el desplazamiento del modelo original.

Los datos de entrenamiento consisten en 220 sprites generados con Krea 2 combinando el LoRA de pixel art propio, un LoRA de estilo de terceros de Krea 2 y palabras de poster en el prompt (contornos gruesos, cel shading, iluminacion de atardecer). Se generaron 267 sprites y se descartaron 47 por tener la rejilla de pixeles sucia. Los sprites se entrenaron con la caption plana del sujeto y el trigger delante. Se reservaron 22 sprites para validacion; la loss de validacion bajo de 0,2208 (modelo base) a 0,1754 en el paso 750 y 0,1737 en el paso 1.500. Se eligio el checkpoint de 750 pasos por criterio visual: mantiene mejor las formas y altera menos el modelo base.

## Capacidades

- Generacion de sprites pixel art con estetica de poster de juego de accion cuando se antepone "crime poster" al prompt.
- Aplicacion de iluminacion de contorno morada y naranja, colores mas saturados y contornos mas gruesos.
- Generacion de un disco de sol naranja detras del sujeto en aproximadamente la mitad de los casos; en el resto mantiene fondo transparente solo con la iluminacion.
- Conservacion de los colores reconocibles del sujeto (una manzana roja sigue siendo roja, un pez azul sigue siendo azul).
- Control de intensidad del estilo mediante el parametro de fuerza del LoRA (rango recomendado 0,75-1,0; a 0,5 el efecto es minimo).
- Compatibilidad con los modelos Turbo de Solstice (donde el efecto puede ser mas fuerte y conviene bajar la fuerza).
- No dibuja texto ni logotipos.
- Prompts sin el trigger se mantienen cercanos al modelo base.
- Sin soporte de tool calling, agentes, vision ni capacidades multilingues documentadas.

## Casos de uso

- Generacion de sprites para portadas de juego retro: el LoRA produce directamente arte de portada con composicion de poster (sujeto centrado con disco solar detras) sin trabajo de postproduccion.
- Creacion de iconos y avatares tematicos: personajes pixel art con iluminacion dramatica para perfiles, tiendas o menus de juego.
- Produccion de assets en lote para videojuegos indie: al ser un adaptador de 2,5M de parametros sobre un modelo de 62M, la generacion es ligera y cabe en GPU de consumo, lo que permite generar cientos de variantes en un pipeline local.
- Prototipado rapido de direccion artistica: comparar el mismo sprite con y sin trigger para decidir si el estilo de poster encaja en el proyecto antes de invertir en arte manual.
- Ilustraciones de objetos y armas para inventarios: los ejemplos de la model card (espada, caballero, gato, pez) muestran que los objetos mantienen su forma y color con la iluminacion de poster aplicada.
- Integracion en flujos ComfyUI: mediante el nodo LoRA de Pixel Art Nodes, se puede encadenar con otros nodos de postprocesado para pipelines de generacion automatizada de sprites.
- Generacion de fondos opacos para sprites: en los casos donde se dibuja el disco solar, el resultado es una imagen opaca con fondo de poster, util para escenas sin transparencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta metricas de entrenamiento: la loss de validacion en sprites reservados pasa de 0,2208 (modelo base) a 0,1754 (paso 750) y 0,1737 (paso 1.500).

## Requisitos de hardware

- VRAM estimada: 1,0 a 1,4 GB de GPU usando el text encoder alternativo Solstice Prism 60M. El text encoder por defecto esta restringido (gated) y no se indica su requisito de VRAM.
- GPU recomendadas: no se especifican modelos concretos; por el consumo de VRAM cabe en cualquier GPU de consumo moderna (serie RTX 30/40, e incluso GPUs de 4 GB).
- Cabe en GPU de consumo: si, con el text encoder Prism 60M.
- Opciones de despliegue: script `generate.py` del repositorio Solstice 62M con los flags `--lora`, `--lora-strength` y `--text-encoder prism-60m`; nodo LoRA de Pixel Art Nodes para ComfyUI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No hay datos de rendimiento ni de otros LoRA comparables en la informacion disponible. A nivel estructural, la comparacion con el propio modelo base y con otros LoRA de Solstice 62M es la siguiente:

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Solstice Crime Poster LoRA | LoRA de estilo sobre Solstice 62M | 2,5 M (adaptador) | no aplica | Apache 2.0 | Hugging Face |
| Solstice 62M (base) | Modelo text-to-image | 62 M | no aplica | no disponible en esta ficha | Hugging Face |
| Otros LoRA de Solstice 62M | LoRA de estilo | no disponible | no aplica | no disponible | Hugging Face |
| Krea 2 | Modelo text-to-image usado para generar datos | no disponible | no aplica | no disponible | no disponible |

## Limitaciones y advertencias

- El LoRA solo encaja con los pesos de la release d62-1211 de Solstice 62M; no funciona con otras versiones.
- El disco de sol aparece en aproximadamente la mitad de los sujetos; en el resto la imagen mantiene fondo transparente y solo recibe iluminacion morada y naranja, por lo que el resultado no es determinista en composicion.
- Los posters son opacos donde se dibuja el disco: esos sprites dejan de ser recortables (sin transparencia).
- El sombreado morado se cuela en sujetos claros (calavera, tetera, tronco de arbol), lo que puede alterar el color percibido.
- Las figuras pequenas (arquero, mago) se vuelven mas recargadas por la iluminacion de contorno adicional.
- El LoRA no dibuja texto ni logotipos.
- En los modelos Turbo de Solstice el efecto puede sobrepasarse; hay que reducir la fuerza.
- No hay datos sobre sesgos del modelo base ni sobre riesgo de alucinacion especifico del adaptador.
- El text encoder por defecto esta restringido (gated); es necesario usar Solstice Prism 60M o solicitar acceso.
- No se documentan idiomas soportados ni rendimiento fuera de prompts en ingles.

## Enlaces

- Hugging Face del LoRA: https://huggingface.co/ThalisAI/solstice-crime-poster-lora
- Modelo base Solstice 62M: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Text encoder alternativo Solstice Prism 60M: https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- LoRA Atlas: https://thalismind.github.io/solstice-lora-atlas/#lora=crime-poster
- Embedding Atlas: https://thalismind.github.io/solstice-embedding-atlas/
- Nodos ComfyUI Pixel Art Nodes: https://github.com/thalismind/comfyui-pixel-art-nodes
- Perfil del autor en GitHub: https://github.com/thalismind
- Licencia Apache 2.0: https://huggingface.co/ThalisAI/solstice-crime-poster-lora/blob/main/LICENSE
