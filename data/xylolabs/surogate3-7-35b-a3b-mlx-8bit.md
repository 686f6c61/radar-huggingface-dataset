# Xylolabs/Surogate3.7-35B-A3B-MLX-8bit

## Resumen

Surogate3.7-35B-A3B-MLX-8bit es una cuantizacion de 8 bits en formato MLX del modelo base surogate/Surogate3.7-35B-A3B, publicada por Xylolabs para su ejecucion en Apple Silicon. El modelo base emplea una arquitectura de mezcla de expertos (MoE) con 34.660.608.768 parametros totales y una designacion A3B que indica aproximadamente 3.000 millones de parametros activos por token, bajo la arquitectura qwen3_5_moe segun las etiquetas del repositorio. Esta version cuantizada pesa 36,8 GB en el repositorio y esta pensada para inferencia local en equipos Mac con memoria unificada de 64 GB o superior.

La relevancia de esta ficha radica en que permite ejecutar un modelo MoE de ~35B parametros en hardware de consumo Apple sin GPU dedicada, manteniendo una fidelidad respecto al modelo BF16 de referencia medida en divergencia KL de 0,012688 sobre WikiText-2 y un acuerdo top-1 del 95,15% en el mismo conjunto. Xylolabs publica tambien una variante de 4 bits (21,39 GB) para equipos con menos memoria.

La informacion disponible sobre el modelo base es limitada: no se detallan los datos de entrenamiento, la composicion del dataset ni los resultados de benchmarks de capacidad. Esta ficha se limita a los datos verificables del repositorio de cuantizacion y del modelo base referenciado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), familia qwen3_5_moe |
| Parametros totales | 34.660.608.768 (~34,7B) |
| Parametros activos | ~3B (designacion A3B; cifra exacta no disponible) |
| Longitud de contexto | 32K tokens segun la tabla de hardware del autor |
| Tipos de cuantizacion | 8-bit affine (g=64) con normas, escalas y sesgos en BF16; existe variante 4-bit OBS mixta (4/6/8-bit) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), libreria mlx |
| Tamano del repositorio | 36,8 GB |
| Modelo base | surogate/Surogate3.7-35B-A3B (revision 29246e71) |
| Fecha de publicacion | 2026-12-04 |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) identificado con la arquitectura qwen3_5_moe en las etiquetas del repositorio, con 34,7B parametros totales y aproximadamente 3B activos por token, lo que reduce el coste computacional de inferencia respecto a un modelo denso del mismo tamano. La cuantizacion de Xylolabs aplica cuantizacion affine de 8 bits con grupo de 64 elementos, manteniendo normas, escalas y sesgos en BF16 para preservar precision.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base recibio ajuste por RLHF o DPO. La model card de la cuantizacion solo documenta el proceso de calibracion: la variante de 4 bits emplea calibracion Hessian OBS, y ambas variantes se evaluaron frente a la referencia BF16 con divergencia KL y acuerdo top-1 sobre WikiText-2 y prosa reservada.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline text-generation, etiqueta conversational).
- Razonamiento y generacion de codigo: capacidades inferidas de la familia qwen3_5_moe, aunque no verificadas con benchmarks en la informacion disponible.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion disponible.
- Capacidades multilingues: no disponibles; el repositorio no declara idiomas.
- Capacidades especiales (modo thinking, vision, audio): no disponibles en la informacion proporcionada.

## Casos de uso

- Inferencia local en MacBook Pro o Mac Studio con 64 GB de memoria unificada: el modelo cabe con contexto de 32K, lo que permite asistentes de codigo y chat sin conexion a servicios en la nube.
- Prototipado de agentes conversacionales en Apple Silicon: la ventana de 32K admite historiales largos y documentos de referencia en una sola sesion.
- Generacion de codigo en entornos de desarrollo locales: un MoE de 3B activos ofrece latencia baja por token en hardware Apple, adecuado para autocompletado interactivo.
- Procesamiento de documentos largos en local: resumen y extraccion sobre textos de hasta 32K tokens sin salir del equipo, util en entornos con requisitos de privacidad.
- Evaluacion comparativa de cuantizaciones: la publicacion de metricas KL y top-1 frente a BF16 permite medir el impacto de la cuantizacion en tareas propias antes de desplegar.
- Despliegue en estaciones de trabajo Mac Studio Ultra de 256 GB: permite servir varias instancias o contextos largos con margen de memoria.
- Educacion e investigacion: reproduccion de experimentos de cuantizacion y evaluacion de MoE en hardware de consumo.

