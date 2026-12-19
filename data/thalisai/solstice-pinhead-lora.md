# ThalisAI/solstice-pinhead-lora

## Resumen
Solstice Pinhead LoRA es un adaptador LoRA para generacion text-to-image especializado en sprites y retratos pixel art de 32×32 del personaje Pinhead (de la franquicia Hellraiser). Lo desarrolla ThalisAI y se monta sobre el modelo base ThalisAI/solstice-62m-pixel-art, un modelo de difusion de 62 millones de parametros orientado a generar sprites RGBA a su tamano real.

El adaptador permite incorporar el personaje a hojas de sprites con tres conjuntos de ropa predefinidos y controles de proporciones (game proportions, film proportions o retrato sin modificador). Se activa colocando el token Pinhead al inicio del prompt, con una fuerza recomendada de 1.0. Su relevancia radica en que demuestra un flujo de entrenamiento ligero (rango 16, 61 sprites sinteticos) sobre un modelo base pequeno, lo que reduce los requisitos de computo frente a adaptadores sobre modelos de miles de millones de parametros.

El adaptador se distribuye en formato safetensors (FP32 y BF16) bajo licencia Apache 2.0, aunque la licencia no cubre los derechos sobre el personaje ni su nombre.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelo de difusion text-to-image |
| Parametros totales | No disponible (rango 16 y alpha 16 en capas de atencion y MLP; el modelo base tiene 62M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo text-to-image) |
| Tipos de cuantizacion | FP32 y BF16 (pesos del adaptador) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (los pesos del adaptador; no cubre derechos del personaje) |
| Formato de pesos | safetensors (pinhead.safetensors en FP32, pinhead.bf16.safetensors en BF16) |

## Arquitectura y entrenamiento
El adaptador es un LoRA de rango y alpha 16 aplicado a las capas de atencion y MLP del modelo base Solstice 62M, un generador text-to-image de 62 millones de parametros que produce sprites RGBA de 32×32 a su tamano real. El entrenamiento se realizo sobre 70 sprites sinteticos generados con Krea 2: 61 de entrenamiento (incluidos 21 retratos) y 9 reservados para validacion, con un 50% de prior preservation para limitar el olvido del modelo base.

Se selecciono el paso 1.250 de un total de 2.000. La perdida de validacion descendio de 0.1415 a 0.0888. La perdida no activada (untriggered) sobre 256 sprites ordinarios cambio un +3.78% respecto al modelo base, metrica que el autor presenta como medida de deriva y no como puntuacion de parecido. El adaptador apunta al checkpoint d62-1211 del modelo base y funciona con el sampler Regular; el cargador de LoRA de Solstice tambien admite Turbo sobre esta familia de modelos base.

## Capacidades
- Generacion text-to-image de sprites pixel art de 32×32 con el personaje Pinhead.
- Tres conjuntos de ropa controlables por prompt: black high-collared leather coat, charcoal tailored suit y crimson military coat with a standing collar.
- Control de proporciones mediante modificadores de prompt: game proportions (figura mas rechoncha), film proportions (figura mas alta) o ninguno para retratos.
- Generacion de vistas traseras y retratos, segun la galeria de muestra.
- Activacion por token Pinhead al inicio del prompt, con fuerza recomendada de 1.0.
- Integracion con el nodo LoRA de Pixel Art Nodes para ComfyUI.
- No dispone de soporte de tool calling, agentes ni capacidades multilingues documentadas (es un modelo de imagen).

