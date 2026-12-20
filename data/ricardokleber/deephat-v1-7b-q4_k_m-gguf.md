# ricardokleber/DeepHat-V1-7B-Q4_K_M-GGUF

## Resumen

DeepHat-V1-7B-Q4_K_M-GGUF es una cuantizacion en formato GGUF (Q4_K_M) del modelo base DeepHat/DeepHat-V1-7B, un modelo de lenguaje de 7.615.616.512 parametros orientado a generacion de codigo, ciberseguridad y DevOps. La cuantizacion ha sido publicada por el usuario ricardokleber en Hugging Face, clonando y modificando ligeramente una conversion previa de VISHNUDHAT para anadir compatibilidad con consultas via API desde aplicaciones de chat web y herramientas.

El modelo se distribuye bajo licencia Apache 2.0, esta etiquetado como compatible con endpoints y llama.cpp, y hereda del modelo base las capacidades propias de la familia Qwen-Coder en la que se inspira su arquitectura. Su relevancia actual radica en que permite desplegar un modelo de 7B especializado en tareas tecnicas de seguridad y desarrollo en hardware modesto gracias a la cuantizacion Q4_K_M, con un tamano de repositorio de 9,4 GB.

La informacion disponible sobre el modelo base es limitada: no se han publicado en la model card datos sobre arquitectura interna, contexto, dataset de entrenamiento ni benchmarks. Esta ficha recoge unicamente los datos verificables disponibles y marca explicitamente como "no disponible" aquellos que no se han publicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen-Coder, segun tags; detalles no disponibles) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 9,4 GB) |

## Arquitectura y entrenamiento

El modelo base DeepHat/DeepHat-V1-7B pertenece a la familia Qwen-Coder segun los tags de la model card, lo que sugiere una arquitectura transformer decoder-only con atencion por ventana deslizante y RoPE, aunque no se han publicado detalles especificos sobre numero de capas, dimensiones de atencion o configuracion de cabezas. El modelo cuenta con 7.615.616.512 parametros totales, lo que lo situa en la categoria de 7B.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o instruction tuning. La cuantizacion Q4_K_M aplicada reduce los pesos a 4 bits con un esquema de cuantizacion mixta K-quants, que mantiene mayor precision en las capas mas sensibles (tipicamente atencion y embeddings) y reduce el tamano del modelo a aproximadamente 4,5-5 GB de pesos, permitiendo su ejecucion en GPUs de consumo. La modificacion introducida por ricardokleber respecto a la conversion original de VISHNUDHAT no se detalla tecnicamente en la model card, mas alla de mencionar soporte para consultas via API desde aplicaciones de chat web y herramientas.

## Capacidades

- Generacion de texto en ingles orientada a dominios tecnicos.
- Generacion y asistencia de codigo, con especial enfasis en tareas de programacion (tag `qwen-coder`).
- Conocimiento y asistencia en ciberseguridad (tag `cybersecurity`).
- Soporte de tareas DevOps (tag `devops`).
- Capacidad conversacional (tag `conversational`).
- Compatibilidad con endpoints y llama.cpp, lo que facilita su integracion en aplicaciones de chat web y herramientas externas.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles declarado; no disponible para otros idiomas.
- Capacidades especiales (vision, audio, thinking mode): no disponible en la informacion proporcionada.

## Casos de uso

