# Xylolabs/AREX-2-MLX-8bit

## Resumen

AREX-2-MLX-8bit es una cuantizacion en 8 bits del modelo BAAI/AREX-2, publicada por Xylolabs para su ejecucion sobre Apple Silicon mediante la libreria MLX de Apple. El modelo base, desarrollado por BAAI (Instituto de Inteligencia Artificial de Pekin), es un transformer de tipo qwen3_5 con 26.895.993.856 parametros (aproximadamente 26,9 mil millones), segun los pesos safetensors del repositorio. Esta version concreta no introduce cambios arquitectonicos: su proposito es ofrecer una inferencia de alta fidelidad numerica en hardware de Apple con memoria unificada.

La relevancia de esta ficha radica en su enfoque de cuantizacion: emplea cuantizacion afin de 8 bits con grupo de 64 y mantiene normas, escalas y sesgos en BF16, lo que produce una divergencia KL media de 0,001616 frente a la referencia BF16 en WikiText-2 y una coincidencia top-1 del 98,42 %. Se publica junto a una variante de 4 bits calibrada con OBS (Hessian) para quienes priorizan el ahorro de memoria.

El repositorio ocupa 28,6 GB y esta pensado para Mac con 48 GB o mas de memoria unificada, con una ventana de contexto declarada de 32K en la tabla de hardware del autor. La licencia es Apache 2.0. No se dispone de informacion sobre idiomas soportados ni sobre el proceso de entrenamiento del modelo base en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (tag qwen3_5), cuantizado en 8 bits |
| Parametros totales | 26.895.993.856 (~26,9 B) |
| Parametros activos | no disponible |
| Longitud de contexto | 32K (segun tabla de hardware del autor) |
| Tipos de cuantizacion | 8 bits afin, grupo de 64, normas/escalas/sesgos en BF16; existe variante 4 bits OBS |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |
| Tamano del repositorio | 28,6 GB |
| Modelo base | BAAI/AREX-2 (commit d4e3502f) |
| Libreria | mlx |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo base BAAI/AREX-2 corresponde a la familia qwen3_5, segun la etiqueta del repositorio, lo que implica una arquitectura transformer con atencion por tokens. Esta version es una cuantizacion post-entrenamiento: no se ha reentrenado ni ajustado el modelo, sino que se han convertido los pesos BF16 originales a un esquema de cuantizacion afin de 8 bits con grupo de 64, manteniendo en BF16 las normas, escalas y sesgos para preservar la estabilidad numerica. La calibracion de la variante de 4 bits emplea el metodo OBS (Optimal Brain Surgeon) basado en informacion de Hessian, mientras que la de 8 bits se evalua directamente contra la referencia BF16.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni innovaciones de decodificacion del modelo base en la documentacion proporcionada. La unica innovacion documentada por el autor es el propio pipeline de cuantizacion (tensix-bfp-gptq) y la evaluacion en divergencia KL y coincidencia top-1 sobre WikiText-2 y prosa reservada.

## Capacidades

- Generacion de texto conversacional: el pipeline declarado es text-generation con etiqueta conversational.
- Razonamiento y generacion de codigo: capacidades heredadas del modelo base BAAI/AREX-2, si bien no se detallan en la informacion disponible.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; el repositorio no declara idiomas.
- Capacidades especiales (modo thinking, vision, audio): no disponible.
- Inferencia local en Apple Silicon: soporte nativo via MLX con `mlx_lm.generate`.

## Casos de uso

