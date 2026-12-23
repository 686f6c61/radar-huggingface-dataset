# OmegaVoyager/minigpt-21m-base

## Resumen

minigpt-21m-base es un modelo de lenguaje de tipo GPT con 21 millones de parametros, desarrollado por OmegaVoyager y entrenado completamente desde cero sobre un corpus en ingles. Emplea una arquitectura transformer causal estandar (10 capas, 6 cabezas de atencion, dimension 384) con embeddings atados y una ventana de contexto de 512 tokens, junto con un tokenizador BPE propio de 8.000 entradas.

El modelo se publica como checkpoint base orientado a completado de texto, no a seguir instrucciones; el autor ofrece una variante instruction-tuned en `minigpt-21m-instruct`. Su interes radica en el valor de investigacion: documenta de forma transparente el pipeline completo (tokenizador, preparacion de datos, entrenamiento en una sola H100) con metricas honestas como bits-per-byte (1.526) y val loss (4.012), lo que lo convierte en un caso reproducible para estudiar escalado y entrenamiento desde cero en modelos por debajo de 100M de parametros.

No esta pensado para produccion ni para tareas de conocimiento factual, sino como referencia didactica y experimental de bajo coste computacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal tipo GPT (pre-norm, SDPA causal, GELU, expansion FFN 4x) |
| Parametros totales | 21.006.656 (21,0M), embeddings atados |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | No disponible (pesos safetensors en bf16/fp32 presumiblemente; no se indica) |
| Idiomas soportados | Ingles |
| Licencia | MIT |
| Formato de pesos | safetensors (requiere `trust_remote_code=True`) |

Detalles adicionales de arquitectura: 10 capas, 6 cabezas de atencion, dimension de modelo 384, vocabulario de 8.000 tokens BPE, dropout 0.05, atencion causal con scaled dot-product attention y normalizacion previa a cada subcapa.

## Arquitectura y entrenamiento

El modelo sigue un diseno transformer causal clasico de tipo GPT, con normalizacion previa (pre-norm), atencion causal implementada mediante SDPA, capas feed-forward con activacion GELU y factor de expansion 4x, y embeddings de entrada y salida atados. El tokenizador es un BPE entrenado especificamente sobre el mismo corpus, con un vocabulario de 8.000 tokens.

El entrenamiento se realizo completamente desde cero (sin destilacion) en una unica GPU H100 mediante Modal. Se ejecutaron 14.500 pasos con batch de 128 y longitud de secuencia 512, lo que supone aproximadamente 948M de tokens vistos (unas 3,6 epocas sobre el corpus). Se uso autocast en bf16, optimizador Adam, learning rate de 6e-4 con calentamiento y decaimiento coseno, y grad-clip de 1.0. El corpus de entrenamiento tiene 264M de tokens y se compone de un 75% de FineWeb-Edu, un 20% de Wikipedia y un 5% de Cosmopedia. El autor reporta una val loss de 4.012 y 1.526 bits-per-byte como metrica independiente del tokenizador sobre bytes UTF-8. No se menciona uso de RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Generacion de texto y completado de secuencias en ingles (checkpoint base, no instruccional).
- Modelado de lenguaje autoregresivo con ventana de contexto de 512 tokens.
- Razonamiento basico y coherencia local a nivel de frase o parrafo, limitado por el tamano del modelo.
- Capacidad multilingue: no disponible (solo ingles).
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.
- Entrenado con datos de caracter educativo (FineWeb-Edu, Wikipedia, Cosmopedia), lo que puede favorecer texto de estilo expositivo simple.

## Casos de uso

