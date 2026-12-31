# ThalisAI/solstice-judy-alvarez-lora

## Resumen

Solstice Judy Alvarez LoRA es un adaptador de bajo rango (LoRA) para generacion de texto a imagen en pixel art, desarrollado por ThalisAI y entrenado sobre el modelo base Solstice 62M, un difusor ligero de 62 millones de parametros especializado en sprites de 32x32 pixeles. El adaptador permite generar la personaje Judy Alvarez en estilo pixel art, con fidelidad de identidad lo suficientemente consistente como para sostener un rasgo caracteristico a 32 pixeles de resolucion: el flequillo rosado y verde.

El problema que resuelve es la generacion de personajes concretos con identidad estable en un modelo de tamano muy reducido, donde los adaptadores tradicionales suelen perder los rasgos distintivos. El LoRA se entreno con el metodo de preservacion previa al 50 por ciento, de modo que el modelo base mantiene su comportamiento en prompts no relacionados, y es compatible simultaneamente con las variantes Regular y Turbo del modelo base, asi como con tres codificadores de texto distintos (Prism 60M, Prism 140M y T5Gemma 2B).

Es relevante ahora porque demuestra que es posible obtener control de personaje en un difusor de 62M parametros con un adaptador publicado en safetensors a rango 16 completo, algo poco habitual en el ecosistema, y porque abre la puerta a pipelines de generacion de assets pixel art en hardware muy modesto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre difusor de pixel art Solstice 62M; rango y alpha 16 en capas de atencion y MLP, incluyendo dos bloques de pixel 32x32 |
| Parametros totales | No disponible (adaptador LoRA; el modelo base tiene 62M) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (modelo text-to-image; la longitud depende del codificador de texto) |
| Tipos de cuantizacion | No disponible; pesos publicados en fp32 y bf16 |
| Idiomas soportados | No disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (`judy-alvarez.safetensors` en fp32 y `judy-alvarez.bf16.safetensors` en bf16) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Solstice 62M, un modelo de difusion text-to-image de 62 millones de parametros orientado a sprites y retratos de 32x32 pixeles. El LoRA se entreno con rango y alpha 16 sobre capas de atencion y MLP, incluyendo dos bloques de pixel de 32x32 (configuracion denominada `all+pix`), y se publica a su rango completo de entrenamiento sin compresion posterior. El objetivo de entrenamiento combino preservacion previa al 50 por ciento: la mitad de las muestras eran sprites ordinarios generados por el modelo base 1.0 sin el nombre del personaje.

Los datos de entrenamiento son sprites y retratos sinteticos generados con Krea 2, con aproximadamente un diez por ciento reservado para validacion. El optimizador fue AdamW con tasa de aprendizaje 2e-4, 100 pasos de calentamiento y decaimiento constante despues, tamano de lote 16 y aumento por espejo activado. Cada leyenda de entrenamiento se codifico con uno de tres codificadores de texto elegido al azar: T5Gemma 2B para la mitad de las filas, Prism 60M para una cuarta parte y Prism 140M para la otra cuarta parte. El entrenamiento se completo hasta el paso 5.000 de 5.000, con una perdida de validacion que descendio de 0,1638 a 0,1026 (minimo de 0,1019 en el paso 4.500). Sobre 156 sprites ordinarios del modelo base sin el nombre, la perdida cambio un +1,5 por ciento respecto al base.

## Capacidades

- Generacion de sprites pixel art de cuerpo completo y retratos a 32x32 pixeles con la identidad de Judy Alvarez.
- Control de proporciones mediante prefijos de prompt: `game proportions` (cabeza mas grande y cuerpo mas corto), `film proportions` (figura mas alta) y ningun prefijo para retratos.
- Seis conjuntos de vestuario documentados: camiseta blanca y peto negro, chaleco negro y pantalon oscuro, chaqueta bomber turquesa y vaqueros grises, sudadera morada y pantalon corto negro, minivestido negro de cuero y bano azul de dos piezas.
- Vistas controlables por prompt: frontal, trasera, lateral izquierdo y retrato.
- Generacion con el objeto tableta en las manos del personaje, con mejor resultado a la altura de la cintura.
- Compatibilidad con las variantes Regular y Turbo del modelo base, con y sin pasos reducidos.
- Compatibilidad con los codificadores de texto Prism 60M, Prism 140M y T5Gemma 2B.
- Fuerza de adaptador recomendada de 1.0 como punto de partida, con la etiqueta `Judy Alvarez` en primera posicion del prompt.
- No disponible: capacidades multilingues, tool calling, agentes y razonamiento multi-paso, por tratarse de un modelo text-to-image.

## Casos de uso

