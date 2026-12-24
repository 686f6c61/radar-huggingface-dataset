# ThalisAI/solstice-watercolour-lora

## Resumen

Solstice Watercolour LoRA es un adaptador de bajo rango (LoRA) de tipo style para el modelo de generacion de imagenes Solstice 62M, desarrollado por ThalisAI (thalismind). Su funcion es transformar los sprites pixel-art de 32x32 generados por el modelo base en imagenes con acabado de acuarela suelta: lavados irregulares de color, papel claro visible y ausencia de contorno negro. Se activa anteponiendo la palabra clave `watercolour` a cualquier caption.

El adaptador tiene rango 16 y 2,5 millones de parametros, y se distribuye en safetensors en fp32 (y una variante en bf16) bajo licencia Apache 2.0. La version publicada es d62-1211 (2026-12-14) y esta ligada especificamente a los pesos de la release d62-1211 del modelo base, aunque segun la model card tambien funciona sobre las variantes Turbo con efecto potencialmente mas intenso.

Es relevante para desarrolladores que quieran experimentar con estilizacion controlada en modelos de difusion pequenos (62M) ejecutables en GPU de consumo, y como ejemplo practico de entrenamiento de LoRA con conjunto de datos sintetico generado por un modelo de imagen (Krea 2) a partir de los propios sprites del modelo base. El repositorio no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango, rango 16) sobre modelo de difusion base Solstice 62M |
| Parametros totales | 2,5 M (solo el adaptador LoRA) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo text-to-image) |
| Tipos de cuantizacion | no disponible (pesos en fp32 y bf16) |
| Idiomas soportados | no disponible (captions en ingles segun los ejemplos) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`watercolour.safetensors` en fp32, `watercolour.bf16.safetensors` en bf16) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 aplicado sobre todas las capas lineales de atencion y MLP, ademas de las capas de pixel del modelo base Solstice 62M (release d62-1211, variante Regular). El entrenamiento se realizo con AdamW a tasa de aprendizaje 2e-4, batch 16, 1.500 pasos y mirroring activado. Cada batch mezcla al 50 % el conjunto prior (239 sprites planos sin trigger) para preservar el comportamiento original del modelo base cuando no se usa la palabra clave.

El conjunto de datos se construyo generando 239 sprites planos a partir de captions sencillos con el propio modelo base y redibujandolos en acuarela mediante Krea 2 con el LoRA de pixel-art del autor (image-to-image a fuerza 0,8, prompt con el caption y una descripcion de acuarela suelta), para despues reescalarlos de vuelta a 32x32. El LoRA se entreno emparejando cada sprite redibujado con su caption original antecedido por el trigger. Se reservaron 24 pares para validacion y ninguno de los 16 sujetos mostrados en las imagenes de muestra pertenece al conjunto de entrenamiento. La perdida de validacion bajo de 0,1662 (modelo base) a 0,1471 a los 500 pasos y se mantuvo estable hasta 1.500 pasos (0,1466); se publica el checkpoint de 1.500 pasos por conservar mejor sujetos como el arquero y la silla.

## Capacidades

- Estilizacion text-to-image: transforma sprites pixel-art de 32x32 en imagenes con acabado de acuarela, activado mediante el trigger `watercolour` antepuesto al caption.
- Control de intensidad del estilo: fuerza 1.0 para el efecto completo, 0.5 para un lavado ligero que conserva el contorno, y por encima de 1.0 el efecto se sobrexpone y blanquea sujetos claros.
- Preservacion del estilo base: los captions sin el trigger mantienen contornos y colores del modelo base, con posibles desplazamientos menores en pequenos detalles.
- Eliminacion del contorno negro: los bordes se dibujan con el propio lavado de color, en un tono mas oscuro del color del sujeto.
- Lavados irregulares: rellenos con zonas mas claras visibles sobre todo en areas planas grandes (manzana, calavera, copa del arbol).
- Compatibilidad con variantes: funciona sobre el modelo Regular y sobre las variantes Turbo del modelo base (donde conviene bajar la fuerza).
- Generacion reproducible: la model card documenta resultados con semillas fijas (42 y 43), 30 pasos Heun y guidance 4.0.
- Capacidades de tool calling, agentes, razonamiento o multilingues: no disponibles; es un adaptador de estilo, no un modelo de lenguaje.

## Casos de uso

