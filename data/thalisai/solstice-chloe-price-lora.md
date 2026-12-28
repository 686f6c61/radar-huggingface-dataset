# ThalisAI/solstice-chloe-price-lora

## Resumen

Solstice Chloe Price LoRA es un adaptador de bajo rango (LoRA) para generacion de imagenes de pixel art sobre un modelo base de difusion de 62 millones de parametros, ThalisAI/solstice-62m-pixel-art. Lo desarrolla ThalisAI y se publica en Hugging Face con licencia Apache 2.0 para los pesos del adaptador. Su funcion es introducir un personaje concreto (Chloe Price, de *Life is Strange*) en el espacio de generacion de sprites 32×32, permitiendo prompts de texto que produzcan sprites y retratos consistentes del personaje con distintos atuendos y proporciones.

El adaptador se entrena a rango y alpha 16 sobre capas de atencion y MLP, incluidas los dos bloques de pixel de 32×32, y se reduce a rango 8 para su publicacion. El modelo base tiene 62M de parametros y pipeline text-to-image. La relevancia actual es que demuestra un flujo de personalizacion Ligero (LoRA de rango 8) sobre modelos de difusion pequenos especializados en pixel art, con preservacion previa del 50% para evitar el olvido de conceptos del modelo base.

No se dispone de datos de parametros del adaptador ni de contexto, idiomas o cuantizacion especificos del LoRA en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (bajo rango) sobre modelo base de difusion ThalisAI/solstice-62m-pixel-art |
| Parametros totales | No disponible (modelo base: 62M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en fp32 y bf16) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (pesos del adaptador) |
| Formato de pesos | safetensors (`chloe-price.safetensors` fp32, `chloe-price.bf16.safetensors` bf16) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 8 (entrenado inicialmente a rango y alpha 16 y reducido a rango 8 mediante el comando `reduce` del trainer de publicacion) aplicado sobre las capas de atencion y MLP del modelo base, incluyendo los dos bloques de pixel de 32×32 (`all+pix`). El entrenamiento usó sprites sinteticos generados con Krea 2 (cuerpo completo y retratos) con aproximadamente una decima parte reservada para validacion, 50% de preservacion previa (sprites ordinarios dibujados por el modelo base 1.0 sin el nombre del personaje), AdamW con tasa 2e-4 (100 pasos de warmup y luego constante), batch 16 y mirroring activado. Se completaron 5.000 de 5.000 pasos; la perdida de validacion paso de 0.1288 a 0.0715 (minimo 0.0711 en 4.250 pasos). En 156 sprites ordinarios no etiquetados la perdida cambio un +0.4% respecto al modelo base, lo que mide deriva y no fidelidad de semejanza.

Existe una version beta (d62-1211) entrenada hasta el paso 3.750 de 10.000, con su propia configuracion en el repositorio. No se especifican datos sobre la arquitectura interna del modelo base (tipo de transformer, mecanismo de difusion), el numero de tokens de entrenamiento ni el uso de RLHF/DPO.

## Capacidades

- Generacion de sprites pixel art de 32×32 y retratos del personaje Chloe Price a partir de prompts de texto.
- Control de proporciones mediante indicaciones como `game proportions` (cabeza mas grande y cuerpo mas corto) o `film proportions` (figura mas alta), y sin ninguna de ellas para retratos.
- Varios atuendos soportados: chaqueta negra sobre camiseta blanca con calavera y vaqueros azules; camiseta de tirantes blanca con calavera y vaqueros rotos; camisa de cuadros rojos y pantalones negros; chaqueta de campo oliva y pantalones cargo; vestido punk morado y botas negras; mono de natacion negro.
- Control de vistas y poses: cuerpo completo, retrato, de pie, caminando, vista frontal, vista lateral.
- El adaptador funciona tanto con el modo Regular (normal) como con Turbo del modelo base.
- No se especifica soporte de tool calling, agentes, capacidades multilingues, vision, audio ni modo de razonamiento.

## Casos de uso

