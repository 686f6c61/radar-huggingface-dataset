# Xylolabs/Ling-3.0-flash-Sante-NVFP4

## Resumen

Ling-3.0-flash-Sante-NVFP4 es la version cuantizada en NVFP4 (`W4A16_NVFP4`, formato `modelopt_fp4`) del modelo inclusionAI/Ling-3.0-flash-Sante, un modelo MoE híbrido especializado en salud. La cuantizacion la ha realizado Xylolabs sobre el checkpoint upstream `f74bd27bd26f` y el resultado se distribuye bajo licencia MIT. El modelo original procede de inclusionAI y esta orientado a razonamiento médico, investigacion sanitaria y flujos asistidos por herramientas.

El modelo base es un MoE de arquitectura hibrida con atencion lineal (Kimi Delta Attention), MLA con compuertas y capas MoE dispersas: 124.000 millones de parametros totales con 5.100 millones activos por token. Su entrenamiento se extiende hasta 256K tokens de contexto, lo que lo hace util para analisis de documentos largos, sintesis de evidencia y razonamiento multi-paso.

La relevancia de esta build concreta es de despliegue: los pesos ocupan 77,02 GB (71,73 GiB) y caben en una sola GPU H200, RTX PRO 6000 o DGX Spark de 128 GB, con perdida de calidad medida frente al BF16 upstream mediante divergencia KL (KL media de 0,0244 y 97,04 % de acuerdo top-1 en WikiText-2). Esto convierte un modelo de 124B en una alternativa desplegable en un nodo unico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrido de transformer con atencion lineal Kimi Delta Attention (KDA), MLA con compuertas y capas MoE dispersas; codigo personalizado (`bailing_hybrid`) |
| Parametros totales | 124B |
| Parametros activos | 5.1B por token |
| Longitud de contexto | 256K tokens (entrenamiento) |
| Tipos de cuantizacion | NVFP4 `W4A16_NVFP4` (`modelopt_fp4`); expertos ruteados en FP4, resto en BF16/F32 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors, repositorio de 77,1 GB (pesos de 77,02 GB / 71,73 GiB) |

Detalle de la cuantizacion: los expertos MoE ruteados de las capas 2 a 41 y la capa MTP 42 se cuantizan a FP4; las capas densas 0 y 1, atencion, expertos compartidos, routers, normas, embeddings y `lm_head` permanecen en BF16/F32.

## Arquitectura y entrenamiento

El modelo base combina tres mecanismos en una arquitectura hibrida de tipo MoE disperso: atencion lineal Kimi Delta Attention (KDA), atencion MLA con compuertas y capas de mezcla de expertos (MoE) con direccionamiento disperso. Con 124B de parametros totales y 5,1B activos por token, el coste de inferencia se aproxima al de un modelo denso de ~5B manteniendo la capacidad representacional de uno de 124B. Incorpora una capa MTP (multi-token prediction), que en esta build se cuantiza tambien a FP4 y puede usarse como decodificacion especulativa en vLLM (`method: mtp`, 1 token especulativo).

El modelo se entrena para contextos de hasta 256K tokens. La model card upstream cita evaluaciones en tareas sanitarias profesionales, conocimiento y seguridad médica, razonamiento complejo, deep research, colaboracion multi-agente y agentes asistidos por herramientas, pero no detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF/DPO. Respecto a la cuantizacion, Xylolabs publica que las capas ruteadas 35 a 41 llevan clamps SwiGLU de 4, las compartidas 34 a 39 de 5 y las compartidas 40 y 41 de 7; se requieren para replicar la calibracion al usar el backend `marlin` en Hopper y Blackwell.

## Capacidades

- Generacion de texto conversacional con modo de razonamiento (thinking mode) activado por defecto, con etiquetas think.
- Razonamiento médico complejo, conocimiento sanitario profesional y evaluacion de seguridad clínica.
- Deep research: analisis de documentos largos de hasta 256K tokens y sintesis de evidencia.
- Tool calling / function calling mediante frameworks de serving compatibles (vLLM con `--reasoning-parser ling3`).
- Flujos de agente multi-paso y colaboracion multi-agente.
- Decodificacion especulativa integrada via capa MTP (`num_speculative_tokens: 1`).
- Conserva las capacidades generales de Ling-3.0-flash fuera del dominio sanitario.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Analisis de historia clinica y documentacion médica extensa: con 256K tokens de contexto, el modelo puede ingerir un dossier completo de un paciente o un protocolo y responder preguntas sobre el, siempre con revision humana obligatoria.
- Sintesis de evidencia para investigacion: procesar articulos, guias y revisiones sistematicas en una sola ventana de contexto y producir resumenes estructurados con trazabilidad de fuente.
- Asistencia a la codificacion clínica: generar sugerencias de codigos y terminos estandar (por ejemplo, terminologia oncológica) en pipelines de revision, con validacion posterior por codificadores humanos.
- Chatbot interno de soporte a personal sanitario: conversaciones multi-turno con tool calling para consultar bases de conocimiento internas o APIs de protocolos, desplegado en vLLM con un solo H200 o RTX PRO 6000.
- Agente de deep research sanitario: orquestacion multi-paso con llamadas a herramientas de busqueda y lectura de documentos, usando el modo thinking para planificar y verificar.
- Generacion asistida de resumenes de alta y notas clinicas: transformacion de notas escuetas en borradores estructurados que el profesional revisa antes de firmar.
- Evaluacion de seguridad en contenido médico: clasificacion de respuestas ante consultas sensibles como capa adicional en un sistema de moderacion sanitaria.

