# ThalisAI/solstice-black-and-white-lora

## Resumen

Solstice Black and White LoRA es un adaptador de estilo LoRA (rank 16, 2,5 millones de parametros en fp32) desarrollado por ThalisAI para el modelo de generacion de imagenes Solstice 62M, un modelo de difusion text-to-image especializado en pixel art de 32 px. Su funcion es convertir en blanco y negro cualquier sprite generado: anteponiendo el disparador `black and white` a la descripcion, el modelo dibuja una forma blanca con contornos negros y unas pocas lineas interiores oscuras, independientemente de los colores que mencione el texto.

El adaptador se publica bajo licencia Apache 2.0 y se distribuye en safetensors, en dos variantes (fp32 y bf16). Es relevante porque demuestra un caso de uso muy concreto y bien resuelto: control de estilo monocromo en un modelo pequeno (62M de parametros) que puede ejecutarse en 1,0-1,4 GB de VRAM con el codificador de texto ligero Solstice Prism 60M, lo que lo hace viable en GPUs de consumo y en pipelines de generacion de assets pixel art.

La version publicada es d62-1211 (14 de diciembre de 2026) y solo es compatible con los pesos d62-1211 del modelo base. El repositorio tiene un tamano de 0,0 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelo de difusion text-to-image Solstice 62M |
| Parametros totales | 2,5 millones (rank 16, fp32) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible; se ofrecen pesos fp32 y bf16 |
| Idiomas soportados | no disponible (prompts en ingles segun los ejemplos de la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`black-and-white.safetensors` en fp32 y `black-and-white.bf16.safetensors` en bf16) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 aplicado a todas las capas lineales de atencion y MLP del modelo base, ademas de las capas de pixel. El modelo base, Solstice 62M (release d62-1211, variante Regular), es un modelo de difusion text-to-image para sprites pixel art de 32 px; el LoRA tambien funciona sobre las variantes Turbo, donde el efecto puede ser mas intenso y conviene reducir la fuerza.

Los datos de entrenamiento proceden de los propios sprites del modelo base: 253 sujetos dibujados a partir de captions simples, a los que se aplico una edicion de imagen exacta que conserva el contorno y las lineas oscuras mas fuertes como tinta negra y convierte el resto de pixeles en blanco. Se retuvieron 239 pares, de los cuales 24 se reservaron para validacion. El conjunto prior consta de 375 sprites sin disparador (los 239 pares mas 136 adicionales). La receta usa AdamW con learning rate 2e-4, batch 16, 1.500 pasos y mirroring activado; la mitad de cada batch es el conjunto prior. La perdida de validacion en los pares reservados bajo de 0,1736 (modelo base) a 0,1266 a los 1.500 pasos. Un entrenamiento anterior con un prior mas pequeno blanqueaba sprites sin disparador a los 750 pasos; con el prior ampliado y el checkpoint de 1.500 pasos, ninguno de 32 sprites de test sin disparador cambio.

## Capacidades

- Generacion de sprites pixel art en blanco y negro (dos tonos: blanco con contornos y lineas interiores negras) mediante el disparador `black and white`.
- Sobrescritura de los terminos de color del caption: aunque el prompt mencione "brown trunk" o "green crown", el resultado es monocromo.
- Fuerza ajustable entre 0,25 y 1,0; a 0,75-1,0 el efecto es completo, mientras que entre 0,25 y 0,75 los sujetos viran uno a uno y producen mezclas de color y blanco.
- Los prompts sin el disparador quedan practicamente inalterados, por lo que el LoRA puede permanecer cargado para generar otros sprites a color.
- Compatibilidad con el modelo base Solstice 62M en variantes Regular y Turbo (en Turbo el efecto puede ser mas fuerte).
- Integracion con ComfyUI mediante el nodo LoRA de Pixel Art Nodes.
- Carga con `generate.py` del repositorio base y opcion `--text-encoder prism-60m` para evitar el codificador gated.
- No dispone de capacidades de texto, razonamiento, codigo, tool calling, agentes ni vision: es exclusivamente un adaptador text-to-image.

## Casos de uso

