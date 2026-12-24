# ThalisAI/solstice-ugly-sweater-lora

## Resumen

Solstice Ugly Sweater LoRA es un adaptador de bajo rango (LoRA) para generacion de imagenes de pixel art, desarrollado por ThalisAI (thalismind) sobre el modelo base Solstice 62M, un modelo de difusion de 62 millones de parametros especializado en sprites de 32x32 pixeles. El adaptador aplica un estilo concreto: convierte cualquier sujeto descrito en el prompt en una version tejida con el patron de un jersey navideno tipico ("ugly christmas sweater"), con bandas de punto en rojo, verde y blanco, motivos de copo de nieve y zigzag.

El modelo resuelve un problema de estilizacion controlada y ligera: permite anadir un estilo festivo coherente a cualquier sprite sin reentrenar el modelo base ni consumir recursos adicionales significativos, ya que el adaptador ocupa 2,5 millones de parametros en fp32 (o la mitad en bf16). Es relevante porque demuestra un flujo de trabajo completo de destilacion de estilo mediante image-to-image y LoRA de rango 16, con validacion cuantitativa de la perdida y preservacion del comportamiento del modelo base en prompts sin el disparador.

La version publicada es d62-1211 (15 de diciembre de 2026), compatible con los pesos d62-1211 de Solstice 62M, tanto en la variante Regular como en las variantes Turbo. El disparador es la frase `ugly christmas sweater` antepuesta al caption.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre un modelo de difusion text-to-image de 62M de parametros |
| Parametros totales | 2,5 millones (adaptador LoRA, rango 16) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo text-to-image; no hay ventana de contexto de texto) |
| Tipos de cuantizacion | fp32 (archivo principal) y bf16 (archivo alternativo, mitad de tamano) |
| Idiomas soportados | No disponible (los prompts se redactan en ingles en los ejemplos de la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`ugly-sweater.safetensors` en fp32 y `ugly-sweater.bf16.safetensors` en bf16) |

Datos adicionales del adaptador:

| Parametro | Valor |
|---|---|
| Rango LoRA | 16 |
| Capas adaptadas | Todas las lineas lineales de atencion y MLP mas las capas de pixeles |
| Modelo base | ThalisAI/solstice-62m-pixel-art (release d62-1211) |
| Version | d62-1211 (2026-12-15) |
| Tamano del repo | 0,0 GB segun la ficha de Hugging Face |
| Fuerza recomendada | 0,75 a 1,0 para el efecto completo; 0,5 para efecto parcial |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 aplicado sobre todas las capas lineales de atencion y MLP del modelo base, ademas de las capas de pixeles. El modelo base Solstice 62M es un modelo de difusion text-to-image de 62 millones de parametros que genera sprites de 32x32 pixeles; el adaptador no modifica la arquitectura del base, solo anade matrices de bajo rango que desplazan los pesos en la direccion del estilo aprendido.

El entrenamiento se realizo con un conjunto de 239 sprites del propio modelo base, redibujados como versiones tejidas mediante un modelo de imagen externo (Krea 2 con un LoRA de pixel art propio, en modo image-to-image con fuerza 0,9), y posteriormente reescalados de vuelta a 32x32. Cada par consta del sprite original y su version tejida; el LoRA se entreno sobre el sprite tejido usando el caption original (con palabras de color incluidas) y el disparador `ugly christmas sweater` antepuesto. Se reservaron 24 pares para validacion y ninguno de los 16 sujetos mostrados en las imagenes de ejemplo forma parte del conjunto de entrenamiento.

La receta fue: AdamW con tasa de aprendizaje 2e-4, batch de 16, 1500 pasos, con mirroring activado. La mitad de cada batch provenia del conjunto previo (los 239 sprites originales sin el disparador), lo que preserva el comportamiento del modelo base en prompts sin trigger. La perdida de validacion en los pares reservados bajo de 0,1686 (modelo base) a 0,1512 a los 250 pasos y se mantuvo entre 0,147 y 0,149 desde los 500 hasta los 1500 pasos. El checkpoint de 1500 pasos se eligio por inspeccion visual; sobre 256 sprites ordinarios reservados sin el disparador, su perdida es un 3,5 % superior a la del modelo base.

