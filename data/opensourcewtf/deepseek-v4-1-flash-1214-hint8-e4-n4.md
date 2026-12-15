# OpensourceWTF/DeepSeek-V4.1-Flash-1214-HINT8-E4-N4

## Resumen

DeepSeek-V4.1-Flash-1214-HINT8-E4-N4 es un pack cuantizado del modelo de mezcla de expertos (MoE) DeepSeek-V4.1-Flash-1214 de DeepSeek, publicado por el usuario OpensourceWTF el 15 de diciembre de 2026. No es un modelo entrenado desde cero, sino una conversión de los pesos originales para servirlos con el plugin `nvfp4_ds41` de mlx-serve, un servidor de LLM para Apple Silicon, sobre un Mac con M5 Ultra y 512 GB de memoria unificada.

El pack combina tres componentes: un tronco (todas las matrices fuera de los expertos enrutados y de las tablas de n-gramas) en MXFP8 con una copia int8 adicional en formato HINT8-RF para prefill; expertos enrutados en MXFP4 con los mismos bytes que la versión original; y las dos tablas de n-gramas (Engram) de las capas 1 y 14, re-cuantizadas de FP8 a un formato propietario de 4 bits por fila denominado HINT4XL. La cabeza LM se mantiene en BF16.

Su relevancia es limitada por ahora: el repositorio solo contiene la model card y la licencia, la subida está en curso y el plugin no es público. Los datos de tamaño en disco, precisión (KLD) y velocidad están pendientes de medición, por lo que la ficha refleja únicamente lo que el autor documenta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) de DeepSeek, con tablas de n-gramas Engram en las capas 1 y 14 |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el autor reporta una medición a 32.768 tokens) |
| Tipos de cuantizacion | MXFP8 (tronco), MXFP4 (expertos enrutados), HINT8-RF (copia int8 del tronco), HINT4XL (tablas de n-gramas), BF16 (cabeza LM) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (con archivos `model-mxfp8-scales.safetensors` y `hint8/trunk.safetensors`), configuración JSON y `draft-vocab.txt` |

## Arquitectura y entrenamiento

El modelo base es DeepSeek-V4.1-Flash-1214, un modelo de mezcla de expertos de DeepSeek. Esta ficha describe un pack derivado, no un entrenamiento nuevo: no se documentan datos de entrenamiento, número de tokens, composición del dataset ni fases de RLHF o DPO, porque el autor solo publica detalles de conversión y cuantización.

La conversión re-etiqueta los tensores y añade archivos de escalas para que el plugin pueda leerlos. El tronco se almacena en MXFP8 (códigos FP8 E4M3 con una escala de potencia de dos por cada 32 valores de una fila), mientras que la versión original usa una escala por cada baldosa de 32×32. Los expertos enrutados se conservan en MXFP4 con los mismos bytes. La innovación principal es la copia int8 en HINT8-RF: 100 matrices de pesos de las capas 0 a 19, con rotación Hadamard de 256 puntos, códigos int8 y una escala f32 por fila (2.569.011.200 bytes de códigos y 3.952.640 bytes de escalas), que el plugin emplea solo en prefill para pasadas de 1.024 tokens o más. Las tablas Engram de las capas 1 y 14 pasan de FP8 (unos 101,4 GB cada una) a HINT4XL, un cambio con pérdida cuya KLD está pendiente. También se incluye `draft-vocab.txt`, el vocabulario del borrador integrado DSpark de DeepSeek.

## Capacidades

- Generación de texto y razonamiento: heredadas del modelo base DeepSeek-V4.1-Flash-1214, sin detalle publicado en esta ficha.
- Mezcla de expertos con enrutado disperso, lo que reduce el coste de inferencia por token.
- Tablas de n-gramas Engram en las capas 1 y 14, orientadas a memorización de secuencias largas.
- Decodificación especulativa mediante el borrador integrado DSpark (se incluye su vocabulario).
- Prefill acelerado en int8 sobre las unidades de enteros de los aceleradores neuronales de la GPU, en pasadas de 1.024 tokens o más.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling, agentes y visión: no disponible.

