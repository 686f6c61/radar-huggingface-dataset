# SLM-Records/SupraLabs__Supra-Mini-v4-2M

## Resumen

Supra Mini v4 2M es un modelo de lenguaje de generacion de texto de codigo abierto desarrollado por SupraLabs (publicado bajo el perfil SLM-Records), disenado como una cuarta iteracion de su serie de modelos Minimamente pequenos. Con 2.623.104 parametros y arquitectura Llama, su objetivo es explorar el limite inferior de capacidad en modelos entrenables en hardware domestico, sirviendo como banco de pruebas para pipelines de entrenamiento, tokenizacion y despliegue en entornos con recursos muy limitados.

El modelo fue entrenado sobre 3.000 millones de tokens del dataset FineWeb-Edu durante 2 epochs, empleando un tokenizador BPE personalizado con vocabulario de 8.192 tokens. Su contexto maximo es de 1.024 tokens, y esta disenado para ejecutarse en CPU o GPU de consumo. Es relevante ahora como referencia para investigacion educativa sobre escalado, fine-tuning de juguete y validacion de infraestructura de inferencia, no como herramienta de produccion.

La propia model card advierte de que el modelo no razona, no mantiene conversaciones coherentes, no programa y produce texto mayoritariamente sin fundamento factual. Su utilidad es experimental y documental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Llama (transformer causal, 6 capas, 4 cabezas de atencion, hidden size 128, intermediate size 512) |
| Parametros totales | 2.623.104 (~2M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens (max_position_embeddings) |
| Tipos de cuantizacion | no disponible; entrenado en bfloat16 y compatible con carga en float16/float32 segun el ejemplo de uso |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Vocabulario | 8.192 tokens (tokenizador BPE personalizado) |
| Libreria | transformers, text-generation-inference, endpoints_compatible |
| Tamano del repo | 0.0 GB (practicamente despreciable) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer causal estilo Llama con 6 capas, 4 cabezas de atencion, dimension oculta de 128 y dimension intermedia de 512, con un vocabulario reducido de 8.192 tokens generado mediante un tokenizador BPE propio. Emplea una longitud maxima de 1.024 posiciones. El entrenamiento se realizo en bfloat16 con una tasa de aprendizaje de 3e-4 y weight decay de 0.01, sobre los primeros 3.000 millones de tokens del subconjunto Sample-10BT de FineWeb-Edu, durante 2 epochs, con tokenizacion en streaming. El proceso completo se ejecuto en una unica NVIDIA RTX 5060 Ti de 16 GB en aproximadamente 3 horas.

La perdida final de entropia cruzada sobre el conjunto de entrenamiento fue de 4,618. El repositorio incluye el codigo de entrenamiento: `train_tokenizer.py` (entrenamiento del tokenizador BPE), `train.py` (entrenamiento del modelo) e `inference.py` (pruebas de inferencia). No se documenta el uso de RLHF, DPO ni otras fases de alineamiento posteriores, ni tecnicas de atencion eficiente o decodificacion especulativa.

## Capacidades

- Generacion de texto autoregresiva en ingles con continuaciones a nivel de oracion y parrafo corto.
- No soporta razonamiento, dialogo multi-turno ni generacion de codigo (segun la propia model card).
- No se documenta soporte de tool calling, function calling ni comportamiento de agente.
- Capacidad multilingue: solo ingles.
- No dispone de modo thinking, vision, audio ni capacidades multimodales.
- Uso principal: continuacion de prompt (text completion) con decodificacion de muestreo (temperature, top_k, top_p, repetition_penalty en el ejemplo del autor).
- Entrenable y afinable facilmente por su tamano minimo (2,6 millones de parametros).

## Casos de uso

- Investigacion educativa sobre escalado: comparar perdidas, curvas de aprendizaje y comportamiento de arquitecturas Llama a este tamano para estudiar fenomenos de emergencia y limites de escalado.
- Validacion de pipelines de entrenamiento: el repositorio incluye scripts para entrenar tokenizador, modelo e inferencia; sirve como test de integracion de flujos completos en una sola GPU de consumo.
- Fine-tuning de juguete en entornos edge: su reducido tamano permite experimentar tecnicas de ajuste (LoRA, full fine-tune) en CPU o GPU modestas con fines de investigacion.
- Pruebas de infraestructura de despliegue: validar configuraciones de transformers, text-generation-inference o endpoints compatibles con un modelo de carga instantanea y bajo consumo.
- Docencia universitaria de NLP: demostrar en clases como funciona un transformer completo (tokenizador, entrenamiento, inferencia) sin requerir grandes infraestructuras.
- Prototipado de benchmarks: usar el modelo como referencia "piso" (nivel aleatorio) al evaluar pipelines de `lm-eval` y metricas como perplexity o BLiMP, tal y como el autor documenta.
- Experimentos de interpretabilidad: al tener solo 6 capas y hidden size 128, facilita analisis de activaciones y atencion con coste de calculo minimo.

## Benchmarks y rendimiento

Resultados publicados por el autor usando `lm-eval`:

| Tarea | Valor | Nivel aleatorio |
|---|---|---|
| Arc_Easy | 0,3152 | 0,25 (25 %) |
| Wikitext | 3,1652 | - |
| BLiMP | 0,607 | 0,5 (50 %) |

Perdida final de entropia cruzada en entrenamiento: 4,618.

Estos resultados son ligeramente superiores al azar en Arc_Easy y BLiMP y una perplexity elevada en Wikitext, lo que refleja una coherencia linguistica muy limitada, en linea con las advertencias del propio autor. No se han publicado comparativas formales con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: inferior a 100 MB en float32 (2,6 M parametros), practicamente despreciable. Cabe en cualquier GPU de consumo.
- CPU: ejecutable sin GPU; la model card promociona explicitamente el tag `cpu`.
- GPU recomendadas: cualquiera (RTX 5060 Ti, RTX 4090, A100, H100) sin aprovechamiento significativo de las capacidades de las unidades grandes.
- Entrenamiento documentado: NVIDIA RTX 5060 Ti 16 GB, ~3 horas, 2 epochs.
- Opciones de despliegue: `transformers` con `pipeline`, text-generation-inference (tag), endpoints compatibles de HF. DFisponible GGUF en el repositorio, pero al ser safetensors puede convertirse con llama.cpp si se requiere.
- Latencia y throughput: no se han publicado mediciones formales; por el tamano, la generacion en CPU es del orden de miles de tokens por segundo, aunque no hay dato confirmado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Supra Mini v4 2M | 2,62 M | 1.024 | en | Apache 2.0 | Este modelo; docencia y experimentacion |
| TinyStories-style tiny models | ~1-10 M | 512-1.024 | en | Variable | Comparables en tamano y proposito didactico; no hay resultados directos en la informacion disponible |
| Supra Mini v5 8M | 8 M (aprox., segun etiqueta `new_version`) | no disponible | en | no disponible | Version posterior del mismo autor, anunciada como `new_version` en la model card |
| GPT-2 small | 124 M | 1.024 | en | MIT | Dos ordenes de magnitud mayor; benchmark de referencia habitual para modelos pequenos, no directamente comparable en calidad |

La comparativa cuantitativa con otros modelos de su misma clase no esta disponible en la informacion proporcionada mas alla de la referencia interna a la version v5.

## Limitaciones y advertencias

- No razona, no mantiene conversaciones coherentes y no genera codigo (limitacion explicita del autor).
- Texto incoherente con frecuencia y, segun el autor, mayoritariamente sin fundamento factual.
- Solo soporta ingles; no hay capacidades multilingues.
- Contexto muy corto (1.024 tokens), insuficiente para documentos o dialogos extensos.
- Resultados de benchmarks cercanos al nivel aleatorio: Arc_Easy 0,3152 frente a 0,25; BLiMP 0,607 frente a 0,5; Wikitext con perdida elevada.
- Riesgo alto de alucinacion y deriva semantica (los ejemplos de la model card muestran frases rotas, URLs inventadas y texto incoherente).
- Licencia Apache 2.0 permite uso comercial y modificaciones, pero el modelo no es apto para produccion por su calidad.
- No recomendado para atencion al cliente, generacion de codigo, agentes ni cualquier tarea con requisitos de fiabilidad.
- Modelo recien publicado (0 descargas y 0 likes en el momento de la ficha), lo que implica ausencia de validacion independiente de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/SLM-Records/SupraLabs__Supra-Mini-v4-2M
- Dataset de entrenamiento: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Version posterior anunciada: https://huggingface.co/SupraLabs/Supra-Mini-v5-8M
