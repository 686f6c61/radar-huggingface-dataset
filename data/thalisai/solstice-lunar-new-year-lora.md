# ThalisAI/solstice-lunar-new-year-lora

## Resumen

Solstice Lunar New Year LoRA es un adaptador de bajo rango (LoRA) de tipo estilo para el modelo de generacion de imagenes pixel art Solstice 62M, desarrollado por ThalisAI (thalismind). Su funcion es decorar cualquier sujeto descrito en un prompt con motivos de Ano Nuevo Lunar: farolillos rojos de papel con borlas doradas, emblemas circulares rojo y dorado y ribetes decorativos, sin alterar la forma ni los colores base del sujeto.

El adaptador tiene rango 16, 2,5 millones de parametros y se distribuye en safetensors (fp32 y bf16). Se activa anteponiendo el disparador `lunar new year, ` al caption. La fuerza recomendada es de 0,75 a 1,0, aunque el efecto puede intensificarse hasta 1,25 para anadir mas farolillos. Es relevante porque demuestra un flujo de trabajo completo de destilacion de estilo sobre un modelo pequeno (62M) y de codigo abierto, con receta de entrenamiento reproducible y evaluacion cuantitativa sobre un conjunto de validacion reservado.

El modelo base es Solstice 62M (release d62-1211), un generador text-to-image de pixel art de 32x32 pixeles. El LoRA solo es compatible con los pesos d62-1211 y funciona tambien sobre las variantes Turbo del modelo base, donde el efecto puede ser mas marcado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre el modelo base Solstice 62M |
| Parametros totales | 2,5 millones (rango 16) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en fp32 y bf16) |
| Idiomas soportados | No disponible (prompts en ingles segun los ejemplos de la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`lunar-new-year.safetensors` en fp32 y `lunar-new-year.bf16.safetensors` en bf16) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 aplicado sobre todas las capas lineales de atencion y MLP del modelo base, ademas de las capas de pixel. Se entreno con AdamW a una tasa de aprendizaje de 2e-4, batch de 16, 1.500 pasos y espejado (mirroring) activado. La mitad de cada batch corresponde al conjunto previo (prior set): sprites planos sin el disparador, para preservar el comportamiento del modelo base cuando no se usa el trigger.

Los datos de entrenamiento se generaron a partir de los propios sprites del modelo base, redibujados por un modelo de imagen (Krea 2 con un LoRA de pixel art propio) mediante image-to-image a fuerza 0,9, con prompts que describian el caption decorado para Ano Nuevo Lunar en rojo y dorado, con un pequeno farolillo redondo de papel rojo con borlas doradas colgando. Despues se releian a 32x32. El LoRA se entreno sobre el sprite redibujado de cada par bajo el caption plano (incluidas las palabras de color) con el disparador delante. Un 10% de los pares se reservo para validacion y ningun sujeto de las imagenes aparece en el conjunto.

La seleccion del checkpoint se hizo por perdida de validacion: bajo de 0,1798 (modelo base) a 0,1452 a los 750 pasos y se mantuvo entre 0,1452 y 0,1460 hasta los 1.500. Se eligio el checkpoint de 750 pasos por inspeccion visual, porque se mantiene mas cerca del modelo base sin el disparador. Sobre sprites ordinarios reservados sin trigger, su perdida es un 1,9% superior a la del modelo base. El muestreo de las imagenes de muestra uso 30 pasos Heun, guidance 4,0 y semillas 42 y 43.

## Capacidades

- Generacion de imagenes text-to-image de pixel art a 32x32 pixeles mediante el modelo base Solstice 62M.
- Aplicacion de estilo tematico de Ano Nuevo Lunar: farolillos rojos de papel con tapas y borlas doradas, emblemas circulares rojo y dorado y ribetes decorativos.
- Preservacion de la forma y los colores del sujeto: el rojo y el dorado se anaden, no se sustituyen (un pez azul o una rana verde conservan su color).
- Aplicacion de emblemas sobre superficies planas (vientre de tetera, respaldo de silla, escudo de caballero).
- Control de intensidad mediante `--lora-strength`: 0,5 genera un farolillo o emblema pequeno; 0,75 a 1,0 genera uno o dos farolillos por sujeto; 1,25 cuelga mas farolillos alrededor.
- Compatibilidad con las variantes Turbo del modelo base (efecto mas fuerte, requiere bajar la fuerza).
- Integracion con ComfyUI mediante el nodo LoRA de Pixel Art Nodes.
- No dispone de tool calling, capacidades de agente, vision ni audio; es un adaptador de generacion de imagen.

## Casos de uso

