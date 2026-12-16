# ThalisAI/solstice-night-sky-lora

## Resumen

Solstice Night Sky LoRA es un adaptador de bajo rango (LoRA) de estilo para el modelo de generacion de imagenes pixel art Solstice 62M, desarrollado por ThalisAI (thalismind). Su funcion es anadir una escena de cielo nocturno estrellado como fondo a cualquier sprite pixel art de 32×32 descrito por un prompt textual: el sujeto se mantiene centrado con su forma y colores originales, mientras el resto del tile se convierte en un paisaje nocturno con luna, estrellas fugaces, via lactea, colinas oscuras, pinos o un lago.

El adaptador se activa anteponiendo la frase "night sky landscape" al caption. Con una fuerza de 0.75 a 1.0 el tile queda completamente opaco y lleno por la escena nocturna, lo que lo hace adecuado como tarjeta de escena o icono con fondo, no como sprite recortable con fondo transparente. Sin la frase de activacion, el modelo se comporta practicamente igual que el modelo base.

El LoRA tiene rango 16 y 2,5 millones de parametros, se distribuye en safetensors (fp32 y bf16) bajo licencia Apache 2.0, y solo es compatible con los pesos d62-1211 de Solstice 62M. Su interes practico reside en que permite generar fondos de escena coherentes en pixel art para videojuegos y assets 2D sin necesidad de entrenar un modelo completo desde cero.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre el modelo base Solstice 62M (text-to-image) |
| Parametros totales | 2,5 millones (rango 16) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo text-to-image, no de lenguaje) |
| Tipos de cuantizacion | no disponible; pesos en fp32 y bf16 |
| Idiomas soportados | no disponible (prompts en ingles en los ejemplos) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`night-sky.safetensors` en fp32 y `night-sky.bf16.safetensors` en bf16) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 aplicado a todas las capas lineales de atencion y MLP del modelo base, ademas de las capas de pixel. Se entreno con AdamW a una tasa de aprendizaje de 2e-4, batch de 16, durante 1.500 pasos, con mirroring activado. La mitad de cada batch corresponde al conjunto prior: sprites planos sin la frase de activacion, para reducir el olvido del modelo base.

Los datos de entrenamiento se generaron a partir de los propios sprites del modelo base, redibujados por un modelo de imagen (Krea 2 con un LoRA de pixel art de ThalisAI) mediante image-to-image a fuerza 0.9, con prompts que describian cada sujeto al aire libre de noche bajo un cielo estrellado, combinando opciones de luna creciente, luna llena, via lactea o estrellas fugaces con colinas, bosque de pinos o lago. Cada par sprite plano / sprite redibujado se entreno bajo el caption original (incluyendo palabras de color) con la frase "night sky landscape" antepuesta. Un 10% de los pares se reservo para validacion y ningun sujeto de las imagenes aparece en el conjunto de entrenamiento. El guardado de 750 pasos fue el elegido por inspeccion visual: llena el tile con la escena nocturna desde fuerza 0.75 con la menor deriva respecto al modelo base, mientras que el de 1.500 pasos anade poco.

## Capacidades

- Generacion de imagenes pixel art de 32×32 con fondo de escena nocturna estrellada.
- Aplicacion de estilo condicionada por la frase de activacion "night sky landscape" antepuesta al caption.
- Control de intensidad mediante el parametro de fuerza del LoRA (0.5 produce cielo parcial; 0.75-1.0 produce escena completa y tile opaco).
- Preservacion del sujeto: mantiene centrado, tamano y colores del sprite original bajo el cielo nocturno.
- Variacion de fondo segun el sujeto: luna creciente o llena, estrellas fugaces, banda de estrellas, colinas, pinos o lago.
- Compatibilidad con los modelos Regular y Turbo de Solstice 62M (en Turbo el efecto puede ser mas fuerte y requiere bajar la fuerza).
- Integracion con ComfyUI mediante el nodo LoRA de Pixel Art Nodes.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues (es un adaptador de difusion text-to-image).

## Casos de uso

