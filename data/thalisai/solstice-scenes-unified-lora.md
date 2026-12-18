# ThalisAI/solstice-scenes-unified-lora

## Resumen

Solstice Scenes Unified LoRA es un adaptador LoRA experimental para el modelo de generacion de imagenes Solstice 62M, desarrollado por ThalisAI (thalismind). Su funcion es unificar en un unico archivo quince LoRAs de fondos y estilos previamente entrenados por separado, de modo que un unico trigger al inicio del prompt situe al sujeto en un escenario concreto: ocho paisajes, seis estilos de cartel y un marco cuadrado tipo slot de inventario, todos renderizados en pixel art de 32x32.

El adaptador resuelve un problema practico de gestion de estilos: en lugar de cargar y descargar LoRAs individuales segun el fondo deseado, un solo archivo cubre quince escenas. Ademas, generaliza parcialmente a descripciones de escena no vistas durante el entrenamiento, como `beach at sunset`, `cave interior` o `wheat field`. Es relevante para flujos de generacion de sprites y assets de videojuego en pixel art, donde se necesita variar el fondo manteniendo el sujeto centrado y coherente.

El archivo tiene rango 16 y 2,5 millones de parametros en fp32 (con variante bf16 de la mitad de tamano), se distribuye en formato safetensors y solo es compatible con los pesos de la release d62-1211 del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre el modelo base Solstice 62M; rango 16 |
| Parametros totales | 2,5 millones (LoRA); 62 millones en el modelo base |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica a un adaptador de difusion text-to-image) |
| Tipos de cuantizacion | no disponible; pesos en fp32 y bf16 |
| Idiomas soportados | no disponibles (prompts en ingles segun los ejemplos de la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`scenes-unified.safetensors` en fp32 y `scenes-unified.bf16.safetensors` en bf16) |

## Arquitectura y entrenamiento

Se trata de un adaptador LoRA de rango 16 que se aplica sobre el modelo base Solstice 62M (release d62-1211, variante Regular). El LoRA unifica quince adaptadores individuales entrenados previamente: ocho paisajes (`snowy landscape`, `desert landscape`, `coral reef`, `night sky landscape`, `autumn forest`, `jungle`, `city background`, `outer space`), seis estilos de cartel (`art deco poster`, `constructivist poster`, `national park poster`, `psychedelic poster`, `retro space poster`, `woodblock print`) y un marco cuadrado (`square frame`).

La model card no detalla el dataset de entrenamiento, el numero de pasos ni la composicion de las imagenes usadas, por lo que esos datos no estan disponibles. Si se indica que el adaptador encaja solo con los pesos d62-1211 del modelo base y que funciona tambien sobre las variantes Turbo, donde el efecto puede ser mas intenso y conviene reducir la fuerza. El modelo base usa un codificador de texto por defecto con acceso restringido; existe la alternativa Solstice Prism 60M (`prism-60m`) para evitar esa descarga y ejecutar en 1,0 a 1,4 GB de memoria GPU.

## Capacidades

- Generacion text-to-image en pixel art de 32x32 tiles mediante un trigger al inicio del prompt.
- Quince triggers de escena: ocho paisajes, seis estilos de cartel y un marco cuadrado.
- Generalizacion parcial a escenas no entrenadas explicitamente (`beach at sunset`, `cave interior`, `wheat field`).
- Mantiene el sujeto centrado con su forma y colores originales del modelo base al mismo seed.
- Prompts sin trigger se comportan como el modelo base, permitiendo dejar el LoRA cargado para otros sprites.
- Compatible con ComfyUI mediante el nodo LoRA de Pixel Art Nodes.
- No dispone de tool calling, agentes, razonamiento multi-paso ni capacidades multilingues documentadas.

## Casos de uso

