# reaperdoesntknow/GPT-X2-125M-CIx-Long-Context

## Resumen

GPT-X2-125M-CIx-Long-Context es un checkpoint experimental de generacion de texto derivado de AxiomicLabs/GPT-X2-125M, publicado por el usuario reaperdoesntknow. Se trata de un modelo causal decoder-only de 126 millones de parametros, orientado a investigacion en contexto largo, codificaciones posicionales (RoPE, YaRN y un mecanismo propio denominado Symplectic Metric-RoPE Governor) y experimentacion con un optimizador heterogeneo llamado CIxOpt.

El modelo emplea una arquitectura GPT-X2 compacta con 30 bloques transformer, atencion con query agrupada (GQA, 9 cabezas de query y 3 de key/value), RMSNorm, SwiGLU, embeddings de entrada y salida compartidos y una longitud maxima de posiciones de 32768 tokens. Su relevancia actual reside en que sirve como banco de pruebas reproducible para estudiar tecnicas de extension de contexto y rutado de parametros por tipo en modelos pequenos, no como un modelo de produccion.

La licencia es Apache 2.0 y el idioma declarado es unicamente ingles. El repositorio ocupa 1,5 GB e incluye codigo personalizado compatible con Transformers, por lo que requiere `trust_remote_code` para su carga.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder-only transformer GPT-X2 (causal LM) |
| Parametros totales | 126.006.398 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32768 tokens (max_position_embeddings) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

Configuracion por defecto declarada en la model card:

| Campo | Valor |
|---|---|
| vocab_size | 32768 |
| hidden_size | 576 |
| num_hidden_layers | 30 |
| num_attention_heads | 9 |
| num_key_value_heads | 3 |
| head_dim | 64 |
| intermediate_size | 1536 |
| rope_theta | 100000.0 |
| rms_norm_eps | 1e-6 |
| tie_word_embeddings | true |

## Arquitectura y entrenamiento

El modelo es un transformer causal decoder-only de 30 capas con dimension oculta de 576 y MLP SwiGLU de dimension intermedia 1536. La atencion usa GQA con 9 cabezas de query y 3 de key/value, head_dim de 64, RMSNorm con epsilon 1e-6 y embeddings de entrada y salida compartidos. Incorpora cache dinamico para generacion, manejo de position IDs consciente de left-padding y comportamiento seguro de la perdida cuando las etiquetas estan enmascaradas.

Sobre la base se anaden dos innovaciones experimentales. La primera es el Symplectic Metric-RoPE Governor, una capa opcional de control en espacio de fases que modula las frecuencias rotacionales mediante estado de reloj global tipo Hamiltoniano, reloj local simplectico por capa, proyecciones metricas y deltas de masa y espin; sus proyecciones se inicializan a cero para partir del comportamiento RoPE estandar y reordenan el estado de reloj de forma segura para beam search. La segunda es CIxOpt, un optimizador heterogeneo que enruta actualizaciones segun el tipo de parametro: momento con signo estilo Lion para matrices de proyeccion grandes, AdamW para normalizacion y parametros sensibles, rutado compatible con AdaMax para embeddings y lm-head, y actualizacion adaptativa precisa para los parametros del governor. CIxOpt incluye centralizacion de gradiente, weight decay desacoplado, filtrado de cautela en actualizaciones de signo, hooks de decaimiento conscientes de activaciones y estado del optimizador en fp32 para seguridad con fp16/bf16.

No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO. El modelo se presenta como checkpoint de investigacion y fine-tuning continuado, no como modelo final alineado.

## Capacidades

- Generacion de texto autoregresiva en ingles con contexto de hasta 32768 tokens.
- Modelado de lenguaje causal con soporte de enmascarado de etiquetas.
- Atencion con query agrupada (GQA) para reducir el coste de la cache KV.
- Codificacion posicional RoPE con soporte opcional de escalado estilo YaRN.
- Mecanismo experimental Symplectic Metric-RoPE Governor activable por configuracion, con diagnostico de reloj y terminos opcionales de regularizacion.
- Generacion con cache dinamico y compatibilidad con beam search (reordenacion segura del estado de reloj).
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento con etiquetas think.
- Capacidad multilingue limitada al ingles segun los metadatos.

## Casos de uso