## Benchmarks y rendimiento

La model card solo publica metricas de fidelidad de cuantizacion frente a la referencia BF16, no benchmarks de capacidad (MMLU, HumanEval, GSM8K, etc.).

| Cuantizacion | Tamano | KL WikiText-2 | Top-1 WikiText-2 | KL held-out | Top-1 held-out |
|---|---:|---:|---:|---:|---:|
| MLX 8-bit (affine g=64, BF16) | 36,83 GB | 0,012688 | 95,15% | 0,014562 | 95,72% |
| MLX 4-bit OBS (mixta 4/6/8-bit) | 21,39 GB | 0,026673 | 93,07% | 0,041799 | 92,94% |

No se han publicado resultados de benchmarks de capacidad en la informacion disponible.

## Requisitos de hardware

- Memoria unificada: 64 GB minimo para la variante de 8 bits con contexto de 32K (MacBook Pro o Mac Studio).
- Mac Studio con 128 GB y Mac Studio Ultra con 256 GB: soportados con contexto de 32K segun el autor.
- GPU dedicadas (A100, H100, RTX 4090): no aplica; el formato MLX esta orientado a Apple Silicon. Para CUDA seria necesario usar el modelo base en safetensors con otro runtime.
- Cabe en GPU de consumo: no en el sentido tradicional; requiere Apple Silicon con memoria unificada de 64 GB o mas.
- Despliegue: mlx_lm (comando `mlx_lm.generate` documentado); no se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Formato | Licencia | Notas |
|---|---|---:|---:|---|---|---|
| Surogate3.7-35B-A3B-MLX-8bit | 34,7B | ~3B | 32K | MLX 8-bit | Apache 2.0 | Esta ficha; fidelidad KL 0,0127 |
| Surogate3.7-35B-A3B-MLX-4bit | 34,7B | ~3B | 32K | MLX 4-bit OBS | Apache 2.0 | 21,39 GB; KL 0,0267; para equipos de menor memoria |
| Surogate3.7-35B-A3B (base) | 34,7B | ~3B | no disponible | safetensors BF16 | Apache 2.0 | Referencia de fidelidad; mayor requisito de memoria |

No se dispone de datos de benchmarks de capacidad para comparar con modelos de otros autores de la misma categoria.

## Limitaciones y advertencias

- Solo ejecutable en Apple Silicon mediante MLX; no es portable a CUDA sin reconversion.
- Requiere 64 GB de memoria unificada como minimo para la variante de 8 bits con 32K de contexto, lo que excluye la mayoria de portatiles.
- La cuantizacion introduce degradacion medible: KL de 0,0127 y 95,15% de acuerdo top-1 en WikiText-2 frente a BF16; en tareas sensibles puede acumularse error.
- No se han publicado benchmarks de capacidad ni evaluaciones de sesgo o alucinacion en la informacion disponible.
- Idiomas soportados no declarados; no se garantiza calidad en castellano.
- Soporte de tool calling y agentes no confirmado; verificar antes de usarlo en pipelines automatizados.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar la licencia y condiciones del modelo base surogate/Surogate3.7-35B-A3B, ya que la cuantizacion hereda sus obligaciones.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validacion de la comunidad.

## Enlaces

- Repositorio de la cuantizacion: https://huggingface.co/Xylolabs/Surogate3.7-35B-A3B-MLX-8bit
- Modelo base: https://huggingface.co/surogate/Surogate3.7-35B-A3B
- Variante 4-bit: https://huggingface.co/Xylolabs/Surogate3.7-35B-A3B-MLX-4bit
- Repositorio de herramientas de cuantizacion de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
