# ThalisAI/solstice-flatten-slider

## Resumen

Solstice Flatten Slider es un adaptador LoRA de un solo fichero para el modelo de generacion de imagenes Solstice 62M Pixel Art de ThalisAI, especializado en pixel art de 32 px. El LoRA funciona como un control deslizante (slider) bidireccional: con fuerzas positivas elimina el sombreado de los sprites y los reduce a rellenos planos de un color por zona, mientras que con fuerzas negativas incrementa el contraste y el numero de tonos. A fuerza 0 el adaptador es equivalente al modelo base, pixel a pixel.

El adaptador tiene rango 16 y 2,5 millones de parametros, se distribuye en safetensors en fp32 (con variante bf16 de la mitad de tamano) y se publica bajo licencia Apache 2.0. La version actual es d62-1224 (27 de diciembre de 2026) y solo es compatible con los pesos 1.0 de Solstice 62M; existe una version beta previa en la carpeta `d62-1211/`.

Su relevancia practica es acotada pero clara: permite controlar de forma continua y sin palabra de activacion el nivel de sombreado de sprites generados, algo util para pipelines de arte pixelado donde se necesitan variantes planas (por ejemplo, para reducir paleta o para animacion) del mismo dibujo manteniendo la semilla. El repositorio registra 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango, rango 16) sobre el modelo base de difusion Solstice 62M Pixel Art; arquitectura interna del modelo base: no disponible |
| Parametros totales | 2,5 millones (solo el adaptador LoRA); parametros del modelo base: no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo text-to-image; contexto textual no especificado) |
| Tipos de cuantizacion | no disponible; pesos del adaptador publicados en fp32 y bf16 |
| Idiomas soportados | no disponibles (prompts en ingles en los ejemplos de la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`flatten-slider.safetensors` en fp32 y `flatten-slider.bf16.safetensors` en bf16) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 entrenado sobre el modelo Regular (teacher) de Solstice 62M en su release d62-1224. Un unico adaptador cubre los dos extremos del slider: sprites planos y sprites con mayor contraste. No requiere palabra de activacion; el unico control es la fuerza del LoRA, que se aplica en el rango de 0 a +1 para aplanar y entre -1,5 y +1,5 para el recorrido completo verificado.

El conjunto de entrenamiento se construyo a partir de sprites generados por el propio modelo base para 239 sujetos, redibujados con los pesos 1.0 a partir de los mismos prompts y semillas. Cada sprite se edito dos veces mediante una transformacion exacta de color: en el extremo plano se fusionan los tonos de cada color dentro de una zona delimitada por contorno en un unico color; en el extremo sombreado se conserva el color pero se amplia la dispersion de luminosidad (sombras mas oscuras, luces mas claras). Ningun pixel cambia de posicion y ambos extremos mantienen el prompt original del sprite. Se reservaron 24 sujetos para validacion y ninguno de los 16 sujetos mostrados en las imagenes de muestra esta en el conjunto. El dataset se publica en `ThalisAI/solstice-flatten-slider-dataset`. No se menciona en la model card el uso de RLHF, DPO ni decodificacion especulativa.

## Capacidades

- Generacion de sprites de pixel art a 32 px condicionada por texto, heredada del modelo base Solstice 62M.
- Control continuo del sombreado mediante la fuerza del LoRA: de -1,5 (mas contraste y brillos) a +1,5 (mas plano), pasando por 0 (modelo base exacto).
- Preservacion de contornos y colores al aplanar: a fuerza +1 cada zona queda en un solo color, con menos brillos y los contornos intactos.
- Incremento de contraste en el lado negativo (-1 a -1,5) manteniendo reconocible el sprite.
- Reproducibilidad por semilla: la misma semilla y prompt permiten recorrer el slider y comparar resultados.
- Integracion en ComfyUI mediante el nodo LoRA de Pixel Art Nodes, que admite fuerzas de -8 a 8.
- Compatibilidad con el codigo de referencia del modelo base (`generate.py`, que anade automaticamente el prefijo `pixel art, 32px, `).
- Soporte de text encoder alternativo sin gating: Solstice Prism 60M (`--text-encoder prism-60m`).
- No se documentan capacidades de tool calling, agentes, vision, audio, razonamiento multi-paso ni multilingueismo.

## Casos de uso