## Casos de uso
- Creacion de hojas de sprites para videojuegos: el adaptador genera sprites de 32×32 en tres outfits y proporciones distintas, lo que permite poblar un sprite sheet con un personaje consistente sin modelado manual.
- Retratos de personaje para dialogos o interfaces: con el prompt sin modificador de proporciones se obtienen retratos de 32×32, utiles para cuadros de dialogo en juegos retro.
- Prototipado rapido de assets en un pipeline indie: al ejecutarse sobre un modelo base de 62M, la generacion es viable en hardware modesto y permite iterar sobre variantes de vestuario con cambios de prompt.
- Generacion de datasets sinteticos etiquetados: el mismo flujo de entrenamiento del autor (sprites sinteticos con prompts controlados) sirve para producir conjuntos de imagenes etiquetadas para entrenar otros adaptadores o clasificadores.
- Pruebas de concepto de LoRA sobre modelos pequenos: el adaptador es un ejemplo reproducible de entrenamiento de rango 16 con prior preservation al 50%, util como referencia para experimentos de investigacion.
- Integracion en ComfyUI mediante Pixel Art Nodes: permite encadenar el LoRA con otros nodos de postprocesado o generacion por lotes dentro de un grafo de ComfyUI.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta metricas de entrenamiento: perdida de validacion de 0.1415 a 0.0888 en el paso 1.250 y un cambio de +3.78% en la perdida no activada sobre 256 sprites ordinarios respecto al modelo base.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explicita; al tratarse de un adaptador sobre un modelo base de 62M de parametros, los requisitos son bajos y compatibles con GPU de consumo.
- GPU recomendadas: no disponibles en la informacion proporcionada; por el tamano del modelo base, cualquier GPU consumer moderna deberia ser suficiente.
- Cabe en GPU consumer: si, previsiblemente, dado el tamano del modelo base (62M), aunque no se especifican modelos concretos.
- Opciones de despliegue: script generate.py del repositorio del modelo base (con flag --lora), nodo LoRA de Pixel Art Nodes para ComfyUI. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de difusion de imagen).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Solstice Pinhead LoRA | LoRA sobre difusion text-to-image | No disponible (base 62M) | No aplica | Apache 2.0 (pesos) | Hugging Face |
| ThalisAI/solstice-2b-lora | LoRA sobre difusion text-to-image | No disponible (base 2B) | No aplica | No disponible | Hugging Face |
| Pinhead Female (Tensor.Art) | LoRA SD 1.5 | No disponible (base SD 1.5) | No aplica | No disponible | Tensor.Art |

El adaptador de ThalisAI se diferencia de las alternativas por apoyarse en un modelo base de 62M (frente a SD 1.5 o una base de 2B), lo que reduce el coste de inferencia y entrenamiento, y por estar orientado especificamente a sprites de 32×32 en lugar de imagenes de mayor resolucion.

## Limitaciones y advertencias
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no aplica en el sentido textual, pero el autor advierte que los perfiles estrictos (strict profiles) no son consistentes.
- Limitaciones de contexto o idioma: no disponibles; los prompts de ejemplo estan en ingles.
- Restricciones de licencia: la licencia Apache 2.0 cubre los pesos del adaptador, pero no otorga derechos sobre el personaje Pinhead, su nombre ni su imagen (personaje de Hellraiser). El proyecto no esta afiliado ni respaldado por los titulares de derechos.
- Caveat para produccion: se recomienda fuerza 1.0 y colocar Pinhead primero en el prompt; los pines se leen mejor a esa fuerza, especialmente en retratos. El adaptador apunta al checkpoint d62-1211 y las muestras se generaron con el sampler Regular.
- El cambio de +3.78% en la perdida no activada es una medida de deriva, no una puntuacion de parecido, segun el propio autor.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y un tamano de 0.0 GB reportado.

## Enlaces
- Hugging Face: https://huggingface.co/ThalisAI/solstice-pinhead-lora
- Modelo base: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- LoRA Atlas: https://thalismind.github.io/solstice-lora-atlas/
- Embedding Atlas: https://thalismind.github.io/solstice-embedding-atlas/
- Pixel Art Nodes (ComfyUI): https://github.com/thalismind/comfyui-pixel-art-nodes
- Solstice 2B LoRA: https://huggingface.co/ThalisAI/solstice-2b-lora
- Pinhead Female (Tensor.Art): https://tensor.art/models/651430106805377455
