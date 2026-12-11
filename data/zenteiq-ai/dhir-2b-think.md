# zenteiq-ai/Dhir-2B-think

## Resumen

Dhir 2B Think es la variante de razonamiento del modelo Dhir 2B, el miembro ligero de la familia BrahmAI desarrollada por ZenteiQ AiTech Innovations Pvt. Ltd., con sede en Bengaluru (India). A diferencia de muchos modelos compactos que se adaptan a partir de una base existente, este modelo fue disenado y preentrenado desde cero por el equipo de ZenteiQ, incluyendo tokenizer, pipeline de datos y post-entrenamiento, con el apoyo de la IndiaAI Mission y MeitY dentro de la iniciativa Foundation Model.

Se trata de un transformer decoder-only denso de 2.030 millones de parametros con una ventana de contexto de 16.384 tokens y un vocabulario de 131.072 entradas disenado especificamente para lenguas indias. Su rasgo distintivo es el modo de razonamiento explicito: el modelo redacta un borrador de trabajo dentro de un bloque de etiquetas think antes de emitir la respuesta final, lo que mejora el rendimiento en matematicas multietapa, codigo y decisiones de uso de herramientas.

El modelo es relevante porque cubre un nicho poco atendido: razonamiento y function calling de calidad en diez lenguas indias con un peso de aproximadamente 3,8 GB en BF16, lo que permite ejecucion en una sola GPU o dentro de un perimetro empresarial con datos privados. Se distribuye bajo licencia Apache 2.0, lo que facilita su adopcion comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso con Grouped-Query Attention |
| Parametros totales | 2.030.167.040 (2,03B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 16.384 tokens |
| Tipos de cuantizacion | No disponible (pesos publicados en bfloat16; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | Ingles, hindi, gujarati, bengali, kannada, malayalam, marathi, odia, punyabi y tamil, telugu |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (checkpoints originales en Orbax, convertidos a formato Hugging Face) |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only denso de 28 capas con dimension oculta de 2048. La atencion usa Grouped-Query Attention con 16 cabezas de consulta y 8 cabezas de clave/valor de dimension 128, lo que reduce el coste de memoria del KV cache frente a atencion multi-cabeza completa. La red feed-forward es una gated FFN con dimension intermedia de 8192, la normalizacion es RMSNorm, el codificado posicional usa RoPE y el kernel de atencion es Flash Attention. El vocabulario de 131.072 tokens fue construido internamente para cubrir las lenguas indias soportadas, y la precision de entrenamiento y publicacion es bfloat16.

El preentrenamiento se realizo desde cero sobre la pila MaxText (JAX) en TPU v6e de Google, con checkpoints en formato Orbax convertidos posteriormente a formato Hugging Face. El post-entrenamiento combina SFT, aprendizaje por refuerzo y alineamiento de seguridad mediante un framework de red-teaming interno de ZenteiQ. La model card no detalla el numero de tokens de preentrenamiento ni la composicion exacta del dataset, por lo que esos datos deben considerarse no disponibles. La innovacion principal es el modo de razonamiento por defecto: la plantilla de chat abre el bloque de etiquetas think, el modelo razona y lo cierra antes de la respuesta, y existe un modo directo alternativo mediante el flag `enable_thinking=False`.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles y diez lenguas indias.
- Razonamiento explicito con cadena de pensamiento en un bloque de etiquetas think, activado por defecto.
- Razonamiento matematico multietapa, con resultados destacados en MGSM para bengali y telugu.
- Generacion de codigo, con 71,4 en MBPP+.
- Function calling de un solo turno (BFCL v3 single-turn: 75,9) y decision de cuando invocar una herramienta, pedir aclaracion o declinar (When2Call: 30,8).
- Seguimiento de instrucciones (IFEval: 87,8).
- Alineamiento de seguridad especifico para modelos de razonamiento, entrenado con red-teaming interno.
- Modo sin razonamiento para respuestas directas y de menor coste en tokens.
- Capacidades multilingues centradas en el subcontinente indio, con tokenizer propio.

## Casos de uso

- Atencion al cliente en lenguas indias: el modelo puede gestionar conversaciones multi-turno en hindi, tamil o bengali con hasta 16.384 tokens de contexto, suficiente para historiales de incidencia largos, y su modo sin razonamiento reduce la latencia en respuestas rutinarias.
- Tutoria educativa de matematicas: el bloque de razonamiento explicito permite mostrar el desarrollo del problema paso a paso, util en plataformas de aprendizaje para estudiantes que necesitan ver el procedimiento y no solo el resultado.
- Agentes con function calling en backoffice: con BFCL v3 de 75,9 y una puntuacion When2Call de 30,8, el modelo es adecuado para decidir cuando consultar una API, pedir un dato adicional o rechazar una peticion mal formulada en flujos de tramitacion.
- Despliegue on-premise con datos sensibles: con unos 3,8 GB en BF16 cabe en una sola GPU y puede ejecutarse dentro del perimetro de la empresa, lo que encaja en sectores regulados que no pueden enviar datos a la nube.
- Generacion y revision de codigo en pipelines de CI/CD: el modelo puede integrarse como paso de revision o generacion de parches en repositorios con documentacion en ingles o lenguas indias, apoyandose en su capacidad de instrucciones y codigo.
- Procesamiento de documentacion multilingue: resumen, extraccion y respuesta sobre documentos en cualquiera de las once lenguas soportadas, aprovechando el vocabulario amplio del tokenizer para reducir el coste por token en lenguas indias.
- Investigacion sobre razonamiento en modelos pequenos: al ser Apache 2.0 y preentrenado desde cero, sirve como base reproducible para estudiar alineamiento de seguridad en modelos con cadena de pensamiento.

## Benchmarks y rendimiento

| Capacidad | Benchmark | Dhir 2B Think | Mejor de los otros modelos de hasta 3B |
|---|---|---|---|
| Matematicas indicas | MGSM bengali | 56,8 | 48,4 (Gemma 4 E2B) |
| Matematicas indicas | MGSM telugu | 54,4 | 52,0 (Gemma 4 E2B) |
| Decision de uso de herramienta | When2Call | 30,8 | 29,5 (Gemma 4 E2B) |
| Seguimiento de instrucciones | IFEval | 87,8 | 94,1 (LFM2.5-2.6B) |
| Function calling | BFCL v3 single-turn | 75,9 | 78,1 (LFM2.5-2.6B) |
| Codigo | MBPP+ | 71,4 | 79,9 (Gemma 4 E2B) |

Todas las puntuaciones corresponden al modo de razonamiento. La model card menciona una evaluacion completa contra cuatro modelos abiertos y un modelo de referencia de mayor tamano, pero esos resultados no se incluyen en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3,8 GB en BF16 para los pesos; con el KV cache de 16k tokens y 8 cabezas KV de dimension 128 se anaden del orden de 0,5 a 1 GB adicionales segun lote y longitud.
- GPU recomendadas: A100, H100 o L40S para produccion con lotes grandes; RTX 4090, RTX 3090 o RTX A6000 para desarrollo y despliegue individual.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en BF16 o FP16; con cuantizacion a 8 bits o 4 bits cabria en GPUs de 6 GB, aunque el autor no publica variantes cuantizadas.
- Opciones de despliegue: transformers con `trust_remote_code=True` (soporte oficial documentado); vLLM, TGI, llama.cpp u Ollama no estan confirmados en la informacion disponible, y su compatibilidad dependeria del codigo personalizado del repositorio.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Dhir 2B Think | 2,03B | 16.384 | Apache 2.0 | Razonamiento explicito y function calling, fuerte en lenguas indias |
| Gemma 4 E2B | No disponible | No disponible | No disponible | Mejor en MGSM bengali y telugu segun la comparativa del autor; mejor en MBPP+ |
| LFM2.5-2.6B | 2,6B | No disponible | No disponible | Mejor en IFEval y BFCL v3 single-turn en la comparativa del autor |
| Dhir 2B (no thinking) | 2,03B | 16.384 | Apache 2.0 | Variante sin razonamiento explicito de la misma familia |

Los datos de los modelos comparables provienen exclusivamente de la tabla de la model card; no se dispone de sus especificaciones completas de contexto o licencia en la informacion proporcionada.

## Limitaciones y advertencias

- El razonamiento explicito consume tokens adicionales y aumenta la latencia; conviene usar `enable_thinking=False` en tareas simples.
- Riesgo de alucinacion inherente a los modelos de 2B, especialmente en conocimiento factual y en lenguas con menos datos de entrenamiento.
- El rendimiento en IFEval (87,8) y MBPP+ (71,4) queda por debajo de alternativas de tamano similar, por lo que no es la mejor opcion para instrucciones estrictas o codigo complejo.
- La cobertura linguistica se limita a once lenguas; no se documenta soporte para otras.
- Aunque la licencia es Apache 2.0, el modelo requiere `trust_remote_code=True`, lo que implica ejecutar codigo del repositorio y conviene auditar antes de produccion.
- No se documentan sesgos especificos ni resultados de evaluacion de seguridad mas alla de la mencion al framework de red-teaming interno.
- El modelo se publico en diciembre de 2026 y no registra descargas ni interacciones en Hugging Face, por lo que la validacion por parte de la comunidad es practicamente inexistente.
- No hay variantes cuantizadas oficiales publicadas, lo que limita el despliegue en hardware muy restringido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zenteiq-ai/Dhir-2B-think
- Variante sin razonamiento: https://huggingface.co/zenteiq-ai/Dhir-2B
- Variante MoE de mayor capacidad: https://huggingface.co/zenteiq-ai/Dhir-5B-A1.7B-think
- Sitio del desarrollador: https://www.zenteiq.ai
