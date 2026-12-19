# wrspatii/rupastra-3M

## Resumen

RUPASTRA Text-to-Image 3M es un modelo autoregresivo de generacion de texto a imagen desarrollado por el usuario wrspatii, disenado especificamente para producir personajes de pixel-art a partir de descripciones textuales. Con apenas 3.273.488 parametros unicos (aproximadamente 3,27 millones), se posiciona como una propuesta de generacion de imagenes de muy bajo coste computacional, entrenada desde cero sobre el dataset `m1guelpf/nouns`, compuesto por 49.859 muestras.

El modelo emplea una arquitectura Transformer personalizada denominada `RupastraFastForConditionalGeneration`, que combina Grouped Query Dual-Attention (GQDA) con 6 cabezas de consulta y 2 de clave-valor, embeddings rotatorios 2D multimodales (RoPE-2D), embeddings factorizados de bajo rango (r=64) con weight tying, KV-Cache estatico y muestreo Gumbel-Max fusionado. La salida es una imagen RGB de 64x64 pixeles, ampliable opcionalmente a 512x512 mediante interpolacion nearest-neighbor para preservar el aspecto pixel-art.

Su relevancia radica en explorar el limite inferior de parametros para generacion de imagenes: demuestra que es posible generar imagenes coherentes de 64x64 con solo 3,27 millones de parametros, lo que permite inferencia en hardware muy modesto y abre la puerta a experimentacion accesible en entornos de recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer autoregresivo personalizado con GQDA (Grouped Query Dual-Attention), RoPE-2D y embeddings factorizados |
| Parametros totales | 3.273.488 (~3,27 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 96 tokens combinados (32 texto + 64 parches de imagen) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

Especificaciones adicionales de la arquitectura:

| Componente | Configuracion |
|---|---|
| Capas Transformer | 6 |
| Dimension oculta (d_model) | 192 |
| Cabezas de atencion (query) | 6 |
| Cabezas de atencion (key-value) | 2 |
| Dimension feed-forward | 512 |
| Activacion feed-forward | SwiGLU |
| Rango de embedding factorizado | r = 64 |
| Longitud maxima de texto | 32 tokens |
| Rejilla latente de imagen | 16x16 (256 posiciones latentes) |
| Tamano de parche espacial | 2x2 |
| Rejilla de parches | 8x8 |
| Parches autoregresivos de imagen | 64 |
| Decoder de imagen | VQ-VAE (`CompVis/ldm-super-resolution-4x-openimages`, subcarpeta `vqvae`) |
| Tokenizador de texto | BPE personalizado |
| Resolucion de salida | 64x64 RGB (ampliable a 512x512 con NEAREST) |

## Arquitectura y entrenamiento

RUPASTRA emplea un Transformer autoregresivo personalizado con seis capas y dimension oculta de 192. La atencion utiliza Grouped Query Dual-Attention (GQDA) con 6 cabezas de consulta y 2 cabezas de clave-valor, una configuracion que reduce el coste de la KV-Cache manteniendo capacidad expresiva. La informacion posicional se gestiona mediante RoPE-2D multimodal, que codifica tanto posiciones de texto como espaciales de los tokens de imagen. Los embeddings son factorizados de bajo rango (r=64) y estan atados a la cabeza de salida (weight tying), lo que reduce el numero de parametros unicos.

La generacion de imagen se estructura en una rejilla latente de 16x16 (256 posiciones) agrupada en parches no solapados de 2x2, resultando en 64 parches autoregresivos. Con un maximo de 32 tokens de texto, la secuencia combinada alcanza 96 tokens. La decodificacion a pixeles se realiza con un VQ-VAE de `CompVis/ldm-super-resolution-4x-openimages`. Para la inferencia se usa KV-Cache estatico (reutilizacion de estados clave-valor) y muestreo Gumbel-Max fusionado. El entrenamiento se realizo desde cero sobre el dataset `m1guelpf/nouns` (49.859 muestras); no se dispone de informacion sobre el numero total de tokens de entrenamiento, la composicion detallada del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto a imagen autoregresiva de personajes pixel-art a 64x64 RGB.
- Ampliacion opcional a 512x512 mediante interpolacion nearest-neighbor para preservar el estilo pixel-art.
- Procesamiento de secuencias multimodales (texto + parches de imagen) con RoPE-2D.
- Generacion autoregresiva con KV-Cache estatico para reutilizacion de estados.
- Muestreo de tokens mediante Gumbel-Max fusionado.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo ingles.
- Capacidades especiales: no se documentan modos de pensamiento, vision de entrada ni audio.

## Casos de uso

- Generacion de sprites para videojuegos indie: el modelo produce personajes pixel-art de 64x64 a partir de prompts como "cat red body" o "robot blue body", adecuados como sprites base en prototipos de juegos 2D.
- Prototipado rapido de assets en entornos educativos: con solo 3,27 M de parametros, puede ejecutarse en portatiles o GPUs de gama baja, lo que lo hace idoneo para ensenar conceptos de generacion autoregresiva de imagenes.
- Generacion de avatares y iconos para comunidades: la salida a 64x64 ampliable a 512x512 con NEAREST permite crear avatares pixel-art con estetica retro para foros, bots o perfiles.
- Experimentacion en investigacion sobre modelos de bajo parametro: sirve como baseline para estudiar el limite inferior de parametros en generacion de imagenes y para comparar tecnicas como GQDA, RoPE-2D o embeddings factorizados.
- Generacion de ilustraciones para prototipos de interfaz: util para rellenar placeholders visuales en maquetas de aplicaciones con tematica retro o pixel-art.
- Pruebas de pipeline de inferencia con KV-Cache y muestreo Gumbel-Max: el modelo expone `generate_image_tokens()` y permite validar implementaciones de decodificacion autoregresiva eficiente en entornos de recursos limitados.
- Generacion de variaciones tematicas controladas: los ejemplos de la model card (gato rojo, robot azul, corona amarilla, pizza morada) muestran que el prompt permite controlar objeto y color, util para generar variantes de un mismo personaje.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye imagenes de ejemplo (gato rojo, robot azul, corona amarilla, pizza morada) pero indica explicitamente que no representan una evaluacion estandarizada de calidad. Tampoco se proporcionan metricas como FID, CLIP score ni comparativas cuantitativas.

## Requisitos de hardware

- VRAM estimada para inferencia: con 3,27 M de parametros, el modelo en precision completa (fp32) ocupa aproximadamente 13 MB de pesos; en fp16/bf16, unos 6,5 MB. El VQ-VAE decoder de `CompVis/ldm-super-resolution-4x-openimages` anade una huella adicional no cuantificada en la informacion disponible.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es sobrada; tambien es viable en CPU.
- Cabe en consumer GPU: si, en practicamente cualquier GPU consumer e incluso en CPU.
- Opciones de despliegue: la model card documenta carga via `transformers` con `AutoModel.from_pretrained(..., trust_remote_code=True)`, seguido de `model.tie_weights()` y `model.rebuild_buffers()`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: la model card incluye una tabla de "Inference Performance" con tiempos de generacion por hardware, pero el contenido esta truncado en la informacion disponible; no se pueden reportar cifras concretas.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparativas publicadas en la informacion proporcionada. Como referencia estructural, se comparan a continuacion caracteristicas objetivas frente a otros enfoques de generacion texto-a-imagen de bajo parametro, aunque los datos de rendimiento de los alternativas no estan verificados en esta ficha:

| Modelo | Parametros | Contexto / resolucion | Licencia | Notas |
|---|---|---|---|---|
| RUPASTRA 3M | 3,27 M | 96 tokens combinados; 64x64 RGB | Apache 2.0 | Autoregresivo, pixel-art, dataset Nouns |
| Alternativas de difusion ligeras | no disponible | no disponible | no disponible | No se dispone de datos verificados en la informacion proporcionada |
| Alternativas autoregresivas de imagen | no disponible | no disponible | no disponible | No se dispone de datos verificados en la informacion proporcionada |

## Limitaciones y advertencias

- Sesgos conocidos: el entrenamiento sobre `m1guelpf/nouns` limita el dominio a personajes pixel-art con estetica y vocabulario propios del dataset; no se documentan analisis de sesgo.
- Riesgo de alucinacion: al ser un modelo generativo autoregresivo de muy baja capacidad, puede producir imagenes incoherentes o que no correspondan al prompt; no se han publicado evaluaciones cuantitativas de fidelidad.
- Limitaciones de contexto o idioma: maximo de 32 tokens de texto y solo ingles; prompts mas largos o en otros idiomas no estan soportados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el decoder VQ-VAE proviene de `CompVis/ldm-super-resolution-4x-openimages`, cuyos terminos deben verificarse por separado.
- Caveats para produccion: requiere `trust_remote_code=True` y llamadas de inicializacion manual (`tie_weights()`, `rebuild_buffers()`); el repositorio tiene 0.0 GB reportados y 79 descargas, sin validacion comunitaria; la resolucion nativa es 64x64, insuficiente para muchos casos de produccion sin ampliacion; no se documentan cuantizaciones ni soporte en motores de inferencia estandar.

## Enlaces

- Hugging Face: https://huggingface.co/wrspatii/rupastra-3M
- Dataset: https://huggingface.co/datasets/m1guelpf/nouns
- Decoder VQ-VAE: https://huggingface.co/CompVis/ldm-super-resolution-4x-openimages
