# Xylolabs/Qwen3-4B-SafeRL-MLX-4bit

## Resumen

Qwen3-4B-SafeRL-MLX-4bit es una cuantizacion en 4 bits del modelo Qwen/Qwen3-4B-SafeRL, publicada por Xylolabs y optimizada para ejecutarse sobre Apple Silicon mediante el framework MLX. El modelo base es un transformer denso de Qwen con 4.022.468.096 parametros, afinado con tecnicas de alineamiento de seguridad (SafeRL) sobre la familia Qwen3. Esta version cuantizada reduce el peso del repositorio a 2,3 GB, lo que permite ejecutar un modelo de 4B en equipos con memoria unificada de 16 GB.

La relevancia de esta ficha radica en que combina tres elementos poco habituales: una cuantizacion mixta 4/6/8 bits con calibracion Hessiana OBS (Optimal Brain Surgeon), evaluacion de fidelidad frente a la referencia BF16 mediante divergencia KL y acuerdo top-1, y un enfoque exclusivo para el ecosistema MLX de Apple. No es un modelo nuevo entrenado desde cero, sino un artefacto de despliegue que preserva el comportamiento del modelo original con una perdida medible y documentada.

El modelo esta pensado para desarrolladores que quieran inferencia local en Mac con una ventana de contexto de 32K tokens declarada por el autor. La licencia Apache 2.0 facilita su uso comercial, aunque las capacidades reales heredan las del Qwen3-4B-SafeRL original, sobre el que no se aportan datos de entrenamiento en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3), cuantizado para MLX |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 32K tokens (segun la model card) |
| Tipos de cuantizacion | 4-bit mixto (4/6/8 bits, affine g=64, normas/escalas/sesgos en BF16); existe variante 8-bit del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del checkpoint Qwen/Qwen3-4B-SafeRL (revision `1b95ccb8`), que a su vez pertenece a la familia Qwen3 de Alibaba, basada en transformers densos con atencion por cabezas y contexto extendido. Esta publicacion no entrena el modelo: aplica cuantizacion post-entrenamiento con calibracion Hessiana OBS sobre un esquema mixto de 4, 6 y 8 bits con grupos de 64 elementos y parametros de normalizacion en BF16. El resultado se empaqueta en safetensors compatibles con MLX.

La innovacion tecnica destacable es la mezcla de precisiones por capa o modulo combinada con OBS, que asigna mas bits a los pesos mas sensibles y menos a los menos criticos. El autor documenta la fidelidad frente a la referencia BF16: divergencia KL media de 0,0598 y acuerdo top-1 del 89,38 % en WikiText-2, y 0,0664 / 88,84 % en prosa reservada. No se detallan en la informacion disponible los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO), mas alla de la referencia implicita a un proceso de alineamiento de seguridad en el nombre SafeRL.

## Capacidades

- Generacion de texto y conversacion multi-turno, heredadas del modelo base Qwen3-4B-SafeRL.
- Razonamiento y respuesta a instrucciones, presumiblemente con soporte de modo de pensamiento (etiquetas think) propio de la familia Qwen3; no confirmado en la model card.
- Generacion de codigo y matematicas: capacidades tipicas de Qwen3, no verificadas en la informacion disponible.
- Soporte de tool calling y function calling: no documentado en esta publicacion.
- Capacidades de agente y razonamiento multi-paso: no documentadas.
- Multilingue: no disponible; la model card no especifica idiomas.
- Capacidades especiales (vision, audio): no disponibles; el modelo base es solo texto.

## Casos de uso

- Asistente local en Mac: ejecutar un chatbot de 4B en un MacBook Air de 16 GB usando `mlx_lm.generate`, con contexto de 32K para conversaciones largas o documentos extensos.
- Prototipado rapido en Apple Silicon: validar prompts y flujos conversacionales sin depender de GPU dedicada ni de servicios en la nube, gracias a los 2,3 GB del repositorio.
- Procesamiento de documentos con contexto largo: resumir o extraer informacion de textos de hasta 32K tokens en local, manteniendo los datos en el dispositivo.
- Desarrollo de aplicaciones MLX: integrar el modelo en apps Swift o Python sobre MLX para tareas de generacion de texto en escritorio, aprovechando el formato nativo del framework.
- Evaluacion de cuantizaciones: usar el par 4-bit / 8-bit del mismo autor para comparar calidad frente a coste de memoria en pipelines de investigacion sobre compresion de modelos.
- Filtrado y clasificacion de contenido sensible: aprovechar el alineamiento de seguridad del modelo base (SafeRL) para tareas de moderacion o generacion con restricciones, con la cautela de que no se documentan evaluaciones de seguridad especificas.
- Educacion y experimentacion offline: entornos sin conectividad o con requisitos de privacidad donde un modelo local de 4B es suficiente para tareas de redaccion y Q&A.

