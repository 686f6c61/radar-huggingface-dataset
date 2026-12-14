# ThalisAI/solstice-gold-lora

## Resumen

Solstice Gold LoRA es un adaptador de bajo rango (LoRA) para el modelo de generacion de imagenes Solstice 62M, especializado en pixel art, desarrollado por ThalisAI (thalismind). Su funcion es forzar que cualquier sujeto descrito en un prompt se renderice como si estuviera hecho de oro macizo, independientemente de los colores que el propio prompt mencione, manteniendo la forma, la pose y los detalles originales del sujeto.

El adaptador se activa anteponiendo la expresion "solid gold" al inicio de la descripcion y funciona como un control de intensidad ajustable entre 0.25 y 1.0. A diferencia del modelo base, que puede dibujar objetos de oro si se le pide explicitamente pero tiende a perder el resto del prompt, este LoRA hace que el material prevalezca sobre las palabras de color sin sacrificar los detalles. Es relevante para flujos de trabajo de generacion de sprites y assets pixel art donde se necesita una variante de material uniforme sobre un catalogo de objetos ya definido.

El adaptador ocupa 2.5 millones de parametros en rango 16 y se distribuye en un unico archivo safetensors en fp32, pensado para cargarse sobre los pesos del modelo base Solstice 62M (release d62-1211 Regular).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre un modelo de difusion text-to-image; rango 16, alpha 16, aplicado a todas las capas lineales de atencion y MLP mas las capas de pixel (`all+pix`) |
| Parametros totales | 2.5M (solo el adaptador; el modelo base tiene 62M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible; el adaptador se publica en fp32 |
| Idiomas soportados | no disponible (prompts en ingles segun los ejemplos) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`gold.safetensors`, fp32) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 y alpha 16 insertado sobre todas las capas lineales de atencion y MLP del modelo base, ademas de las capas de pixel. Se entreno con AdamW a una tasa de aprendizaje de 2e-4 con 100 pasos de calentamiento, tamano de lote 16 y 750 pasos efectivos (guardado intermedio de una ejecucion de 1.500 pasos). La preservacion de conocimiento previo ocupa la mitad de cada lote, usando los sprites planos sin el trigger, y se aplico aumento por espejo horizontal con intercambio de izquierda y derecha en el texto.

Los datos de entrenamiento proceden del propio modelo base: 253 sujetos dibujados dos veces con la misma semilla, una con una descripcion plana que incluye sus colores y otra con la variante "hecho de oro macizo". Tras una revision visual se conservaron 219 pares; el LoRA aprendio a mapear el sprite dorado bajo la descripcion plana con el trigger delante, de modo que el trigger sobrescribe los colores del prompt. Se reservaron 22 pares para validacion y ninguno de los 16 sujetos mostrados en las imagenes de ejemplo forma parte del conjunto de entrenamiento. La perdida de validacion bajo de 0.1496 en el modelo base a 0.1408 a los 750 pasos; el guardado de 1.500 pasos se descarto porque se degrada por encima de fuerza 1.0.

## Capacidades

- Generacion de sprites pixel art a partir de descripciones textuales, heredada del modelo base Solstice 62M.
- Aplicacion de un material uniforme (oro macizo) sobre cualquier sujeto descrito, con control de intensidad entre 0.25 y 1.0.
- Sobrescritura de las palabras de color del prompt sin perder la forma, la pose ni los detalles del sujeto.
- Preservacion de acentos menores en algunos casos (por ejemplo, una hoja verde en una manzana dorada).
- Comportamiento selectivo: los prompts sin el trigger "solid gold" quedan practicamente intactos, lo que permite mantener el LoRA cargado para otros sprites.
- Compatibilidad con ComfyUI mediante el nodo LoRA del paquete Pixel Art Nodes.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni vision; el adaptador es exclusivamente de generacion de imagen.

## Casos de uso

