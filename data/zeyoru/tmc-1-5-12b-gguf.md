# ZeYoru/TMC-1.5-12B-GGUF

## Resumen

TMC-1.5-12B es un ajuste fino (fine-tune) del modelo Mistral-Nemo-Instruct-2407, desarrollado por ZeYoru como proyecto personal de hobby. El autor declara que la serie TMC tiene como objetivos de entrenamiento mejorar la honestidad, el uso de herramientas (tool calling) y el razonamiento, aunque estos objetivos no han sido evaluados con benchmarks hasta la fecha. El modelo se distribuye principalmente en formato GGUF, orientado a su uso en hardware local mediante herramientas como Ollama o LM Studio.

El modelo hereda la arquitectura y el tamano del modelo base: aproximadamente 12.250 millones de parametros (12.247.782.400 segun los metadatos del Hub), lo que lo situa en la categoria de modelos de 12B. La licencia es Apache 2.0, lo que permite uso comercial sin restricciones adicionales, y el repositorio ocupa 33,5 GB, coherente con la publicacion de multiples cuantizaciones GGUF.

La relevancia de esta ficha es limitada: se trata de un modelo sin descargas registradas, con un unico "like", sin benchmarks publicados, sin datos de entrenamiento detallados y sin informacion sobre idiomas soportados. Es, por tanto, un modelo experimental de un autor individual, adecuado para pruebas locales y experimentacion, pero no para entornos de produccion que requieran garantias de rendimiento verificadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Mistral-Nemo-Instruct-2407) |
| Parametros totales | 12.247.782.400 (aprox. 12,25B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Mistral-Nemo soporta 128.000 tokens; el fine-tune no lo especifica) |
| Tipos de cuantizacion | GGUF: Q4_K_M (7,48 GB), Q8_0 (13 GB); el resto de variantes no detalladas |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo principal); el modelo base esta en safetensors |
| Modelo base | mistralai/Mistral-Nemo-Instruct-2407 |
| Tamano del repositorio | 33,5 GB |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del Mistral-Nemo-Instruct-2407, un transformer decoder-only de aproximadamente 12B parametros desarrollado por Mistral AI y NVIDIA. Al ser un fine-tune, conserva la arquitectura del modelo base, aunque la model card no detalla si se han modificado aspectos estructurales como la ventana de contexto, el tokenizador o la configuracion de atencion. No se especifica si el ajuste se realizo mediante SFT, DPO, RLHF u otra tecnica.

La informacion sobre el entrenamiento es practicamente inexistente: la model card indica explicitamente que "los detalles sobre los datos y el procedimiento de entrenamiento se anadiran" y que no hay benchmarks ni comparaciones con el modelo base. El autor declara tres objetivos de entrenamiento (honestidad, tool calling y razonamiento) pero no aporta evidencia cuantitativa de su consecucion. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni posibles innovaciones tecnicas.

## Capacidades

- Generacion de texto y conversacion multi-turno, heredadas del modelo base.
- Tool calling / function calling: declarado como objetivo de entrenamiento, aunque no verificado con benchmarks.
- Razonamiento: declarado como objetivo de entrenamiento, sin evaluacion publicada.
- Capacidades multilingues: no disponibles (el modelo base Mistral-Nemo es multilingue, pero el fine-tune no documenta idiomas).
- Uso en local mediante Ollama y LM Studio, segun los tags del repositorio.
- Compatibilidad con endpoints (tag "endpoints_compatible").
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito con etiquetas think.

## Casos de uso