- Inferencia local en Mac para desarrollo: un desarrollador puede ejecutar el modelo con `mlx_lm.generate` en un MacBook Pro o Mac Studio con 48 GB o mas de memoria unificada, sin depender de la nube, gracias a la integracion nativa con MLX.
- Prototipado de asistentes conversacionales: el modelo puede gestionar conversaciones multi-turno con una ventana de 32K tokens, adecuada para sesiones largas de chat o documentos extensos en local.
- Evaluacion de cuantizaciones en produccion: sirve como referencia de alta fidelidad (KL de 0,001616, top-1 del 98,42 %) para comparar con la variante de 4 bits y decidir el equilibrio entre memoria y calidad en un despliegue.
- Generacion de texto en estaciones de trabajo Apple: equipos con 64, 128 o 256 GB de memoria unificada pueden mantener el modelo en 8 bits con contexto de 32K, util para tareas de redaccion y resumen offline.
- Investigacion en cuantizacion: el repositorio incluye BENCHMARKS.md con comparaciones frente a rivales, lo que permite reproducir y auditar metodologias de cuantizacion afin con grupo de 64.
- Entornos con requisitos de privacidad: al ejecutarse localmente en hardware Apple, el modelo permite procesar datos sensibles sin enviarlos a servicios externos, sujeto a la licencia Apache 2.0.

## Benchmarks y rendimiento

El autor publica metricas de fidelidad de cuantizacion (divergencia KL media y coincidencia top-1) frente a la referencia BF16, no benchmarks de tareas:

| Metrica | MLX 8-bit | MLX 4-bit (OBS) |
|---|---:|---:|
| Tamano | 28,58 GB | 15,49 GB |
| WikiText-2 KL | 0,001616 | 0,023979 |
| WikiText-2 top-1 | 98,42 % | 93,31 % |
| Held-out KL | 0,001663 | 0,047571 |
| Held-out top-1 | 98,80 % | 92,84 % |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada: el repositorio pesa 28,6 GB; se recomienda al menos 48 GB de memoria unificada para cargar el modelo con contexto de 32K.
- Hardware soportado segun el autor: MacBook Pro / Mac mini con 48 GB, MacBook Pro / Mac Studio con 64 GB, Mac Studio con 128 GB y Mac Studio Ultra con 256 GB.
- GPU consumer: no aplica a GPU dedicadas; el modelo esta empaquetado para Apple Silicon (MLX). No se documenta soporte para CUDA ni para GPUs NVIDIA.
- Opciones de despliegue: `mlx_lm.generate` (libreria MLX). No se mencionan vLLM, llama.cpp, Ollama ni TGI para este repositorio.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---:|---:|---|---|---|
| Xylolabs/AREX-2-MLX-8bit | ~26,9 B | 32K | safetensors MLX 8-bit | Apache 2.0 | KL 0,001616, top-1 98,42 % |
| Xylolabs/AREX-2-MLX-4bit | ~26,9 B | 32K | safetensors MLX 4-bit | Apache 2.0 | KL 0,023979, top-1 93,31 %, 15,49 GB |
| BAAI/AREX-2 (BF16) | ~26,9 B | no disponible | safetensors BF16 | Apache 2.0 | Referencia de fidelidad |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Alucinacion: al ser una cuantizacion del modelo base, conserva el riesgo de alucinacion del modelo original; la cuantizacion introduce ademas una divergencia residual (KL de 0,001616) frente a BF16.
- Idiomas: el repositorio no declara idiomas soportados, por lo que no puede garantizarse cobertura multilingue sin validacion previa.
- Contexto: la ventana de 32K figura en la tabla de hardware del autor; no se documenta el contexto nativo maximo del modelo base.
- Licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base BAAI/AREX-2 y de los pesos derivados.
- Plataforma: el formato MLX esta limitado a Apple Silicon; no es portable a CUDA sin reconversion.
- Benchmarks de tareas: no hay datos publicados de MMLU, HumanEval u otros, por lo que el rendimiento real en tareas no puede verificarse con la informacion disponible.
- Madurez: repositorio con 58 descargas y 0 likes, creado en diciembre de 2026; ecosistema y soporte limitados.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/AREX-2-MLX-8bit
- Modelo base: https://huggingface.co/BAAI/AREX-2
- Variante 4 bits: https://huggingface.co/Xylolabs/AREX-2-MLX-4bit
- Repositorio del pipeline de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks completos: BENCHMARKS.md (referenciado en el repositorio del modelo)