- Generacion de assets estilizados para videojuegos indie: anteponer `watercolour` a captions de sprites (por ejemplo, "watercolour, green frog with a pale belly, sitting, front view") para obtener variantes de acuarela de sprites 32x32 destinadas a menus, fondos o ilustraciones, manteniendo la legibilidad del sujeto a fuerza 1.0.
- Prototipado rapido de direccion de arte: comparar con una misma semilla la salida del modelo base y la del LoRA para decidir entre estilo pixel-art con contorno o estilo acuarela sin contorno antes de producir un set completo.
- Pruebas de concepto en GPU de consumo: el flujo completo se ejecuta en 1,0 a 1,4 GB de VRAM usando el text encoder Solstice Prism 60M, lo que permite experimentar en portatiles o tarjetas modestas sin infraestructura dedicada.
- Integracion en ComfyUI: cargar el LoRA con el nodo de LoRA de Pixel Art Nodes dentro de un pipeline de ComfyUI para combinarlo con otros nodos de post-proceso o con otras variantes del modelo base.
- Ajuste fino de estilo en investigacion: servir como referencia reproducible de entrenamiento de LoRA con datos sinteticos generados por un modelo de imagen y conjunto prior para evitar el olvido catastrófico del estilo original.
- Generacion de iconos y avatares tematicos: usar captions descriptivos con colores explicitos cuando el color importe, porque algunos sujetos pueden derivar hacia tonos claros o azulados (silla de madera, tetera blanca).
- Evaluacion de robustez de adaptadores: reproducir las hojas de muestra con semillas 42 y 43 y comparar con los resultados publicados para validar la instalacion y el checkpoint utilizado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (FID, CLIP score, MMLU, etc.) en la informacion disponible. La model card reporta unicamente perdida de validacion del entrenamiento:

| Metrica | Modelo base | LoRA a 500 pasos | LoRA a 1.500 pasos |
|---|---|---|---|
| Perdida de validacion (24 pares retenidos) | 0,1662 | 0,1471 | 0,1466 |

Ajustes de muestreo documentados para las imagenes de muestra: 30 pasos Heun, guidance 4.0, semillas 42 y 43.

## Requisitos de hardware

- VRAM estimada para inferencia: 1,0 a 1,4 GB de GPU usando el text encoder Solstice Prism 60M (`--text-encoder prism-60m`), segun la model card; el text encoder por defecto esta restringido (gated) y no se detalla su huella.
- GPU recomendadas: no se especifican modelos concretos; por la huella de memoria indicada cabe en practicamente cualquier GPU consumer moderna (el requisito exacto por modelo de tarjeta no esta disponible).
- Cabe en GPU consumer: si, con 1,0 a 1,4 GB de VRAM usando el text encoder alternativo.
- Opciones de despliegue: script `generate.py` del repositorio del modelo base, ComfyUI mediante Pixel Art Nodes (nodo LoRA); no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de difusion).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de listado de adaptadores comparables dentro de la informacion proporcionada. Como referencia estructural del mismo ecosistema:

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Solstice Watercolour LoRA (este) | 2,5 M (LoRA r16) | no disponible | perdida val. 0,1466 | Apache 2.0 | Hugging Face, sin descargas registradas |
| Solstice 62M (base) | 62 M | no disponible | perdida val. 0,1662 | no disponible en esta ficha | Hugging Face |
| Solstice 62M Turbo | no disponible | no disponible | no disponible | no disponible en esta ficha | Hugging Face |
| Otras LoRAs de Solstice 62M | no disponible | no disponible | no disponible | no disponible | indice de modelos con `base_model:adapter:ThalisAI/solstice-62m-pixel-art` |

## Limitaciones y advertencias

- Deriva de color: algunos sujetos cambian de tono (la silla de madera sale crema palido y la tetera blanca gana un patron azul); el modelo base ya asocia `watercolour` con azul en esos casos, por lo que conviene repetir el color en el caption si es importante.
- Sobreexposicion del estilo: por encima de fuerza 1.0 el efecto se blanquea y los sujetos claros o verdes se funden con el papel.
- Fuerza reducida en Turbo: en las variantes Turbo el efecto puede ser mas intenso y requerir bajar la fuerza.
- Cambios menores sin trigger: aunque los captions sin `watercolour` conservan el estilo base, algunos detalles pequenos pueden variar.
- Acoplamiento a version: el LoRA encaja solo con los pesos d62-1211 del modelo base; no se garantiza compatibilidad con otras releases.
- Text encoder gated: el text encoder por defecto del modelo base requiere autorizacion; hay que usar la alternativa `prism-60m` para evitarlo.
- Contenido de la card en ingles: los captions de ejemplo y la documentacion estan en ingles; no hay datos sobre soporte multilingue.
- Riesgo de alucinacion irrelevante en el sentido de texto, pero existe riesgo de que el estilo no se aplique o se aplique en exceso segun fuerza y semilla; se recomienda fijar semillas y verificar visualmente.
- Uso comercial: permitido bajo Apache 2.0 para el adaptador; deben revisarse las licencias del modelo base, del text encoder y de las herramientas (Krea 2) usadas para generar los datos, que no se detallan en la informacion disponible.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en produccion por terceros.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ThalisAI/solstice-watercolour-lora
- Modelo base Solstice 62M: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Text encoder Solstice Prism 60M: https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- LoRAs de pixel-art de Krea 2: https://huggingface.co/ThalisAI/Krea-2-Pixel-Art-LoRAs
- Listado de todas las LoRAs para Solstice 62M: https://huggingface.co/models?other=base_model:adapter:ThalisAI/solstice-62m-pixel-art
- LoRA Atlas: https://thalismind.github.io/solstice-lora-atlas/#lora=watercolour
- Embedding Atlas: https://thalismind.github.io/solstice-embedding-atlas/
- Repositorio de nodos ComfyUI: https://github.com/thalismind/comfyui-pixel-art-nodes
- Perfil del autor: https://github.com/thalismind