## Benchmarks y rendimiento

La model card de la build cuantizada publica unicamente metricas de fidelidad frente al checkpoint BF16 upstream, medidas en NVIDIA H200 sobre WikiText-2, chat y texto retenido:

| Build | Tamano | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Retenido KL | Top-1 | KL media |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4 (W4A16) | 77,02 GB | 0,0086 | 97,04 % | 0,0551 | 94,48 % | 0,0093 | 96,09 % | 0,0244 |

La model card upstream cita evaluaciones en benchmarks de salud profesional, conocimiento y seguridad médica, razonamiento complejo, deep research y agentes, pero los valores numericos no estan disponibles en la informacion proporcionada. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) con cifras en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 77,02 GB (71,73 GiB) de pesos, segun la propia model card. La VRAM adicional para KV cache, activaciones y grafo de ejecucion depende del contexto configurado y no esta cuantificada en la informacion disponible.
- GPU validadas por el autor: 1x NVIDIA H200 (141 GB), 1x NVIDIA RTX PRO 6000 (96 GB) o un DGX Spark de 128 GB.
- En GPU de consumo: no disponible; la build NVFP4 requiere cuantizacion nativa FP4 y un backend compatible, por lo que no cabe en RTX 4090 (24 GB) tal cual.
- Despliegue: vLLM con `--quantization modelopt_fp4 --moe-backend marlin --trust-remote-code --reasoning-parser ling3` y, opcionalmente, `--speculative-config '{"method":"mtp","num_speculative_tokens":1}'`. Se recomienda `--moe-backend marlin` en Hopper y Blackwell para aplicar los clamps SwiGLU por capa.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Ling-3.0-flash-Sante-NVFP4 (esta ficha) | 124B | 5.1B | 256K | NVFP4 W4A16 | MIT | Hugging Face |
| Ling-3.0-flash-Sante (upstream) | 124B | 5.1B | 256K | BF16 | MIT | Hugging Face, ModelScope, Vercel AI Gateway |
| Ling-3.0-flash (generalista) | no disponible | no disponible | no disponible | no disponible | no disponible | Hugging Face |

La comparativa directa es con el checkpoint upstream BF16, que es la referencia de calidad: la build NVFP4 reduce el tamano a 77,02 GB con una KL media de 0,0244 frente a el. No se dispone de datos de otros modelos MoE sanitarios comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El autor advierte explicitamente que Ling-3.0-flash-Sante es un modelo de investigacion, no un dispositivo medico; sus salidas pueden ser incompletas o incorrectas y no sustituyen el consejo, diagnostico o tratamiento profesional.
- Todo uso de alto riesgo exige revision humana cualificada, verificacion independiente y cumplimiento de la normativa aplicable de privacidad, seguridad y salud.
- Riesgo de alucinacion no cuantificado en la informacion disponible; en dominio clinico debe tratarse como riesgo critico.
- La cuantizacion introduce degradacion medible: la KL en chat es 0,0551 (el peor de los tres conjuntos) y el acuerdo top-1 baja al 94,48 %, frente al 97,04 % en WikiText-2.
- La ejecucion correcta depende de usar el backend `marlin` y de codigo remoto (`--trust-remote-code`); sin los clamps SwiGLU por capa la fidelidad numerica puede desviarse de la calibracion publicada.
- La model card upstream recomienda habilitar el modo thinking por defecto; la paridad de esa configuracion en tool calling depende del framework de serving.
- Licencia MIT tanto del upstream como de la build, sin restricciones de uso comercial explicitas, pero la advertencia sanitaria del autor se mantiene.
- Idiomas soportados no disponibles: no se puede asumir cobertura multilingue.
- Sesgos conocidos no disponibles en la informacion proporcionada.

## Enlaces

- Hugging Face (esta build): https://huggingface.co/Xylolabs/Ling-3.0-flash-Sante-NVFP4
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.0-flash-Sante
- Checkpoint upstream (commit): https://huggingface.co/inclusionAI/Ling-3.0-flash-Sante/tree/f74bd27bd26ffc71a50dd847805f8f7666ff0b43
- Ling-3.0-flash: https://huggingface.co/inclusionAI/Ling-3.0-flash
- ModelScope: https://www.modelscope.cn/models/inclusionAI/Ling-3.0-flash-Sante
- Vercel AI Gateway: https://vercel.com/ai-gateway/models/ling-3.0-flash-sante
- Organizacion inclusionAI en Hugging Face: https://huggingface.co/inclusionAI
- Repositorio del toolkit de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
