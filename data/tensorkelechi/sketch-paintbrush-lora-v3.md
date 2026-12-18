# tensorkelechi/sketch-paintbrush-lora-v3

## Resumen

Sketch Paintbrush v3 es un adaptador Control-LoRA de rango 32 entrenado sobre el modelo base de generacion de imagen `Qwen/Qwen-Image-2.1` en su version vanilla, sin fusion con los adaptadores Chameleon v5/v6. Lo desarrolla el usuario tensorkelechi y esta disenado para componerse de forma ortogonal con Chameleon v5/v6 mediante apilamiento Block-Selective y Decoupled CFG. El adaptador condiciona la generacion sobre dos imagenes en los slots multi-imagen nativos de Qwen-Image-2.1: una imagen de referencia estructural (blueprint) y otra de referencia de estilo pictorico.

El modelo resuelve el problema de transferir estructura y estilo de forma desacoplada en generacion de imagen: la imagen 1 aporta la geometria o el boceto y la imagen 2 aporta la paleta y la factura de pincel. Para ello se entreno con dos modos explicitos mediante etiquetas de prompt: `[MODE: STRUCTURE]` (aproximadamente el 70% de las filas, con blueprints en escala de grises rellenados y lavados translucidos) y `[MODE: COLOR_EDIT]` (aproximadamente el 30%, con blueprints coloreados que preservan ediciones deterministicas de color SVG/DSL). Es relevante porque permite edicion de color controlada y composicion con otros LoRA sin reentrenar el modelo base.

El adaptador tiene un tamano de repo de 0,3 GB, se entreno durante 550 pasos con batch efectivo 4, rango 32, alpha 32.0 y learning rate de 0.0001 a 1e-05, y la perdida final fue de 0.220069. La inferencia se plantea con ruido puro (sigma = 1.0), 20 pasos Euler y CFG 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Control-LoRA (rank 32, alpha 32.0) sobre DiT de Qwen-Image-2.1; bloques DiT 0:12 |
| Parametros totales | no disponible (adaptador de 63.985.952 bytes por checkpoint en bf16) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en bf16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (claves diffusers/peft `lora_A.weight` / `lora_B.weight`, bf16) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 32 con alpha 32.0 restringido a los bloques tempranos del DiT (`0:12`); los bloques tardios (12 a 31) quedan intactos. Se entreno directamente sobre `Qwen/Qwen-Image-2.1` vanilla, sin merge con Chameleon v5/v6, lo que permite apilarlo con esos adaptadores mediante Block-Selective + Decoupled CFG. La condicionacion usa los slots multi-imagen nativos del modelo: `<image1>` como blueprint estructural y `<image2>` como referencia de estilo.

El conjunto de entrenamiento se derivo exclusivamente de train (sin fuga de val/test/eval) a partir del manifiesto de entrenamiento del merge de Paintbrush v2. Se compone de unas 507 filas en modo `[MODE: STRUCTURE]` (blueprints `value_gray` rellenados con lavados translucidos coarsened, jittered y soft-blurred) y unas 219 filas en modo `[MODE: COLOR_EDIT]` (blueprints coloreados que preservan ediciones deterministicas de color SVG/DSL). Se aplico un filtro estricto para rechazar lienzos vacios o solo con lineas negras (`line_bw`). El entrenamiento duro 550 pasos con batch efectivo 4, learning rate de 0.0001 a 1e-05 y dropout de condicion decoupled-CFG de 0.15/0.15/0.05. La perdida evoluciono de 0.25511 (primeras 10) a 0.24299 (ultimas 20), con valor final de 0.220069.

## Capacidades

- Generacion y edicion de imagen condicionada por dos imagenes: estructura desde `<image1>` y estilo desde `<image2>`.
- Modo `[MODE: STRUCTURE]`: transferencia de estructura con blueprints en escala de grises rellenados, tomando paleta y pincelada de la imagen de estilo.
- Modo `[MODE: COLOR_EDIT]`: edicion de color sobre blueprints coloreados preservando ediciones deterministicas SVG/DSL.
- Composicion ortogonal con Chameleon v5/v6 mediante apilamiento Block-Selective + Decoupled CFG.
- Inferencia con ruido puro (sigma = 1.0), 20 pasos Euler y CFG 2.0.
- No disponible: soporte de tool calling, agentes, razonamiento multi-paso, texto o audio. Es un adaptador de imagen.

