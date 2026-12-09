# richardyoung/Qwen3.5-4B-MPOA-heretic-MLX-4bit

## Resumen

Qwen3.5-4B-MPOA-heretic-MLX-4bit es una cuantizacion en 4 bits para MLX del modelo richardyoung/Qwen3.5-4B-MPOA-heretic, que a su vez es una variante "abliterated" (decensored) del Qwen3.5-4B de Alibaba. El autor, richardyoung, publica esta version optimizada para ejecutarse en hardware Apple Silicon mediante el framework MLX de Apple, con pesos en formato safetensors y cuantizacion de 4 bits. El modelo cuenta con 4.205.751.296 parametros (aproximadamente 4,2 mil millones) y un tamano de repositorio de 2,4 GB.

La relevancia de esta ficha radica en que combina tres elementos poco habituales: una base Qwen3.5 (arquitectura densa de la familia Qwen), un proceso de "abliteration" orientado a eliminar los mecanismos de rechazo del modelo original (etiquetado como heretic/uncensored/decensored) y una cuantizacion de 4 bits especifica para MLX, lo que permite inferencia local en Macs con memoria unificada. El acceso esta restringido (gated) en Hugging Face y requiere aceptar condiciones adicionales.

No se dispone de informacion publica sobre el proceso de entrenamiento, los datos utilizados ni resultados de benchmarks en la informacion proporcionada. La model card no detalla composicion del dataset, tecnicas de alineacion ni evaluaciones cuantitativas, por lo que los apartados correspondientes se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso de la familia Qwen3.5 (no se detalla la variante exacta) |
| Parametros totales | 4.205.751.296 (4,2 B) |
| Parametros activos | no disponible (no es MoE segun los datos disponibles) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (MLX); el modelo base admite otras cuantizaciones no detalladas |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer denso de la familia Qwen3.5, con aproximadamente 4,2 mil millones de parametros. El modelo original Qwen3.5-4B es desarrollado por el equipo Qwen de Alibaba; sobre esa base, el autor richardyoung aplica una tecnica de "abliteration" (eliminacion de direcciones de rechazo en el espacio de activaciones) para producir la variante heretic, y posteriormente una cuantizacion de 4 bits especifica para MLX. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF, DPO o similares en el modelo base o en la variante heretic.

La innovacion tecnica destacable es la cuantizacion MLX de 4 bits, que reduce el peso del repositorio a 2,4 GB y permite ejecutar el modelo en memoria unificada de Apple Silicon. El proceso de abliteration, por su parte, modifica el comportamiento del modelo para reducir los rechazos ante peticiones que el modelo original declinaria. No se detallan en la informacion disponible aspectos como decodificacion especulativa, atencion lineal u otras optimizaciones de inferencia.

## Capacidades

- Generacion de texto conversacional: el pipeline declarado es text-generation con uso conversational, adecuado para dialogos multi-turno.
- Razonamiento y generacion de codigo: heredado de la base Qwen3.5-4B, aunque no se detallan capacidades especificas en la model card.
- Comportamiento "decensored": el proceso heretic/abliterated reduce los rechazos ante contenido que el modelo base filtraria.
- Inferencia local en Apple Silicon: gracias a la cuantizacion MLX de 4 bits, se ejecuta en Macs con memoria unificada.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; no se listan idiomas soportados.
- Modo thinking, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Prototipado local en Mac: desarrolladores que trabajan en Apple Silicon pueden cargar el modelo con MLX y probar flujos conversacionales sin depender de la nube, gracias a los 2,4 GB de pesos en 4 bits.
- Generacion de texto creativo sin filtros: el proceso abliterated permite usar el modelo para escritura de ficcion, guiones o contenido narrativo que el modelo base rechazaria por sus politicas de seguridad.
- Asistente personal offline: al ejecutarse localmente en memoria unificada, se puede integrar en aplicaciones de escritorio para Mac sin enviar datos a servidores externos.
- Experimentacion en investigacion sobre alineacion: el modelo sirve como caso de estudio para analizar como el abliteration afecta al comportamiento y a los rechazos en modelos de 4 B.
- Evaluacion de cuantizacion MLX: util para comparar la calidad de la cuantizacion 4-bit frente al modelo base en tareas de generacion y razonamiento.
- Base para fine-tuning ligero: con 4,2 B de parametros y licencia Apache 2.0, puede servir como punto de partida para ajustes especificos en dominios concretos, aunque la cuantizacion 4-bit limita el fine-tuning directo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: aproximadamente 2,4 GB para los pesos en 4 bits; se recomienda al menos 4-6 GB de memoria unificada para margen de contexto y overhead.
- Hardware objetivo: Apple Silicon (M1, M2, M3, M4 y posteriores) con memoria unificada, dado que el formato es MLX.
- GPU dedicadas (A100, H100, RTX 4090): no aplicables directamente, ya que MLX esta optimizado para Apple Silicon; para GPU NVIDIA habria que usar otra cuantizacion del modelo base.
- Cabe en consumer GPU: si, en el ecosistema Apple; en GPUs NVIDIA consumer requeriria una version GGUF o similar no incluida en este repositorio.
- Opciones de despliegue: MLX (libreria mlx-lm); no se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI para este repositorio concreto.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-4B-MPOA-heretic-MLX-4bit (este) | 4,2 B | no disponible | Apache 2.0 | safetensors MLX 4-bit | Gated en HF |
| Qwen3.5-4B (base) | 4,2 B | no disponible | Apache 2.0 | safetensors | Publico en HF |
| richardyoung/Qwen3.5-4B-MPOA-heretic (base de este) | 4,2 B | no disponible | Apache 2.0 | safetensors | Publico en HF |
| Otras variantes abliterated de 4 B | ~4 B | no disponible | variable | variable | variable |

La comparativa se limita a la familia de origen porque no se dispone de datos de rendimiento ni de contexto para confrontar con alternativas de otros desarrolladores.

## Limitaciones y advertencias

- Modelo "abliterated": el proceso heretic elimina los mecanismos de rechazo, lo que implica un mayor riesgo de generar contenido inapropiado, ofensivo o inseguro; no es adecuado para aplicaciones de cara al publico sin moderacion adicional.
- Riesgo de alucinacion: como todo modelo de 4 B, la precision factografica es limitada y puede inventar datos con seguridad aparente.
- Contexto e idiomas: no se dispone de informacion sobre la longitud de contexto ni sobre los idiomas soportados, lo que dificulta planificar su uso en produccion multilingue o con documentos largos.
- Licencia Apache 2.0: permite uso comercial, pero el acceso esta restringido (gated) en Hugging Face y requiere aceptar condiciones; conviene revisar los terminos adicionales del autor.
- Cuantizacion 4-bit: puede degradar la calidad frente al modelo base en tareas de razonamiento complejo o generacion de codigo.
- Dependencia de MLX: solo es directamente utilizable en el ecosistema Apple; para otros entornos hay que recurrir al modelo base u otras cuantizaciones.
- Sin benchmarks publicados: no hay evidencia cuantitativa de rendimiento que respalde su uso en produccion.
- Popularidad muy baja: 22 descargas y 0 likes en el momento de la consulta, lo que reduce la validacion comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/richardyoung/Qwen3.5-4B-MPOA-heretic-MLX-4bit
- Modelo base (variante heretic): https://huggingface.co/richardyoung/Qwen3.5-4B-MPOA-heretic
- Paper referenciado en los tags (arxiv:2611.17846): https://arxiv.org/abs/2611.17846
- Framework MLX: https://github.com/ml-explore/mlx
- Libreria mlx-lm: https://github.com/ml-explore/mlx-examples/tree/main/llms
