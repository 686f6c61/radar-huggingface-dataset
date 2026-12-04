# Xylolabs/Phi-4-mini-reasoning-MLX-8bit

## Resumen

Phi-4-mini-reasoning-MLX-8bit es una cuantizacion en 8 bits del modelo microsoft/Phi-4-mini-reasoning, publicada por Xylolabs y empaquetada especificamente para el framework MLX de Apple, lo que permite ejecutarlo de forma nativa en chips Apple Silicon (series M). El modelo base es un transformer denso de aproximadamente 3.836 millones de parametros (3,8B) orientado a tareas de razonamiento, derivado de la familia Phi-4 de Microsoft.

La relevancia de esta ficha concreta no reside en el modelo original, sino en el proceso de cuantizacion: el autor documenta una evaluacion de divergencia KL y acuerdo top-1 frente a la referencia BF16 sobre WikiText-2 y prosa reservada, con resultados de 0,0519 de KL y 90,54% de top-1 en WikiText-2 para la variante de 8 bits. Esto permite al desarrollador juzgar la perdida de fidelidad antes de desplegar.

El repositorio ocupa 4,1 GB y esta bajo licencia MIT, lo que facilita su uso comercial. Se distribuye en formato safetensors con cuantizacion afin de 8 bits y grupo de 64, pensado para ejecutarse con la libreria mlx_lm. No se proporcionan datos de idiomas soportados ni resultados de benchmarks de razonamiento en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Phi-4, tag phi3) |
| Parametros totales | 3.836.021.760 (3,8B) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 32K (segun tabla de hardware del autor) |
| Tipos de cuantizacion | 8-bit affine (g=64), normas/escalas/sesgos en BF16; existe variante 4-bit OBS mixta |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base microsoft/Phi-4-mini-reasoning es un transformer denso de la familia Phi-4, con tag de arquitectura phi3 en el repositorio. Esta variante es una cuantizacion: los pesos originales en BF16 se han convertido a 8 bits mediante cuantizacion afin con grupo de 64, manteniendo normas, escalas y sesgos en BF16 para preservar estabilidad numerica. El autor menciona el uso de calibracion Hessian OBS para la variante de 4 bits, aunque para la de 8 bits no se detalla el metodo de calibracion mas alla de la evaluacion KL.

No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento del modelo base, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. El autor no documenta innovaciones arquitectonicas propias mas alla del proceso de cuantizacion y su evaluacion de fidelidad. El modelo base esta especializado en razonamiento, segun su nombre, pero no se aportan detalles tecnicos adicionales en esta ficha.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline text-generation, tag conversational).
- Razonamiento: el modelo base esta etiquetado como reasoning, orientado a tareas de razonamiento paso a paso.
- Codigo y matematicas: no confirmado explicitamente en la informacion disponible, aunque es habitual en la familia Phi-4.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; el autor no declara idiomas.
- Capacidades especiales (vision, audio, thinking mode): no disponible en la informacion proporcionada.

## Casos de uso

- Razonamiento local en Mac: ejecutar tareas de razonamiento paso a paso directamente en un MacBook con 16 GB de memoria unificada, aprovechando la cuantizacion de 8 bits y el soporte nativo de MLX para evitar dependencias de la nube.
- Asistente de desarrollo en Apple Silicon: integrar el modelo en un flujo de trabajo local para explicar fragmentos de codigo o resolver problemas algoritmicos, con contexto de 32K que permite incluir archivos completos.
- Procesamiento de documentos largos en local: analizar contratos, informes o articulos de hasta 32K tokens sin enviar datos a servicios externos, util en entornos con requisitos de privacidad.
- Prototipado rapido de aplicaciones de IA: usar mlx_lm.generate para validar prompts y flujos de razonamiento antes de comprometerse con un despliegue en servidor.
- Educacion y tutoria: generar explicaciones razonadas de problemas matematicos o logicos en un dispositivo personal, con la ventaja de que el modelo cabe en equipos de consumo.
- Evaluacion de cuantizacion: servir como referencia practica para comparar la fidelidad de 8 bits frente a la variante 4 bits del mismo autor, usando las metricas KL y top-1 publicadas.
- Investigacion en eficiencia: estudiar el impacto de la cuantizacion afin de 8 bits en un modelo de razonamiento de 3,8B, con datos de KL y acuerdo top-1 ya medidos.

