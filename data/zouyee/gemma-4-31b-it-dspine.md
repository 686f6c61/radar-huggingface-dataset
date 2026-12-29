# zouyee/gemma-4-31B-it-DSpine

## Resumen

`zouyee/gemma-4-31B-it-DSpine` es un modelo borrador (*draft model*) de decodificacion especulativa, destilado a partir de `google/gemma-4-31B-it`, que no genera respuestas por si mismo: su funcion es proponer bloques de tokens en paralelo para que el modelo objetivo de 31B los verifique, acelerando la inferencia. Lo publica el autor `zouyee` en diciembre de 2026 bajo licencia Apache 2.0 y con un total de 2.851.080.192 parametros almacenados en pesos safetensors (tamano del repo: 11,4 GB).

Sigue la arquitectura DSpine (*adjacent-causal block-parallel*), descrita en arXiv:2609.36173, con un backbone de 5 capas causales GQA de dimension oculta 5376, 32 cabezas y 16 cabezas KV, mas un puente de codigo (*code bridge*) de 1024 entradas que condiciona la propuesta del borrador con la salida del modelo objetivo. Esta pensado para el runtime `dmlx` nativo sobre Metal en Apple Silicon (`is_dspine=1`) y es compatible con el contrato de checkpoint del DSpine de Tencent (`dspine_mlx` / `sglang_dspine`).

Es relevante porque la decodificacion especulativa es una de las pocas tecnicas que reduce la latencia de decodificacion sin cambiar la distribucion final de salida: el modelo objetivo verifica los tokens propuestos y solo se aceptan los que coinciden. Un borrador destilado de 2,85B de pesos frente a un objetivo de 31B ofrece una ratio de compresion de aproximadamente 10,9x en parametros, lo que puede permitir aceleraciones notables en equipos Apple Silicon donde un modelo de 31B a 4 bits ya ocupa una fraccion importante de la memoria unificada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DSpine (*adjacent-causal block-parallel speculative draft*): backbone de 5 capas causales GQA + puente de codigo condicionado por el objetivo |
| Parametros totales | 2.851.080.192 (pesos completos segun metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; la card solo menciona la integracion con `dmlx` y `sglang_dspine`) |
| Idiomas soportados | no disponible (depende del modelo objetivo `google/gemma-4-31B-it`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria MLX) |
| Modelo objetivo | `google/gemma-4-31B-it` (`target_layer_ids = [1, 17, 29, 47, 59]`) |
| Dimensiones del borrador | `H=5376`, `I=21504`, `nh=32`, `nkv=16`, `hd=256` |
| Puente de codigo | `code_size=1024`, `rank=512`, `head_topk=16`, `block_size=8` |
| Tamano del repositorio | 11,4 GB |
| Libreria / runtime | `mlx` (Metal nativo via `dmlx`, flag `is_dspine=1`) |
| Descargas / likes | 46 / 0 |
| Fecha de creacion | 2026-12-26 |
| Pipeline | no disponible |

## Arquitectura y entrenamiento

El modelo implementa una propuesta especulativa por bloques de tamano 8 (`block_size=8`) usando causalidad adyacente en lugar de causalidad estricta, de modo que las 5 capas del borrador pueden calcular en paralelo la propuesta de un bloque entero. El backbone GQA de 5 capas (dimension oculta 5376, 32 cabezas de atencion, 16 cabezas KV, dimension de cabeza 256, dimension intermedia FFN 21504) se refina mediante un puente de rango 512 sobre un espacio de codigo de 1024 entradas y una seleccion top-16 de cabezas del modelo objetivo.

Las caracteristicas del modelo objetivo se extraen de las capas `[1, 17, 29, 47, 59]` de `google/gemma-4-31B-it`, que actuan como entrada condicionante del borrador. El entrenamiento es 100% on-policy sobre autogeneracion con la plantilla de chat y emplea una destilacion en dos pasadas: una pasada 1 con entropia cruzada causal paralela y una pasada 2 con entropia cruzada de refinamiento *last-write* con profesor forzado (teacher forcing) exacto del emisor. El pipeline de destilacion y el runtime Metal asociado se publican en el repositorio `dmlx`.

## Capacidades

- Generacion de propuestas de tokens en paralelo (bloques de 8) para decodificacion especulativa con el modelo objetivo `google/gemma-4-31B-it`.
- No es un modelo de chat autonomo: su salida no debe usarse como respuesta final sin verificacion del modelo objetivo.
- Verificacion de hipotesis por bloque: el objetivo valida los tokens propuestos y acepta o descarta el sufijo inconsistente.
- Compatible con el contrato de checkpoint DSpine de Tencent (`dspine_mlx` / `sglang_dspine`) y con el runtime Metal `dmlx` con `is_dspine=1`.
- Capacidades multilingues, vision, tool calling y razonamiento: no disponibles para el borrador; dependen del modelo objetivo.
- Ejecucion optimizada para Apple Silicon mediante MLX y Metal.

## Casos de uso