- Reduccion de paleta en pipelines de arte pixelado: aplicar fuerza +1 sobre un sprite generado para obtener una version de un color por zona antes de exportar, lo que simplifica el trabajo de indexado de paleta en motores 2D.
- Generacion de variantes animadas coherentes: fijar prompt y semilla y recorrer fuerzas de 0 a +1 para producir fotogramas o estados con distinto nivel de sombreado del mismo sujeto.
- Ajuste de contraste para legibilidad en pantallas pequenas: usar fuerzas negativas (-0,5 a -1) cuando el sprite necesita destacar sobre fondos oscuros o en resoluciones muy reducidas.
- Prototipado rapido de assets para juegos: generar un sprite sombreado y su version plana con el mismo comando y semilla, sin reentrenar ni cambiar de modelo.
- Integracion en flujos ComfyUI: insertar el nodo LoRA entre el cargador del modelo y el sampler para exponer la fuerza como parametro ajustable en un grafo de generacion por lotes.
- Exploracion de estilos en investigacion de adaptadores: el par de extremos (plano y sombreado) con transformaciones exactas de color sirve como caso controlado para estudiar como responde un LoRA de rango 16 a un atributo continuo.
- Limpieza de detalles no deseados en sombreado: en el extremo plano, patrones y brillos menores desaparecen, util cuando se busca una silueta limpia para post-procesado manual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo documenta comprobaciones cualitativas sobre hojas de 16 prompts y dos semillas en fuerzas -1,5, -1, -0,5, 0,5, 1 y 1,5.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; el adaptador pesa 2,5 millones de parametros en fp32 (unos 10 MB) y la variante bf16 ocupa la mitad, por lo que la VRAM viene determinada por el modelo base Solstice 62M y su codificador de texto, cuyos requisitos no se detallan.
- GPU recomendadas: no disponibles.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: script de referencia `generate.py` del modelo base con las opciones `--lora` y `--lora-strength`; ComfyUI mediante el nodo LoRA de Pixel Art Nodes (fuerzas de -8 a 8). No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo text-to-image de este tipo).
- Latencia y throughput: no disponibles.
- Nota de compatibilidad: los ficheros de esta version solo funcionan con los pesos d62-1224 (1.0); los de `d62-1211/` son para la beta. Los modelos Turbo no se comprobaron con la version 1.0.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Solstice Flatten Slider (d62-1224) | LoRA de control de sombreado sobre Solstice 62M | 2,5 M (adaptador) | no disponible | sin benchmarks; validacion cualitativa en 16 prompts y 2 semillas | Apache 2.0 | Hugging Face, repo con 0 descargas |
| Solstice 62M Pixel Art (modelo base) | Text-to-image de pixel art | 62 M (segun nombre del modelo) | no disponible | sin benchmarks en la informacion disponible | no disponible en esta ficha | Hugging Face |
| Otros LoRA para Solstice 62M | Adaptadores de la misma familia | no disponible | no disponible | no disponible | no disponible | listados en Hugging Face bajo el filtro `base_model:adapter:ThalisAI/solstice-62m-pixel-art` |
| Versiones alternativas de pixel art (otros autores) | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El lado plano es el mas robusto; el lado sombreado es mas suave y, hacia -1,5, algunas partes pequenas pueden anadirse o desplazarse (un baston extra, un escudo movido).
- Las partes finas pueden perder su indicacion de sombreado: a +1, la empunadura oscura de una espada puede convertirse en una sombra gris plana.
- En el lado plano, los blancos lisos pueden adquirir un patron azul: un techete blanco liso lo hace a partir de +1.
- No hay palabra de activacion: cualquier fuerza distinta de cero modifica todos los prompts, por lo que conviene cargar el LoRA solo cuando se desea el efecto.
- El adaptador solo es compatible con los pesos d62-1224 (1.0); usarlo con la beta o con modelos Turbo no esta verificado.
- La transformacion de entrenamiento es una edicion exacta de color sobre sprites del propio modelo base, por lo que el efecto puede no generalizar fuera del dominio de sprites de 32 px y de los sujetos representados.
- No hay datos publicados de sesgos, tasas de alucinacion, idiomas soportados ni benchmarks cuantitativos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero no se detalla la licencia del modelo base ni del text encoder gated por defecto, que hay que verificar por separado.
- El text encoder por defecto esta restringido (gated); para evitarlo hay que usar `--text-encoder prism-60m`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ThalisAI/solstice-flatten-slider
- Modelo base Solstice 62M: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Dataset de entrenamiento: https://huggingface.co/datasets/ThalisAI/solstice-flatten-slider-dataset
- Solstice LoRA Atlas: https://thalismind.github.io/solstice-lora-atlas/#lora=flatten
- Solstice Embedding Atlas: https://thalismind.github.io/solstice-embedding-atlas/
- Nodos de ComfyUI (Pixel Art Nodes): https://github.com/thalismind/comfyui-pixel-art-nodes
- Perfil del autor en GitHub: https://github.com/thalismind
- Listado de LoRA para Solstice 62M: https://huggingface.co/models?other=base_model:adapter:ThalisAI/solstice-62m-pixel-art
- Text encoder alternativo Solstice Prism 60M: https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
