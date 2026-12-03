# noema-art/cheeseworld-qwenimage

## Resumen

cheeseworld-qwenimage es un adaptador LoRA de tipo text-to-image desarrollado por el usuario noema-art sobre el modelo base Qwen-Image 2.1 (Comfy-Org/Qwen-Image-2.1). No se trata de un modelo completo, sino de un adaptador de bajo rango (rank 32, alpha 32) entrenado con ai-toolkit para transferir un estilo visual muy concreto, bautizado como "#CHEESEWORLD": animales antropomorfos con trajes de yakuza, queso, dinero, oro, armas y humo, con Godzilla como motivo central, colores saturados, negros aplastados y rótulos meme llamativos.

El adaptador resuelve un problema de personalizacion estilistica: permite reproducir de forma consistente una estetica de arte meme dentro del pipeline de Qwen-Image 2.1 sin reentrenar el modelo base. Aprovecha la buena capacidad de Qwen-Image para escribir texto legible en las imágenes, de modo que los rótulos meme se mantienen correctamente escritos. Se activa mediante la palabra disparadora "cheeseworld style".

El repositorio ocupa 0,2 GB y contiene unicamente los pesos del adaptador, la configuracion de entrenamiento y el dataset de referencia. Esta publicado bajo la licencia qwen-research-license heredada del modelo base, lo que condiciona su uso comercial. Por su naturaleza de LoRA, su relevancia es acotada: interesa a quien ya trabaje con Qwen-Image 2.1 y quiera un estilo meme especifico, no como modelo generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre transformer de difusion Qwen-Image 2.1 |
| Parametros totales | no disponible (adaptador LoRA; rank 32, alpha 32) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo text-to-image) |
| Tipos de cuantizacion | base entrenado en 8 bits; pesos del adaptador en bf16 |
| Idiomas soportados | no disponible |
| Licencia | qwen-research-license (licencia del modelo base) |
| Formato de pesos | no disponible (repositorio ai-toolkit, 0,2 GB) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 32 y alpha 32 aplicado sobre Qwen-Image 2.1, un modelo de difusion texto-a-imagen. El entrenamiento se realizo con ai-toolkit sobre una unica GPU de 24 GB, con el modelo base cuantizado a 8 bits. Se emplearon 2000 pasos, batch 1, optimizador AdamW8bit, learning rate 1e-4, scheduler flowmatch, precision bf16 y buckets de resolucion 512, 768 y 1024.

El dataset consta de 66 imágenes de arte meme seleccionadas manualmente, con leyendas que incluyen el contenido, el texto meme literal y la marca de agua. La configuracion completa esta en el archivo config.yaml del repositorio y el dataset en la carpeta dataset/. No se documentan innovaciones tecnicas mas alla del ajuste fino estandar de un LoRA de estilo.

## Capacidades

- Generacion de imágenes texto-a-imagen con el estilo "#CHEESEWORLD" mediante la palabra disparadora "cheeseworld style".
- Transferencia de estilo con fuerza ajustable: 1.0 funciona, 1.25 se aproxima mas al look original y 1.5 es el maximo antes de perder detalle.
- Renderizado de rotulos meme legibles: el texto se especifica en el prompt (por ejemplo, un rotulo blanco en negrita en la parte superior que lea "TRUST ME") y Qwen-Image lo escribe correctamente.
- Composicion de escenas con animales antropomorfos, trajes, joyeria, dinero y ambientaciones urbanas o nocturnas.
- El efecto de estilo se aplica con o sin la palabra disparadora, por lo que debe descargarse el adaptador para recuperar el modelo base sin modificar.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades de audio o vision de entrada.

## Casos de uso

- Generacion de arte meme para redes sociales: el adaptador produce imágenes con la estetica "#CHEESEWORLD" y rotulos legibles, adecuado para contenido viral de tono humoristico.
- Ilustracion de personajes antropomorfos: permite crear animales con trajes y accesorios (Godzilla, buho, rana, mapache) para narrativas o merchandising de estilo urbano.
- Prototipado de estilos visuales para marcas o proyectos creativos: sirve para explorar una direccion estetica concreta antes de encargar arte final.
- Generacion de portadas o cabeceras con texto integrado: la capacidad de Qwen-Image para escribir rotulos correctamente reduce la necesidad de posprocesado tipografico.
- Creacion de assets para juegos o fanzines de tono satirico: escenas con ambientacion nocturna, neones y personajes con actitud.
- Experimentacion en investigacion sobre LoRA de estilo: el repositorio incluye configuracion y dataset, util para reproducir o comparar tecnicas de ajuste fino con ai-toolkit.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador en si ocupa 0,2 GB, pero requiere cargar el modelo base Qwen-Image 2.1 completo para la inferencia.
- El entrenamiento se realizo con el base cuantizado a 8 bits en una unica GPU de 24 GB, lo que da una referencia del minimo practico para ajuste fino.
- Para inferencia, la VRAM dependera de la cuantizacion del modelo base; no se especifica en la informacion disponible.
- GPU recomendadas: no disponible de forma explicita; una GPU consumer de 24 GB (por ejemplo, RTX 4090) fue suficiente para entrenar con cuantizacion 8 bits.
- Opciones de despliegue: el repositorio usa ai-toolkit; no se documentan otras integraciones como vLLM, llama.cpp, Ollama o TGI (no aplicables a un modelo de difusion).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cheeseworld-qwenimage | LoRA de estilo sobre Qwen-Image 2.1 | no disponible (rank 32) | no aplica | qwen-research-license | Hugging Face, 15 descargas |
| Qwen-Image 2.1 (base) | Modelo de difusion texto-a-imagen | no disponible | no aplica | qwen-research-license | Hugging Face (Comfy-Org) |
| Otros LoRA de estilo sobre Qwen-Image | Adaptadores de bajo rango | no disponible | no aplica | depende del autor | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas opciones en la informacion proporcionada.

## Limitaciones y advertencias

- El dataset es arte meme y conserva el texto original de forma literal, parte del cual es ofensivo; el adaptador puede reproducir ese tono.
- Riesgo de alucinacion tipografica: aunque Qwen-Image escribe bien los rotulos, el LoRA puede deformar o inventar texto en prompts complejos.
- El estilo se filtra incluso sin la palabra disparadora; es necesario descargar el adaptador para obtener el modelo base sin modificar.
- La fuerza excesiva (1.5) degrada el detalle de la imagen.
- Licencia qwen-research-license: restricciones para uso comercial derivadas del modelo base; conviene revisar los terminos antes de produccion.
- No hay informacion sobre sesgos demograficos ni sobre el comportamiento multilingue del adaptador.
- Es un adaptador especifico de estilo, no un modelo generalista; su utilidad fuera de la estetica "#CHEESEWORLD" es limitada.

## Enlaces

- Hugging Face: https://huggingface.co/noema-art/cheeseworld-qwenimage
- Modelo base: https://huggingface.co/Comfy-Org/Qwen-Image-2.1
- Licencia: https://huggingface.co/Comfy-Org/Qwen-Image-2.1
