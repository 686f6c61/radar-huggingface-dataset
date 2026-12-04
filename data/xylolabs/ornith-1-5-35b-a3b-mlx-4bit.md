# Xylolabs/Ornith-1.5-35B-A3B-MLX-4bit

## Resumen

Ornith-1.5-35B-A3B-MLX-4bit es una cuantizacion de 4 bits en formato MLX del modelo ornith-ai/Ornith-1.5-35B-A3B, publicada por Xylolabs para su ejecucion en Apple Silicon. El modelo base es un transformer de tipo mezcla de expertos (MoE) con 34.660.608.768 parametros totales y un esquema de activacion de aproximadamente 3.000 millones de parametros por token, segun indica el sufijo A3B de su nombre. La arquitectura declarada en los metadatos es qwen3_5_moe.

La relevancia de esta publicacion es practica: permite ejecutar un modelo MoE de unos 35.000 millones de parametros en equipos Mac con memoria unificada de 36 GB o superior, algo imposible con los pesos en BF16. El repositorio ocupa 21,4 GB y emplea una cuantizacion mixta de 4, 6 y 8 bits con calibracion OBS (Hessian), manteniendo normas, escalas y sesgos en BF16.

La ficha se centra en la version cuantizada; los detalles de entrenamiento, contexto nativo e idiomas del modelo original no estan disponibles en la informacion proporcionada y se indican como tales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen3_5_moe) |
| Parametros totales | 34.660.608.768 |
| Parametros activos | aproximadamente 3.000 millones (segun sufijo A3B; no confirmado en la model card) |
| Longitud de contexto | 32K (segun tabla de hardware de la model card) |
| Tipos de cuantizacion | MLX 4-bit mixta (4/6/8 bits, affine g=64, OBS con calibracion Hessian); existe tambien una version MLX 8-bit |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX, cuantizado) |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura de mezcla de expertos identificada como qwen3_5_moe. Con 34.660 millones de parametros totales y una activacion estimada de unos 3.000 millones por token, el coste de inferencia se aproxima al de un modelo denso de ese orden, mientras que la capacidad de representacion corresponde al total. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

La innovacion de esta publicacion es la cuantizacion. Xylolabs aplica una cuantizacion mixta con asignacion de precision por capa (4, 6 u 8 bits) guiada por calibracion OBS basada en la matriz Hessiana, con grupos affine de tamano 64 y normas, escalas y sesgos en BF16. El resultado reduce el peso de 36,83 GB (8 bits) a 21,39 GB (4 bits). La model card reporta la divergencia KL y la coincidencia top-1 frente a la referencia BF16: 0,045142 de KL y 91,28% de top-1 en WikiText-2, y 0,046868 de KL y 91,98% de top-1 en prosa reservada.

## Capacidades

- Generacion de texto y conversacion multi-turno; la etiqueta conversational figura en los metadatos del repositorio.
- Razonamiento y generacion de codigo: capacidades esperables de la familia base, aunque no se documentan explicitamente en la model card.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; los idiomas no estan declarados.
- Capacidades especiales (modo thinking, vision, audio): no disponible.
- Ventana de contexto operativa de 32K tokens en la configuracion de hardware documentada.

## Casos de uso

