# sskver/Qwen4-35B-A3B-mixers-q6

## Resumen

Qwen4-35B-A3B-mixers-q6 es un artefacto de cuantización parcial publicado por el usuario sskver sobre el modelo base Qwen/Qwen4-35B-A3B. No es un modelo completo: contiene únicamente las matrices grandes de los "mixers" (proyecciones de entrada y salida) de las 30 capas recurrentes y las 10 capas de atención del modelo original, cuantizadas a 6 bits. El repositorio ocupa 1,0 GB y excluye explícitamente expertos, embeddings, normalizaciones y el resto de componentes necesarios para ejecutar inferencia por sí solo.

El interés del artefacto es metodológico: las matrices se derivan directamente de los pesos bf16 (no de una cuantización Q8_0 intermedia), de modo que el redondeo se aplica una sola vez, y las escalas se eligen por grupo de 32 pesos minimizando el error ponderado por la magnitud de las activaciones en prompts de agente y de código. El autor reporta menor error relativo y menor divergencia KL que una cuantización a 6 bits derivada de Q8_0.

Está pensado para el motor raiko, orientado a ejecutar este modelo en una Tesla V100, y se distribuye bajo licencia Apache 2.0, la misma del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cuantizacion parcial de las matrices de mezcla (mixers) de un modelo base Qwen4-35B-A3B con 30 capas recurrentes y 10 capas de atencion; no es un modelo autonomo |
| Parametros totales | No disponible (el repositorio contiene solo las matrices de mixers en 6 bits, 1,0 GB) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 6 bits por peso, con escala F16 por grupo de 32 pesos; empaquetado en tensores U8 (4 bits bajos + 2 bits altos) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tensores `.low`, `.high`, `.scale` por capa `blk.N.input` y `blk.N.output`); incluye `decode.py` para reconstruir a float32 |

## Arquitectura y entrenamiento

El artefacto no entrena nada: es una cuantización post-entrenamiento de las matrices grandes de los mixers del modelo base Qwen/Qwen4-35B-A3B. Según la model card, el modelo base combina 30 capas recurrentes y 10 capas de atención. Para cada capa se almacenan dos bloques, `blk.N.input` y `blk.N.output`, cada uno descompuesto en tres tensores: `.low` (U8, filas × columnas/2) con los 4 bits bajos, `.high` (U8, filas × columnas/4) con los 2 bits altos, y `.scale` (F16, filas × columnas/32) con una escala por cada 32 pesos. La reconstrucción de un peso es `(6 bits con signo << 2) * scale`, con los bits intercalados sobre bloques de 1024 pesos para facilitar el acceso en GPU; `unpack` en `decode.py` documenta el procedimiento.

El bloque `input` agrupa `q_proj`, `k_proj` y `v_proj` en las capas de atención, y `in_proj_qkv` e `in_proj_z` en las recurrentes; el bloque `output` corresponde a `o_proj` o `out_proj`. Las cabezas de las capas recurrentes se almacenan en orden GGUF donde es relevante (`v`, `z` y la salida), y `decode.py` las reordena. Las escalas se calculan desde los pesos bf16 originales, sin pasar por una cuantización Q8_0 intermedia, eligiendo por grupo de 32 pesos la escala que minimiza el error ponderado por la magnitud de las entradas de cada columna en prompts de agente y de código. No se documentan datos de entrenamiento, RLHF ni DPO, porque el artefacto no implica entrenamiento.

## Capacidades

- No es un modelo ejecutable de forma autonoma: faltan expertos, embeddings, normalizaciones y el resto de pesos del modelo base.
- Proporciona las matrices de proyección de entrada y salida de las 30 capas recurrentes y las 10 capas de atención en 6 bits.
- Reconstrucción a float32 con nombres, formas y orden originales mediante `decode.py`.
- Integración directa con el motor raiko mediante `raiko serve MODEL.gguf --mixers-file mixers_q6.safetensors`.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, tool calling, agentes, vision ni multilingues propias del artefacto; dependen del modelo base y de los pesos restantes, no incluidos.
- No se documenta modo de razonamiento ni etiquetas think.

## Casos de uso

