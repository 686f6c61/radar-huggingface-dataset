# Xylolabs/Qwen2.5-7B-MLX-4bit

## Resumen

Xylolabs/Qwen2.5-7B-MLX-4bit es una cuantizacion de 4 bits en formato MLX del modelo Qwen2.5-7B de Alibaba Qwen, publicada por Xylolabs para su ejecucion nativa en Apple Silicon. El modelo base es un transformer decoder-only denso de 7.615.616.512 parametros (7,6 B) con soporte de contexto largo y capacidades multilingues; esta version reduce el peso del repositorio a 4,39 GB, lo que permite ejecutarlo en equipos Mac con memoria unificada desde 16 GB.

La relevancia de esta ficha es practica: no aporta un modelo nuevo, sino un artefacto de despliegue orientado a inferencia local en Mac. La cuantizacion emplea una mezcla de precisiones 4/6/8 bits con calibracion Hessiana OBS y grupo afin de tamano 64, manteniendo normas, escalas y sesgos en BF16. El autor reporta una divergencia KL media de 0,032929 frente a la referencia BF16 en WikiText-2, con un 91,15% de coincidencia top-1.

El modelo se distribuye bajo licencia Apache 2.0, lo que facilita su uso comercial, y esta pensado para flujos de generacion de texto y conversacion mediante la libreria mlx_lm. No se han publicado en la informacion disponible datos sobre composicion del dataset de entrenamiento del modelo base ni sobre idiomas soportados explicitamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Qwen2.5) |
| Parametros totales | 7.615.616.512 (7,6 B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 32K tokens (segun tabla de hardware del autor) |
| Tipos de cuantizacion | 4 bits mixta 4/6/8 bits, afin por grupos g=64, calibracion Hessian OBS; normas, escalas y sesgos en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), repositorio de 4,4 GB |

## Arquitectura y entrenamiento

El modelo subyacente, Qwen2.5-7B, es un transformer decoder-only denso de 7,6 B parametros con atencion causal estandar y contexto de 32K tokens. Esta publicacion no reentrena el modelo: aplica cuantizacion post-entrenamiento sobre los pesos BF16 del checkpoint `d1497293` de Qwen/Qwen2.5-7B. La tecnica destacable es el uso de calibracion Hessian OBS (Optimal Brain Surgeon) para decidir la asignacion de precision por capa, combinando 4, 6 y 8 bits en una misma red con grupo afin de 64, mientras que normas, escalas y sesgos se conservan en BF16.

El autor publica metricas de fidelidad frente a la referencia BF16 medidas sobre WikiText-2 y prosa reservada, lo que permite estimar la perdida de calidad respecto al modelo original. No se detalla en la informacion disponible el numero de tokens de calibracion, la composicion del dataset de calibracion ni si el modelo base incorporo RLHF o DPO; esos datos corresponden a la model card original de Qwen y no se reproducen aqui.

## Capacidades

- Generacion de texto y conversacion multi-turno en el pipeline text-generation.
- Razonamiento general y respuesta a instrucciones heredadas del modelo base Qwen2.5-7B.
- Generacion de codigo y matematicas, capacidades propias de la familia Qwen2.5 (no verificadas en esta cuantizacion concreta).
- Soporte multilingue segun el modelo base; la lista concreta de idiomas no esta disponible en esta ficha.
- Ejecucion local en Apple Silicon mediante mlx_lm, con contexto de hasta 32K tokens segun el autor.
- No se documenta soporte explicito de tool calling, function calling, agentes, vision ni audio en la informacion proporcionada.

## Casos de uso