- Investigacion sobre escalado y entrenamiento desde cero: el modelo sirve como referencia reproducible para estudiar curvas de perdida, efectos del tokenizador BPE propio y comparativas de bits-per-byte frente a modelos de tamano similar.
- Docencia y formacion en LLM: permite ejecutar un transformer completo en un portatil o en CPU, ilustrando el ciclo completo de tokenizacion, entrenamiento y generacion sin infraestructura pesada.
- Experimentos de tokenizacion: al incluir un BPE propio de 8.000 tokens entrenado sobre el corpus, es util para analizar el impacto del tamano de vocabulario en modelos pequenos.
- Generacion de texto de relleno o plantillas en ingles: puede completar frases cortas y parrafos simples en aplicaciones de demostracion o prototipado donde no se requiere precision factual.
- Base para fine-tuning ligero: al ser un checkpoint base con licencia MIT, puede adaptarse con LoRA o fine-tuning completo a dominios acotados (clasificacion de texto, generacion de titulares, etc.) en entornos con recursos limitados.
- Benchmark de infraestructura de despliegue: su tamano reducido (0,1 GB de repo) lo hace adecuado para validar pipelines de inferencia (transformers, ONNX, cuantizacion) antes de escalar a modelos mayores.
- Analisis de sesgos y comportamiento en modelos pequenos: util para estudiar fenomenos como alucinacion temprana o dependencia de contexto corto en modelos por debajo de 100M de parametros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta metricas de entrenamiento: val loss 4.012 y bits-per-byte 1.526 sobre el corpus de validacion.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (21M de parametros x 4 bytes ~ 84 MB de pesos, mas activaciones y cache KV para contexto 512), y del orden de 50-100 MB en bf16/fp16.
- GPU recomendadas: cualquier GPU consumer moderna es sobrada; el modelo cabe incluso en CPU. El entrenamiento se realizo en una H100, pero la inferencia no requiere GPU dedicada.
- Cabe en GPU consumer: si, en practicamente cualquier GPU (GTX 1050, RTX 3060, RTX 4090, etc.), y tambien en CPU.
- Opciones de despliegue: transformers con `trust_remote_code=True` (metodo documentado por el autor); no se mencionan soporte en vLLM, llama.cpp, Ollama ni TGI. Al usar codigo personalizado (`custom_code`), la conversion a GGUF requeriria trabajo adicional.
- Latencia y throughput estimados: no disponibles. Por el tamano del modelo, se espera generacion en tiempo real incluso en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| minigpt-21m-base | 21,0M | 512 | Ingles | MIT | Entrenado desde cero, checkpoint base, sin benchmarks publicados |
| GPT-2 small | 124M | 1024 | Ingles | MIT | Referencia clasica de la misma familia; 6x mas grande, ampliamente evaluado |
| SmolLM-135M | 135M | 2048 | Ingles | Apache 2.0 | Modelo pequeno moderno con benchmarks publicados y soporte en ecosistema |
| TinyStories-33M | ~33M | 512 | Ingles | MIT | Entrenado en corpus sintetico de cuentos; enfocado a texto narrativo simple |

La comparativa es aproximada: no existen resultados de benchmarks de minigpt-21m-base que permitan una comparacion cuantitativa directa. Frente a GPT-2 small o SmolLM-135M, minigpt-21m-base es entre 6 y 6,5 veces menor, con contexto mas corto (512 frente a 1024-2048) y solo en ingles, pero con licencia MIT y un pipeline documentado de entrenamiento desde cero.

## Limitaciones y advertencias

- Es un checkpoint base: completa texto, no sigue instrucciones. Para conversacion debe usarse la variante `minigpt-21m-instruct`.
- Riesgo alto de alucinacion y de respuestas factuales incorrectas: el propio autor indica que el QA factual esta cerca del azar a esta escala, algo esperado por debajo de ~100M de parametros.
- Solo ingles; no hay soporte multilingue.
- Ventana de contexto muy corta (512 tokens), lo que limita tareas que requieran contexto largo.
- Entrenado con solo ~948M de tokens vistos, insuficiente para adquirir conocimiento factual amplio.
- Requiere `trust_remote_code=True` por el uso de `custom_code`, lo que implica ejecutar codigo del autor; conviene revisar el repositorio antes de usarlo en entornos sensibles.
- Aunque la licencia MIT permite uso comercial, la calidad del modelo lo hace inadecuado para aplicaciones en produccion que requieran fiabilidad.
- No se han publicado evaluaciones de sesgos; al entrenarse sobre FineWeb-Edu, Wikipedia y Cosmopedia, puede heredar sesgos presentes en esas fuentes.
- Sin soporte documentado en motores de inferencia estandar (vLLM, llama.cpp, Ollama, TGI), lo que anade friccion para su despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OmegaVoyager/minigpt-21m-base
- Variante instruction-tuned: https://huggingface.co/OmegaVoyager/minigpt-21m-instruct
- Repositorio GitHub del pipeline y preparacion de datos: no disponible (la model card incluye un marcador `<GITHUB_URL>` sin resolver)
- Modal (plataforma de entrenamiento citada): https://modal.com