- Investigacion en codificaciones posicionales: el checkpoint permite comparar RoPE estandar frente a YaRN y frente al governor simplectico en tareas de modelado de lenguaje con secuencias largas, manteniendo el resto de la arquitectura fija.
- Experimentos de extension de contexto: con 32768 posiciones maximas y atencion GQA, es adecuado para probar tecnicas de escalado de RoPE y medir degradacion de perplejidad por longitud.
- Evaluacion de optimizadores: CIxOpt enruta actualizaciones por tipo de parametro, por lo que el modelo sirve para estudiar convergencia y estabilidad frente a AdamW en arquitecturas compactas.
- Fine-tuning continuado e instruccional: al ser un checkpoint base pequeno (126 M), cabe en una unica GPU consumer para experimentos de ajuste supervisado y ablaciones de arquitectura.
- Prototipos locales de generacion de texto: con 126 millones de parametros y pesos safetensors de 1,5 GB en el repositorio, es viable ejecutarlo en entornos de desarrollo sin infraestructura dedicada.
- Ablaciones de arquitectura: permite aislar el efecto de GQA, RMSNorm, SwiGLU y embeddings compartidos en modelos de escala reducida antes de escalar disenos.
- Estudio de comportamiento de reloj y estado interno: las diagnosticos de reloj del governor permiten analizar como evoluciona el estado de fase a lo largo de una secuencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La propia model card indica explicitamente que los resultados de benchmark aun no estan incluidos.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,5 GB solo de pesos (126 M parametros x 4 bytes), mas cache KV y overhead; en fp16/bf16 alrededor de 0,25 GB de pesos.
- La cache KV con GQA (3 cabezas KV, head_dim 64) es reducida: por token y por capa ocupa 2 x 3 x 64 valores, lo que a 32768 tokens supone del orden de cientos de MB en fp16, manejable en GPU consumer.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; tambien A100/H100 si se integra en infraestructura existente, aunque el modelo no las aprovecha por tamano.
- Cabe holgadamente en GPU consumer de 8 GB o menos, e incluso en CPU para inferencia lenta.
- Opciones de despliegue: Transformers con `trust_remote_code=True` es la via documentada; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, y la ausencia de pesos GGUF publicados limita el despliegue en llama.cpp sin conversion previa.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| GPT-X2-125M-CIx-Long-Context | 126 M | 32768 | Apache 2.0 | Hugging Face, transformers con codigo custom | Checkpoint experimental con governor RoPE y CIxOpt |
| AxiomicLabs/GPT-X2-125M (base) | 125 M (aprox.) | no disponible | no disponible | Hugging Face | Modelo base del que deriva este checkpoint |
| GPT-2 124M | 124 M | 1024 | MIT | Hugging Face, ampliamente soportado | Referencia clasica de misma escala; contexto mucho menor |
| SmolLM-135M | 135 M | 2048 | Apache 2.0 | Hugging Face, transformers | Modelo pequeno moderno con soporte estandar |

La comparativa se basa en datos publicos generales de los modelos citados; no se dispone de resultados de benchmark del modelo analizado para comparar rendimiento numerico.

## Limitaciones y advertencias

- Riesgo de alucinacion: la model card advierte que puede inventar hechos, fechas, citas o detalles tecnicos.
- Puede heredar limitaciones del modelo base AxiomicLabs/GPT-X2-125M.
- Sensibilidad al formato del prompt: el rendimiento puede variar con cambios de plantilla.
- El soporte de contexto largo no garantiza razonamiento preciso a larga distancia.
- El comportamiento del Symplectic Metric-RoPE Governor es experimental y no esta validado a escala.
- El entrenamiento con CIxOpt puede producir comportamientos distintos a los de lineas base entrenadas con AdamW.
- El comportamiento de seguridad no ha sido evaluado en profundidad.
- No hay resultados de benchmark publicados que respalden afirmaciones de rendimiento.
- Uso fuera de alcance: no debe usarse como autoridad unica ni como decisor autonomo en contextos de alto riesgo (medicina, legal, finanzas, emergencias, seleccion de personal, infraestructura critica, vigilancia, operaciones ciberneticas autonomos o cualquier ambito que exija exactitud factual verificada).
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la propia model card indica que pueden aplicar restricciones del modelo base o de los datasets upstream.
- Idioma: solo ingles declarado; el rendimiento en castellano no esta garantizado.
- Requiere `trust_remote_code=True` por el codigo personalizado, lo que implica ejecutar codigo del repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/GPT-X2-125M-CIx-Long-Context
- Modelo base: https://huggingface.co/AxiomicLabs/GPT-X2-125M
- Paper, blog, repositorio o demo adicionales: no disponibles en la informacion proporcionada.