## Casos de uso

- Generacion de ilustraciones a partir de bocetos: se introduce un blueprint estructural en `<image1>` y una pintura de referencia en `<image2>` con la etiqueta `[MODE: STRUCTURE]` para obtener una imagen final que respeta la geometria del boceto y adopta la paleta y factura de la referencia.
- Recoloreado controlado de disenos: con `[MODE: COLOR_EDIT]` y un blueprint coloreado generado por SVG/DSL, el adaptador preserva los cambios de color deterministicos y aplica el estilo de la imagen 2, util en flujos de diseno grafico.
- Composicion con LoRA de estilo: al estar restringido a los bloques DiT 0:12 y no fusionarse con Chameleon v5/v6, se puede apilar con esos adaptadores usando Block-Selective + Decoupled CFG para combinar control estructural con estilos adicionales.
- Prototipado de concept art: iterar rapidamente sobre variantes de una escena manteniendo el boceto fijo en `<image1>` y cambiando la referencia de estilo en `<image2>`.
- Pipelines de edicion de imagen por lotes: aplicar el adaptador en un flujo diffusers/peft con 20 pasos Euler y CFG 2.0 para procesar conjuntos de blueprints de forma reproducible.
- Investigacion en control de imagen: servir como base para experimentos de desacoplamiento estructura-estilo y de apilamiento de LoRA sobre Qwen-Image-2.1 vanilla.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los unicos datos de entrenamiento reportados son la evolucion de la perdida: 0.25511 en los primeros 10 pasos, 0.24299 en los ultimos 20 y valor final de 0.220069 tras 550 pasos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; depende del modelo base Qwen-Image-2.1 (no se indica su tamano en la informacion). El adaptador en si ocupa 63.985.952 bytes por checkpoint en bf16.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: diffusers/peft (claves `lora_A.weight` / `lora_B.weight` en bf16); no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un adaptador de difusion).
- Latencia y throughput: no disponibles; la inferencia se especifica con 20 pasos Euler, CFG 2.0 y sigma = 1.0.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Sketch Paintbrush v3 | Control-LoRA rank 32 sobre Qwen-Image-2.1 | adaptador de 63.985.952 bytes (bf16) | no disponible | perdida final 0.220069 | no disponible | Hugging Face (tensorkelechi) |
| Chameleon v5/v6 | LoRA/apilamiento sobre Qwen-Image-2.1 | no disponible | no disponible | no disponible | no disponible | mencionado en la model card |
| Paintbrush v2 | LoRA/merge previo sobre Qwen-Image-2.1 | no disponible | no disponible | no disponible | no disponible | mencionado en la model card |

No se dispone de datos de parametros, contexto, rendimiento ni licencia de las alternativas mas alla de su mencion en la model card.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar el uso comercial sin consultar al autor.
- El adaptador esta restringido a los bloques DiT 0:12; los bloques 12 a 31 no se modifican, lo que limita su efecto a las capas tempranas.
- Disenado para Qwen-Image-2.1 vanilla; no esta fusionado con Chameleon v5/v6 y su comportamiento al apilarse depende de la configuracion Block-Selective + Decoupled CFG.
- Requiere prompts con las etiquetas de modo (`[MODE: STRUCTURE]` o `[MODE: COLOR_EDIT]`) para operar segun lo entrenado.
- Filtro de entrenamiento que rechaza lienzos vacios o solo con lineas negras; entradas de ese tipo pueden degradar el resultado.
- No hay datos de sesgos, idiomas ni evaluacion cualitativa publicados.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; sin validacion de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/tensorkelechi/sketch-paintbrush-lora-v3
- Modelo base: https://huggingface.co/Qwen/Qwen-Image-2.1
