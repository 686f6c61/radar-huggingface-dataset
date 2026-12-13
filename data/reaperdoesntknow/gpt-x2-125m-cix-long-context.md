# reaperdoesntknow/GPT-X2-125M-CIx-Long-Context

## Resumen

GPT-X2-125M-CIx-Long-Context es un checkpoint experimental de tipo decoder-only derivado de AxiomicLabs/GPT-X2-125M, publicado por el usuario reaperdoesntknow. Con 126.006.398 parámetros reales (unos 125M), está disenado como banco de pruebas para investigacion en codificacion posicional (RoPE, YaRN y un mecanismo propietario llamado Symplectic Metric-RoPE Governor), generacion de contexto largo y optimizacion heterogenea mediante CIxOpt. No es un modelo de proposito general, sino una pieza de laboratorio para ablaciones arquitectonicas y experimentos de entrenamiento continuado.

La arquitectura es un transformer causal compacto de 30 bloques, 576 dimensiones ocultas, 9 cabezas de atencion de consulta con 3 cabezas clave/valor (GQA), atencion con RoPE escalable, RMSNorm y MLP SwiGLU con embeddings atados. El contexto maximo configurado es de 32.768 tokens, lo que resulta notable para su tamano. El vocabulario es de 32.768 tokens y el modelo solo declara soporte para ingles.

Su relevancia actual es doble: por un lado, permite estudiar si un control aprendido sobre las frecuencias de RoPE (el governor simplectico) mejora el razonamiento de largo alcance sin degradar el comportamiento identidad al inicializar; por otro, sirve para evaluar CIxOpt, un optimizador que enruta actualizaciones distintas segun el tipo de parametro (matrices de proyeccion, normalizacion, embeddings, modulos governor). La licencia Apache 2.0 y el formato safetensors facilitan su reutilizacion en investigacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only causal (tipo GPT-X2), 30 bloques, GQA, RoPE, RMSNorm, SwiGLU |
| Parametros totales | 126.006.398 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens (max_position_embeddings), con soporte opcional de escalado YaRN |
| Tipos de cuantizacion | No disponible (el repo solo incluye safetensors; no se documentan GGUF ni otras) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 1.5 GB), requiere custom code de Transformers |

## Arquitectura y entrenamiento

El modelo sigue un diseno decoder-only con 576 dimensiones ocultas, 9 cabezas de atencion (head_dim 64) y 3 cabezas clave/valor, lo que da una relacion GQA de 3:1 y reduce el coste de cache KV. La MLP intermedia tiene 1.536 unidades con SwiGLU, la normalizacion es RMSNorm con epsilon 1e-6 y los embeddings de entrada y salida estan atados (tie_word_embeddings). El RoPE usa theta 100.000 y admite escalado estilo YaRN. El codigo incluye soporte de cache dinamica, manejo de position IDs con left-padding y perdida causal segura cuando las etiquetas estan enmascaradas.

La innovacion principal es el Symplectic Metric-RoPE Governor, un mecanismo opcional que anade un reloj hamiltoniano global y relojes simplecticos locales por capa, modulos de proyeccion metrica y deltas de masa y espin que modulan las frecuencias rotatorias. Las proyecciones del governor se inicializan a cero para que el modelo arranque con RoPE estandar y aprenda desviaciones; incluye reordenamiento de estado de reloj compatible con beam search y terminos de regularizacion opcionales. El entrenamiento se diseno alrededor de CIxOpt, un optimizador heterogeneo que combina AdamW, momentum de signo tipo Lion, AdaMax y ASGD, con centralizacion de gradiente, weight decay desacoplado, filtrado de cautela y estado en fp32. No se documentan el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto causal en ingles con vocabulario de 32.768 tokens.
- Modelado de contexto largo de hasta 32.768 tokens, con soporte opcional de YaRN para extrapolacion.
- Experimentacion con codificacion posicional: RoPE estandar, YaRN y governor simplectico metrico.
- Generacion con cache dinamica y compatibilidad con beam search (incluido reordenamiento de estado de reloj).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso nativo.
- Capacidades multilingues limitadas al ingles segun la model card.
- No dispone de vision, audio ni modo thinking documentado.
- Uso previsto como checkpoint de investigacion para fine-tuning continuado y ablaciones.

