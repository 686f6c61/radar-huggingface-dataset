# ThalisAI/solstice-tifa-lora

## Resumen

Solstice Tifa LoRA es un adaptador LoRA de bajo rango (rank 6, 0,9 millones de parametros) para el modelo de generacion de imagenes Solstice 62M, desarrollado por ThalisAI. Su funcion es especializar el modelo base en la generacion de sprites pixel art de 32x32 del personaje Tifa Lockhart (Final Fantasy VII), manteniendo el rostro y el pelo oscuro del personaje y tomando la vestimenta, la pose y el angulo del prompt.

El modelo resuelve un problema muy concreto: los modelos de difusion generalistas rara vez reproducen con fidelidad personajes de videojuegos a resolucion de sprite clasico. Este LoRA, entrenado sobre sprites sinteticos, permite controlar proporciones mediante dos palabras clave (`game proportions` y `film proportions`), asi como vistas frontales, traseras, laterales y retratos de busto.

Es relevante por su eficiencia: el adaptador pesa 0,1 GB en el repositorio y esta disenado para ejecutarse junto a un modelo base de 62 millones de parametros, lo que permite inferencia en GPU de consumo con entre 1,0 y 1,4 GB de VRAM usando el codificador de texto alternativo Solstice Prism 60M. La version actual es d62-1224 (2026-12-27) y la licencia de los pesos es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango, rank 6) sobre modelo base de difusion Solstice 62M |
| Parametros totales | 0,9 millones (adaptador LoRA) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible; pesos en fp32 y bf16 |
| Idiomas soportados | no disponible (prompts en ingles segun los ejemplos de la model card) |
| Licencia | Apache 2.0 (pesos); ver condiciones del personaje en la model card |
| Formato de pesos | safetensors (`tifa.safetensors` en fp32, `tifa.bf16.safetensors` en bf16) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rank 6 con 0,9 millones de parametros que se aplica sobre el modelo base Solstice 62M (version d62-1224 / 1.0, variante Regular). No se dispone de informacion sobre la arquitectura interna del modelo base, el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

Segun la model card, el LoRA fue entrenado sobre sprites sinteticos. El adaptador aprende el rostro y el cabello del personaje a partir de las palabras clave `Tifa Lockhart`, mientras que la vestimenta se toma del prompt. El entrenamiento cubre prendas concretas (camiseta blanca con tirantes negros, minifalda, guantes y botas rojas; chaleco negro con pantalon corto; vestido azul violaceo; sombrero vaquero con chaleco de cuero; qipao negro; biquini blanco con pareo azul) y tambien generaliza a prendas nuevas. Existen dos controles de proporciones: `game proportions` (cabeza grande y cuerpo corto) y `film proportions` (figura esbelta de unas siete cabezas). Los retratos de busto se entrenaron sin palabra clave de proporciones.

## Capacidades

- Generacion de sprites pixel art de 32x32 de Tifa Lockhart a partir de prompts de texto.
- Control de proporciones mediante `game proportions` y `film proportions`.
- Vistas multiples: frontal, tres cuartos, lateral y trasera.
- Encuadres de cuerpo completo y retratos de busto (hasta los hombros).
- Generacion de vestimenta a partir de la descripcion del prompt, incluyendo prendas no vistas en entrenamiento.
- Compatible con modelos Regular y Turbo de Solstice 62M; en Turbo el efecto puede ser mas intenso y conviene bajar la fuerza del LoRA.
- Integracion con ComfyUI mediante el nodo LoRA de Pixel Art Nodes.
- No se documentan capacidades de tool calling, agentes ni razonamiento multi-paso (no aplica a un modelo text-to-image).

## Casos de uso