## Capacidades

- Generacion de pixel art de 32x32 pixeles con estilo de jersey navideno tejido aplicado al sujeto del prompt.
- Aplicacion del estilo a criaturas y personas: conservan cabeza, extremidades y accesorios, y el cuerpo pasa a ser tejido.
- Aplicacion del estilo a objetos: manzanas, setas, botas, sillas, copas de arbol y hojas de espada se cubren de punto manteniendo la forma.
- Patron generado: motivo de copo de nieve o cruz con bandas de zigzag y puntos en rojo, verde y crema.
- Preservacion de materiales especiales: metal y hueso (espada, calavera) reciben una banda o cobertura de punto en lugar de perder su material por completo.
- Control de intensidad mediante el parametro `--lora-strength`: a 0,5 la mayoria de sujetos obtienen una banda tejida o un cuerpo parcialmente tejido; a 1,0 el sujeto completo es de punto.
- Compatibilidad con prompts sin disparador: sin `ugly christmas sweater` el resultado se mantiene cercano al modelo base.
- Compatibilidad con las variantes Regular y Turbo del modelo base (en Turbo el efecto puede ser mas fuerte y requiere bajar la fuerza).
- No dispone de tool calling, function calling, capacidades de agente, razonamiento multi-paso ni capacidades multilingues documentadas; es un adaptador de estilizacion de imagen.

## Casos de uso

- Generacion de sprites festivos para videojuegos: el adaptador permite producir variantes navidenas de sprites existentes de un juego 2D sin redibujar manualmente cada asset, manteniendo la paleta y la forma originales del sujeto.
- Creacion de packs de assets estacionales para tiendas o mods: anteponiendo el disparador a captions ya existentes se obtiene un conjunto coherente de sprites con tematica de invierno para publicar como DLC o pack de temporada.
- Prototipado rapido de estilos en pipelines de arte: los artistas pueden evaluar como quedaria un personaje o prop con un estilo tejido antes de invertir tiempo en arte final, usando `--lora-strength` para ajustar la intensidad.
- Generacion de ilustraciones para tarjetas, felicitaciones o merchandising: sprites de 32x32 ampliables para usar en tarjetas navidenas, avatares o estampados, con control del sujeto mediante el caption.
- Integracion en ComfyUI para flujos de trabajo con nodos: el adaptador se carga con el nodo LoRA de Pixel Art Nodes y se encadena con otros LoRAs de Solstice 62M para combinar estilos (por ejemplo, tematica festiva mas un estilo de personaje concreto).
- Experimentacion en investigacion sobre adaptadores de estilo: el repo incluye `train-config.json` y la receta completa, lo que permite reproducir el entrenamiento o adaptar la metodologia a otros estilos y modelos base de la familia Solstice.
- Generacion de variaciones controladas por semilla: la model card documenta resultados con semillas 42 y 43, lo que facilita la generacion reproducible de conjuntos de sprites con el mismo estilo y sujeto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, FID, CLIP score, etc.) en la informacion disponible. Los unicos datos cuantitativos proporcionados son de validacion durante el entrenamiento:

| Metrica | Valor |
|---|---|
| Perdida de validacion, modelo base | 0,1686 |
| Perdida de validacion, LoRA a 250 pasos | 0,1512 |
| Perdida de validacion, LoRA a 500-1500 pasos | 0,147 - 0,149 |
| Perdida en 256 sprites reservados sin disparador (LoRA 1500 pasos vs. base) | +3,5 % |

## Requisitos de hardware

