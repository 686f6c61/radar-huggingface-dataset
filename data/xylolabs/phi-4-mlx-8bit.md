# Xylolabs/phi-4-MLX-8bit

## Resumen

phi-4-MLX-8bit es una cuantización de 8 bits del modelo microsoft/phi-4, publicada por Xylolabs y empaquetada en el formato MLX para su ejecución nativa en Apple Silicon. El modelo base phi-4 es un transformer decoder-only de 14.660 millones de parámetros desarrollado por Microsoft Research, orientado a razonamiento, matemáticas y generación de texto de alta calidad. Esta versión concreta no introduce cambios arquitectónicos: reproduce el comportamiento del original en BF16 con una pérdida de fidelidad muy reducida, medida en divergencia KL frente a la referencia.

El interés de esta ficha radica en que permite ejecutar un modelo de casi 15.000 millones de parámetros en equipos Mac con memoria unificada moderada, manteniendo una calidad prácticamente indistinguible del original. Según la model card, la cuantización 8-bit alcanza un 97,91% de coincidencia top-1 en WikiText-2 y un 98,37% en prosa reservada, con una KL media de 0,000678 y 0,000487 respectivamente.

El autor publica además una variante de 4 bits calibrada con OBS (Hessian), lo que permite elegir entre máxima fidelidad (8 bits, 15,58 GB) o menor huella de memoria (4 bits, 8,57 GB) a costa de una pérdida de calidad notablemente mayor. La licencia es MIT, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia phi-3/phi-4) |
| Parametros totales | 14.659.507.200 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32K tokens segun la tabla de hardware de la model card; 8K en configuraciones de 24 GB |
| Tipos de cuantizacion | 8-bit affine con grupo de 64, normas/escalas/sesgos en BF16; existe variante 4-bit OBS del mismo autor |
| Idiomas soportados | no disponible en la model card (el modelo base phi-4 esta orientado principalmente a ingles) |
| Licencia | MIT |
| Formato de pesos | safetensors en formato MLX (libreria mlx) |

## Arquitectura y entrenamiento

Esta publicacion es una cuantizacion, no un reentrenamiento. La arquitectura subyacente es la de microsoft/phi-4, un transformer decoder-only de aproximadamente 14.700 millones de parametros. La model card no detalla la composicion del dataset de entrenamiento original ni las fases de RLHF/DPO, por lo que esos datos deben consultarse en la model card de microsoft/phi-4.

La innovacion tecnica de esta version reside en el proceso de cuantizacion: pesos en 8 bits con esquema affine y tamano de grupo 64, manteniendo normas, escalas y sesgos en BF16 para preservar la estabilidad numerica. El autor documenta la fidelidad mediante divergencia KL y acuerdo top-1 frente a la referencia BF16 sobre WikiText-2 y un conjunto de prosa reservada. La variante 4-bit emplea calibracion OBS basada en la Hessiana, lo que explica su mejor comportamiento relativo frente a cuantizaciones ingenuas de 4 bits.

## Capacidades

- Generacion de texto y conversacion multi-turno, con el pipeline text-generation y la etiqueta conversational.
- Razonamiento y matematicas, capacidades centrales del modelo base phi-4.
- Generacion de codigo, heredada del modelo original.
- Capacidad de seguir instrucciones y responder en formato conversacional.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible para esta cuantizacion.
- Capacidades de agente y razonamiento multi-paso: no confirmado en la informacion disponible.
- Capacidades multilingues: no disponibles; el modelo base esta enfocado al ingles.
- Capacidades especiales (vision, audio, modo thinking): no disponibles.

## Casos de uso

- Asistente de desarrollo en local sobre Mac: ejecutar el modelo con `mlx_lm.generate` en un MacBook Pro de 36 GB o mas permite disponer de un asistente de codigo y explicacion de fragmentos sin conexion ni envio de datos a la nube.
- Prototipado rapido de aplicaciones de razonamiento: gracias a la alta fidelidad frente a BF16 (97,91% top-1 en WikiText-2), sirve para validar prompts y flujos de razonamiento antes de desplegar el modelo completo en infraestructura GPU.
- Procesamiento de documentos largos: con 32K tokens de contexto en equipos de 36 GB o mas, puede resumir o extraer informacion de contratos, informes o articulos extensos en una sola pasada.
- Generacion de codigo en entornos air-gapped: al ejecutarse localmente en Apple Silicon, encaja en equipos de desarrollo sin acceso a internet donde no se permite enviar codigo a APIs externas.
- Educacion y tutoria automatizada: el modelo base destaca en matematicas y explicaciones paso a paso, y esta cuantizacion permite desplegarlo en un portatil para uso individual o en aula.
- Evaluacion comparativa de cuantizaciones: util como referencia de 8 bits frente a la variante 4-bit OBS del mismo autor para medir el impacto de la compresion en tareas propias.
- Chatbot de atencion al cliente en prototipos: la ventana de contexto y el formato conversacional permiten simular dialogos multi-turno en local antes de escalar a produccion.