- Generacion de hojas de personaje para videojuegos indie: el adaptador produce la misma identidad en cinco vistas (frontal, trasera, lateral y retrato) y en seis vestuarios, lo que permite montar sprite sheets coherentes con el mismo seed y prompt base cambiando solo el vestuario.
- Prototipado rapido de assets pixel art en 32x32: al ser un modelo de 62M parametros y usar la variante Turbo de 20 pasos, permite iterar sobre prompts en hardware de consumo en cuestion de segundos y validar direcciones visuales antes de encargar arte final.
- Integracion en ComfyUI: el nodo LoRA de Pixel Art Nodes permite cargar el adaptador dentro de un grafo de nodes existente, habilitando flujos de generacion por lotes con control de seed y de vestuario.
- Generacion de retratos para fichas de personaje: el prompt de retrato devuelve un busto mas que un recorte facial ajustado, adecuado para avatares y dialogos de juego en pixel art.
- Pruebas de preservacion de estilo en notebooks: el entrenamiento con preservacion previa al 50 por ciento hace que la perdida sobre sprites no relacionados solo cambie un +1,5 por ciento, lo que permite usar este adaptador como ejemplo de referencia para evaluar el impacto de LoRA sobre un modelo base pequeno.
- Investigacion sobre control de personaje en modelos de baja capacidad: el rango 16 publicado sin compresion y las metricas de validacion publicadas lo hacen util como linea base para comparar estrategias de LoRA en difusores de decenas de millones de parametros.
- Generacion de assets con vestuario especifico: los seis vestuarios documentados cubren escenarios de juego, cine y piscina, de modo que un pipeline puede seleccionar vestuario por etiqueta de prompt sin reentrenar el adaptador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los unicos datos cuantitativos de la model card son de entrenamiento: perdida de validacion de 0,1638 a 0,1026 (minimo de 0,1019 en el paso 4.500) y un cambio de +1,5 por ciento sobre 156 sprites del modelo base sin el nombre del personaje.

## Requisitos de hardware

- VRAM estimada: el modelo base tiene 62M parametros, por lo que la inferencia cabe en cualquier GPU de consumo; el adaptador LoRA en fp32 o bf16 supone un incremento minimo sobre el base. No se publican cifras exactas de VRAM.
- GPU recomendadas: no se especifican; por tamano, cualquier GPU de consumo con soporte PyTorch es suficiente.
- GPU de consumo: cabe previsiblemente en GPU de consumo de gama media y baja; no disponible la lista concreta.
- Opciones de despliegue: script `generate.py` del repositorio del modelo base, y nodo LoRA de Pixel Art Nodes para ComfyUI. No se documenta vLLM, llama.cpp, Ollama ni TGI (el modelo es text-to-image, no un LLM).
- Latencia y throughput: no disponible; la model card indica que la variante Turbo usa 20 pasos y es mas rapida que la variante Regular con T5Gemma 2B.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Solstice Judy Alvarez LoRA (ThalisAI) | Adaptador LoRA rango 16 sobre base de 62M | No disponible | Sin benchmarks publicados; perdida de validacion de 0,1026 | apache-2.0 | Hugging Face |
| Solstice 62M pixel art (ThalisAI) | 62M | No disponible | Sin benchmarks publicados; es el modelo base sobre el que se mide el +1,5 por ciento de la perdida | No disponible en la informacion proporcionada | Hugging Face |
| No disponibles | - | - | - | - | - |

No se dispone de informacion sobre modelos comparables alternativos en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos. El entrenamiento usa sprites sinteticos generados por Krea 2, lo que introduce el sesgo del generador de datos.
- Riesgo de alucinacion: no se reporta. En generacion de imagen el riesgo equivale a deriva de identidad cuando se usa una fuerza de adaptador distinta de 1.0.
- Fuga de atributos a prompts no relacionados: la propia model card documenta que, sin el nombre del personaje en el prompt, la mujer anonima con peto negro adquiere una mecha verde en el pelo y la segunda manzana gana motas verdes. Es un efecto medible del adaptador y debe tenerse en cuenta en prompts generales.
- Limitacion de resolucion: el modelo esta pensado para 32x32 pixeles, por lo que no es adecuado para resoluciones mayores sin reentrenamiento o superresolucion.
- Limitacion del prompt de retrato: devuelve un busto y no un recorte facial ajustado.
- Limitacion del objeto tableta: solo da un resultado correcto a la altura de la cintura.
- Hebras rosadas y verdes: el rasgo distintivo del personaje se mantiene entre vestuarios, pero no se documenta su tasa de exito.
- Restricciones de licencia: apache-2.0, uso comercial permitido con atribucion. El codificador de texto T5Gemma 2B es una descarga con acceso restringido (gated), por lo que su uso en produccion requiere aceptar la licencia correspondiente.
- Advertencias de produccion: el adaptador se publica a rango 16 completo sin compresion; la calidad con el modelo Regular y T5Gemma 2B es superior a la del Turbo con Prism 60M, a costa de velocidad y de una dependencia adicional con acceso restringido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ThalisAI/solstice-judy-alvarez-lora
- Modelo base Solstice 62M: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Codificador de texto Solstice Prism 60M: https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- LoRA Atlas: https://thalismind.github.io/solstice-lora-atlas/#lora=judy-alvarez
- Embedding Atlas: https://thalismind.github.io/solstice-embedding-atlas/
- Pixel Art Nodes para ComfyUI: https://github.com/thalismind/comfyui-pixel-art-nodes
