# OmniDimen/OmniDimen-e-31B-GGUF

## Resumen

OmniDimen-e 31B es un modelo de lenguaje de gran tamano desarrollado por OmniDimen, construido como un ajuste fino (fine-tune) del modelo Gemma 4 de 31B. Su especializacion es el reconocimiento de emociones y la generacion de texto emocionalmente consciente, un eje poco cubierto por los modelos generalistas. La variante aqui descrita es la conversion a formato GGUF, pensada para despliegue local en herramientas como LM Studio, Ollama o PocketPal.

El modelo cuenta con 30.697.345.596 parametros (aproximadamente 30,7 mil millones) y una longitud de contexto nativa de 262.144 tokens, lo que lo situa en la gama alta de modelos abiertos. Incluye capacidad multimodal mediante un proyector de vision (mmproj) distribuido como archivo separado en formato F16 de aproximadamente 1,2 GB.

La relevancia de esta ficha radica en que el modelo combina tres elementos poco frecuentes en el ecosistema abierto: un contexto extremadamente largo, capacidades de vision y una especializacion emocional explicita. La licencia MIT facilita su adopcion comercial, aunque el autor advierte que el modelo esta enfocado a lo emocional y puede no rendir de forma tan amplia como su modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Gemma 4, no se detalla variante) |
| Parametros totales | 30.697.345.596 (~30,7 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens (nativa) |
| Tipos de cuantizacion | F16 (completa) y Q4_K_M (4 bits) |
| Idiomas soportados | chino (zh) e ingles (en) |
| Licencia | MIT |
| Formato de pesos | GGUF (F16 y Q4_K_M), safetensors BF16 en el repo base |

## Arquitectura y entrenamiento

El modelo es un fine-tune del OmniDimen-e 31B, que a su vez deriva de Gemma 4 de 31B. La model card no detalla la arquitectura interna mas alla de indicar que opera de forma similar a Gemma-4-31B, por lo que se asume una arquitectura transformer con las innovaciones propias de la familia Gemma 4, aunque no se confirman detalles como atencion lineal, decodificacion especulativa o mecanismos hibridos.

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La unica indicacion sobre el proceso es que el sufijo "e" hace referencia a "emotion" y a la constante de Euler, lo que subraya el enfoque en interacciones emocionales. La model card menciona que el modelo puede alucinar en interacciones emocionales y recomienda informar al modelo de la identidad del usuario para reducir ese comportamiento.

## Capacidades

- Generacion de texto conversacional con enfasis en matices emocionales y literarios.
- Reconocimiento de emociones en texto de entrada y generacion de respuestas emocionalmente coherentes.
- Capacidad multimodal de vision mediante el proyector `mmproj` (entrada de imagenes junto al texto).
- Contexto largo de 262.144 tokens, adecuado para documentos extensos o conversaciones prolongadas.
- Soporte bilingue: chino e ingles.
- Compatibilidad con endpoints (tag `endpoints_compatible`) y con el pipeline de text-generation de Hugging Face.
- No se documenta soporte explicito de tool calling, function calling ni razonamiento multi-paso agentico.
- No se documenta modo "thinking" ni capacidades de audio.

## Casos de uso

- Analisis de sentimiento y emociones en resenas o redes sociales: el modelo puede clasificar y describir estados emocionales en textos largos gracias a su contexto de 262.144 tokens, procesando hilos completos o documentos extensos sin truncar.
- Generacion de contenido literario y creativo con carga emocional: la model card incluye ejemplos de respuesta poetica, lo que lo hace adecuado para narrativa, guiones o poesia que requieran matiz afectivo.
- Atencion al cliente con tono empatico: el modelo puede gestionar conversaciones multi-turno y adaptar el registro emocional de la respuesta, util en sectores como salud mental de baja intensidad o soporte sensible.
- Moderacion de contenido con componente emocional: deteccion de discurso hostil o angustia en textos largos, aprovechando la ventana de contexto para revisar conversaciones completas.
- Asistentes conversacionales locales: con la cuantizacion Q4_K_M (~18 GB) puede desplegarse en equipos con GPU de consumo alta o en configuraciones CPU/GPU mixtas mediante Ollama o LM Studio.
- Analisis multimodal de documentos con imagenes: combinando el modelo con `mmproj`, puede interpretar capturas, graficos o ilustraciones junto a texto, util en tareas de accesibilidad o revision de contenido.
- Investigacion en psicologia computacional: estudio de respuestas emocionales generadas por LLM en contextos controlados, con la ventaja de un modelo abierto y licencia MIT.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia:
  - F16 (~58 GB): requiere al menos 64 GB de VRAM o descarga en CPU/RAM.
  - Q4_K_M (~18 GB): requiere aproximadamente 20-24 GB de VRAM para contexto moderado; el contexto completo de 262.144 tokens incrementa notablemente el consumo de KV cache.
- GPU recomendadas: A100 80 GB o H100 para F16; RTX 4090 (24 GB) o A6000 (48 GB) para Q4_K_M con contexto reducido.
- Cabe en GPU de consumo: si, con Q4_K_M en RTX 4090, RTX 3090 o similares de 24 GB, reduciendo la ventana de contexto si aparece OOM (la model card lo advierte explicitamente).
- Opciones de despliegue: LM Studio, Ollama, PocketPal, llama.cpp (formato GGUF nativo). Para safetensors BF16, vLLM o TGI en el repo base.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| OmniDimen-e 31B (GGUF) | ~30,7 B | 262.144 | MIT | GGUF | Especializado en emociones, multimodal |
| Gemma 4 31B (base) | ~31 B | no disponible en esta ficha | Gemma license | safetensors | Modelo base, mas generalista |
| Modelos 30B de proposito general | ~30 B | variable | variable | varios | No especializados en emociones |

La comparativa se limita al modelo base Gemma 4 por falta de datos de benchmarks publicos del modelo especializado. No se dispone de resultados que permitan una comparacion cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- El modelo esta enfocado a lo emocional y puede no rendir de forma tan amplia como el modelo base en tareas generales.
- Riesgo de alucinacion en interacciones emocionales; el autor recomienda informar al modelo de la identidad del usuario para mitigarlo.
- Idiomas limitados a chino e ingles; no se garantiza un rendimiento adecuado en castellano.
- El contexto completo de 262.144 tokens puede provocar errores de memoria (OOM); se recomienda reducir la ventana si ocurre.
- Contenido sensible: el autor advierte de un uso responsable en contextos delicados.
- No se documentan sesgos conocidos, pero al derivar de Gemma 4 puede heredar los sesgos del modelo base.
- Licencia MIT: permite uso comercial, pero conviene revisar las condiciones del modelo base Gemma 4 por si imponen restricciones adicionales.
- La cuantizacion Q4_K_M puede degradar la calidad respecto a F16, especialmente en matices emocionales finos.

## Enlaces

- Repositorio GGUF: https://huggingface.co/OmniDimen/OmniDimen-e-31B-GGUF
- Modelo base: https://huggingface.co/OmniDimen/OmniDimen-e-31B
- LM Studio: https://lmstudio.ai/
- Ollama: https://ollama.com/
- PocketPal: https://github.com/a-ghorbani/pocketpal-ai