## Benchmarks y rendimiento

La model card solo publica metricas de fidelidad de cuantizacion frente a la referencia BF16, no benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.).

| Metrica | MLX 4-bit OBS | MLX 8-bit |
|---|---:|---:|
| Tamano | 2,32 GB | 4,27 GB |
| WikiText-2 KL | 0,059755 | 0,0016779 |
| WikiText-2 top-1 | 89,38 % | 97,84 % |
| Held-out KL | 0,066354 | 0,0017277 |
| Held-out top-1 | 88,84 % | 97,82 % |

No se han publicado resultados de benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- VRAM / memoria unificada estimada: unos 2,3 GB para los pesos en 4 bits; con cache KV para 32K de contexto el consumo real es mayor, pero el autor confirma encaje en equipos de 16 GB.
- GPU recomendadas: no aplica GPU dedicada; el modelo esta disenado para Apple Silicon (M1/M2/M3/M4 en adelante) mediante MLX.
- Cabe en consumer hardware: si, en MacBook Air y Mac mini con 16 GB de memoria unificada segun la tabla del autor; tambien en configuraciones de 24, 36, 48, 64, 128 y 256 GB.
- Opciones de despliegue: `mlx_lm` (libreria MLX-LM); no se documenta soporte para vLLM, llama.cpp, Ollama o TGI, ya que el formato es especifico de MLX.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Plataforma |
|---|---|---:|---|---|---|
| Xylolabs/Qwen3-4B-SafeRL-MLX-4bit | 4,02B | 32K | 4-bit mixto OBS | Apache 2.0 | Apple Silicon (MLX) |
| Xylolabs/Qwen3-4B-SafeRL-MLX-8bit | 4,02B | 32K | 8-bit | Apache 2.0 | Apple Silicon (MLX) |
| Qwen/Qwen3-4B-SafeRL (BF16) | 4,02B | no disponible | BF16 | Apache 2.0 | GPU / CPU generica |

La comparacion con alternativas de otros autores (por ejemplo, cuantizaciones GGUF del mismo Qwen3-4B para llama.cpp) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Perdida de calidad medible: el 4-bit mixto degrada la fidelidad frente a BF16 (KL 0,0598, top-1 89,38 % en WikiText-2); para tareas sensibles a la precision conviene usar la variante 8-bit o el modelo original.
- Plataforma restringida: el formato es MLX y no es portable directamente a CUDA, ROCm ni CPU generica sin conversion.
- Idiomas no declarados: la model card no especifica cobertura linguistica; no se puede asumir un rendimiento multilingue sin verificar el modelo base.
- Riesgo de alucinacion: inherente a los modelos de 4B; no se documentan evaluaciones de veracidad.
- Sesgos: no se documentan analisis de sesgo en la informacion disponible.
- Seguridad: aunque el modelo base se denomine SafeRL, esta publicacion no aporta evaluaciones de seguridad propias; el alineamiento del base no garantiza comportamiento seguro en todos los casos.
- Soporte limitado: 71 descargas y 0 likes en el momento de la consulta, sin comunidad consolidada ni issues documentadas.
- Sin benchmarks de tareas: no hay datos publicados de MMLU, HumanEval o GSM8K para esta cuantizacion.
- Uso comercial: permitido por Apache 2.0, pero conviene revisar los terminos del modelo base Qwen3-4B-SafeRL.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-SafeRL-MLX-4bit
- Variante 8-bit del mismo autor: https://huggingface.co/Xylolabs/Qwen3-4B-SafeRL-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-SafeRL
- Repositorio de herramientas del autor (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