- Generacion de assets monocromos para juegos retro: anteponiendo `black and white` al caption se obtienen sprites de 32 px en dos tonos listos para integrar en tilesets o interfaces de estilo 1-bit, con la ventaja de que el LoRA puede quedar cargado y solo afecta a los prompts que llevan el disparador.
- Prototipado rapido de personajes y objetos en blanco y negro: util para validar siluetas y legibilidad antes de decidir la paleta final, ya que la forma se mantiene con la misma semilla aunque la pose pueda variar ligeramente.
- Produccion de iconografia y elementos de HUD monocromos: objetos como manzanas, teteras o calaveras se leen mejor que figuras humanas (caballero, arquero, mago), por lo que el caso encaja en objetos e iconos.
- Pipelines de generacion por lotes en ComfyUI: el nodo LoRA de Pixel Art Nodes permite encadenar el adaptador en grafos de generacion masiva de sprites monocromos con fuerza configurable.
- Experimentacion en investigacion de control de estilo: el caso documenta un metodo reproducible de edicion exacta de imagen para crear pares de entrenamiento y un esquema de prior set para evitar el blanqueado de prompts no disparados, replicable en otros estilos.
- Despliegue en entornos con VRAM limitada: con el codificador Prism 60M el conjunto cabe en 1,0-1,4 GB de GPU, lo que permite generar sprites monocromos en portatiles o GPUs de gama de entrada.
- Generacion de variantes monocromas de un catalogo existente: al mantener la misma semilla y cambiar solo la presencia del disparador, se pueden obtener versiones en blanco y negro de sprites ya generados con cambios minimos en la forma.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta la perdida de validacion: 0,1736 para el modelo base y 0,1266 a los 1.500 pasos en los 24 pares reservados. Ademas, se indica que los 16 sujetos de las imagenes de muestra salen en blanco y negro con fuerza 1,0 en las semillas 42 y 43, y que ninguno de los 32 sprites de test sin disparador cambio tras el entrenamiento.

## Requisitos de hardware

- VRAM estimada: 1,0-1,4 GB de GPU con el codificador de texto ligero Solstice Prism 60M (`--text-encoder prism-60m`); con el codificador por defecto (gated) el requisito es mayor, aunque no se especifica la cifra.
- GPU recomendadas: no se indica una lista concreta; el rango de 1,0-1,4 GB permite GPUs de consumo como RTX 3060, RTX 4060 o superiores, y tambien A100/H100 para despliegues en servidor.
- Cabe en GPU de consumo: si, con el codificador Prism 60M.
- Opciones de despliegue: script `generate.py` del repositorio de Solstice 62M, y ComfyUI mediante el nodo LoRA de Pixel Art Nodes.
- Latencia y throughput: no disponibles. La model card indica los ajustes de muestreo usados para las imagenes de muestra: 30 pasos Heun, guidance 4,0, semillas 42 y 43.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. Como referencia interna, el propio autor publica otros LoRA para el mismo modelo base (listados en Hugging Face bajo `base_model:adapter:ThalisAI/solstice-62m-pixel-art`), pero no se incluyen sus especificaciones ni resultados.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Solstice Black and White LoRA | 2,5M (LoRA rank 16) | no disponible | perdida de validacion 0,1266 | Apache 2.0 | Hugging Face (ThalisAI) |
| Otros LoRA de Solstice 62M | no disponible | no disponible | no disponible | no disponible | Hugging Face (ThalisAI) |
| Alternativas externas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Solo es compatible con los pesos d62-1211 del modelo base Solstice 62M; no funciona con otras versiones.
- Los objetos se leen mejor que las figuras: solo sobreviven como detalle interior las lineas oscuras fuertes, por lo que caballero, arquero y mago son mas dificiles de interpretar que manzana, tetera o calavera.
- A fuerza 0,75 puede quedar algo de color (por ejemplo, el pico naranja del pato o la capa verde del arquero); para monocromo completo se recomienda 1,0.
- Entre 0,25 y 0,75 los sujetos viran uno a uno, produciendo mezclas de color y blanco.
- En las variantes Turbo el efecto puede ser mas fuerte y conviene bajar la fuerza para evitar que se pase.
- La pose puede variar ligeramente respecto a la generacion sin LoRA, aunque la forma se mantiene con la misma semilla.
- El modelo base hace poco con las palabras `black and white` por si solas: sin el LoRA, la silla vira a negro o blanco pero la mayoria de sujetos no cambian.
- Los prompts de ejemplo estan en ingles; no hay informacion sobre soporte de otros idiomas.
- No hay datos publicados de sesgos, tasas de alucinacion ni evaluaciones de calidad fuera de las 16 captions de muestra.
- La licencia Apache 2.0 permite uso comercial, pero el codificador de texto por defecto es gated y requiere aceptar sus condiciones; la alternativa Prism 60M evita esa descarga.
- El repositorio figura con 0,0 GB de tamano y sin descargas ni likes, lo que sugiere que la informacion de despliegue y validacion por terceros es practicamente inexistente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ThalisAI/solstice-black-and-white-lora
- Modelo base Solstice 62M: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Codificador de texto Solstice Prism 60M: https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- Repositorio del autor en GitHub: https://github.com/thalismind
- Nodos de ComfyUI para pixel art: https://github.com/thalismind/comfyui-pixel-art-nodes
- Solstice LoRA Atlas: https://thalismind.github.io/solstice-lora-atlas/#lora=black-and-white
- Solstice Embedding Atlas: https://thalismind.github.io/solstice-embedding-atlas/
- Listado de LoRA para Solstice 62M: https://huggingface.co/models?other=base_model:adapter:ThalisAI/solstice-62m-pixel-art
