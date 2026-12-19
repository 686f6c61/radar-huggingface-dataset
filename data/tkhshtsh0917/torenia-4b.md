# tkhshtsh0917/torenia-4B

## Resumen
torenia-4B es un modelo de decision especializado en agentes de busqueda en japones: dado un estado compuesto por una pregunta y las evidencias recuperadas hasta el momento, devuelve la probabilidad de que esa evidencia ya responda a la pregunta, de modo que el agente pueda detener la busqueda. Lo desarrolla el usuario de Hugging Face tkhshtsh0917 y se publica bajo licencia Apache-2.0, lo que permite uso comercial.

El modelo parte de Qwen/Qwen3.5-4B (revision `851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a`) y se distribuye como pesos de Transformers (safetensors, 4.841.450.496 parametros, repositorio de 9,7 GB) mas una version GGUF para llama.cpp. No es un modelo de generacion de texto libre: la propia model card indica que la generacion de texto plano no esta soportada y que la salida es una puntuacion de decision entre dos etiquetas.

Su relevancia practica es que ataca un problema concreto de los pipelines de RAG y agentes de busqueda: decidir cuando parar de buscar. El autor calibra un umbral de parada (0,0407 con Q8_0; 0,0420 con Transformers) sobre 660 preguntas de desarrollo con tres rondas de busqueda web en vivo, de forma que el numero medio de busquedas se situa en 1,6.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basado en Qwen3.5-4B (tag `qwen3_5_text`), ajustado como modelo de decision |
| Parametros totales | 4.841.450.496 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens en el ejemplo de servicio con llama.cpp (`-c 8192`); no se especifica el maximo nativo |
| Tipos de cuantizacion | GGUF Q8_0 (recomendado) y BF16; safetensors en BF16/16-bit |
| Idiomas soportados | japones (`ja`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (Transformers) y GGUF (llama.cpp) |

## Arquitectura y entrenamiento
El modelo hereda la arquitectura de Qwen3.5-4B, un transformer de 4,84 mil millones de parametros, y se ajusta para una tarea de decision binaria: a partir de un estado (pregunta y lista numerada de evidencias con `source`, `title` y `text`) y de una instruccion con criterios `true`/`false`, produce una probabilidad `noul` de que la evidencia sea suficiente. La inferencia con Transformers se realiza con `torenia.decision.DecisionModel`, que renderiza el prompt tal y como se hizo en entrenamiento y lee las dos puntuaciones de un unico forward pass.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Si se documenta que las etiquetas de los umbrales (respuestas graduadas) fueron generadas por modelos de lenguaje y no por personas. La model card reporta equivalencia numerica entre formatos: en 40 registros sinteticos cortos, BF16 y Q8_0 difieren de los pesos de Transformers en menos de 0,0001 de media; en 1.188 estados de busquedas web reales con evidencias mas largas, la diferencia media es de 0,004 (BF16) y 0,006 (Q8_0), con un maximo de 0,17 y 3 decisiones distintas en el umbral propio de cada formato.

## Capacidades
- Decision de parada de busqueda: devuelve la probabilidad de que la evidencia acumulada responda a la pregunta.
- Evaluacion de suficiencia de evidencia frente a requisitos de la pregunta (faltan datos, objeto o fecha discrepantes, contradicciones entre evidencias).
- Integracion con agentes de busqueda multi-ronda mediante el endpoint `/v1/systemone` de llama.cpp o mediante `DecisionModel` en Transformers.
- Soporte de criterios configurables: la instruccion y las descripciones de las etiquetas `true`/`false` se pasan en japones en cada llamada.
- Procesamiento de estados con multiples evidencias numeradas y metadatos de fuente.
- No soporta generacion de texto libre.
- No se documentan capacidades de tool calling, vision, audio ni modo de razonamiento explicito.

## Casos de uso
- Agentes de busqueda web en japones: en cada ronda, el agente envia la pregunta y las evidencias recogidas al endpoint `/v1/systemone`; si la probabilidad supera el umbral (0,0407 con Q8_0), detiene la busqueda y pasa a redactar la respuesta. Reduce busquedas redundantes con una media de 1,6 busquedas por pregunta en el conjunto de desarrollo.
- Pipelines RAG con control de coste: actuar como guardia antes de invocar un modelo generador grande, evitando recuperaciones adicionales cuando la evidencia ya es suficiente.
- Deteccion de evidencia contradictoria: el criterio `false` incluye explicitamente el caso de evidencias que se contradicen entre si, por lo que el modelo puede señalar estados inconsistentes que requieren nueva busqueda.
- Verificacion de cobertura de requisitos compuestos: preguntas con varias condiciones (objeto, fecha, ubicacion) se evaluan contra la evidencia para detectar requisitos sin respaldo directo.
- Enrutado en sistemas de atencion al cliente en japones: decidir si la documentacion recuperada basta para responder una consulta antes de escalar a un operador humano o a una busqueda adicional.
- Servicio local en Apple Silicon: con llama.cpp (probado con Homebrew 1.2.0 en macOS Apple Silicon) y el GGUF Q8_0 se puede desplegar un servidor de decision en una maquina de sobremesa.
- Evaluacion offline de calidad de recuperacion: usar la probabilidad como metrica continua de suficiencia para comparar configuraciones de recuperadores o de chunking.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta datos de calibracion y consistencia entre formatos (diferencias medias de 0,004 y 0,006 frente a Transformers en 1.188 estados reales), no resultados de MMLU, HumanEval, GSM8K ni similares.

## Requisitos de hardware
- VRAM estimada: no disponible de forma explicita; con 4,84 mil millones de parametros, el GGUF Q8_0 ocupa del orden de 5 GB y BF16 del orden de 9,7 GB (tamaño del repositorio de safetensors).
- GPU recomendadas: no se especifican; el autor documenta ejecucion en `cuda`, `mps` y `cpu` con Transformers, y en Apple Silicon con llama.cpp.
- Cabe en GPU de consumo: si, en tarjetas con al menos ~6 GB de VRAM para Q8_0 y ~10 GB para BF16; no se dan modelos concretos de GPU en la documentacion.
- Opciones de despliegue: llama.cpp con `llama-server` y endpoint `/v1/systemone` (via recomendada, con `-hf tkhshtsh0917/torenia-4B-GGUF:Q8_0 -c 8192 --parallel 1 --flash-attn on --no-context-shift`); Transformers con `torenia.decision.DecisionModel`; no se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles. Se indica que cada decision se obtiene en un unico forward pass.

## Comparativa con modelos similares
No se han proporcionado datos de modelos comparables en la informacion disponible. Como referencia estructural, el modelo base es Qwen/Qwen3.5-4B (4,84 mil millones de parametros, licencia no indicada en esta ficha), del que torenia-4B hereda arquitectura y tamano pero no la funcionalidad de generacion de texto. No hay datos de rendimiento frente a otros clasificadores de suficiencia de evidencia.

## Limitaciones y advertencias
- No es un modelo generativo: la generacion de texto plano no esta soportada; solo produce puntuaciones de decision entre dos etiquetas.
- Solo japones: la instruccion y los criterios de referencia estan redactados en japones; no hay evaluacion en otros idiomas.
- Las etiquetas usadas para fijar los umbrales fueron generadas por modelos de lenguaje, no por anotadores humanos, lo que introduce sesgo del modelo etiquetador.
- El umbral es sensible al formato: 0,0407 (Q8_0), 0,0404 (BF16) y 0,0420 (Transformers); usar el valor equivocado desplaza la politica de parada.
- Bajar el umbral reduce busquedas pero aumenta el riesgo de parar con evidencia insuficiente; la model card advierte explicitamente de este coste.
- La evaluacion publicada se midio solo con el archivo Q8_0.
- El endpoint `/v1/systemone` requiere una build de llama.cpp que lo incluya (probado con los commits `1014775` y `3f4c934`, y con Homebrew llama.cpp 1.2.0); builds sin ese endpoint no sirven.
- Riesgo de alucinacion no aplicable en el sentido generativo, pero si existe riesgo de falsos positivos de suficiencia (marcar como respondida una pregunta cuya evidencia no cubre todos los requisitos).
- Licencia Apache-2.0: permite uso comercial, con las obligaciones habituales de atribucion y aviso de licencia.

## Enlaces
- Hugging Face: https://huggingface.co/tkhshtsh0917/torenia-4B
- GGUF: https://huggingface.co/tkhshtsh0917/torenia-4B-GGUF
- Repositorio de codigo: https://github.com/tkhshtsh0917/torenia
- Guia de servicio: https://github.com/tkhshtsh0917/torenia/blob/main/docs/guides/serve.md
- Imagen de portada: https://raw.githubusercontent.com/tkhshtsh0917/torenia/main/assets/social-preview.png
- Articulo referenciado en los tags: arxiv:2610.05107
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
