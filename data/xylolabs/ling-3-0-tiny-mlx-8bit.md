# Xylolabs/Ling-3.0-tiny-MLX-8bit

## Resumen

Ling-3.0-tiny-MLX-8bit es una cuantizacion de 8 bits en formato MLX del modelo inclusionAI/Ling-3.0-tiny, publicada por Xylolabs para su ejecucion en Apple Silicon. El modelo base pertenece a la familia Ling-3.0 de inclusionAI y emplea la arquitectura bailing_hybrid, un diseno hibrido que combina mecanismos de atencion con componentes de estado recurrente. Con aproximadamente 7.900 millones de parametros totales, se posiciona en la gama compacta de modelos conversacionales y de generacion de texto.

La relevancia de esta ficha concreta reside en su empaquetado: una cuantizacion afin de 8 bits (grupo de 64, con normas, escalas y sesgos en BF16) que preserva una fidelidad muy alta respecto a la referencia BF16, con una divergencia KL media de 0,009448 y un 95,81% de acuerdo top-1 en WikiText-2. El repositorio ocupa 8,9 GB y esta pensado para ejecutarse con la libreria mlx_lm en equipos Mac con memoria unificada desde 16 GB.

El modelo se distribuye bajo licencia MIT, lo que facilita su uso comercial, y esta etiquetado para generacion de texto y uso conversacional. No se dispone de informacion sobre los idiomas soportados ni sobre el proceso de entrenamiento del modelo base en la documentacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | bailing_hybrid (transformer hibrido, segun tag del modelo) |
| Parametros totales | 7.893.355.648 (aprox. 7,9 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 32K tokens (segun tabla de hardware del autor); 8K en equipos de 16 GB |
| Tipos de cuantizacion | 8 bits afin (g=64, normas/escalas/sesgos en BF16); existe variante 4 bits OBS |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX), libreria mlx |

## Arquitectura y entrenamiento

El modelo base Ling-3.0-tiny emplea la arquitectura identificada como bailing_hybrid, que segun la etiqueta del repositorio corresponde a un diseno hibrido. No se detalla en la informacion disponible la composicion exacta de capas (atencion, estado recurrente o mezcla de ambos), el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La contribucion tecnica de esta publicacion es la cuantizacion: se aplica cuantizacion afin de 8 bits con tamano de grupo 64, manteniendo normas, escalas y sesgos en BF16 para preservar precision. El autor reporta metricas de fidelidad frente a la referencia BF16 (divergencia KL y acuerdo top-1) en WikiText-2 y en prosa reservada, y ofrece en paralelo una variante de 4 bits calibrada con OBS (Optimal Brain Surgeon basado en Hessiano). No se documentan innovaciones de decodificacion especulativa ni de atencion lineal en la informacion proporcionada.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline text-generation, tag conversational).
- Razonamiento y respuesta a instrucciones, heredado del modelo base Ling-3.0-tiny.
- Ejecucion local en Apple Silicon mediante la libreria MLX.
- Cuantizacion de 8 bits con alta fidelidad respecto a BF16 (95,81% de acuerdo top-1 en WikiText-2).
- Soporte de contexto largo de hasta 32K tokens en equipos con memoria suficiente.
- Soporte de tool calling / function calling: no disponible en la informacion.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion.
- Capacidades multilingues: no disponible en la informacion.
- Vision, audio o modo thinking: no disponible en la informacion.

## Casos de uso