## Casos de uso

- Servicio local de LLM en Apple Silicon: el pack está diseñado para mlx-serve con el plugin `nvfp4_ds41`, de modo que un Mac con M5 Ultra y 512 GB de memoria unificada puede servir el modelo sin GPU dedicada.
- Prefill de prompts largos: la copia int8 HINT8-RF acelera las pasadas de prefill de 1.024 tokens o más en las capas 0 a 19, útil en cargas con documentos extensos.
- Generación con contexto de 32.768 tokens: el autor midió 327,1 GB de memoria pico a esa longitud con las tablas Engram en FP8 sobre la ruta de pesos `ssd`, lo que permite trabajar con ventanas de contexto amplias en una sola máquina.
- Decodificación especulativa: el borrador DSpark incluido puede reducir la latencia de generación en escenarios interactivos, siempre que el plugin lo soporte.
- Evaluación de cuantización: el pack sirve para estudiar el impacto de HINT4XL y HINT8-RF frente a la versión FP8 original, comparando KLD y velocidad cuando el autor publique las mediciones.
- Investigación reproducible: al conservar los valores originales en tronco y expertos, permite reproducir resultados de DeepSeek-V4.1-Flash-1214 con una huella de memoria menor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica que los datos de precisión (KLD de las tablas HINT4XL), tamaño en disco y velocidad están pendientes; solo reporta una medición de memoria pico de 327,1 GB a 32.768 tokens de contexto con las tablas Engram en FP8 sobre la ruta `ssd`, realizada sobre la versión original de DeepSeek en el layout nativo del plugin, no sobre este pack.

## Requisitos de hardware

- VRAM/memoria unificada: el autor reporta 327,1 GB de memoria pico a 32.768 tokens de contexto con las tablas Engram en FP8 sobre la ruta `ssd`; el valor para este pack está pendiente.
- GPU recomendada: Mac con Apple M5 Ultra y 512 GB de memoria unificada, según el autor.
- GPU de consumo: no disponible; el pack está orientado a Apple Silicon, no a GPU NVIDIA o AMD.
- Despliegue: mlx-serve con el plugin `nvfp4_ds41` (en CommunityServe), que aún no es público. El modo int8 se activa con el marcador `hint8_trunk` en `config.json`; para desactivarlo se usan las variables `NVFP4_DS41_PRECISION=lossless` y `NVFP4_DS41_HEAD8=0`.
- Latencia y throughput: pendientes de medición en la compilación del plugin que fija el pull request.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables ni datos de rendimiento de alternativas.

## Limitaciones y advertencias

- El repositorio solo contiene la model card y la licencia; los archivos del pack se subirán tras validar sus checksums y todavía no se puede servir.
- El plugin `nvfp4_ds41` y el ajuste del kernel TurboNAX no son públicos, por lo que el pack no es utilizable de forma autónoma.
- Las tablas de n-gramas Engram se re-cuantizan de FP8 a HINT4XL con pérdida; su KLD está pendiente y no se ha medido la precisión del pack completo.
- El tamaño en disco y la velocidad están pendientes de medición.
- Sesgos conocidos y riesgo de alucinación: no disponibles en la información proporcionada.
- Idiomas soportados: no disponibles.
- Licencia MIT, sin restricciones conocidas para uso comercial, aunque el plugin necesario no está publicado.
- Requiere hardware Apple Silicon de gama alta (M5 Ultra, 512 GB de memoria unificada), lo que limita su despliegue a entornos muy específicos.

## Enlaces

- Hugging Face: https://huggingface.co/OpensourceWTF/DeepSeek-V4.1-Flash-1214-HINT8-E4-N4
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- mlx-serve: https://github.com/ddalcu/mlx-serve