- VRAM estimada para inferencia: entre 1,0 y 1,4 GB de memoria GPU si se usa el text encoder alternativo Solstice Prism 60M (`--text-encoder prism-60m`); el text encoder por defecto es gated y su requisito de memoria no se detalla en la informacion disponible.
- GPU recomendadas: no se especifican modelos concretos; el rango de 1,0 a 1,4 GB indica que el modelo cabe en practicamente cualquier GPU consumer moderna (por ejemplo, GTX 1060 6 GB, RTX 3060, RTX 4090) y en GPUs de datacenter (A100, H100) con enorme margen.
- Cabe en GPU consumer: si, con el text encoder Prism 60M el consumo es de 1,0 a 1,4 GB, lo que incluye GPUs de gama baja y media.
- Opciones de despliegue: script `generate.py` del repositorio del modelo base (con flags `--lora`, `--lora-strength`, `--prompt`, `--seed`, `--output`), y ComfyUI mediante el nodo LoRA de Pixel Art Nodes. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de difusion de este tipo).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas de alternativas comparables en la informacion proporcionada. La comparativa se limita a aspectos estructurales conocidos:

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Solstice Ugly Sweater LoRA | LoRA sobre difusion text-to-image | 2,5 M (adaptador); base de 62 M | No aplica | Apache 2.0 | Hugging Face (ThalisAI/solstice-ugly-sweater-lora) |
| Solstice 62M (modelo base) | Difusion text-to-image | 62 M | No aplica | No disponible en la informacion | Hugging Face (ThalisAI/solstice-62m-pixel-art) |
| Krea 2 Pixel Art LoRAs | LoRA sobre modelo de imagen externo | No disponible | No aplica | No disponible en la informacion | Hugging Face (ThalisAI/Krea-2-Pixel-Art-LoRAs) |

No se han identificado en la informacion proporcionada otros LoRAs de estilo navideno para modelos de pixel art de 62M con los que comparar metricas.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos; al entrenarse sobre sprites generados por el propio modelo base, el adaptador hereda la distribucion de sujetos y estilos de ese conjunto (239 sprites), lo que puede limitar la diversidad de sujetos fuera de ese dominio.
- Riesgo de alucinacion: no aplica en el sentido de texto; en generacion de imagen, el riesgo es que el patron tejido sustituya detalles del sujeto cuando la fuerza es alta (a 1,0 el sujeto completo pasa a ser de punto).
- Limitaciones de contexto o idioma: los ejemplos de prompt estan en ingles; no se documenta soporte para otros idiomas. El modelo genera sprites de 32x32, por lo que no es adecuado para imagenes de alta resolucion sin reescalado posterior.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base Solstice 62M y del text encoder por defecto (gated) antes de desplegar en produccion.
- El LoRA solo es compatible con los pesos d62-1211 del modelo base; no funciona con otras versiones.
- En las variantes Turbo del modelo base el efecto puede ser mas fuerte de lo esperado y requiere reducir `--lora-strength`.
- El text encoder por defecto es gated; para evitar la descarga restringida hay que usar `--text-encoder prism-60m`, lo que anade una dependencia adicional.
- El repositorio figura con 0 descargas y 0 likes y un tamano de 0,0 GB en la ficha de Hugging Face, lo que sugiere un lanzamiento muy reciente o poco difundido; no hay evidencia de uso en produccion.
- La perdida en sprites sin disparador es un 3,5 % superior a la del modelo base, por lo que en prompts sin trigger el resultado puede diferir ligeramente del original.

## Enlaces

- Hugging Face del LoRA: https://huggingface.co/ThalisAI/solstice-ugly-sweater-lora
- Modelo base Solstice 62M: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Text encoder alternativo Solstice Prism 60M: https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- LoRA de pixel art para Krea 2: https://huggingface.co/ThalisAI/Krea-2-Pixel-Art-LoRAs
- Listado de todos los LoRAs para Solstice 62M: https://huggingface.co/models?other=base_model:adapter:ThalisAI/solstice-62m-pixel-art
- Solstice LoRA Atlas: https://thalismind.github.io/solstice-lora-atlas/#lora=ugly-sweater
- Solstice Embedding Atlas: https://thalismind.github.io/solstice-embedding-atlas/
- Nodos de ComfyUI para pixel art: https://github.com/thalismind/comfyui-pixel-art-nodes
- Perfil del autor en GitHub: https://github.com/thalismind