- Asistente conversacional local en Mac: el modelo puede gestionar dialogos multi-turno directamente en un MacBook o Mac mini con 16 GB de memoria unificada, sin depender de la nube, gracias a su cuantizacion de 8 bits y su tamano de 8,9 GB.
- Procesamiento de documentos largos: con hasta 32K tokens de contexto en equipos de 24 GB o mas, es adecuado para resumir o extraer informacion de articulos, informes o transcripciones extensas.
- Prototipado de aplicaciones de IA en desarrollo: al ser un modelo compacto con licencia MIT, permite integrarlo en pruebas de concepto y entornos de desarrollo sin coste de licencia.
- Generacion de texto en escritorio: tareas de redaccion asistida, reescritura y generacion de borradores ejecutadas localmente con mlx_lm.
- Evaluacion de tecnicas de cuantizacion: sirve como referencia practica para comparar el impacto de 8 bits frente a 4 bits (variante OBS) en calidad de generacion mediante divergencia KL y acuerdo top-1.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse en local en Apple Silicon, los datos no salen del dispositivo, lo que encaja en escenarios con datos sensibles.
- Integracion en herramientas de linea de comandos: mediante `mlx_lm.generate` puede incorporarse a scripts y flujos de automatizacion de texto en macOS.

## Benchmarks y rendimiento

El autor publica metricas de fidelidad de cuantizacion (no benchmarks de tareas como MMLU o HumanEval) frente a la referencia BF16:

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| MLX 8-bit (afin g=64) | 8,87 GB | 0,009448 | 95,81% | 0,006069 | 96,27% |
| MLX 4-bit (OBS) | 5,52 GB | 0,054502 | 90,10% | 0,032411 | 91,90% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM / memoria unificada: la cuantizacion de 8 bits ocupa 8,87 GB; el repositorio pesa 8,9 GB.
- MacBook Air / Mac mini con 16 GB: cabe con contexto de 8K.
- MacBook Pro / Mac mini con 24 GB o mas: cabe con contexto de 32K.
- Mac Studio (64 GB, 128 GB, 256 GB): cabe con contexto de 32K.
- GPU dedicadas (A100, H100, RTX 4090): no aplica directamente, ya que el formato es MLX para Apple Silicon; no se documenta soporte en CUDA.
- Opciones de despliegue: libreria mlx_lm (comando `mlx_lm.generate`); no se documenta soporte en vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / plataforma | Licencia | Notas |
|---|---|---|---|---|---|
| Ling-3.0-tiny-MLX-8bit (este) | ~7,9 mil millones | hasta 32K | MLX 8 bits, Apple Silicon | MIT | KL 0,009448 en WikiText-2 |
| Ling-3.0-tiny-MLX-4bit (OBS) | ~7,9 mil millones | hasta 32K | MLX 4 bits, Apple Silicon | MIT | 5,52 GB, KL 0,054502 |
| inclusionAI/Ling-3.0-tiny (base) | ~7,9 mil millones | no disponible | BF16, safetensors | MIT | Referencia de fidelidad |

No se dispone de datos de benchmarks de tareas para comparar con otras familias de modelos del mismo tamano en la informacion proporcionada.

## Limitaciones y advertencias

- Solo es ejecutable en Apple Silicon mediante MLX; no es compatible directamente con CUDA, vLLM o llama.cpp.
- La cuantizacion de 8 bits introduce una pequena perdida de fidelidad (KL 0,009448, acuerdo top-1 95,81% en WikiText-2) respecto a BF16.
- No se documentan los idiomas soportados, por lo que el rendimiento multilingue es incierto.
- No hay informacion sobre sesgos conocidos del modelo base ni sobre su dataset de entrenamiento.
- Riesgo de alucinacion inherente a los modelos generativos; no se documenta mitigacion especifica.
- El contexto se limita a 8K en equipos de 16 GB, frente a 32K en equipos con 24 GB o mas.
- Aunque la licencia MIT permite uso comercial, conviene verificar las condiciones del modelo base inclusionAI/Ling-3.0-tiny.
- El repositorio tiene pocas descargas (75) y cero likes, lo que sugiere validacion comunitaria limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Ling-3.0-tiny-MLX-8bit
- Variante 4 bits: https://huggingface.co/Xylolabs/Ling-3.0-tiny-MLX-4bit
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.0-tiny
- Repositorio del autor (tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: incluido en el repositorio del modelo (./BENCHMARKS.md)
