# Xylolabs/Qwen3.6-35B-A3B-Tenstorrent-Tensix

## Resumen

Qwen3.6-35B-A3B-Tenstorrent-Tensix es una exportación cuantizada del modelo Qwen/Qwen3.6-35B-A3B preparada por Xylolabs para su ejecución sobre los aceleradores NPU Tensix de Tenstorrent. No es un modelo nuevo, sino una conversión de pesos a formato propietario tile-packed `bfloat4_b` (block floating point) pensada para el stack `tt-metal`/`ttnn` y el runtime `tensix-runner` v0.2.0 o superior.

El modelo base es un transformer de tipo Mixture-of-Experts de 35B de parámetros totales con 3B activos (el sufijo A3B del nombre indica parámetros activos). La exportación mantiene en `bfloat4_b` la atención, DeltaNet, los expertos enrutados y compartidos, mientras que el resto de capas permanecen en `bf16` dentro de los tiles Tensix. El repositorio ocupa 23,6 GB y declara un pipeline `image-text-to-text`, lo que implica soporte multimodal en el base model.

Su relevancia es de nicho pero práctica: permite desplegar un MoE multimodal de 35B en hardware Tenstorrent Blackhole (TT-QuietBox 2), con un consumo de 54,8 W a 90,53 tok/s en un solo chip, ofreciendo una alternativa energéticamente eficiente a GPU para inferencia local y para desarrolladores que trabajan sobre la plataforma Tensix.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts con atencion y DeltaNet (segun model card del base); empaquetado en tiles Tensix |
| Parametros totales | 35B |
| Parametros activos | 3B |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | `bfloat4_b` (block floating point, 4 bits) con mezcla `bf16` y `bfloat4_b` en el fichero `bfp4-packed/` |
| Idiomas soportados | no disponible (la evaluacion de KL cubre texto en ingles y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados en `bfp4-packed/` (tile-packed Tensix) |
| Tamano del repositorio | 23,6 GB |
| Pipeline | image-text-to-text (multimodal) |
| Modelo base | Qwen/Qwen3.6-35B-A3B |

## Arquitectura y entrenamiento

La ficha del repositorio no describe el entrenamiento del base model; los datos disponibles indican que Qwen3.6-35B-A3B sigue una arquitectura MoE con 35B de parámetros totales y 3B activos por token, e incluye DeltaNet (mecanismo de attention lineal recurrente) en la mezcla de capas. Los expertos enrutados y compartidos, junto con la atención y DeltaNet, se han cuantizado a `bfloat4_b` (block floating point de 4 bits), una variante que agrupa valores en bloques con un exponente compartido, reduciendo error respecto a una cuantización escalar uniforme. El resto de parámetros se conserva en `bf16` dentro de los tiles Tensix.

No se especifican en la información proporcionada el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO. Tampoco se documenta la técnica de cuantización exacta (GPTQ se sugiere por el nombre del repositorio `tensix-bfp-gptq`, pero la model card no lo confirma). La evaluación del error de cuantización reportada es una KL media de 0,05013 sobre 8.188 posiciones de texto plano en inglés y coreano (WikiText-2 y Wikipedia en coreano).

## Capacidades

- Generacion de texto y respuesta a instrucciones sobre el base model Qwen3.6-35B-A3B.
- Capacidad multimodal image-text-to-text, heredada del base (pipeline declarado).
- Razonamiento multi-paso y mezcla de expertos con 3B activos por token.
- Razonamiento matematico y generacion de codigo (heredado del base; sin benchmarks confirmados en la ficha).
- Capacidades multilingues del base model Qwen; la evaluacion KL reportada cubre ingles y coreano.
- Ejecucion optimizada en NPU Tenstorrent Tensix (Blackhole) con `tensix-runner` v0.2.0+, incluyendo ejecucion trazada (`--kernels`), tensor parallelism (TP2, TP4) y trazas de ejecucion (`--trace`).
- Soporte de decodificacion especulativa o tool calling: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en TT-QuietBox 2: desplegar un MoE multimodal de 35B con solo 54,8 W por chip (1c) y 90,53 tok/s estables, util para laboratorios con acceso a hardware Tenstorrent que quieran evaluar el rendimiento real frente a GPU.
- Evaluacion de cuantizacion block floating point: investigadores que estudien degradacion de una `bfloat4_b` frente a `bf16` pueden usar la KL media (0,05013) y reproducir la comparativa sobre WikiText-2 y Wikipedia en coreano.
- Desarrollo de kernels Tensix: el repo `tensix-bfp-gptq` y `tensix-runner` permiten experimentar con kernels `ttnn`, `tt-metal` y `FABRIC_1D_RING`, con puntos de referencia pp512/tg128 ya publicados.
- Prototipado multimodal sobre Blackhole: usar la opcion `--image` de `tensix-runner` v0.2.0+ para gestión de imagenes y texto en un modelo local sin depender de GPU NVIDIA.
- Servicio de chat en produccion de bajo consumo energetico: comparar la huella de 0,606 J/tok (1 chip) frente a despliegues en GPU, apropiado para entornos con restricciones de energia o ruido (por ejemplo, laboratorios o edge computing con alimentacion limitada).
- Benchmarking de tensor parallelism en NPU: usar las cifras TP2 y TP4 ya reportadas (108,28 y 116,97 tok/s estables) para validar escalado en configuraciones multi-chip TT-QuietBox.
- Integracion en pipelines de Transformers via unpack: el script `python -m tensix_bfp.packed unpack` de `tensix-bfp-gptq` permite reconstruir `bf16` y ejecutar el modelo en `transformers` para comparaciones A/B contra la ruta nativa Tensix.

## Benchmarks y rendimiento

Los datos de rendimiento están medidos en Tenstorrent Blackhole p300c (TT-QuietBox 2, 180 W TDP, batch 1, decode plano, `ttnn 0.83.0`, `tensix-runner` v0.2.0 o posterior):

| Chips | pp512 (tok/s) | tg128 d0 (tok/s) | tg128 d4096 (tok/s) | Estable (tok/s) | Potencia (W) | Energia (J/tok) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 1.958 | 80,31 | 81,43 | 90,53 | 54,8 | 0,606 |
| 2 (TP2) | 2.521 | 97,85 | 95,80 | 108,28 | 103,1 | 0,952 |
| 4 (TP4) | 2.906 | 104,99 | 101,87 | 116,97 | 183,9 | 1,573 |

Evaluación de calidad de cuantizacion:

| Carpeta | Precision | Tamano (GB) | Mean KL |
| --- | --- | ---: | ---: |
| `bfp4-packed/` | `bfloat4_b` (atencion, DeltaNet, expertos enrutados y compartidos); resto `bf16` | 23,586 | 0,05013 |

KL computada sobre 8.188 posiciones de texto plano en ingles y coreano (WikiText-2, Wikipedia en coreano). No se han publicado resultados de MMLU, HumanEval, GSM8K ni de tareas multimodales estandar en la informacion disponible.

## Requisitos de hardware

- Peso del repositorio: 23,6 GB en `bfp4-packed/`. La inferencia debe ejecutarse sobre NPU Tensix de Tenstorrent; no es un GGUF ni un safetensors estandar.
- GPU: no aplica; el formato tile-packed `bfloat4_b` esta disenado para Tenstorrent Tensix (Blackhole). La model card no documenta ejecucion en GPU NVIDIA o AMD.
- Hardware recomendado: TT-QuietBox 2 con Blackhole p300c (180 W TDP por caja); 1, 2 o 4 chips soportados con TP1/TP2/TP4.
- Consumo: 54,8 W (1 chip), 103,1 W (2 chips), 183,9 W (4 chips) en las pruebas reportadas.
- Software: `tensix-runner` v0.2.0 o superior, `tensix-kernels` (fuente 2026-12-17 con `FABRIC_1D_RING` para 4c), `ttnn 0.83.0`; `tensix-bfp-gptq` para desempaquetar a `bf16` si se quiere usar `transformers`.
- Despliegue: `tensix-runner run <dir> --chips N --trace --kernels "prompt"`; opcion `--image` para multimodal en Blackhole. Soporte de vLLM, llama.cpp, Ollama o TGI no disponible.
- Latencia y throughput reportados: 90,53 tok/s estables en 1 chip; 108,28 tok/s en TP2; 116,97 tok/s en TP4 (decode plano, batch 1). No se han publicado datos de latencia por peticion ni de servidores concurrentes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Rendimiento reportado |
| --- | --- | --- | --- | --- | --- |
| Xylolabs/Qwen3.6-35B-A3B-Tenstorrent-Tensix | 35B totales, 3B activos (MoE) | no disponible | Apache 2.0 | Hugging Face (export Tensix) | KL 0,05013; 90,53 tok/s estables en 1 chip Blackhole |
| Qwen/Qwen3.6-35B-A3B (base) | 35B totales, 3B activos (MoE) | no disponible | Apache 2.0 | Hugging Face | no disponible en la informacion proporcionada |
| Otros modelos MoE de ~30-40B ejecutables en GPU (por ejemplo, variantes de Qwen o Mixtral de tamano similar) | comparable a 35B MoE | no disponible | varia | no disponible | no disponible |

La comparativa directa con otros modelos de 35B MoE en formato Tensix no esta disponible; no hay otros modelos Tenstorrent de este tamano documentados en la informacion proporcionada. Frente al base Qwen3.6-35B-A3B en `bf16`, esta version reduce el peso a 23,6 GB con una KL de 0,05, pero restringe el despliegue a NPU Tenstorrent o a reconversion via `unpack`.

## Limitaciones y advertencias

- Restriccion de hardware: el formato `bfp4-packed/` solo es ejecutable en NPU Tensix de Tenstorrent; en GPU o CPU hay que desempaquetar a `bf16` (proceso documentado en `tensix-bfp-gptq`) y se pierden las ventajas de cuantizacion.
- La cuantizacion `bfloat4_b` introduce error: KL media de 0,05013 sobre inglés y coreano en texto plano; no se ha medido impacto en tareas multimodales ni de codigo.
- No se reportan resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) ni evaluaciones de sesgo o seguridad; el riesgo de alucinacion es el del base model, no evaluado en esta ficha.
- La evaluacion de calidad solo cubre 8.188 posiciones de texto en dos idiomas; no hay datos para el resto del soporte multilingue del base.
- Advertencia de marca: la model card declara que el proyecto es independiente y no esta afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- Licencia Apache 2.0 heredada del base model, con cambios listados en `NOTICE`; permitida para uso comercial segun Apache 2.0, pero no se documentan obligaciones adicionales del autorexportador.
- Repositorio con muy pocas interacciones (45 descargas, 1 like a fecha de datos) y publicado en noviembre de 2026; madurez y soporte comunitario limitados.
- Requiere `tensix-runner` v0.2.0+ y versiones especificas de `tensix-kernels` y `ttnn` (0.83.0); compatibilidad con versiones anteriores no esta garantizada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3.6-35B-A3B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Run guide del Model Zoo: https://modelzoo.xylolabs.com/m/qwen3.6-35b-a3b-tenstorrent-tensix/
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Tabla detallada de benchmarks (BENCHMARKS.md): https://huggingface.co/Xylolabs/Qwen3.6-35B-A3B-Tenstorrent-Tensix/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/Xylolabs/Qwen3.6-35B-A3B-Tenstorrent-Tensix/blob/main/LICENSE
