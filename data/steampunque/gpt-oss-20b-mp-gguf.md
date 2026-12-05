# steampunque/gpt-oss-20b-MP-GGUF

## Resumen

steampunque/gpt-oss-20b-MP-GGUF es una cuantizacion GGUF de precision mixta por capas del modelo openai/gpt-oss-20b, publicado por el usuario steampunque en Hugging Face. No se trata de un modelo nuevo, sino de una reempaquetado del modelo original de OpenAI en formato GGUF con niveles de cuantizacion distintos asignados capa a capa, con el objetivo declarado de estabilizar la generacion autoregresiva del modelo cuando se ejecuta en llama.cpp.

El modelo base gpt-oss-20b es un transformer de 20.914.757.184 parametros (aproximadamente 21B) publicado por OpenAI bajo licencia Apache 2.0. Este repositorio derivado anade el tag "4-bit" y emplea una mezcla de cuantizaciones MXFP4, Q8_0, Q4_0 y variantes Q4_K/Q5_K/Q6_K segun la version, con embeddings y tensor de salida en Q4_0 o Q5_1 segun el fichero.

La relevancia de esta ficha es doble: por un lado documenta una cuantizacion concreta de un modelo abierto de OpenAI; por otro, la propia model card advierte de inestabilidad numerica grave (bucles de repeticion con decodificacion greedy) que el autor atribuye a un posible bug en llama.cpp relacionado con el SwiGLU con clipping y las layer norms del modelo. El autor publica varias versiones (MXFP4, MXFP4_H y Q4_E_H) con resultados de perplejidad divergentes y recomienda usar temperatura 1.0 y top-k 1 en lugar de greedy.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base gpt-oss-20b de OpenAI); detalles internos no disponibles en la informacion proporcionada |
| Parametros totales | 20.914.757.184 (~21B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | MXFP4, Q8_0, Q4_0, Q4_K, Q5_K, Q5_0, Q6_K, Q2_K, Q3_K, F16, F32 (mezcla por capas); embeddings y salida en Q4_0 o Q5_1 segun variante |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo subyacente es openai/gpt-oss-20b, un transformer de aproximadamente 21B parametros. La informacion proporcionada no detalla la composicion del dataset de entrenamiento, el numero de tokens, ni si hubo RLHF, DPO u otras fases de alineamiento; estos datos deben consultarse en la model card original de OpenAI.

La innovacion de este repositorio es la cuantizacion de precision mixta por capas. El autor asigna manualmente distintos tipos de cuantizacion a cada una de las 24 capas (indices 0 a 23), combinando MXFP4 en la mayoria de capas con Q8_0 en las capas 2 y 23 en la variante MXFP4_H, y una variante Q4_E_H que elimina completamente MXFP4 usando Q4_0 con distintos niveles de bits por capa, embeddings en Q5_1 y padding del feed-forward a 3072 para permitir cuantizacion K en el tensor ffn_down. El objetivo declarado es contrarrestar la inestabilidad numerica del modelo en llama.cpp, que el autor atribuye al SwiGLU con clipping y a las layer norms. La model card menciona explicitamente un posible bug en llama.cpp y recomienda decodificacion con temperatura 1.0 y top-k 1 en lugar de greedy.

## Capacidades

- Generacion de texto conversacional, segun el tag "conversational" del repositorio.
- Razonamiento de multiples pasos: la model card menciona "reasoning based eval prompts" y un "specific system prompt" recomendado, aunque no se detalla su contenido.
- No se documentan en la informacion disponible capacidades de codigo, matematicas, vision, audio, tool calling ni function calling.
- Soporte multilingue: no disponible.
- Capacidades de agente: no documentadas en la informacion proporcionada.

## Casos de uso

- Experimentacion local con modelos abiertos de OpenAI: el formato GGUF permite ejecutar gpt-oss-20b en llama.cpp u Ollama en hardware de consumo, lo que facilita probar el modelo sin infraestructura de GPU dedicada.
- Investigacion sobre estabilidad numerica en cuantizacion: el repositorio documenta de forma inusualmente detallada el efecto de distintas combinaciones de cuantizacion sobre la perplejidad y los bucles de repeticion, lo que lo convierte en material de referencia para quien estudie cuantizacion mixta.
- Evaluacion comparativa de cuantizaciones: las variantes MXFP4, MXFP4_H y Q4_E_H permiten medir el impacto de eliminar MXFP4 en calidad y estabilidad sobre un mismo modelo base.
- Prototipado de asistentes conversacionales en local: con temperatura 1.0 y top-k 1, el autor reporta resultados aceptables en prompts de razonamiento, lo que permite validar flujos conversacionales antes de migrar a produccion.
- Despliegue en CPU o configuraciones multi-GPU modestas: la model card menciona ejecucion con `-ot exps=CPU` y con dos RTX 4070 mediante RPC, lo que indica viabilidad en equipos no empresariales.
- Reproduccion de resultados de perplejidad: el autor publica cifras de PPL (459 para MXFP4, 300,5 para MXFP4_H) que pueden reproducirse para auditar el comportamiento de llama.cpp con este modelo.

## Benchmarks y rendimiento

La model card unicamente reporta perplejidad (PPL) y tamano de pesos para las distintas variantes:

| Variante | Tamano | PPL | Comentario |
|---|---|---|---|
| MXFP4 | 12,1e9 | 459 | Embeddings y salida en Q8_0; muy inestable con greedy |
| MXFP4_H | 12,4e9 | 300,5 | Embeddings y salida en Q4_0; inestable con greedy |
| Q4_E_H | no disponible | no disponible | Elimina MXFP4; optimizada con temperatura 1.0 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor senala ademas que la PPL de MXFP4_H empeoro respecto a mediciones anteriores, lo que sugiere una posible regresion en llama.cpp.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 37,8 GB, aunque los tamanos de pesos reportados para las variantes cuantizadas rondan los 12,1-12,4e9 (es decir, aproximadamente 12 GB). El resto del repositorio corresponde a otros ficheros.
- GPU recomendadas: el autor valida el modelo con dos RTX 4070 mediante RPC y con offload parcial a CPU (`-ot exps=CPU`). No se mencionan A100 ni H100.
- Cabe en GPU de consumo: si, segun la model card, en dos RTX 4070 con offload completo por CUDA, o en una sola GPU con offload parcial de expertos a CPU.
- Opciones de despliegue: llama.cpp (herramienta principal documentada); Ollama y otros runners compatibles con GGUF no se mencionan explicitamente.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| steampunque/gpt-oss-20b-MP-GGUF | ~21B | no disponible | GGUF (mixto) | apache-2.0 | Cuantizacion inestable con greedy; autor recomienda temp 1.0 |
| openai/gpt-oss-20b | ~21B | no disponible | safetensors | apache-2.0 | Modelo original sin cuantizar; referencia de calidad |
| Otras cuantizaciones GGUF de gpt-oss-20b | ~21B | no disponible | GGUF | apache-2.0 | No se dispone de datos comparativos en la informacion proporcionada |

No se dispone de informacion suficiente para comparar con alternativas de otros fabricantes (Llama, Qwen, Mistral) en parametros, contexto o rendimiento dentro de la informacion proporcionada.

## Limitaciones y advertencias

- Inestabilidad numerica grave: la model card advierte que el modelo cae en bucles de repeticion con decodificacion greedy en practicamente todos los prompts. El autor lo atribuye a un posible bug en llama.cpp relacionado con el SwiGLU con clipping y las layer norms.
- Recomendacion de muestreo no estandar: para obtener resultados usables debe configurarse temperatura 1.0 y top-k 1; no se garantiza estabilidad con otros parametros.
- Regresion observada: el autor reporta que la variante MXFP4_H empeoro con el tiempo en versiones recientes de llama.cpp, con mayor PPL y bucles en todos los prompts.
- Perplejidad elevada: los valores reportados (300-459) son muy altos en terminos absolutos, lo que sugiere degradacion significativa respecto al modelo original.
- Idiomas soportados no documentados: no se puede garantizar calidad multilingue.
- Capacidades no verificadas: no hay evidencia en la informacion disponible sobre tool calling, codigo, matematicas o vision.
- Uso comercial: la licencia Apache 2.0 lo permite, pero la inestabilidad documentada hace desaconsejable su uso en produccion sin validacion exhaustiva.
- Riesgo de alucinacion: no cuantificado en la informacion disponible, pero los bucles de repeticion indican un riesgo alto de salidas degeneradas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/steampunque/gpt-oss-20b-MP-GGUF
- Modelo base original: https://huggingface.co/openai/gpt-oss-20b
