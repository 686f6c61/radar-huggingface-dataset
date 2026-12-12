# Xylolabs/gpt-oss-20b-Tenstorrent-Tensix-BFP4

## Resumen

Este repositorio contiene los pesos de `openai/gpt-oss-20b` cuantizados específicamente para las NPU Tensix de Tenstorrent (arquitecturas Wormhole y Blackhole), desarrollados por Xylolabs. No es un modelo nuevo, sino una distribución de inferencia optimizada del modelo abierto de OpenAI: un transformer MoE de 20.914.757.184 parámetros totales (aproximadamente 21B) con unos 3,6B de parámetros activos, pensado para razonamiento, tareas agénticas y uso local con baja latencia.

La particularidad es el formato de cuantización: block floating point (BFP) con bloques `bfloat4_b` y `bfloat8_b` almacenados como tiles Tensix nativos, lo que permite ejecutar el modelo directamente sobre hardware Tenstorrent mediante `tensix-runner`, sin pasar por GPUs. El repo ofrece dos variantes empaquetadas: BFP4 (expertos en 4 bits, atención y LM head en 8 bits) y BFP8 (atención, expertos y LM head en 8 bits).

Es relevante porque demuestra una vía de despliegue de un modelo de razonamiento de OpenAI sobre aceleradores no-GPU con licencia Apache 2.0, y porque publica métricas de degradación (KL frente a BF16) que permiten evaluar el coste de la cuantización agresiva a 4 bits en los expertos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts) de OpenAI gpt-oss; pesos empaquetados como tiles Tensix (TT-NN) |
| Parametros totales | 20.914.757.184 (aprox. 21B) |
| Parametros activos | 3,6B (según model card upstream de gpt-oss-20b) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | BFP4 (expertos `bfloat4_b`, atención y LM head `bfloat8_b`, resto bf16) y BFP8 (atención, expertos y LM head `bfloat8_b`, resto bf16); block floating point |
| Idiomas soportados | no disponible (la evaluacion KL usa texto en ingles y coreano, pero no se declara lista de idiomas) |
| Licencia | Apache 2.0 (con USAGE_POLICY del modelo base) |
| Formato de pesos | safetensors + tiles Tensix empaquetados (`tensix_pack.json`, `quant4.json`); convertible a bf16 para Transformers |

Datos adicionales del repo:

| Dato | Valor |
|---|---|
| Tamano del repo | 34,2 GB |
| Tamano BFP4 empaquetado | 13,246 GB |
| Tamano BFP8 empaquetado | 22,802 GB |
| KL medio BFP4 vs BF16 | 0,0636 |
| KL medio BFP8 vs BF16 | 0,0488 |
| Cobertura de la evaluacion KL | 8.188 posiciones (WikiText-2 test y Wikipedia en coreano) |
| Descargas | 187 |
| Likes | 0 |
| Creado | 2026-11-11 |
| Actualizado | 2026-12-11 |

## Arquitectura y entrenamiento

El modelo base es `gpt-oss-20b` de OpenAI, un transformer con mezcla de expertos (MoE) de aproximadamente 21B parámetros totales y 3,6B activos por token, entrenado por OpenAI con su formato de respuesta harmony y con niveles de esfuerzo de razonamiento configurables (low, medium, high). La model card upstream menciona acceso completo a la cadena de pensamiento y el uso obligatorio del formato harmony para que el modelo funcione correctamente. No se detallan en la informacion proporcionada el número de tokens de entrenamiento, la composición del dataset ni las etapas de RLHF/DPO.

La aportación de Xylolabs es de cuantización y empaquetado, no de entrenamiento. Aplica block floating point (BFP) con GPTQ sobre los pesos del modelo base: en BFP4 los expertos enrutados se almacenan en `bfloat4_b` y la atención y el LM head en `bfloat8_b`, mientras que el resto de capas permanece en bf16; en BFP8 atención, expertos y LM head van en `bfloat8_b`. Los pesos se guardan como bytes de tiles Tensix (TT-NN) y se cargan con `tensix-runner` (build `e4361257` o posterior), o bien se desempaquetan a un checkpoint bf16 para Transformers con `tensix_bfp.packed`. La degradación se mide como divergencia KL frente al modelo en BF16 sobre texto plano en inglés y coreano.

## Capacidades

- Generación de texto y razonamiento con cadena de pensamiento completa (etiquetas think), con esfuerzo de razonamiento configurable (low, medium, high).
- Tareas agénticas y razonamiento multi-paso, según la orientación del modelo base de OpenAI.
- Uso del formato harmony de OpenAI para estructurar roles, canales y tool calling; la model card advierte de que el modelo no funciona correctamente fuera de ese formato.
- Generación de código y matemáticas: capacidades heredadas del modelo base gpt-oss-20b (no se aportan métricas específicas en este repo).
- Multilingüe: la evaluación de cuantización incluye coreano, pero no se declara una lista formal de idiomas.
- Ejecución sobre NPU Tensix (Wormhole, Blackhole) mediante `tensix-runner`, y conversión a bf16 para su uso con Transformers.
- No se mencionan capacidades de visión ni audio en la informacion proporcionada.

## Casos de uso