- Generacion de assets para videojuegos con variantes de material: cargar el LoRA y anteponer "solid gold" a las descripciones de un catalogo de objetos (armas, mobiliario, personajes) para obtener versiones doradas coherentes con la misma pose y silueta que el sprite original.
- Creacion de iconos y recompensas de oro en interfaces de juego: generar iconos de objetos coleccionables dorados (monedas, trofeos, reliquias) a partir de descripciones ya existentes, ajustando la fuerza para controlar cuantos elementos del sprite se convierten.
- Produccion de variantes tematicas de un mismo set de sprites: mantener el LoRA cargado y alternar prompts con y sin el trigger para producir pares de sprite normal y dorado con la misma semilla, util para hojas de sprites o comparativas.
- Prototipado rapido de direccion de arte: evaluar como quedaria un personaje o prop en acabado dorado antes de encargar arte manual, con control fino de intensidad (0.25 para tintes parciales, 1.0 para conversion completa).
- Integracion en pipelines de ComfyUI: usar el nodo LoRA de Pixel Art Nodes dentro de un grafo de generacion por lotes para producir variantes de material de forma automatizada sobre un conjunto de captions.
- Generacion de material promocional o decorativo en pixel art: sprites dorados para banners, merchandising o ilustraciones de estilo retro, aprovechando que el adaptador conserva los detalles del sujeto descrito.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (FID, CLIP score, etc.) en la informacion disponible. El unico dato cuantitativo aportado por el autor es la perdida de validacion sobre los 22 pares reservados:

| Metrica | Modelo base | LoRA a 750 pasos |
|---|---|---|
| Perdida de validacion (pares reservados) | 0.1496 | 0.1408 |

El autor indica ademas que, con fuerza 1.0, los 16 sujetos de las imagenes de ejemplo se convierten en oro macizo en dos semillas distintas (42 y 43), y que la conversion ocurre sujeto a sujeto dentro de un margen de aproximadamente un paso de 0.25 de fuerza: algunos sujetos cambian a 0.25, otros a 0.5, 0.75 o 1.0, y las personas son las ultimas en convertirse.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; el adaptador pesa 2.5M parametros en fp32 y el modelo base tiene 62M, por lo que el conjunto es de tamano reducido.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; por el tamano del modelo base (62M) es razonable esperar que quepa en GPU de consumo, pero no se confirma en la documentacion.
- Opciones de despliegue: script `generate.py` del repositorio del modelo base, y ComfyUI mediante el nodo LoRA de Pixel Art Nodes.
- Latencia y throughput estimados: no disponible. La configuracion de muestreo usada para las imagenes de ejemplo es de 30 pasos Heun con guidance 4.0.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Solstice Gold LoRA | LoRA sobre modelo text-to-image de pixel art | 2.5M (adaptador); base de 62M | no disponible | Apache 2.0 | Hugging Face (ThalisAI/solstice-gold-lora) |
| Solstice Ice LoRA | LoRA sobre el mismo modelo base, material hielo | no disponible | no disponible | no disponible | Hugging Face (ThalisAI/solstice-ice-lora) |
| Solstice 62M | Modelo base text-to-image de pixel art | 62M | no disponible | no disponible | Hugging Face (ThalisAI/solstice-62m-pixel-art) |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada. El autor senala que Solstice Ice LoRA se elaboro con el mismo metodo que el Gold LoRA.

## Limitaciones y advertencias

- Los pares de entrenamiento son dibujos del propio modelo base, por lo que el LoRA no puede representar un material mejor de lo que el modelo base es capaz de dibujar a partir de un prompt.
- La conversion es gradual y depende del sujeto: con fuerzas bajas (0.25) solo se convierten algunos objetos, y las personas requieren fuerzas de 0.75 a 1.0.
- Por encima de fuerza 1.0 el guardado de 1.500 pasos se degrada; el autor publica el de 750 pasos por este motivo, pero no se documenta el comportamiento del publicado por encima de 1.0.
- Los prompts sin el trigger "solid gold" no quedan totalmente intactos: se observan cambios menores en algunos sprites (marcas del gato, pose del caballero, respaldo de la silla) aunque sin efecto dorado.
- El adaptador solo es compatible con los pesos del release d62-1211 del modelo base; no funciona con otras versiones.
- El codificador de texto por defecto del modelo base esta restringido (gated), lo que anade un paso de acceso en el flujo de uso.
- No se documentan sesgos conocidos ni evaluaciones de alucinacion; al ser un modelo de generacion de imagen, el riesgo de alucinacion se traduce en sprites que no se corresponden con la descripcion.
- La licencia Apache 2.0 permite uso comercial del adaptador, pero deben verificarse las condiciones del modelo base y del codificador de texto asociados.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/ThalisAI/solstice-gold-lora
- Modelo base Solstice 62M: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- LoRA hermano Solstice Ice: https://huggingface.co/ThalisAI/solstice-ice-lora
- Repositorio del autor: https://github.com/thalismind
- Nodos de ComfyUI para pixel art: https://github.com/thalismind/comfyui-pixel-art-nodes