- Generacion de sprites para videojuegos 2D: el adaptador permite producir sprites 32×32 coherentes del personaje en distintas vistas y poses, adecuado para prototipado rapido de assets en proyectos indie.
- Creacion de retratos y bustos para dialogos: los prompts de retrato frontal generan bustos del personaje con expresiones controlables (por ejemplo, sonriente o serio) para pantallas de conversacion.
- Variacion de atuendos para narrativa: los seis atuendos documentados permiten generar variaciones del personaje para escenas o capitulos distintos sin reentrenar.
- Integracion en pipelines de ComfyUI: el nodo LoRA de Pixel Art Nodes permite encadenar el adaptador con el modelo base para flujos de generacion por lotes.
- Exploracion de prompt embeddings: el adaptador se puede inspeccionar en el Solstice Embedding Atlas para analizar como se representan las indicaciones del personaje.
- Generacion programatica desde linea de comandos: el script `generate.py` del modelo base acepta `--lora` y `--seed`, lo que facilita la generacion reproducible por lotes con semillas fijas.
- Comparacion de deriva del modelo base: la preservacion previa del 50% permite evaluar como afecta el adaptador a prompts no relacionados mediante las hojas de control sin el nombre del personaje.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo base tiene 62M de parametros y el adaptador se ofrece en fp32 y bf16 (bf16 ocupa la mitad), por lo que el consumo deberia ser muy reducido, aunque no se da una cifra concreta.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible de forma explicita; por el tamano del modelo base (62M) y del LoRA (rango 8) es previsible que quepa en GPU de consumo, pero no se confirma en la informacion.
- Opciones de despliegue: ComfyUI mediante Pixel Art Nodes; linea de comandos con `generate.py` del modelo base; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de difusion).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Solstice Chloe Price LoRA | LoRA sobre difusion 62M | No disponible (base 62M) | No disponible | Apache 2.0 (adaptador) | Hugging Face |
| ThalisAI/solstice-62m-pixel-art | Modelo base de difusion | 62M | No disponible | No disponible en la informacion | Hugging Face |
| ThalisAI/Krea-2-Pixel-Art-LoRAs | LoRA de pixel art para Krea 2 | No disponible | No disponible | No disponible en la informacion | Hugging Face |

No se dispone de datos de rendimiento ni de contexto para establecer una comparacion cuantitativa. Las alternativas listadas son las referenciadas en la model card; no se identifican otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El personaje Chloe Price pertenece a *Life is Strange*; el repositorio no esta afiliado ni respaldado por Square Enix ni Dontnod Entertainment, y la licencia Apache 2.0 sobre los pesos del adaptador no concede derechos sobre el personaje, su nombre ni su semejanza.
- Uso comercial: deben revisarse las normas aplicables, y las licencias de Krea 2 y del pixel-art LoRA aplican por separado a esas herramientas.
- La guitarra puede cambiar de forma y un retrato sonriente puede exagerar los dientes; se recomienda un busto serio para expresiones mas contenidas.
- El adaptador se entreno con sprites sinteticos generados por Krea 2; no es una reproduccion fidelisima del personaje original y no se incluyen fotogramas del juego ni imagenes fuente.
- La metrica de perdida (+0.4% sobre sprites no etiquetados) mide deriva respecto al modelo base, no semejanza con el personaje.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion, idiomas soportados ni limitaciones de contexto.
- El repositorio tiene un tamano de 0.0 GB segun los metadatos, lo que puede indicar que los archivos de pesos no estan subidos o que el calculo no los refleja; conviene verificarlo antes de usar el adaptador.
- No se especifica el numero de parametros del adaptador ni los requisitos de hardware, por lo que las estimaciones de despliegue no estan confirmadas.

## Enlaces

- Hugging Face: https://huggingface.co/ThalisAI/solstice-chloe-price-lora
- Modelo base: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- LoRA Atlas: https://thalismind.github.io/solstice-lora-atlas/#lora=chloe-price
- Embedding Atlas: https://thalismind.github.io/solstice-embedding-atlas/
- Nodos de ComfyUI: https://github.com/thalismind/comfyui-pixel-art-nodes
- LoRA de pixel art para Krea 2: https://huggingface.co/ThalisAI/Krea-2-Pixel-Art-LoRAs
- Licencia: https://huggingface.co/ThalisAI/solstice-chloe-price-lora/blob/main/LICENSE