- Despliegue en hardware Tenstorrent: ejecutar gpt-oss-20b en NPU Wormhole o Blackhole con `tensix-runner`, evitando depender de GPUs NVIDIA o AMD en el centro de datos.
- Inferencia local de bajo consumo: la variante BFP4 ocupa 13,246 GB empaquetada, lo que la hace adecuada para entornos con memoria limitada en aceleradores Tensix.
- Razonamiento con presupuesto de latencia ajustable: usar el nivel de esfuerzo de razonamiento bajo para respuestas rápidas y alto para problemas complejos, en función del SLA.
- Asistentes de código en pipelines internos: aprovechar las capacidades de generación de código del modelo base y el formato harmony para integrarlo en herramientas de desarrollo con tool calling.
- Agentes multi-paso: construir flujos agénticos que requieran cadena de pensamiento visible y llamadas a funciones estructuradas mediante harmony.
- Evaluación de cuantización: usar las métricas KL publicadas (0,0636 en BFP4 y 0,0488 en BFP8 frente a BF16) para decidir qué variante desplegar según la tolerancia a la degradación.
- Investigación en aceleradores no-GPU: comparar el comportamiento de un MoE de 21B en Tensix frente a implementaciones en GPU con vLLM o llama.cpp.
- Prototipado con Transformers: desempaquetar a bf16 con `tensix_bfp.packed` para experimentar en un stack estándar antes de pasar al hardware Tensix.

## Benchmarks y rendimiento

La informacion proporcionada solo incluye métricas de fidelidad de cuantización (divergencia KL frente a BF16), no benchmarks de tareas como MMLU, HumanEval o GSM8K.

| Variante | Formato | Tamano empaquetado | KL medio vs BF16 |
|---|---|---|---|
| Xylolabs BFP4 | Expertos `bfloat4_b`; atención y LM head `bfloat8_b`; resto bf16 | 13,246 GB | 0,0636 |
| Xylolabs BFP8 | Atención, expertos y LM head `bfloat8_b`; resto bf16 | 22,802 GB | 0,0488 |

La evaluación KL cubre 8.188 posiciones de texto en inglés y coreano (WikiText-2 test y Wikipedia en coreano). No se han publicado resultados de benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Tensix de Tenstorrent, arquitecturas Wormhole y Blackhole. No está pensado para ejecutarse en GPU directamente en su formato empaquetado.
- Memoria: la variante BFP4 empaquetada ocupa 13,246 GB y la BFP8 22,802 GB; el repo completo son 34,2 GB.
- Software: `tensix-runner` build `e4361257` o posterior para cargar los tiles Tensix; `tensix-bfp-gptq` para desempaquetar a bf16.
- GPU consumer: no aplica al formato empaquetado; tras desempaquetar a bf16, el checkpoint resultante requiere hardware con memoria suficiente para un modelo de aproximadamente 21B parámetros en bf16 (no se especifica en la informacion proporcionada).
- Opciones de despliegue: `tensix-runner` (nativo Tensix) o Transformers tras desempaquetar a bf16. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este repo.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Xylolabs gpt-oss-20b Tensix BFP4 (este repo) | 20,9B | 3,6B | no disponible | Apache 2.0 | NPU Tensix (Wormhole, Blackhole) |
| openai/gpt-oss-20b | 21B | 3,6B | no disponible | Apache 2.0 | GPU (formato original) |
| openai/gpt-oss-120b | 117B | 5,1B | no disponible | Apache 2.0 | GPU de 80 GB (H100, MI300X) |

La comparación relevante es con el modelo base sin cuantizar: este repo intercambia fidelidad (KL de 0,0636 en BFP4 y 0,0488 en BFP8) por un tamaño mucho menor y ejecución sobre Tensix. No se dispone de datos de benchmarks de tareas para comparar rendimiento cualitativo con alternativas.

## Limitaciones y advertencias

- La cuantización BFP4 introduce degradación medible: KL medio de 0,0636 frente a BF16, casi un 30 % superior al de BFP8 (0,0488); conviene validar la calidad en la tarea concreta antes de producción.
- El modelo solo funciona correctamente con el formato harmony de OpenAI; usarlo con otras plantillas de prompt puede producir resultados incorrectos.
- La licencia Apache 2.0 incluye la política de uso (`USAGE_POLICY`) del modelo base, que debe revisarse para despliegues comerciales.
- El formato empaquetado está atado a `tensix-runner` (build `e4361257` o posterior) y a hardware Tensix; no es portable a GPU sin desempaquetar a bf16.
- Los pesos empaquetados cargan `-0.0` como `+0.0`, una diferencia menor pero documentada.
- No se declara lista de idiomas soportados; la evaluación KL solo cubre inglés y coreano.
- No hay benchmarks de tareas publicados en este repo, por lo que el rendimiento real en MMLU, HumanEval o GSM8K debe medirse por cuenta propia.
- Riesgo de alucinación y sesgos: no se documentan en la informacion proporcionada más allá de lo que aplique al modelo base de OpenAI.
- Longitud de contexto: no disponible en la informacion proporcionada; es un dato crítico para planificar despliegues con prompts largos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/gpt-oss-20b-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Modelo base (README fijado): https://huggingface.co/openai/gpt-oss-20b/blob/6cee5e81ee83917806bbde320786a8fb61efebee/README.md
- Modelo mayor de la familia: https://huggingface.co/openai/gpt-oss-120b
- Repo de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- Runner de inferencia: https://github.com/XylolabsInc/tensix-runner
- Benchmarks del repo: https://huggingface.co/Xylolabs/gpt-oss-20b-Tenstorrent-Tensix-BFP4/blob/main/BENCHMARKS.md
- Documentación de Tenstorrent: https://docs.tenstorrent.com
- Formato harmony: https://github.com/openai/harmony
- Paper del modelo: https://arxiv.org/abs/2508.10925
- Blog de OpenAI: https://openai.com/index/introducing-gpt-oss/
- Guías de OpenAI Cookbook: https://cookbook.openai.com/topic/gpt-oss
- Sitio del modelo: https://gpt-oss.com
- Modelos abiertos de OpenAI: https://openai.com/open-models