## Benchmarks y rendimiento

El autor publica metricas de fidelidad de cuantizacion (no benchmarks de tareas) frente a la referencia BF16:

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| MLX 8-bit (affine g=64) | 4,08 GB | 0,051924 | 90,54% | 0,052383 | 89,23% |
| MLX 4-bit OBS (mixta) | 2,24 GB | 1,580551 | 55,58% | 0,841643 | 62,05% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada: el autor indica que la variante de 8 bits (4,08 GB) cabe en equipos con 16 GB de memoria unificada o superior.
- Equipos recomendados por el autor: MacBook Air, Mac mini, MacBook Pro y Mac Studio con 16, 24, 36, 48, 64, 128 o 256 GB de memoria unificada, todos con contexto de 32K.
- GPU: exclusivo para Apple Silicon (MLX); no se documenta soporte para GPU NVIDIA o AMD en esta variante.
- Cabe en GPU de consumo: si, en el ecosistema Apple; no se proporcionan datos para GPUs de consumo tipo RTX 4090.
- Opciones de despliegue: mlx_lm (comando `mlx_lm.generate`); no se mencionan vLLM, llama.cpp, Ollama ni TGI para este repositorio.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Phi-4-mini-reasoning-MLX-8bit | 3,8B | 32K | safetensors MLX 8-bit | MIT | Hugging Face |
| Xylolabs/Phi-4-mini-reasoning-MLX-4bit | 3,8B | 32K | safetensors MLX 4-bit mixto | MIT | Hugging Face |
| microsoft/Phi-4-mini-reasoning (BF16) | 3,8B | no disponible | safetensors BF16 | MIT | Hugging Face |

La comparativa se limita a las variantes del mismo modelo base, ya que no se dispone de datos de rendimiento en tareas para comparar con otros modelos de razonamiento de tamano similar. La diferencia clave entre las tres es el tamano (4,08 GB frente a 2,24 GB frente al BF16 original) y la fidelidad medida (KL de 0,052 frente a 1,581 en WikiText-2).

## Limitaciones y advertencias

- Perdida de fidelidad por cuantizacion: la variante de 8 bits presenta un KL de 0,052 y un acuerdo top-1 del 90,54% en WikiText-2, lo que implica cierta degradacion frente al BF16 original.
- La variante de 4 bits del mismo autor muestra una degradacion mucho mayor (KL de 1,58, top-1 del 55,58%), lo que advierte sobre el uso de cuantizaciones agresivas en tareas de razonamiento.
- Riesgo de alucinacion: inherente a modelos de lenguaje; no se documentan mitigaciones especificas en esta ficha.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Limitaciones de idioma: el autor no declara idiomas soportados, por lo que no se puede garantizar un rendimiento adecuado en castellano.
- Restricciones de licencia: licencia MIT, que permite uso comercial, pero conviene verificar las condiciones del modelo base microsoft/Phi-4-mini-reasoning.
- Dependencia de plataforma: el formato MLX solo es utilizable en Apple Silicon; no es portable a otros entornos sin reconversion.
- Contexto: el autor indica 32K, pero no se detalla el comportamiento en el limite de la ventana ni la calidad de la atencion en contextos largos.
- Repositorio con muy poca traccion (8 descargas, 0 likes), sin validacion externa de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Phi-4-mini-reasoning-MLX-8bit
- Modelo base: https://huggingface.co/microsoft/Phi-4-mini-reasoning
- Variante 4-bit del mismo autor: https://huggingface.co/Xylolabs/Phi-4-mini-reasoning-MLX-4bit
- Repositorio del autor (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
