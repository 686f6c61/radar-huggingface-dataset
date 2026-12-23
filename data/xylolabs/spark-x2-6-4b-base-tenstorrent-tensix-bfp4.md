# Xylolabs/Spark-X2.6-4B-Base-Tenstorrent-Tensix-BFP4

## Resumen

Spark-X2.6-4B-Base-Tenstorrent-Tensix-BFP4 es una cuantizacion de bloques de coma flotante (block floating point) del modelo base XHToken/Spark-X2.6-4B-Base, publicada por Xylolabs y orientada a los aceleradores NPU Tensix de Tenstorrent (Wormhole y Blackhole). El modelo original es un transformer de 4.000 millones de parametros aproximados (segun el propio nombre del checkpoint, dato no verificado en la model card) entrenado para generacion de texto en ingles y chino. La version publicada aqui aplica cuantizacion bfloat4_b a las capas MLP y de atencion, manteniendo el resto en bf16, con un tamano empaquetado de 2,798 GB.

La relevancia de esta ficha radica en que es un ejemplo de cuantizacion especifica para hardware: en lugar de GGUF o GPTQ genericos, emplea el formato block floating point nativo de Tensix (bfloat4_b y bfloat8_b) y se distribuye junto a un runtime propio, `tensix-runner`, y una guia de ejecucion en el Model Zoo de Xylolabs. Segun la model card, la variante BFP4 presenta una divergencia media de KL de 0,03158 frente a BF16 sobre 8.188 posiciones de texto en ingles y coreano, mientras que la variante BFP8 baja a 0,00029.

Se trata de un proyecto comunitario independiente, no afiliado ni patrocinado por Tenstorrent Inc., con licencia Apache 2.0 heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Spark-X2.6, detalles de capas no disponibles) |
| Parametros totales | ~4B (segun el nombre del checkpoint; no verificado en la model card) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP4 (bfloat4_b en MLP y atencion, resto bf16), BFP8 (bfloat8_b en MLP y atencion, resto bf16), Q4_K_M para llama.cpp (repositorio GGUF separado) |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (carpetas `bfp4/` y `bfp8/`); GGUF en repositorio hermano |

## Arquitectura y entrenamiento

La model card no documenta la arquitectura interna del modelo base Spark-X2.6-4B-Base: no se especifica numero de capas, dimension de atencion, mecanismo de atencion (estandar o lineal), ni si emplea alguna innovacion como decodificacion especulativa. Tampoco se detallan el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO. Lo unico confirmado es que se trata de un modelo base preentrenado que continua texto, no un modelo instruido.

La aportacion tecnica de esta publicacion es la cuantizacion en block floating point para Tensix. Las capas MLP y de atencion se almacenan en bfloat4_b (BFP4) o bfloat8_b (BFP8), mientras que el resto de pesos permanece en bf16. La model card reporta la divergencia KL media frente a BF16 medida sobre 8.188 posiciones de texto en ingles y coreano: 0,03158 para BFP4 y 0,00029 para BFP8. El repositorio incluye los scripts `pack_tensix.py` y `verify_grid.py`, tambien bajo Apache 2.0, que empaquetan y verifican los pesos para el formato Tensix.

## Capacidades

- Generacion de texto autoregresiva en ingles y chino (modelo base, sin ajuste de instrucciones).
- Continuacion de texto y prompting few-shot, propio de un modelo base.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta modo de razonamiento (etiquetas think) ni capacidades de vision o audio.
- Ejecucion nativa en NPU Tensix de Tenstorrent (Wormhole y Blackhole) mediante `tensix-runner`, con trazado opcional (`--trace`).

## Casos de uso

- Prototipado de inferencia en NPU Tenstorrent: cargar la carpeta `bfp8/` con `tensix-runner` para validar pipelines de generacion de texto sobre Wormhole o Blackhole antes de pasar a produccion en ese hardware.
- Evaluacion de cuantizacion block floating point: usar las variantes BFP4 y BFP8 junto con la metrica KL reportada para estudiar el impacto de la precision reducida en tareas de continuacion de texto en ingles y chino.
- Generacion de texto en ingles y chino en entornos con restricciones de memoria: la variante BFP4 ocupa 2,798 GB empaquetados, lo que permite desplegar un modelo de ~4B en dispositivos con poca memoria dedicada.
- Investigacion sobre modelos base: aprovechar el checkpoint para experimentos de fine-tuning o evaluacion de perplejidad sin necesidad de un modelo instruido.
- Comparativa de backends de cuantizacion: contrastar la variante BFP8 de Tensix con la Q4_K_M de llama.cpp (2,600 GB, KL 0,02702) para decidir que formato usar segun el hardware objetivo.
- Integracion en pipelines de investigacion reproducibles: el runtime `tensix-runner` y los scripts de empaquetado permiten reconstruir y verificar los pesos, util en entornos academicos que requieren trazabilidad.