- Asistentes conversacionales locales en Mac: el modelo puede mantener conversaciones multi-turno con hasta 32K tokens de contexto en un MacBook Pro de 36 GB de memoria unificada, sin conexion a servicios externos y sin coste por token.
- Procesamiento de documentos largos en local: con 32K de contexto se pueden resumir, extraer datos o responder preguntas sobre informes, contratos o articulos tecnicos directamente en el portatil, manteniendo los datos en el dispositivo.
- Prototipado de aplicaciones de IA en Apple Silicon: el formato MLX permite integrar el modelo en flujos de desarrollo nativos de macOS mediante mlx_lm, con una API sencilla para generacion y evaluacion.
- Generacion de codigo en entornos con requisitos de privacidad: al ejecutarse localmente, el codigo y los prompts no salen del equipo, lo que encaja en entornos con politicas estrictas de confidencialidad.
- Investigacion y evaluacion de cuantizacion: el repositorio incluye metricas de KL y top-1 frente a BF16, lo que lo convierte en un caso de estudio util para medir el impacto de la cuantizacion mixta en modelos MoE.
- Despliegue de bajo coste en Mac mini o Mac Studio: con 48 GB o mas de memoria unificada se puede servir el modelo como backend de una herramienta interna o de un asistente de equipo sin infraestructura GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La model card solo reporta metricas de fidelidad de la cuantizacion frente a la referencia BF16:

| Metrica | MLX 8-bit | MLX 4-bit OBS |
|---|---:|---:|
| Tamano | 36,83 GB | 21,39 GB |
| KL WikiText-2 | 0,021960 | 0,045142 |
| Top-1 WikiText-2 | 93,79% | 91,28% |
| KL prosa reservada | 0,015390 | 0,046868 |
| Top-1 prosa reservada | 95,05% | 91,98% |

## Requisitos de hardware

- Memoria unificada minima: 36 GB para ejecutar la version de 4 bits con 32K de contexto (MacBook Pro).
- Configuraciones documentadas: 36 GB, 48 GB, 64 GB, 128 GB y 256 GB, todas con contexto de 32K segun la model card.
- GPU dedicadas: no aplica; el formato MLX esta pensado para Apple Silicon. No se documenta soporte en GPU NVIDIA o AMD.
- Cabe en GPU de consumo: no en el sentido tradicional; requiere Apple Silicon con memoria unificada de al menos 36 GB.
- Opciones de despliegue: mlx_lm (comando `mlx_lm.generate`); no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI para este repositorio.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ornith-1.5-35B-A3B-MLX-4bit | 34,66B totales, ~3B activos | 32K | MLX safetensors 4-bit | MIT | Hugging Face |
| Ornith-1.5-35B-A3B-MLX-8bit | 34,66B totales, ~3B activos | 32K | MLX safetensors 8-bit | MIT | Hugging Face |
| ornith-ai/Ornith-1.5-35B-A3B (base) | 34,66B totales, ~3B activos | no disponible | safetensors BF16 | MIT | Hugging Face |

No se dispone de datos de rendimiento en tareas que permitan comparar con modelos de otras familias; la comparativa se limita a las variantes del mismo modelo.

## Limitaciones y advertencias

- La cuantizacion de 4 bits introduce una perdida medible de fidelidad: la coincidencia top-1 baja del 93,79% al 91,28% en WikiText-2 respecto a la version de 8 bits, y la divergencia KL se duplica aproximadamente.
- El modelo solo se distribuye en formato MLX; no es utilizable directamente en GPU NVIDIA, AMD o en entornos de servidor tradicionales sin conversion adicional.
- Requiere al menos 36 GB de memoria unificada en Apple Silicon, lo que excluye a la mayoria de portatiles de consumo.
- Los idiomas soportados no estan declarados; no se puede garantizar un rendimiento adecuado en castellano sin evaluacion previa.
- No hay informacion sobre sesgos, riesgo de alucinacion ni comportamiento en dominios especializados; se recomienda evaluacion propia antes de usar en produccion.
- La licencia MIT permite uso comercial, pero conviene verificar las condiciones del modelo base ornith-ai/Ornith-1.5-35B-A3B por si impusieran requisitos adicionales.
- El repositorio tiene 0 descargas y fue creado recientemente; no hay evidencia de uso en produccion ni validacion independiente de las metricas reportadas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Ornith-1.5-35B-A3B-MLX-4bit
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B
- Version MLX 8-bit: https://huggingface.co/Xylolabs/Ornith-1.5-35B-A3B-MLX-8bit
- Repositorio de Xylolabs (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