- Ejecucion de Qwen4-35B-A3B en Tesla V100: el artefacto se creo expresamente para el motor raiko, que carga los mixers en 6 bits desde `mixers_q6.safetensors` junto con el resto de pesos en un GGUF para reducir la huella de memoria en GPUs sin soporte nativo de bf16.
- Reduccion de memoria en inferencia de modelos MoE grandes: al cuantizar solo las matrices de proyeccion de cada capa a 6 bits con escala por grupo de 32, se recorta el peso de esas matrices manteniendo los expertos en otra cuantizacion (el autor usa UD-Q4_K_XL de unsloth en sus mediciones de KL).
- Investigacion sobre cuantizacion sensible a activaciones: el metodo de eleccion de escalas ponderado por activaciones en prompts de agente y codigo permite comparar el error relativo frente a cuantizaciones derivadas de Q8_0 (0,0215 frente a 0,0241).
- Evaluacion de divergencia KL de variantes de cuantizacion: el autor publica KL frente al modelo original con expertos UD-Q4_K_XL, lo que sirve como referencia para decidir el presupuesto de bits de los mixers.
- Desarrollo de kernels y motores de inferencia: el formato intercalado sobre 1024 pesos y la separacion en `.low`/`.high`/`.scale` estan disenados para descarga y desempaquetado eficiente en GPU, util para quien implemente kernels de 6 bits.
- Verificacion de reconstruccion y trazabilidad: `decode.py` permite recuperar las matrices en float32 con sus nombres y formas originales para auditar el proceso de cuantizacion o compararlas con los pesos bf16 del modelo base.

## Benchmarks y rendimiento

El autor publica dos tablas de fidelidad de la cuantizacion, no benchmarks de tareas.

Error relativo de los pesos ponderado por activaciones:

| Variante | Error relativo |
|---|---|
| 6 bits desde Q8_0 | 0,0241 |
| 6 bits desde bf16 (este archivo) | 0,0215 |
| 8 bits (Q8_0) | 0,0060 |

Divergencia KL frente al modelo original, con los expertos de UD-Q4_K_XL de unsloth:

| Mixers | Pasos de agente | Codigo y documentos | Todos los 12 textos |
|---|---|---|---|
| Q8_0 | 0,0071 | 0,0141 | 0,0176 |
| 6 bits desde Q8_0 | 0,0095 | 0,0193 | 0,0246 |
| Este archivo | 0,0087 | 0,0186 | 0,0220 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM: no disponible para el modelo completo; el artefacto de mixers ocupa 1,0 GB en disco y se carga en memoria para el motor raiko.
- GPU objetivo declarada: Tesla V100, segun la model card del autor.
- No se documenta compatibilidad con otras GPU ni si cabe en GPU de consumo; depende de los pesos restantes del modelo base, no incluidos.
- Despliegue: motor raiko (`raiko serve MODEL.gguf --mixers-file mixers_q6.safetensors`); fuera de raiko, el uso previsto es la recuperacion de matrices en float32 con `decode.py`.
- No se documentan opciones para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Artefacto | Contenido | Precision | Tamano | Licencia | Uso |
|---|---|---|---|---|---|
| sskver/Qwen4-35B-A3B-mixers-q6 | Solo matrices de mixers de 30 capas recurrentes y 10 de atencion | 6 bits, escala F16 por grupo de 32 | 1,0 GB | Apache 2.0 | Motor raiko o reconstruccion con `decode.py` |
| 6 bits derivados de Q8_0 (referencia del autor) | Mismas matrices | 6 bits | No disponible | No disponible | Comparativa de error y KL |
| Q8_0 de los mixers (referencia del autor) | Mismas matrices | 8 bits | No disponible | No disponible | Comparativa de error y KL |
| Qwen/Qwen4-35B-A3B | Modelo completo | bf16 | No disponible | Apache 2.0 | Inferencia completa |

No se dispone de datos de parametros, contexto ni rendimiento del modelo base en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio no es un modelo completo: sin los expertos, embeddings y normalizaciones del modelo base no se puede ejecutar inferencia.
- Esta disenado para raiko y para una Tesla V100; fuera de ese entorno solo se ofrece la reconstruccion a float32 con `decode.py`, sin ruta de despliegue documentada.
- La cuantizacion a 6 bits introduce error (0,0215 relativo ponderado por activaciones) y una divergencia KL de 0,0220 sobre los 12 textos medidos, frente a 0,0176 de Q8_0.
- Las escalas se optimizan para prompts de agente y de codigo; su comportamiento en otros dominios o idiomas no se documenta.
- No se documentan sesgos, idiomas soportados ni riesgo de alucinacion del modelo base en esta ficha.
- Licencia Apache 2.0 heredada del modelo base; conviene verificar los terminos del modelo original antes de uso comercial.
- El repositorio tiene 0 descargas y 0 likes, y fue creado y actualizado el mismo dia: no hay evidencia de uso en produccion.
- No se documenta nada sobre etiquetas think ni modo de razonamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sskver/Qwen4-35B-A3B-mixers-q6
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor raiko: https://github.com/sskver/raiko
- Script de cuantizacion de mixers: https://github.com/sskver/raiko/blob/master/mixers.py