- Asistente de codigo en IDE local: el modelo puede integrarse en extensiones de editor mediante llama.cpp o servidores compatibles con API, ofreciendo autocompletado y explicacion de codigo en ingles sin depender de servicios en la nube, gracias a que la cuantizacion Q4_K_M cabe en GPUs de consumo.
- Revision de codigo orientada a seguridad: el tag `cybersecurity` sugiere que el modelo puede utilizarse para identificar patrones vulnerables, malas practicas y configuraciones inseguras en fragmentos de codigo, integrándose en pipelines de revision previa a merge.
- Generacion de scripts DevOps: el modelo puede producir scripts de automatizacion, ficheros de configuracion de infraestructura y comandos de despliegue, aprovechando su especializacion en `devops`.
- Chat web autoalojado: la model card indica que se han realizado modificaciones para soportar consultas via API desde aplicaciones de chat web, por lo que es adecuado para desplegar un asistente conversacional interno en una organizacion.
- Analisis de logs y alertas de seguridad: el modelo puede resumir y clasificar eventos de seguridad en ingles, ayudando a triaje inicial en centros de operaciones de seguridad (SOC) con coste de inferencia bajo.
- Educacion y formacion tecnica: puede emplearse como tutor de programacion y conceptos de seguridad en ingles, generando explicaciones y ejemplos de codigo en un entorno controlado y sin conexion a internet.
- Prototipado rapido de herramientas CLI: gracias a su compatibilidad con llama.cpp y su tamano reducido, es adecuado para pruebas locales de nuevas funcionalidades de generacion de codigo antes de escalar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4,5-5,5 GB para los pesos Q4_K_M, mas overhead de contexto (kv cache) que depende de la longitud de contexto efectiva (no disponible). En la practica, se recomienda reservar 6-8 GB de VRAM para uso comodo.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4080, RTX 4090, A10, L4, A100 y H100. Cualquier GPU con 8 GB o mas de VRAM puede ejecutar el modelo con contexto moderado.
- Cabe en GPU de consumo: si, en GPUs con 8 GB o mas de VRAM (por ejemplo RTX 3060 12 GB, RTX 4060 8 GB, RTX 4070). En GPUs con 6 GB puede requerir reducir el contexto o descargar capas a CPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, servidores compatibles con la API de OpenAI, y endpoints de Hugging Face (tag `endpoints_compatible`). vLLM y TGI no estan confirmados para este formato GGUF.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| DeepHat-V1-7B-Q4_K_M-GGUF (este) | 7,6B | no disponible | Apache 2.0 | GGUF Q4_K_M | Especializado en codigo, ciberseguridad y DevOps; solo ingles |
| DeepHat/DeepHat-V1-7B (base) | 7,6B | no disponible | Apache 2.0 | safetensors (presumible) | Modelo original sin cuantizar; requiere mas VRAM |
| VISHNUDHAT/DeepHat-V1-7B-Q4_K_M-GGUF | 7,6B | no disponible | Apache 2.0 | GGUF Q4_K_M | Conversion previa en la que se basa este repo |
| Qwen2.5-Coder-7B (referencia de familia) | 7,6B | 32K (segun documentacion publica de Qwen) | Apache 2.0 | safetensors, GGUF | Modelo generalista de codigo; no especializado en ciberseguridad |

Nota: los datos de Qwen2.5-Coder-7B se incluyen como referencia de la familia arquitectonica mencionada en los tags; no se ha confirmado que DeepHat-V1-7B herede exactamente su configuracion.

## Limitaciones y advertencias

- Sesgos conocidos: no se han publicado analisis de sesgos en la informacion disponible; al estar entrenado principalmente en ingles y en dominios tecnicos, es probable que presente sesgos hacia ese dominio y lengua.
- Riesgo de alucinacion: como todo modelo de 7B cuantizado a 4 bits, puede generar codigo o afirmaciones plausibles pero incorrectas, especialmente en tareas de seguridad donde un falso negativo o positivo tiene consecuencias. Se recomienda validacion humana en produccion.
- Limitaciones de contexto o idioma: solo se declara soporte de ingles; no se ha publicado la longitud de contexto, lo que impide garantizar ventanas largas. La cuantizacion Q4_K_M puede degradar ligeramente la calidad respecto al modelo base en tareas de razonamiento complejo.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion y sin garantias. Es responsabilidad del usuario cumplir con los terminos de la licencia del modelo base DeepHat/DeepHat-V1-7B.
- Caveats para produccion: el repo es una cuantizacion de terceros (ricardokleber) basada en otra conversion (VISHNUDHAT), no una publicacion oficial del autor del modelo base; se recomienda verificar la integridad de los pesos y la reproducibilidad de la cuantizacion antes de desplegar en entornos criticos. Las modificaciones para soporte de API no estan documentadas tecnicamente en la model card.
- Al ser un modelo especializado en ciberseguridad, existe riesgo de uso dual (generacion de exploits o analisis ofensivo); debe aplicarse con politicas de uso aceptable.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ricardokleber/DeepHat-V1-7B-Q4_K_M-GGUF
- Modelo base: https://huggingface.co/DeepHat/DeepHat-V1-7B
- Conversion previa en la que se basa: https://huggingface.co/VISHNUDHAT/DeepHat-V1-7B-Q4_K_M-GGUF