- Aceleracion de inferencia local de `gemma-4-31B-it` en Apple Silicon: el borrador propone bloques de 8 tokens, el modelo de 31B los verifica y el resultado final es identico al de la decodificacion autoregresiva. Es el caso de uso principal dado que el checkpoint esta disenado para el runtime `dmlx` con Metal nativo.
- Servidores de desarrollo con `sglang_dspine`: al ser compatible con el contrato de checkpoint de Tencent DSpine, se puede integrar en un motor SGLang que soporte el formato `dspine_mlx` para servir el modelo objetivo con latencia reducida.
- Evaluacion de tecnicas de decodificacion especulativa: sirve como punto de referencia reproducible con un checkpoint destilado frente a un borrador generico, con puente de codigo y seleccion top-16.
- Inferencia interactiva en portatiles con memoria unificada: al sumar solo 2,85B de pesos al objetivo, el coste de memoria del borrador es una fraccion pequena del total y permite mantener tiempos de respuesta aceptables en chats multi-turno.
- Sistemas de generacion de codigo asistida en local: sobre el objetivo (que soporta razonamiento y codigo), el borrador acelera la produccion de completados largos, donde la decodificacion especulativa tiene mayores ganancias al ser mas aceptable el prefijo propuesto.
- Investigacion en destilacion on-policy: la receta de dos pasadas (CE paralela + refinamiento *last-write*) puede replicarse sobre otros modelos base de tamano similar para obtener borradores especificos de dominio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tasas de aceptacion (*acceptance rate*), aceleraciones (*speedup*) ni comparativas con otros borradores.

## Requisitos de hardware

- El checkpoint es un modelo borrador de 2,85B parametros con 11,4 GB en safetensors (pesos completos en precision de entrenamiento). Ademas del borrador, hay que cargar el modelo objetivo `gemma-4-31B-it`, cuyo requisito de memoria no se detalla en la informacion disponible.
- Plataforma objetivo: Apple Silicon con Metal, mediante la libreria `mlx` y el runtime `dmlx` (`is_dspine=1`). No hay indicacion de soporte para CUDA en esta ficha.
- Opciones de despliegue: `dmlx` (nativo Metal) y `sglang_dspine` / `dspine_mlx` por compatibilidad de contrato de checkpoint. No se mencionan GGUF, llama.cpp, Ollama, vLLM ni TGI.
- VRAM estimada: no disponible. La memoria total dependera del modelo objetivo cargado y de la cuantizacion que aplique el runtime, no solo del borrador.
- Latencia y throughput: no disponibles; la card no publica tasas de aceptacion ni aceleraciones medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Funcion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `zouyee/gemma-4-31B-it-DSpine` | 2.851.080.192 | no disponible | Borrador especulativo DSpine para `gemma-4-31B-it` | Apache 2.0 | Hugging Face, 46 descargas |
| Borradores especulativos genericos (p. ej. variantes de tamano ~1-3B) | ~1-3B | no disponible | Borrador de uso general | variable | no disponible en esta busqueda |
| `google/gemma-4-31B-it` | ~31B (no disponible exacto) | no disponible | Modelo objetivo, uso generativo general | no disponible | Hugging Face (referenciado como base) |

No se dispone de datos suficientes en la informacion proporcionada para comparar tasas de aceptacion o aceleracion frente a otros borradores.

## Limitaciones y advertencias

- El modelo no es utilizable como generador autonomo: solo produce propuestas que el modelo objetivo debe verificar. Usarlo sin el objetivo introduce riesgo de alucinacion y salida incorrecta.
- No hay datos publicados sobre sesgos, cobertura idiomatica ni limitaciones de contexto del borrador; hereda indirectamente las del modelo objetivo en cuanto a calidad de la salida final.
- La licencia Apache 2.0 aplica al propio checkpoint, pero `google/gemma-4-31B-it` tiene su propia licencia (no detallada en esta ficha). Es obligatorio revisar los terminos del modelo base antes de uso comercial conjunto.
- Fuerte dependencia del runtime: el checkpoint quedo destilado para `dmlx` (Metal) y para el contrato `dspine_mlx` / `sglang_dspine`. Su uso fuera de esas rutas puede degradar la tasa de aceptacion o ser incompatible.
- `target_layer_ids` y la configuracion del puente de codigo estan ajustados a `gemma-4-31B-it`; usar el borrador con otro modelo objetivo o con otra version del mismo invalida la destilacion.
- Repositorio con 0 likes y 46 descargas en el momento de la consulta: no hay evidencia de comunidad ni de pruebas independientes.
- La etiqueta `qwen3` aparece en los tags del Hub sin explicacion en la model card; conviene no asumir arquitectura Qwen.
- No hay informacion sobre cuantizaciones soportadas, ni sobre comportamiento con contexto largo, ni sobre estabilidad numerica en Metal.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zouyee/gemma-4-31B-it-DSpine
- Repositorio del pipeline de destilacion y runtime Metal (`dmlx`): https://github.com/zouyee/dmlx
- Articulo de la arquitectura DSpine (arXiv:2609.36173): https://arxiv.org/abs/2609.36173
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