- Fondos de escena para videojuegos 2D: generar tiles de 32×32 con un personaje u objeto centrado sobre un paisaje nocturno completo, listos para usar como tarjetas de escena o fondos de nivel en un RPG o aventura pixel art.
- Iconos y avatares con fondo: al producir tiles opacos desde fuerza 0.75, el resultado sirve directamente como icono de inventario, retrato de personaje o miniatura con ambientacion nocturna.
- Generacion de assets ambientales por lotes: anteponer "night sky landscape" a captions existentes permite reconvertir un catalogo de sprites diurnos en variantes nocturnas coherentes sin redisenar cada asset.
- Prototipado rapido de escenas: para equipos que iteran visualmente, el LoRA permite explorar composiciones de cielo nocturno (luna, via lactea, estrellas fugaces) cambiando solo el prompt y la semilla.
- Integracion en pipelines de ComfyUI: cargar el LoRA con el nodo de Pixel Art Nodes dentro de un grafo de generacion para producir fondos nocturnos de forma automatizada junto al modelo base.
- Ilustracion de tarjetas o fondos para interfaces: generar fondos pixel art de tematica nocturna para menus, pantallas de carga o cartas coleccionables con el sujeto centrado.
- Experimentacion con adaptadores de estilo: servir como referencia tecnica de un LoRA de estilo de rango 16 entrenado con conjunto prior, util para investigadores que estudian deriva y retencion del modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta una observacion cualitativa: en sprites ordinarios de validacion sin la frase de activacion, la perdida del guardado de 750 pasos es 2 (dato truncado en la informacion proporcionada).

## Requisitos de hardware

- VRAM estimada: el LoRA anade 2,5 millones de parametros (fp32 o bf16), un coste despreciable frente al modelo base; la model card indica que con el text encoder Prism 60M la generacion completa corre en 1,0 a 1,4 GB de GPU.
- GPU recomendadas: cualquier GPU consumer con al menos 2 GB de VRAM efectiva para el pipeline con Prism 60M; el text encoder por defecto es gated y no se detalla su requisito de memoria.
- Cabe en GPU consumer: si, con el text encoder Prism 60M en el rango de 1,0-1,4 GB.
- Opciones de despliegue: script `generate.py` del repositorio de Solstice 62M, y ComfyUI mediante el nodo LoRA de Pixel Art Nodes.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Solstice Night Sky LoRA | LoRA de estilo sobre Solstice 62M | 2,5 M (rango 16) | no aplica | Apache 2.0 | Hugging Face, ComfyUI |
| Solstice 62M (base) | Modelo text-to-image pixel art | 62 M (segun nombre) | no aplica | no disponible en la informacion | Hugging Face |
| Krea-2-Pixel-Art-LoRAs | LoRA de pixel art sobre Krea 2 | no disponible | no aplica | no disponible en la informacion | Hugging Face |
| Solstice Prism 60M | Text encoder para Solstice | 60 M (segun nombre) | no disponible | no disponible en la informacion | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- El LoRA solo es compatible con los pesos d62-1211 de Solstice 62M; no funciona con otras versiones.
- Con fuerza 0.75 o superior el tile es completamente opaco: no sirve para sprites con fondo transparente.
- Los sujetos verdes, como arboles, se oscurecen hasta casi una silueta con fuerza 1.0 o superior.
- Con fuerza 0.5 el cielo es parcial (una mancha oscura detras de parte del sujeto).
- En los modelos Turbo el efecto puede ser mas fuerte de lo esperado y requiere reducir la fuerza.
- El text encoder por defecto del modelo base es gated; para evitar la descarga restringida hay que usar Prism 60M.
- El entrenamiento se hizo con prompts en ingles; el comportamiento con otros idiomas no esta documentado.
- Riesgo de deriva estilistica respecto al modelo base si se usa sin la frase de activacion o con fuerzas altas.
- No se documentan sesgos conocidos ni evaluaciones cuantitativas de calidad o alucinacion.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base y el text encoder tienen sus propias condiciones que deben verificarse.

## Enlaces

- Hugging Face: https://huggingface.co/ThalisAI/solstice-night-sky-lora
- Modelo base Solstice 62M: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Solstice Prism 60M: https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- LoRA de pixel art para Krea 2: https://huggingface.co/ThalisAI/Krea-2-Pixel-Art-LoRAs
- LoRA Atlas: https://thalismind.github.io/solstice-lora-atlas/#lora=night-sky
- Embedding Atlas: https://thalismind.github.io/solstice-embedding-atlas/
- ComfyUI Pixel Art Nodes: https://github.com/thalismind/comfyui-pixel-art-nodes
- Perfil del autor: https://github.com/thalismind
- Todos los LoRA para Solstice 62M: https://huggingface.co/models?other=base_model:adapter:ThalisAI/solstice-62m-pixel-art