## Benchmarks y rendimiento

La model card proporciona metricas de fidelidad de cuantizacion (no benchmarks de tareas como MMLU o HumanEval), medidas frente a la referencia BF16:

| Metrica | MLX 8-bit | MLX 4-bit (OBS) |
|---|---|---|
| Tamano | 15,58 GB | 8,57 GB |
| WikiText-2 KL | 0,000678 | 0,02209 |
| WikiText-2 top-1 | 97,91% | 92,37% |
| Held-out KL | 0,000487 | 0,01109 |
| Held-out top-1 | 98,37% | 95,12% |

No se han publicado resultados de benchmarks de tareas (MMLU, GSM8K, HumanEval) en la informacion disponible para esta cuantizacion. Deben consultarse en la model card de microsoft/phi-4.

## Requisitos de hardware

- VRAM/memoria unificada: 15,58 GB de pesos; se recomienda al menos 24 GB de memoria unificada para el modelo con contexto de 8K.
- Equipos validados por el autor: MacBook Pro / Mac mini de 24 GB (contexto 8K); MacBook Pro de 36 GB, Mac mini de 48 GB, MacBook Pro / Mac Studio de 64 GB, Mac Studio de 128 GB y Mac Studio Ultra de 256 GB (contexto 32K).
- GPU dedicadas: no aplica de forma nativa; el formato MLX esta pensado para Apple Silicon. Para CUDA seria necesario recurrir a los pesos originales de phi-4 en otro formato.
- Cabe en GPU de consumo: no en el sentido habitual (no es un modelo CUDA/MLX cruzado); en Apple Silicon cabe desde 24 GB de memoria unificada.
- Despliegue: libreria mlx / mlx_lm (`mlx_lm.generate`). No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI para este repositorio.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Formato |
|---|---|---|---|---|---|
| Xylolabs/phi-4-MLX-8bit | 14,66B | 32K | 8-bit affine g=64 | MIT | MLX safetensors |
| Xylolabs/phi-4-MLX-4bit | 14,66B | 32K | 4-bit OBS | MIT | MLX safetensors |
| microsoft/phi-4 (BF16) | 14,66B | 16K (segun model card original) | BF16 | MIT | safetensors |

La comparacion con otros modelos de tamano similar (por ejemplo, familias de 13-14B en formato GGUF) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Es una cuantizacion: no corrige ni mitiga los sesgos del modelo base phi-4; estos deben evaluarse en la model card original.
- Riesgo de alucinacion inherente al modelo base, especialmente en dominios especializados y fechas o datos factuales.
- Idiomas: la model card no declara idiomas soportados; el modelo base esta orientado principalmente al ingles, por lo que el rendimiento en castellano puede ser inferior.
- Dependencia de plataforma: el formato MLX limita su uso a Apple Silicon; no es directamente portable a CUDA sin conversion.
- Perdida de fidelidad: aunque pequena en 8 bits (KL ~0,0007), existe; para tareas de altisima precision conviene validar contra BF16.
- Contexto practico reducido a 8K en equipos de 24 GB de memoria unificada.
- Licencia MIT permite uso comercial, pero conviene verificar las condiciones del modelo base y de los datos de entrenamiento originales.
- Repositorio con muy poca traccion (65 descargas, 0 likes) y creado recientemente; no hay evidencia de validacion independiente.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/phi-4-MLX-8bit
- Variante 4-bit del mismo autor: https://huggingface.co/Xylolabs/phi-4-MLX-4bit
- Modelo base: https://huggingface.co/microsoft/phi-4
- Repositorio del autor (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md del repositorio: incluido en el propio repo de Hugging Face (./BENCHMARKS.md)