## Casos de uso

- Investigacion en codificacion posicional: comparar RoPE estandar frente a YaRN y frente al governor simplectico en tareas de recuperacion de informacion a larga distancia, usando el mismo checkpoint base y variando solo la configuracion.
- Experimentos de optimizacion: entrenar variantes del modelo con CIxOpt y con AdamW para medir el efecto del enrutamiento heterogeneo de actualizaciones sobre la convergencia y la estabilidad.
- Prototipos locales de generacion de texto: al ocupar unos 1.5 GB en safetensors y caber en GPU de consumo, sirve para validar pipelines de inferencia antes de escalar a modelos mayores.
- Fine-tuning de instrucciones a pequena escala: el tamano de 125M permite iterar rapidamente en tecnicas de alineacion o formateo de prompts con coste bajo.
- Estudio de atencion con cache KV reducida: la configuracion GQA 9/3 permite medir el ahorro de memoria en contextos de 32k tokens y su impacto en la calidad.
- Ablaciones arquitectonicas: modificar hidden_size, numero de capas o head_dim y reentrenar desde cero para estudiar compromisos entre capacidad y coste.
- Docencia y divulgacion: ejemplo manejable de transformer causal con mecanismos avanzados (GQA, RoPE escalable, embeddings atados) para explicar arquitecturas modernas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que "Benchmark results are not yet included".

## Requisitos de hardware

- VRAM estimada en fp16/bf16: aproximadamente 250 MB para pesos, mas cache KV y activaciones; en la practica cabe en cualquier GPU con 2 GB o mas.
- VRAM estimada en fp32: unos 500 MB solo para pesos.
- GPU recomendadas: cualquier GPU de consumo moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; tambien A100 o H100 para experimentos por lotes, aunque estan sobredimensionadas.
- Cabe holgadamente en GPU de consumo; incluso podria ejecutarse en CPU para pruebas.
- Opciones de despliegue: Transformers con custom code (requerido por el model_type gptx2); no se documenta soporte en vLLM, llama.cpp, Ollama ni TGI, y la ausencia de pesos GGUF limita el despliegue en esos entornos.
- Latencia y throughput: no disponibles; al ser un modelo de 125M, la latencia por token deberia ser de pocos milisegundos en GPU moderna, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| GPT-X2-125M-CIx-Long-Context | 126M | 32.768 | Apache 2.0 | Hugging Face, requiere custom code |
| GPT-X2-125M (base) | ~125M | No disponible en la informacion | Apache 2.0 (segun upstream) | Hugging Face |
| GPT-2 small | 124M | 1.024 | MIT | Amplia, multiples formatos |
| SmolLM-135M | 135M | 2.048 | Apache 2.0 | Hugging Face, GGUF disponible |

La comparativa con GPT-2 small y SmolLM-135M es orientativa por tamano; no hay datos de rendimiento para establecer comparaciones cuantitativas. La principal diferencia de este checkpoint es su contexto de 32k y los mecanismos experimentales de RoPE y optimizacion, no su calidad de generacion.

## Limitaciones y advertencias

- Puede alucinar hechos, fechas, citas y detalles tecnicos; no debe usarse como fuente de verdad.
- Hereda las limitaciones del modelo base AxiomicLabs/GPT-X2-125M.
- Sensible al formato del prompt; no se ha evaluado su robustez.
- El soporte de contexto largo no garantiza razonamiento preciso a larga distancia.
- El comportamiento del Symplectic Metric-RoPE Governor es experimental y no validado a escala.
- El entrenamiento con CIxOpt puede producir comportamientos distintos a los de lineas base entrenadas con AdamW.
- El comportamiento de seguridad no se ha evaluado por completo.
- Solo soporta ingles; no hay capacidades multilingues documentadas.
- Licencia Apache 2.0, pero sujeta a posibles restricciones de los terminos del modelo o datasets upstream.
- No apto para decisiones autonomas en entornos de alto riesgo (medico, legal, financiero, infraestructura critica, vigilancia).
- Requiere cargar codigo personalizado de Transformers, lo que implica revisar el codigo antes de usarlo en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/GPT-X2-125M-CIx-Long-Context
- Modelo base: https://huggingface.co/AxiomicLabs/GPT-X2-125M
