# ThalisAI/solstice-aerith-lora

## Resumen

Solstice Aerith LoRA es un adaptador LoRA de bajo rango (rank 16) desarrollado por ThalisAI para el modelo de generacion de pixel art Solstice 62M. Su funcion es especializar el modelo base en la generacion de sprites de 32x32 pixeles del personaje Aerith Gainsborough (Final Fantasy VII), incluyendo su trenza marron con cinta rosa, atuendos concretos y proporciones controlables mediante palabras clave en el prompt.

El adaptador se entrena sobre 182 sprites sinteticos generados localmente con Krea 2 Turbo y un LoRA de pixel art del mismo autor. Se distribuye en formato safetensors (fp32 y bf16) bajo licencia Apache 2.0 para los pesos, con una salvedad importante respecto a los derechos del personaje representado. Es relevante para desarrolladores de videojuegos y artistas de pixel art que necesiten sprites consistentes de un personaje concreto sin entrenar un modelo desde cero.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango, rank 16) sobre el modelo base Solstice 62M |
| Parametros totales | No disponible (el adaptador LoRA rank 16 sobre un modelo de 62M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | fp32 y bf16 (pesos del adaptador) |
| Idiomas soportados | No disponible (prompts en ingles segun los ejemplos de la model card) |
| Licencia | Apache 2.0 para los pesos; derechos del personaje sujetos a la seccion "Sources and rights" |
| Formato de pesos | safetensors (`aerith.safetensors` en fp32, `aerith.bf16.safetensors` en bf16) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rank 16 que se aplica sobre los pesos del modelo base Solstice 62M (release d62-1211, variante Regular). Segun la model card, tambien funciona sobre las variantes Turbo, donde el efecto puede ser mas intenso y se recomienda reducir la fuerza del LoRA si se sobrepasa. El LoRA encaja unicamente con los pesos de la release d62-1211.

Los datos de entrenamiento consisten en 208 sprites RGBA de 32x32 pixeles generados localmente con Krea 2 Turbo text-to-image y el LoRA de pixel art del propio autor (`ThalisAI/Krea-2-Pixel-Art-LoRAs`), a partir de prompts. La model card indica que se entrenó sobre 182 sprites sinteticos. Las leyendas de entrenamiento incluyen palabras clave especificas para controlar proporciones (`game proportions` y `film proportions`) y nombres de atuendos concretos (vestido rosa, vestido de noche, vendedora de flores, abrigo de invierno). No se mencionan detalles sobre RLHF, DPO ni otras tecnicas de alineacion.

## Capacidades

- Generacion de sprites de pixel art de 32x32 pixeles del personaje Aerith Gainsborough a partir de prompts en texto.
- Control de proporciones mediante palabras clave: `game proportions` (cabeza grande, cuerpo corto, estilo sprite clasico) y `film proportions` (figura esbelta, cabeza pequena).
- Generacion de vistas: frontal, tres cuartos, lateral y trasera, tanto en cuerpo completo como en retratos de cabeza y hombros.
- Soporte de atuendos predefinidos en las leyendas de entrenamiento (vestido rosa, vestido de noche azul claro, vendedora de flores, abrigo de invierno) y atuendos nuevos no vistos en entrenamiento (por ejemplo, impermeable amarillo y botas rojas).
- Integracion con ComfyUI mediante el nodo LoRA de Pixel Art Nodes.
- Compatibilidad con las variantes Regular y Turbo del modelo base Solstice 62M.
- No es un modelo de texto ni multimodal: es un adaptador text-to-image especializado.

## Casos de uso

- Generacion de sprites para videojuegos 2D: el LoRA produce sprites de 32x32 con vistas frontales, laterales y traseras, adecuados para hojas de sprites de un personaje concreto en un juego de rol o aventura.
- Prototipado rapido de personajes: los desarrolladores pueden generar variantes de atuendo y pose para evaluar direcciones artisticas antes de encargar arte final.
- Creacion de contenido fan y mods: el adaptador permite generar sprites de Aerith en atuendos alternativos (impermeable, abrigo de invierno) para mods de juegos clasicos o proyectos de fans.
- Integracion en pipelines de ComfyUI: gracias al nodo LoRA de Pixel Art Nodes, el adaptador se puede encadenar con otros nodos de pixel art para generar lotes de sprites de forma automatizada.
- Generacion de retratos para dialogos: los retratos de cabeza y hombros se generan sin palabra clave de proporciones y llenan el encuadre con claridad, utiles para cajas de dialogo en juegos.
- Experimentacion con control de proporciones: la combinacion de `game proportions` y `film proportions` permite comparar estilos de sprite clasico y moderno con el mismo prompt y semilla.
- Evaluacion de adaptadores LoRA sobre modelos pequenos: el caso sirve como referencia tecnica para estudiar como un LoRA de rank 16 modifica un modelo de 62M en una tarea de dominio muy acotada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye observaciones cualitativas: en 256 sprites ordinarios retenidos, el LoRA incrementa la loss del modelo base en un 3,34 % cuando no se usa el nombre del personaje, lo que indica cierto arrastre sobre prompts no relacionados.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 1,0 y 1,4 GB de GPU si se usa el text encoder `prism-60m` en lugar del encoder gated por defecto.
- GPU recomendadas: no se especifican modelos concretos; el consumo de memoria es bajo y cabe en GPUs consumer.
- Cabe en GPU consumer: si, con el text encoder `prism-60m` el requisito es de 1,0 a 1,4 GB de VRAM.
- Opciones de despliegue: script `generate.py` del modelo base Solstice 62M; ComfyUI mediante el nodo LoRA de Pixel Art Nodes.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Solstice Aerith LoRA (este) | LoRA rank 16 sobre 62M | No disponible | Cualitativo; loss +3,34 % en prompts no relacionados | Apache 2.0 (pesos); derechos del personaje aparte | Hugging Face, 0 descargas, 0 likes |
| Solstice 62M (modelo base) | 62M | No disponible | Genera pixel art general; no dibuja el personaje | Apache 2.0 | Hugging Face |
| Krea 2 Turbo + Pixel Art LoRA | No disponible | No disponible | Generacion text-to-image de pixel art de mayor resolucion | No disponible | Hugging Face (ThalisAI/Krea-2-Pixel-Art-LoRAs) |

No se dispone de datos cuantitativos de benchmarks para establecer una comparativa de rendimiento con alternativas.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos, pero el modelo esta entrenado exclusivamente con sprites sinteticos de un unico personaje.
- Riesgo de alucinacion: el baston aparece y desaparece segun la semilla y se dibuja de forma distinta en cada generacion.
- Las vistas traseras son inconsistentes: algunos prompts de espalda generan al personaje mirando al espectador o de lado; se recomienda probar varias semillas.
- Arrastre sobre prompts no relacionados: en 256 sprites ordinarios retenidos, el LoRA incrementa la loss del modelo base un 3,34 % sin usar el nombre del personaje; algunos prompts cercanos al personaje (mujer con trenza marron) recogen elementos de su vestuario.
- El LoRA encaja unicamente con los pesos de la release d62-1211 del modelo base; no es portable a otras versiones.
- En las variantes Turbo el efecto puede ser mas fuerte y requerir reducir la fuerza del LoRA.
- Restricciones de licencia: los pesos son Apache 2.0, pero los derechos sobre el personaje Aerith Gainsborough (Final Fantasy VII, propiedad de Square Enix) quedan sujetos a la seccion "Sources and rights" de la model card; el uso comercial del personaje puede estar restringido.
- El default text encoder del modelo base es gated; para evitar la descarga restringida hay que usar `--text-encoder prism-60m`.
- Los prompts de ejemplo estan en ingles; no hay informacion sobre soporte de otros idiomas.

## Enlaces

- Hugging Face: https://huggingface.co/ThalisAI/solstice-aerith-lora
- Modelo base: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Text encoder alternativo: https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- LoRA de pixel art para Krea 2: https://huggingface.co/ThalisAI/Krea-2-Pixel-Art-LoRAs
- Nodos de ComfyUI: https://github.com/thalismind/comfyui-pixel-art-nodes
- Repositorio del autor: https://github.com/thalismind
- Listado de LoRAs para Solstice 62M: https://huggingface.co/models?other=base_model:adapter:ThalisAI/solstice-62m-pixel-art