- Experimentacion local con modelos de 12B: el modelo puede ejecutarse en un equipo de sobremesa con GPU consumer gracias a sus cuantizaciones Q4_K_M (7,48 GB) y Q8_0 (13 GB), lo que permite probar fine-tunes sin infraestructura dedicada.
- Prototipado de asistentes conversacionales: al ser un fine-tune orientado a chat, puede emplearse para validar flujos de conversacion multi-turno antes de invertir en modelos mas grandes o verificados.
- Pruebas de tool calling en entornos controlados: el autor declara este objetivo, por lo que puede usarse para experimentar con llamadas a funciones, revisando siempre las llamadas antes de ejecutarlas, tal como recomienda la propia model card.
- Evaluacion comparativa de fine-tunes: util para investigadores que quieran comparar el comportamiento de distintos ajustes sobre Mistral-Nemo en tareas de honestidad y razonamiento, dado que comparte base con otros modelos.
- Educacion y aprendizaje: adecuado para estudiar como se comporta un fine-tune de un modelo abierto de 12B en tareas de codigo y logica, con la precaucion de verificar las respuestas.
- Despliegue experimental en LM Studio u Ollama: la disponibilidad de GGUF y la licencia Apache 2.0 facilitan montar demos internas sin coste de licencia, siempre que no se trate de decisiones de alto riesgo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente: "No benchmarks or comparisons with the base model yet".

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 8 GB para Q4_K_M (7,48 GB de pesos mas overhead) y unos 14 GB para Q8_0 (13 GB de pesos mas overhead).
- GPU recomendadas: RTX 3060 12 GB o RTX 4060 Ti 16 GB para Q4_K_M; RTX 4090 24 GB o A100/H100 para Q8_0 y cuantizaciones mayores.
- Cabe en GPU consumer: si, en tarjetas con 8-12 GB para Q4_K_M y con 16 GB o mas para Q8_0.
- Opciones de despliegue: Ollama (comando documentado: `ollama run hf.co/ZeYoru/TMC-1.5-12B-GGUF:Q4_K_M`), LM Studio (tag del repositorio), llama.cpp por el formato GGUF, y potencialmente vLLM o TGI si se convierte a safetensors (no documentado).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Benchmarks publicados | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TMC-1.5-12B | 12,25B | no disponible | no | Apache 2.0 | GGUF en HF |
| Mistral-Nemo-Instruct-2407 (base) | 12B | 128.000 tokens | si (ver model card oficial) | Apache 2.0 | safetensors y GGUF en HF |
| Mistral 7B Instruct | 7,3B | 32.000 tokens | si | Apache 2.0 | safetensors y GGUF en HF |
| Gemma 2 9B Instruct | 9B | 8.192 tokens | si | Gemma license | safetensors y GGUF en HF |

La comparativa se limita a modelos de la misma categoria (10-13B, texto, licencia permisiva). TMC-1.5-12B no aporta datos de rendimiento que permitan situarlo frente a sus alternativas; su principal referencia es el propio modelo base, del que no se han publicado comparaciones.

## Limitaciones y advertencias

- Sin benchmarks: no hay evidencia cuantitativa de que los objetivos de honestidad, tool calling y razonamiento se hayan alcanzado.
- Riesgo de alucinacion: la model card advierte que el modelo puede inventar cosas y cometer errores en hechos, codigo y logica.
- Sesgos: puede arrastrar sesgos del modelo base y de los datos de entrenamiento, no documentados.
- Idiomas: no se especifican los idiomas soportados, lo que impide garantizar un rendimiento multilingue.
- Contexto: no se documenta la longitud de contexto efectiva del fine-tune, aunque el modelo base soporta 128.000 tokens.
- Uso comercial: la licencia Apache 2.0 lo permite, pero la ausencia de evaluacion y de documentacion de entrenamiento desaconseja su uso en produccion sin validacion previa.
- Alto riesgo: el autor prohibe explicitamente confiar en el modelo para decisiones medicas, legales, financieras o de otro tipo de alto impacto.
- Tool calling: se recomienda revisar las llamadas a herramientas antes de ejecutarlas, segun la propia model card.
- Proyecto de hobby: un solo autor, sin descargas registradas ni comunidad, lo que implica soporte y mantenimiento limitados.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ZeYoru/TMC-1.5-12B-GGUF
- Modelo base: https://huggingface.co/mistralai/Mistral-Nemo-Instruct-2407
- Pagina del modelo (mencionada en la model card): https://huggingface.co/ZeYoru/TMC-1.5-12B
- Foro de discusion: https://huggingface.co/ZeYoru/TMC-1.5-12B/discussions
