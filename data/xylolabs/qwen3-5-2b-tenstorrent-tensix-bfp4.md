# Xylolabs/Qwen3.5-2B-Tenstorrent-Tensix-BFP4

## Resumen

Qwen3.5-2B-Tenstorrent-Tensix-BFP4 es una cuantizacion del modelo Qwen3.5-2B de Qwen Team, adaptada por Xylolabs para ejecutarse en aceleradores NPU de Tenstorrent (arquitecturas Wormhole y Blackhole) mediante el formato block floating point de 4 bits (bfloat4_b). El modelo base resuelve tareas multimodales de imagen-texto a texto y conversacionales, con 2.274.069.824 parametros totales y licencia Apache 2.0.

La relevancia de esta version radica en que traslada un modelo multimodal de 2B parametros al ecosistema Tenstorrent, un hardware abierto alternativo a las GPU convencionales, con un peso empaquetado de 2,6 GB en el repositorio. La cuantizacion solo afecta a DeltaNet, atencion y MLP (en bfloat4_b), mientras el resto de capas se conserva en bf16/float32, con una divergencia media de KL de 0,0577 respecto al checkpoint BF16.

El modelo se publica como pesos empaquetados en tiles Tensix (TT-NN), no como safetensors estandar cargables directamente en Transformers, y requiere el runner especifico de Xylolabs para su ejecucion o un paso de desempaquetado previo a bf16. Los idiomas declarados son ingles y coreano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con DeltaNet (atencion hibrida), segun estructura de pesos del modelo base Qwen3.5-2B |
| Parametros totales | 2.274.069.824 |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP4 (block floating point 4 bits, bfloat4_b) en DeltaNet, atencion y MLP; resto en bf16/float32 |
| Idiomas soportados | en, ko |
| Licencia | apache-2.0 |
| Formato de pesos | Tiles Tensix empaquetados (tensix_pack.json, quant4.json); no safetensors estandar; desempaquetable a bf16 |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-2B pertenece a la familia Qwen3.5, descrita en la cita como orientada a "agentes multimodales nativos". La estructura de pesos cuantizada incluye capas DeltaNet, atencion y MLP, lo que sugiere una arquitectura hibrida con mecanismos de atencion lineal/DeltaNet combinados con atencion convencional, ademas de un pipeline image-text-to-text. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO.

La intervencion de Xylolabs consiste en una cuantizacion post-entrenamiento (GPTQ sobre block floating point, segun el nombre del repositorio tensix-bfp-gptq) que convierte los pesos a bfloat4_b en las capas indicadas y los empaqueta en el formato de tiles TT-NN para NPU Tensix. La fidelidad de la cuantizacion se mide con una divergencia KL media de 0,0577 frente al modelo en BF16. No se detalla la metodologia de calibracion ni el conjunto de datos usado para el proceso GPTQ.

## Capacidades

- Generacion de texto y respuesta conversacional multi-turno.
- Procesamiento de entrada multimodal imagen-texto (pipeline image-text-to-text).
- Razonamiento y respuesta a preguntas generales.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible.
- Razonamiento multi-paso y uso como agente: no confirmado en la informacion disponible.
- Capacidades multilingues limitadas a ingles y coreano segun los metadatos.
- Modo thinking explicito: no disponible en la informacion.
- Ejecucion en hardware Tenstorrent Tensix (Wormhole, Blackhole) mediante tensix-runner.

## Casos de uso

- Inferencia en NPU Tenstorrent: desplegar un modelo multimodal de 2B parametros en aceleradores Wormhole o Blackhole para entornos que buscan alternativas a GPU, usando tensix-runner como runtime.
- Prototipado de asistentes conversacionales en ingles o coreano: el modelo gestiona dialogos multi-turno con un coste de memoria reducido gracias a los 2,6 GB empaquetados en BFP4.
- Descripcion de imagenes y VQA ligera: al ser un modelo image-text-to-text, permite generar respuestas sobre contenido visual en aplicaciones de accesibilidad o etiquetado.
- Evaluacion de cuantizacion BFP4 en produccion: util como referencia para medir el impacto de bfloat4_b (KL 0,0577) frente a BF16 en tareas reales antes de adoptar el formato en modelos mayores.
- Investigacion en hardware abierto: banco de pruebas para estudiar el rendimiento de TT-NN y tensix-runner con modelos multimodales cuantizados.
- Desempaquetado a bf16 para pipelines Transformers: usando tensix_bfp.packed se obtiene un checkpoint bf16 que puede integrarse en flujos estandar cuando no se dispone de NPU Tenstorrent.

## Benchmarks y rendimiento

La model card solo reporta la fidelidad de cuantizacion respecto al modelo BF16:

| Metrica | Valor |
|---|---|
| Divergencia KL media a BF16 | 0,0577 |
| Tamano empaquetado | 2,600 GB |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card remite a BENCHMARKS.md del repositorio para la comparativa completa, no incluida en los datos proporcionados.

## Requisitos de hardware

- Hardware objetivo: NPU Tenstorrent Tensix (Wormhole, Blackhole); no esta pensado para GPU convencional en su formato empaquetado.
- VRAM: no aplica en el formato nativo (se ejecuta en memoria de la NPU Tensix); el checkpoint empaquetado ocupa 2,6 GB.
- Version de software: tensix-runner e4361257 o posterior, obligatorio.
- Despliegue: tensix-runner para el formato empaquetado; desempaquetado a bf16 con tensix_bfp.packed para usar con Transformers.
- GPU consumer: no disponible para el formato empaquetado; el checkpoint bf16 desempaquetado (aproximadamente 4,5 GB en bf16) podria caber en GPU con 8 GB o mas, aunque este dato no se confirma en la informacion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Qwen3.5-2B-Tenstorrent-Tensix-BFP4 | 2,27B | no disponible | Tiles Tensix BFP4 | Apache 2.0 | NPU Tenstorrent |
| Qwen3.5-2B (base) | 2,27B | no disponible | safetensors bf16 | Apache 2.0 | GPU/CPU |
| Alternativas de 2B cuantizadas para NPU | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada; la unica metrica objetiva es la divergencia KL de 0,0577 frente al BF16 del propio modelo base.

## Limitaciones y advertencias

- El formato empaquetado no es cargable directamente en Transformers ni en llama.cpp/Ollama; requiere tensix-runner o un desempaquetado previo.
- Dependencia de una version concreta del runner (e4361257 o posterior) y de hardware Tenstorrent; no es portable a GPU sin conversion.
- La cuantizacion BFP4 introduce una divergencia medible (KL 0,0577) que puede degradar tareas sensibles a precision, como matematicas o codigo.
- Idiomas limitados a ingles y coreano; el castellano no figura como soportado.
- Riesgo de alucinacion inherente a modelos de 2B parametros; no se documentan mitigaciones.
- Sesgos: no se documentan evaluaciones de sesgo en la informacion disponible.
- La model card no detalla la longitud de contexto, lo que impide planificar cargas de contexto largo.
- Licencia Apache 2.0 permite uso comercial, pero se debe conservar el aviso NOTICE con los cambios de Xylolabs.
- Repositorio con 100 descargas y 0 likes; ecosistema y soporte comunitario muy reducidos.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-2B-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Runner tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Documentacion Tenstorrent: https://docs.tenstorrent.com
- Blog Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Benchmarks del autor: BENCHMARKS.md en el repositorio de Hugging Face