- Generacion de fondos para sprites de videojuego: insertar un trigger como `snowy landscape` o `jungle` al inicio del prompt produce un fondo completo de 32x32 con el sujeto centrado, adecuado para tiles de escenario en juegos 2D.
- Creacion de assets para inventarios: el trigger `square frame` genera un tile oscuro con marco claro tipo slot de inventario, util para iconos de objetos en interfaces de juego.
- Diseno de carteles retro en pixel art: los triggers de estilo (`art deco poster`, `constructivist poster`, `retro space poster`, `woodblock print`) permiten generar composiciones planas de colores limitados para posters o pantallas de titulo.
- Prototipado rapido de escenas para juegos indie: con un unico LoRA cargado se pueden explorar quince fondos distintos variando solo el trigger, sin cambiar de archivo ni reiniciar el pipeline.
- Generacion de fondos tematicos para redes o merchandising: los estilos de cartel producen imagenes con paletas planas y motivos reconocibles (cohetes, planetas, olas, montanas) aptas para impresion o banners.
- Integracion en ComfyUI para artistas tecnicos: cargar el LoRA con Pixel Art Nodes y anteponer el trigger en el prompt permite construir grafos reutilizables para lotes de sprites con fondos variados.
- Exploracion de prompts en entornos con poca VRAM: combinado con el codificador Solstice Prism 60M, el pipeline completo cabe en 1,0 a 1,4 GB de GPU, lo que permite iterar en tarjetas consumer modestas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 1,0 a 1,4 GB de GPU usando el codificador de texto Solstice Prism 60M (`--text-encoder prism-60m`); con el codificador por defecto (con acceso restringido) el consumo no esta documentado.
- GPU recomendadas: no se especifican modelos concretos; el rango de 1,0 a 1,4 GB permite ejecucion en tarjetas consumer de gama baja y media.
- Cabe en GPU consumer: si, segun el rango de memoria indicado para el pipeline con Prism 60M.
- Opciones de despliegue: script `generate.py` del modelo base con los flags `--lora` y `--lora-strength`; ComfyUI mediante el nodo LoRA de Pixel Art Nodes. No se documentan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de difusion).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Solstice Scenes Unified LoRA | LoRA sobre Solstice 62M | 2,5 M (LoRA) / 62 M (base) | no aplica | Apache 2.0 | Hugging Face, ComfyUI |
| LoRAs individuales de Solstice 62M | LoRA por escena | no disponible | no aplica | Apache 2.0 (segun el repositorio) | Hugging Face |
| Solstice 62M (base) | Modelo text-to-image | 62 M | no aplica | no disponible en la informacion | Hugging Face |

No se dispone de datos de benchmarks ni de modelos comparables de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Caracter experimental: la model card advierte de que la mayoria de triggers se aproximan a sus LoRAs individuales, pero el marco cuadrado (`square frame`) es mas debil que su LoRA propio y el fondo de ciudad (`city background`) presenta diferencias.
- Si se necesita la mejor calidad de una escena concreta, la recomendacion del autor es usar el LoRA individual correspondiente.
- No se ha probado mezclar dos triggers en un mismo prompt; se recomienda un trigger por prompt.
- El LoRA solo encaja con los pesos d62-1211 del modelo base; no es compatible con otras releases.
- Sobre las variantes Turbo del modelo base el efecto puede ser mas fuerte y requiere reducir la fuerza del LoRA.
- El codificador de texto por defecto esta sujeto a acceso restringido; sin el, hay que usar Solstice Prism 60M.
- No hay datos sobre sesgos, tasa de alucinacion ni idiomas soportados; los ejemplos de prompt estan en ingles.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y el codificador de texto tienen sus propias condiciones que deben verificarse por separado.

## Enlaces

- Hugging Face del LoRA: https://huggingface.co/ThalisAI/solstice-scenes-unified-lora
- Modelo base Solstice 62M: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Codificador Solstice Prism 60M: https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- LoRA Atlas: https://thalismind.github.io/solstice-lora-atlas/#lora=scenes-unified
- Embedding Atlas: https://thalismind.github.io/solstice-embedding-atlas/
- Repositorio del autor: https://github.com/thalismind
- Nodos ComfyUI: https://github.com/thalismind/comfyui-pixel-art-nodes
- Listado de LoRAs para Solstice 62M: https://huggingface.co/models?other=base_model:adapter:ThalisAI/solstice-62m-pixel-art