- Generacion de assets para videojuegos 2D: produccion de sprites de 32x32 de un personaje concreto en distintas vistas (frontal, trasera, lateral) a partir de prompts, util para prototipado rapido de hojas de sprites.
- Creacion de retratos para interfaces de dialogo: encuadre de busto con vista tres cuartos, adecuado para avatares de personajes en juegos o demos.
- Exploracion de vestuario: el LoRA permite describir prendas nuevas y comparar atuendos sobre el mismo personaje manteniendo consistencia facial.
- Prototipado de conceptos visuales: generar variantes con proporciones de juego clasico (`game proportions`) o proporciones realistas (`film proportions`) para decidir el estilo del proyecto.
- Flujos de trabajo en ComfyUI: integracion del adaptador en nodos personalizados para pipelines de generacion de pixel art con control de semilla y fuerza del LoRA.
- Experimentacion en entornos con recursos limitados: al usar el codificador Solstice Prism 60M, la inferencia cabe en 1,0 a 1,4 GB de VRAM, lo que permite probar variaciones en GPU de consumo o portatiles.
- Generacion de hojas de personaje con semillas fijas: replicar vistas concretas (por ejemplo, semilla 0 para frontal y semilla 1 para trasera y retrato) para mantener consistencia entre frames.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: entre 1,0 y 1,4 GB de GPU si se usa el codificador de texto alternativo Solstice Prism 60M (`--text-encoder prism-60m`). El codificador por defecto esta restringido (gated) y requiere descarga autorizada.
- GPU recomendadas: no se especifican modelos concretos en la model card; por el consumo de memoria, el modelo cabe en practicamente cualquier GPU de consumo moderna.
- Cabe en GPU de consumo: si, con el codificador alternativo; el consumo estimado de 1,0 a 1,4 GB es inferior al de la mayoria de GPUs de consumo actuales.
- Opciones de despliegue: script `generate.py` del repositorio del modelo base, y ComfyUI mediante Pixel Art Nodes.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables de la misma categoria (LoRA de pixel art sobre modelos de difusion pequenos) en la informacion proporcionada.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Solstice Tifa LoRA | 0,9M (LoRA) | no disponible | Apache 2.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El adaptador esta especializado exclusivamente en el personaje Tifa Lockhart; fuera de ese personaje su utilidad no es previsible.
- Los prompts se muestran en ingles; no hay informacion sobre soporte de otros idiomas.
- Existe riesgo de alucinacion visual y de artefactos propios de un modelo base de 62M parametros, especialmente en retratos con caras de pocos pixeles (`film proportions`).
- En los modelos Turbo el efecto del LoRA puede ser demasiado intenso; la model card recomienda reducir la fuerza del adaptador.
- Los retratos de busto no deben incluir palabras clave de proporciones, segun la model card.
- La version actual (d62-1224) solo es compatible con los pesos 1.0 del modelo base; la carpeta `d62-1211/` contiene la version beta para los pesos anteriores.
- Aunque los pesos tienen licencia Apache 2.0, la model card remite a una seccion de fuentes y derechos relativa al personaje; conviene revisar las restricciones de uso comercial de la propiedad intelectual asociada.
- El codificador de texto por defecto esta restringido (gated), lo que anade un paso administrativo al despliegue salvo que se use Solstice Prism 60M.
- No hay informacion sobre sesgos, longitud de contexto ni metricas de calidad objective (FID, CLIP score, etc.).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ThalisAI/solstice-tifa-lora
- Modelo base Solstice 62M: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Codificador alternativo Solstice Prism 60M: https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- LoRA Atlas de Solstice: https://thalismind.github.io/solstice-lora-atlas/#lora=tifa
- Embedding Atlas de Solstice: https://thalismind.github.io/solstice-embedding-atlas/
- Pixel Art Nodes para ComfyUI: https://github.com/thalismind/comfyui-pixel-art-nodes
- Repositorio del autor: https://github.com/thalismind
- Listado de LoRA para Solstice 62M: https://huggingface.co/models?other=base_model:adapter:ThalisAI/solstice-62m-pixel-art
- Prompts exactos de la model card: [prompts.txt](https://huggingface.co/ThalisAI/solstice-tifa-lora/blob/main/prompts.txt)
