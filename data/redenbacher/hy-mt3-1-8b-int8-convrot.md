# redenbacher/Hy-MT3-1.8B-int8-convrot

## Resumen

Hy-MT3-1.8B-int8-convrot es una cuantizacion a int8 del modelo de traduccion automatica tencent/Hy-MT3-1.8B, publicada por el usuario redenbacher. El modelo base lo desarrolla Tencent y esta disenado especificamente para traduccion multilingue (pipeline `translation`), con soporte para mas de 90 idiomas. Esta version reduce el peso de los pesos de 3,6 GB (bf16) a 1,8 GB mediante una tecnica de cuantizacion int8 con rotacion Hadamard por grupos de 256 elementos, denominada ConvRot.

La relevancia de esta ficha radica en que demuestra que es posible cuantizar a int8 un modelo de traduccion denso de 1.800 millones de parametros manteniendo practicamente intacta la calidad (chrF++ de 48,50 frente a 48,43 del original bf16), con tan solo 1,7 GiB de VRAM para los pesos. Sin embargo, no es un checkpoint compatible directamente con `transformers`: requiere un cargador especifico que entienda las capas ConvRot.

El modelo conserva la licencia Apache-2.0 del original y esta pensado para despliegues con recursos limitados donde el ahorro de memoria y el throughput importan mas que la maxima fidelidad numerica. La model card reporta que el 61,3 % de las traducciones int8 son identicas caracter a caracter a las del modelo bf16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (tipo `hunyuan_v1_dense`), 32 capas |
| Parametros totales | 1.791.840.058 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | int8 con rotacion Hadamard (ConvRot), grupos de 256, escala por fila; pesos de normalizacion en bf16 |
| Idiomas soportados | mas de 90 (zh, en, es, fr, de, it, pt, ru, ja, ko, ar, hi, entre otros; lista completa en la model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (int8 + escalas float32 + metadatos JSON por capa) |

## Arquitectura y entrenamiento

El modelo base Hy-MT3-1.8B es un transformer denso de 32 capas y 1.800 millones de parametros orientado a traduccion. Esta version cuantizada no reentrena el modelo: toma el checkpoint original (revision `3e6f986e50bc409f31168973183bf653b236174d`) y cuantiza las 224 proyecciones de atencion y MLP (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`) de las 32 capas, ademas de la tabla de embeddings, que tambien actua como cabeza de salida.

La innovacion tecnica es el esquema ConvRot: para cada capa `W` de forma `out x in`, se rota el eje de entrada en grupos de 256 mediante una matriz de Hadamard normalizada `H` (potencia de Kronecker de una matriz 4x4, dividida por 16), se calcula una escala por fila de salida como `max(|fila|)/127` y se redondea a int8. En tiempo de ejecucion la capa rota su entrada del mismo modo y calcula `(x @ H) @ W_rot.T`, que equivale a `x @ W.T` salvo por el error de cuantizacion, ya que `H` es ortogonal. La tabla de embeddings se almacena del mismo modo con una escala por token. No se dispone de informacion sobre el dataset de entrenamiento original ni sobre el uso de RLHF/DPO en la informacion proporcionada.

## Capacidades

- Traduccion automatica multilingue en mas de 90 idiomas, con prompt especifico de traduccion.
- Generacion de texto condicionada a instrucciones de traduccion (modelo causal de lenguaje).
- Soporte de variantes de prompt para terminologia, estilo y datos estructurados (heredadas del modelo original).
- Capacidad multilingue amplia (chino, ingles, espanol, frances, aleman, arabe, hindi, japones, coreano, entre otros).
- No se documenta soporte de tool calling ni de razonamiento multi-paso en la informacion disponible.
- No se documentan capacidades de vision ni audio.

## Casos de uso

- Traduccion de documentacion tecnica: el modelo puede traducir parrafos largos entre pares de idiomas con alta fidelidad (chrF++ de 64,97 en espanol en la evaluacion WMT24++), adecuado para localizacion de manuales y guias.
- Localizacion de interfaces y contenido web: con 1,7 GiB de VRAM para pesos, se puede desplegar en una sola GPU consumer para traducir cadenas de UI y contenido dinamico en tiempo real.
- Traduccion por lotes de gran volumen: el modelo soporta decodificacion de 40 secuencias simultaneas con una cache de 256 tokens, lo que permite procesar lotes amplios en produccion.
- Atencion al cliente multilingue: traduccion de conversaciones de soporte en mas de 90 idiomas, con latencia reducida gracias al menor peso de los pesos.
- Subtitulado y transcripcion: traduccion de segmentos cortos de audio transcrito a multiples idiomas destino, aprovechando la ventana de contexto del modelo base.
- Investigacion en cuantizacion: el checkpoint sirve como referencia reproducible para evaluar tecnicas de cuantizacion int8 con rotacion Hadamard en tareas de traduccion, comparando chrF++ y acuerdo de tokens frente al bf16.

## Benchmarks y rendimiento

Evaluacion sobre 240 frases fuente en ingles de WMT24++ (20 por idioma), decodificacion greedy con penalizacion de repeticion de 1,05:

| Metrica | bf16 original | int8 ConvRot |
|---|---|---|
| chrF++ | 48,43 | 48,50 |
| Acuerdo de tokens | 98,35 % | 97,69 % |
| NLL por token | 0,1317 | 0,1335 |

chrF++ por idioma destino:

| Idioma | bf16 | int8 ConvRot |
|---|---|---|
| Arabe | 39,80 | 39,13 |
| Chino | 36,08 | 37,93 |
| Checo | 53,91 | 53,33 |
| Frances | 56,84 | 57,16 |
| Aleman | 52,45 | 52,50 |
| Hindi | 33,63 | 33,62 |
| Japones | 35,12 | 35,62 |
| Coreano | 37,57 | 37,42 |
| Polaco | 47,07 | 47,40 |
| Ruso | 49,60 | 50,18 |
| Eslovaco | 42,79 | 41,96 |
| Espanol | 64,97 | 65,43 |

Con 20 frases por idioma, las diferencias por idioma son ruido segun la propia model card. El 61,3 % de las traducciones int8 son identicas caracter a caracter a las bf16.

## Requisitos de hardware

- VRAM para pesos: 1,7 GiB en GPU (1,8 GB en disco), frente a 3,6 GB del bf16.
- VRAM en decodificacion: pico de 3,3 GiB al decodificar 40 secuencias simultaneas con cache de 256 tokens.
- GPU recomendadas: cualquier GPU con al menos 4 GiB de VRAM; cabe en RTX 3060, RTX 4060, RTX 4090, A100, H100.
- Cabe en GPU consumer: si, practicamente cualquier GPU consumer moderna con 4 GiB o mas.
- Opciones de despliegue: no es compatible con `AutoModelForCausalLM.from_pretrained` de `transformers`; requiere un cargador que entienda las capas ConvRot. El formato de capa es el mismo que usan los checkpoints int8 ConvRot de ComfyUI. No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Hy-MT3-1.8B-int8-convrot (este) | 1,8 B | no disponible | Apache-2.0 | safetensors int8 ConvRot | Requiere cargador especifico |
| tencent/Hy-MT3-1.8B (bf16) | 1,8 B | no disponible | Apache-2.0 | safetensors bf16 | Compatible con transformers; 3,6 GB |
| Alternativas de traduccion de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de modelos alternativos en la informacion proporcionada para una comparativa cuantitativa.

## Limitaciones y advertencias

- No es un checkpoint compatible con `transformers` estandar: `AutoModelForCausalLM.from_pretrained` no puede leerlo; se necesita un cargador que implemente las capas ConvRot.
- Riesgo de alucinacion inherente a los modelos de lenguaje; la model card no documenta evaluaciones especificas de fidelidad mas alla de chrF++.
- Sesgos conocidos: no documentados en la informacion proporcionada.
- Limitaciones de contexto: la longitud de contexto no se especifica en la informacion disponible.
- Las diferencias de chrF++ por idioma estan calculadas sobre solo 20 frases, por lo que no son estadisticamente significativas.
- Licencia Apache-2.0 permite uso comercial, pero el repositorio es una version modificada no afiliada ni respaldada por Tencent; el copyright del modelo original es de Tencent (2026).
- La cuantizacion introduce error numerico: el acuerdo de tokens con el bf16 es del 97,69 %, no del 100 %.
- No se documenta soporte en frameworks de inferencia populares (vLLM, llama.cpp, Ollama, TGI), lo que limita su adopcion en produccion sin trabajo de integracion adicional.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/redenbacher/Hy-MT3-1.8B-int8-convrot
- Modelo base: https://huggingface.co/tencent/Hy-MT3-1.8B
- Dataset de evaluacion WMT24++: https://huggingface.co/datasets/google/wmt24pp
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion proporcionada.