- Asistente de codigo local en Mac: con 4,39 GB de pesos y 32K de contexto, se puede ejecutar en un MacBook con 16 GB de memoria unificada para autocompletado, explicacion y refactorizacion de codigo sin conexion.
- Prototipado de chatbots en estaciones de trabajo Apple: permite iterar sobre prompts y flujos conversacionales con mlx_lm antes de desplegar en infraestructura GPU.
- Procesamiento de documentos largos en local: la ventana de 32K tokens admite resumir informes o contratos de decenas de paginas en un portatil, sin enviar datos a la nube.
- Generacion de texto en entornos con requisitos de privacidad: al ejecutarse integramente en el dispositivo, es adecuado para borradores y analisis sobre datos sensibles que no deben salir del equipo.
- Evaluacion comparativa de cuantizaciones: sirve como referencia de 4 bits frente a la variante de 8 bits del mismo autor para medir el equilibrio calidad/memoria en pipelines de investigacion.
- Educacion e investigacion: permite experimentar con tecnicas de cuantizacion (OBS, precision mixta) y medir divergencia KL frente a BF16 en hardware de consumo.
- Inferencia por lotes de baja escala en Mac Studio: con 64 GB o mas de memoria unificada se pueden mantener varias instancias o contextos largos para tareas de generacion por lotes.

## Benchmarks y rendimiento

El autor publica metricas de fidelidad de cuantizacion (no benchmarks de tareas como MMLU o HumanEval) frente a la referencia BF16:

| Variante | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit OBS | 4,39 GB | 0,032929 | 91,15% | 0,015313 | 93,55% |
| Xylolabs MLX 8-bit | 8,09 GB | 0,001196 | 97,73% | 0,000872 | 97,99% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria: aproximadamente 4,4 GB solo para pesos; con cache KV para 32K de contexto se recomienda al menos 16 GB de memoria unificada.
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4 y variantes Pro, Max, Ultra) mediante MLX; no aplica a GPU NVIDIA o AMD en este formato.
- Cabe en consumer: si, en MacBook Air y Mac mini desde 16 GB; el autor lista equipos de 16, 24, 36, 48, 64, 128 y 256 GB con contexto de 32K.
- Opciones de despliegue: mlx_lm (`mlx_lm.generate`), ecosistema MLX; no es compatible directamente con vLLM, llama.cpp, Ollama ni TGI sin conversion de formato.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen2.5-7B-MLX-4bit | 7,6 B | 32K | MLX safetensors 4 bits | Apache 2.0 | Hugging Face, 80 descargas |
| Xylolabs/Qwen2.5-7B-MLX-8bit | 7,6 B | 32K | MLX safetensors 8 bits | Apache 2.0 | Hugging Face |
| Qwen/Qwen2.5-7B (base) | 7,6 B | 32K (segun modelo base) | safetensors BF16 | Apache 2.0 | Hugging Face |

La variante de 8 bits del mismo autor ofrece mayor fidelidad (KL 0,001196 frente a 0,032929 en WikiText-2) a cambio de duplicar el tamano a 8,09 GB. El checkpoint base en BF16 es la referencia de calidad, pero requiere aproximadamente el doble de memoria que la version de 8 bits. No se dispone de datos de rendimiento en tareas para comparar con otras cuantizaciones de la comunidad.

## Limitaciones y advertencias

- La cuantizacion de 4 bits introduce degradacion medible: 91,15% de coincidencia top-1 en WikiText-2 implica que cerca de 1 de cada 11 predicciones de token difiere del modelo BF16, lo que puede acumularse en generaciones largas.
- El formato MLX solo funciona en Apple Silicon; no es portable a GPU NVIDIA ni a servidores x86 convencionales sin conversion.
- No se documentan sesgos especificos de esta cuantizacion; hereda los del modelo base Qwen2.5-7B, no evaluados aqui.
- Riesgo de alucinacion propio de un modelo de 7 B: adecuado para asistencia, no recomendado como fuente de verdad sin verificacion.
- La lista de idiomas soportados no esta disponible en esta ficha; conviene validar el comportamiento en castellano antes de usarlo en produccion.
- No se documenta soporte de tool calling ni de modo thinking en esta variante; verificar con pruebas propias si se necesita.
- Aunque la licencia Apache 2.0 permite uso comercial, el autor no ofrece garantias sobre la calidad de la cuantizacion para cargas criticas.
- El modelo tiene muy poca traccion (80 descargas, 0 likes) y actualizaciones recientes (diciembre de 2026); conviene fijar la revision concreta en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-7B-MLX-4bit
- Variante de 8 bits: https://huggingface.co/Xylolabs/Qwen2.5-7B-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B
- Repositorio del autor (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md del repositorio del modelo: https://huggingface.co/Xylolabs/Qwen2.5-7B-MLX-4bit/blob/main/BENCHMARKS.md
