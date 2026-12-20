# ridloabelian/SILMA-9B-Instruct-v1.0-MLX-4bit

## Resumen

SILMA-9B-Instruct-v1.0-MLX-4bit es una cuantizacion de 4 bits en formato MLX del modelo silma-ai/SILMA-9B-Instruct-v1.0, un modelo de instrucciones basado en la arquitectura Gemma-2 de Google y orientado a generacion de texto en arabe e ingles con enfasis en contenido islamico. La publica el usuario ridloabelian (Amal Produktif / Yayasan Amal Produktif Indonesia) como port para Apple Silicon, lo que permite ejecutar inferencia offline en equipos Mac con chip M1, M2, M3 o M4 mediante la libreria mlx-lm.

El modelo resuelve un caso de uso concreto: disponer de un LLM conversacional en arabe sobre hardware de escritorio Apple sin necesidad de GPU dedicada ni conexion a la nube. Al tratarse de una cuantizacion de 4 bits con group_size=64, el peso total del repositorio es de 5,2 GB (4,87 GB segun la model card), un tamano manejable para memoria unificada de Mac.

La relevancia actual radica en la combinacion de tres factores: el modelo base Gemma-2 9B es una arquitectura ampliamente soportada, el dominio islamico en arabe es un nicho poco cubierto por los LLM generalistas, y el formato MLX optimiza el rendimiento en el ecosistema Apple Silicon, donde otras herramientas de cuantizacion no siempre ofrecen buen soporte.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma-2 (transformer decoder-only) |
| Parametros totales | 9B (segun nombre del modelo y modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit affine (q_bits=4, q_group_size=64) en formato MLX |
| Idiomas soportados | arabe (ar), ingles (en) |
| Licencia | gemma |
| Formato de pesos | MLX safetensors (libreria mlx) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Gemma-2 9B de Google, un transformer decoder-only con atencion por ventanas deslizantes y atencion global alternada, disenado para inferencia eficiente. Esta cuantizacion concreta no modifica la arquitectura: aplica cuantizacion affine de 4 bits con group_size=64 mediante mlx-lm, reduciendo el peso a 4,87 GB.

No se dispone de informacion sobre el entrenamiento del modelo base SILMA-9B-Instruct-v1.0 en la documentacion proporcionada: no se especifica numero de tokens, composicion del dataset, ni si se aplico RLHF, DPO u otra tecnica de alineacion. Tampoco se detalla el proceso de instruccion ni el corpus islamico utilizado. La model card unicamente indica que el port fue convertido y probado superficialmente ("smoke-tested") por Ridlo Abelian.

## Capacidades

- Generacion de texto conversacional en arabe e ingles.
- Instrucciones y dialogo multi-turno (pipeline text-generation, conversational).
- Contenido orientado al dominio islamico (tags islamic-ai), segun la model card.
- Inferencia offline en Apple Silicon via mlx-lm.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.
- No se documenta soporte multilingue fuera de arabe e ingles.

## Casos de uso

- Asistente conversacional en arabe offline en Mac: el modelo puede cargarse con mlx-lm y responder preguntas en arabe sin conexion, aprovechando la cuantizacion de 4 bits para caber en memoria unificada de equipos M1/M2/M3/M4.
- Consultas sobre contenido islamico: el modelo base esta orientado a este dominio, por lo que resulta adecuado para responder preguntas sobre practicas, terminologia y textos religiosos, siempre con supervision humana.
- Prototipado rapido en desarrollo: investigadores pueden cargar el modelo en un Mac portatil para experimentar con prompts y evaluar respuestas antes de desplegar en infraestructura mayor.
- Educacion y formacion bilingue: generacion de explicaciones en arabe e ingles para materiales didacticos, aprovechando el soporte de ambos idiomas.
- Evaluacion comparativa de cuantizaciones: este port sirve como referencia para medir la perdida de calidad de la cuantizacion 4-bit MLX frente al modelo base en tareas en arabe.
- Aplicaciones de bajo consumo en borde: integracion en herramientas locales de escritorio que requieren privacidad de datos y no pueden enviar consultas a la nube.
- Investigacion sobre modelos de nicho: estudio del comportamiento de Gemma-2 9B fine-tuneado para un dominio especifico (islamic-ai) en un idioma de recursos medios como el arabe.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: aproximadamente 5 GB para los pesos en 4 bits, mas overhead de contexto y KV cache; se recomienda al menos 8 GB de memoria unificada para inferencia comoda.
- GPU recomendadas: exclusivamente Apple Silicon (M1, M2, M3, M4) por el formato MLX; no es directamente ejecutable en GPU NVIDIA o AMD sin conversion previa.
- Cabe en consumer hardware: si, en Mac con 8 GB o mas de memoria unificada.
- Opciones de despliegue: mlx-lm (libreria oficial del formato). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI en la informacion proporcionada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SILMA-9B-Instruct-v1.0-MLX-4bit | 9B | no disponible | MLX safetensors 4-bit | gemma | Hugging Face (ridloabelian) |
| silma-ai/SILMA-9B-Instruct-v1.0 | 9B | no disponible | safetensors (base) | gemma | Hugging Face (silma-ai) |
| Gemma-2 9B Instruct (Google) | 9B | no disponible en la informacion | safetensors, GGUF | gemma | Hugging Face (google) |

La comparativa se limita al modelo base y al Gemma-2 original, ya que no se dispone de datos de benchmarks ni de contexto para contrastar rendimiento numerico con alternativas de la misma categoria.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion proporcionada; al estar orientado a un dominio religioso concreto, puede presentar sesgos derivados del corpus de entrenamiento del modelo base, no detallado.
- Riesgo de alucinacion: inherente a los LLM; en contenido religioso el riesgo de afirmaciones incorrectas es especialmente sensible y requiere verificacion humana.
- Limitaciones de contexto o idioma: solo arabe e ingles; el contexto maximo no esta documentado en la model card.
- Restricciones de licencia: licencia gemma, que impone condiciones de uso (terminos de uso de Gemma de Google); es necesario revisar los terminos completos antes de uso comercial.
- Caveat de produccion: la model card indica que el port fue "smoke-tested", no validado exhaustivamente; la cuantizacion 4-bit puede degradar la calidad respecto al modelo base y no se han publicado evaluaciones que lo cuantifiquen.
- Dependencia de plataforma: el formato MLX solo es ejecutable en Apple Silicon, lo que limita el despliegue en servidores Linux con GPU NVIDIA.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en comunidad ni de mantenimiento continuado.

## Enlaces

- [Hugging Face: ridloabelian/SILMA-9B-Instruct-v1.0-MLX-4bit](https://huggingface.co/ridloabelian/SILMA-9B-Instruct-v1.0-MLX-4bit)
- [Modelo base: silma-ai/SILMA-9B-Instruct-v1.0](https://huggingface.co/silma-ai/SILMA-9B-Instruct-v1.0)
- [Perfil del autor: ridloabelian](https://huggingface.co/ridloabelian)