- Generacion de sprites tematicos para videojuegos: anteponer `lunar new year, ` a captions de objetos o personajes existentes permite producir variantes festivas de assets ya definidos sin redisenarlos, manteniendo forma y paleta.
- Creacion de packs de assets estacionales: con fuerza 1,25 se obtienen composiciones con varios farolillos alrededor del sujeto, utiles para tilesets o decoraciones de eventos dentro del juego.
- Prototipado rapido de arte pixel art para campanas de Ano Nuevo Lunar: el modelo base de 62M cabe en GPU de consumo y permite iterar cientos de variantes con semillas distintas en poco tiempo.
- Flujos de trabajo en ComfyUI: el LoRA se carga con el nodo LoRA de Pixel Art Nodes, lo que permite encadenarlo con otros LoRA de Solstice 62M (por ejemplo, de otros estilos) en un grafo de generacion.
- Generacion de iconos y avatares festivos: sujetos simples (teteras, animales, objetos) con emblema rojo y dorado sobre superficie plana sirven como iconos de perfil o insignias para comunidades y eventos.
- Evaluacion e investigacion de adaptadores de estilo: la receta completa (rank, hiperparametros, datos sinteticos, perdida de validacion) y el conjunto de evaluacion reservado lo convierten en un caso de estudio reproducible para tecnicas de LoRA sobre modelos generativos pequenos.
- Educacion y demostraciones: el modelo base y el adaptador caben en 1,0 a 1,4 GB de memoria GPU usando el text encoder alternativo Solstice Prism 60M, lo que facilita ejecutar demos en portatiles con GPU modesta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (FID, CLIP score, etc.) en la informacion disponible. Los unicos datos cuantitativos publicados son de entrenamiento y validacion:

| Metrica | Modelo base | LoRA (750 pasos) | LoRA (1.500 pasos) |
|---|---|---|---|
| Perdida de validacion en pares reservados con trigger | 0,1798 | 0,1452 | 0,1452-0,1460 |
| Perdida en sprites ordinarios reservados sin trigger | Referencia | +1,9% | No disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: 1,0 a 1,4 GB de GPU usando el text encoder alternativo `prism-60m` (Solstice Prism 60M); con el text encoder por defecto (gated) el requisito es mayor y no se especifica en la informacion disponible.
- GPU recomendadas: cualquier GPU con al menos 1,4 GB de VRAM libre; no se publican requisitos especificos para modelos concretos como A100, H100 o RTX 4090.
- Cabe en GPU de consumo: si, dado el bajo requisito de memoria del modelo base de 62M y del adaptador de 2,5M de parametros.
- Opciones de despliegue: script `generate.py` del repositorio de Solstice 62M; ComfyUI mediante Pixel Art Nodes; no se mencionan vLLM, llama.cpp, Ollama ni TGI (son herramientas orientadas a modelos de lenguaje).
- Latencia y throughput: no disponibles en la informacion proporcionada. El muestreo de referencia usa 30 pasos Heun con guidance 4,0.

## Comparativa con modelos similares

No se han identificado modelos comparables directos (adaptadores LoRA de tematica festiva para generadores pixel art pequenos) en la informacion disponible. Como referencia del ecosistema, el propio autor publica otros LoRA para el mismo modelo base (listados en Hugging Face bajo `base_model:adapter:ThalisAI/solstice-62m-pixel-art`) y un LoRA de pixel art para Krea 2, pero no se dispone de sus especificaciones detalladas para una comparativa cuantitativa.

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Solstice Lunar New Year LoRA | LoRA de estilo sobre Solstice 62M | 2,5M (rango 16) | No disponible | Apache 2.0 | Hugging Face (0 descargas, 0 likes en el momento de la consulta) |
| Otros LoRA de Solstice 62M | LoRA de estilo | No disponible | No disponible | No disponible | Hugging Face (listado por el autor) |
| Krea 2 Pixel Art LoRAs | LoRA de pixel art para Krea 2 | No disponible | No disponible | No disponible | Hugging Face |

## Limitaciones y advertencias

- El LoRA solo es compatible con los pesos d62-1211 del modelo base Solstice 62M; no funciona con otras versiones.
- En las variantes Turbo del modelo base el efecto puede ser mas fuerte de lo esperado y requiere reducir la fuerza del adaptador.
- Los prompts sin el disparador `lunar new year` se mantienen cerca del modelo base, pero la perdida en sprites ordinarios sin trigger es un 1,9% superior a la del base, por lo que hay una ligera degradacion fuera de dominio.
- Las notas de comportamiento ("que esperar") se basan en las semillas 42 y 43; la variabilidad con otras semillas no esta documentada.
- Los prompts de ejemplo estan en ingles; no se documenta soporte multilingue.
- Riesgo de alucinacion: como generador de imagenes, puede producir composiciones no fieles al caption (por ejemplo, farolillos en posiciones inesperadas o emblemas en superficies no planas); no hay evaluacion cuantitativa publicada de fidelidad.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base y el text encoder por defecto tienen sus propias condiciones (el text encoder por defecto es gated), que deben revisarse por separado.
- El repositorio figura con 0 descargas y 0 likes en el momento de la consulta, lo que indica que no hay validacion de la comunidad ni informes de uso en produccion.
- El modelo base genera imagenes de 32x32 pixeles; no es adecuado para resoluciones mayores sin tecnicas adicionales.

## Enlaces

- Hugging Face del LoRA: https://huggingface.co/ThalisAI/solstice-lunar-new-year-lora
- Modelo base Solstice 62M: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Text encoder alternativo Solstice Prism 60M: https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- LoRA de pixel art para Krea 2: https://huggingface.co/ThalisAI/Krea-2-Pixel-Art-LoRAs
- Todos los LoRA para Solstice 62M: https://huggingface.co/models?other=base_model:adapter:ThalisAI/solstice-62m-pixel-art
- Repositorio del autor (thalismind): https://github.com/thalismind
- Nodos de ComfyUI (Pixel Art Nodes): https://github.com/thalismind/comfyui-pixel-art-nodes