## Benchmarks y rendimiento

La model card incluye medidas de velocidad en un chip Tenstorrent Blackhole p300c (QuietBox 2, `tensix-runner` del 2026-12-21, `tensix-kernels` del 2026-12-20, decodificacion trazada de un solo usuario, mediana de 3 ejecuciones, coincidencia exacta greedy 32/32 entre eager y trazado):

| Carpeta | Chips | pp512 (tok/s) | tg128 d0 (tok/s) | tg128 d4096 (tok/s) | tg512 (tok/s) | Potencia placa | Energia |
|---|---|---|---|---|---|---|---|
| `bfp8/` | 1 | 3.963,73 | 45,42 | 43,73 | 48,27 | 58,2 W | 1,206 J/tok |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La unica metrica de calidad reportada es la divergencia KL frente a BF16 descrita en la seccion de arquitectura.

## Requisitos de hardware

- VRAM estimada: no disponible de forma directa; los tamanos empaquetados son 2,798 GB (BFP4), 4,685 GB (BFP8) y 2,600 GB (Q4_K_M en GGUF). El repositorio completo ocupa 16,4 GB.
- GPU recomendadas: no aplica de forma nativa; el modelo esta orientado a NPU Tensix de Tenstorrent (Wormhole y Blackhole). No se documenta ejecucion en GPU NVIDIA o AMD.
- Cabe en GPU consumer: no hay datos sobre ejecucion en GPU consumer; la variante Q4_K_M en GGUF podria ejecutarse con llama.cpp en hardware compatible, pero no se proporcionan requisitos.
- Opciones de despliegue: `tensix-runner` v0.2.0 o superior (repositorio XylolabsInc/tensix-runner); llama.cpp para la variante Q4_K_M; el pipeline de Hugging Face indica `transformers`, aunque no se detalla compatibilidad con el formato Tensix.
- Latencia y throughput: en un Blackhole p300c con `bfp8/`, 3.963,73 tok/s en prefill de 512 tokens y entre 43,73 y 48,27 tok/s en generacion de 128 o 512 tokens segun contexto, con 58,2 W de potencia de placa y 1,206 J/tok.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Spark-X2.6-4B-Base-Tenstorrent-Tensix-BFP4 (este) | ~4B | no disponible | BFP4/BFP8 Tensix, NPU Wormhole/Blackhole | Apache 2.0 | Hugging Face, 26 descargas |
| Spark-X2.6-4B-Base (base) | ~4B | no disponible | safetensors BF16 | Apache 2.0 | Hugging Face (XHToken) |
| Spark-X2.6-4B-Base-GGUF (Q4_K_M) | ~4B | no disponible | GGUF, llama.cpp | Apache 2.0 | Hugging Face (Xylolabs) |

No se dispone de datos de benchmarks de calidad para comparar con modelos de otros desarrolladores de tamano similar; no disponible.

## Limitaciones y advertencias

- Es un modelo base, no instruido: no sigue instrucciones de forma fiable ni esta alineado con preferencias humanas.
- Solo soporta ingles y chino; el resto de idiomas no esta cubierto.
- La cuantizacion BFP4 introduce una divergencia KL de 0,03158 frente a BF16, mayor que la de BFP8 (0,00029) y que la de Q4_K_M (0,02702); puede degradar tareas sensibles a precision.
- La metrica KL se midio sobre 8.188 posiciones de texto en ingles y coreano, no sobre chino, por lo que la calidad en chino no esta cuantificada.
- El modelo esta disenado para NPU Tensix; no se documenta soporte en GPU, lo que limita su portabilidad.
- Proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base puede acarrear obligaciones adicionales no detalladas en la model card.
- Riesgo de alucinacion propio de un modelo base de ~4B sin ajuste de instrucciones; no se han publicado evaluaciones de factualidad.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Spark-X2.6-4B-Base-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/XHToken/Spark-X2.6-4B-Base
- Variante GGUF Q4_K_M: https://huggingface.co/Xylolabs/Spark-X2.6-4B-Base-GGUF
- Runtime tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Guia en el Model Zoo: https://modelzoo.xylolabs.com/m/spark-x2.6-4b-base-tenstorrent-tensix/
