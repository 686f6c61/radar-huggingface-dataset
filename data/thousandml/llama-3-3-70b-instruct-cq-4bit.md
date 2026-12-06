# thousandml/Llama-3.3-70B-Instruct-CQ-4bit

## Resumen

Llama-3.3-70B-Instruct-CQ-4bit es una version cuantizada a 4 bits del modelo denso Llama 3.3 70B Instruct de Meta, publicada por thousandml (ThousandML) mediante su esquema propietario CQ. El modelo base es un transformer denso de 70.000 millones de parametros, ajustado con instrucciones, que Meta publico a finales de 2024 como su referencia de gama alta para texto. Esta version reduce el peso de las capas lineales a 4 bits sin emplear datos de calibracion, manteniendo embeddings, normalizaciones y capa de salida en 16 bits.

La relevancia practica esta en el ahorro de memoria: el repositorio ocupa 42,2 GB frente a los aproximadamente 141 GB en bf16 del modelo original, lo que permite servir un 70B en una unica GPU de 80 GB con margen para cache KV. El autor advierte ademas que el contador de parametros del Hub (4.233.371.648) no refleja el tamano real del modelo, porque cuenta los tensores empaquetados de 4 bits en lugar de los pesos originales.

La ficha describe el artefacto tal como se publica: un checkpoint cuantizado con licencia Llama 3.3, servible con vLLM mediante el plugin CQ y ajustable con adaptadores GCMP, el sustituto de LoRA de ThousandML. No es un modelo nuevo ni un fine-tune: hereda integramente las capacidades y limitaciones del Llama 3.3 70B Instruct original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Llama 3.3), capas lineales en cuantizacion CQ 4-bit |
| Parametros totales | 70.000 millones (modelo base); el Hub reporta 4.233.371.648 por el empaquetado de 4 bits |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base Llama 3.3 soporta 128.000 tokens) |
| Tipos de cuantizacion | CQ 4-bit en capas lineales; embeddings, norms y capa de salida en 16-bit; matrices con error superior a -22 dB (NMSE) se mantienen en 16-bit |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | Llama 3.3 Community License (weights); componentes CQ y GCMP bajo licencia de Training Factory |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo subyacente es el transformer denso de Llama 3.3 70B Instruct de Meta, con atencion por grupos (GQA) y decodificacion autoregresiva estandar. Sobre esa base, ThousandML aplica su cuantizacion CQ, que no requiere datos de calibracion: se cuantizan las capas lineales a 4 bits y se verifica cada matriz tras la cuantizacion, de modo que cualquier matriz cuyo error normalizado de error cuadratico medio supere el umbral de -22 dB se conserva en 16 bits y se carga automaticamente. Este control de calidad por matriz es la innovacion tecnica principal del artefacto.

No hay entrenamiento adicional ni destilacion: el proceso es exclusivamente de compresion post-entrenamiento sobre los pesos publicados por Meta. El autor no detalla el numero de tokens de entrenamiento del modelo base ni la composicion del dataset, que corresponde integramente a la model card de Llama 3.3 70B Instruct. Para ajuste fino, ThousandML ofrece GCMP, un sustituto de LoRA que entrena muchos menos parametros, mantiene la base congelada en CQ 4-bit y permite servir multiples adaptadores desde un mismo servidor vLLM.

## Capacidades

- Generacion de texto y razonamiento de proposito general, heredados del Llama 3.3 70B Instruct original.
- Generacion y explicacion de codigo, ademas de matematicas de varios pasos.
- Soporte de tool calling y function calling segun las capacidades del modelo base.
- Uso en flujos de agente y razonamiento multi-paso.
- Capacidades multilingues del modelo base (el detalle de idiomas no se especifica en la informacion disponible).
- Ajuste fino con adaptadores GCMP sobre la base cuantizada, con seleccion de adaptador por peticion.
- Servicio mediante API compatible con OpenAI a traves de vLLM.

## Casos de uso

- Servicio de chat en produccion con un 70B en una sola GPU de 80 GB: el checkpoint de 42,2 GB deja espacio para cache KV y permite atender conversaciones multi-turno con vLLM y API compatible con OpenAI.
- Generacion de codigo asistida en pipelines internos: el modelo base destaca en tareas de programacion y el despliegue con vLLM facilita integrarlo en herramientas de revision o autocompletado.
- Razonamiento documental y resumenes largos: al conservar la ventana de contexto del modelo original, sirve para analizar contratos, informes o documentacion tecnica.
- Atencion al cliente automatizada: la calidad del 70B Instruct y el coste reducido de inferencia permiten desplegar un asistente conversacional con contexto amplio sin recurrir a un cluster multi-GPU.
- Personalizacion por cliente con GCMP: un unico servidor vLLM puede servir varios adaptadores entrenados sobre la misma base cuantizada, util para productos multi-tenant.
- Evaluacion comparativa de cuantizaciones: util para medir la perdida de calidad de CQ 4-bit frente a bf16 en tareas propias antes de adoptarlo en produccion.
- Prototipado en investigacion: permite experimentar con un 70B en infraestructura modesta, algo inviable con los pesos en 16 bits.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: unos 42,2 GB solo para los pesos; con cache KV y overhead de vLLM conviene planificar entre 50 y 70 GB segun longitud de contexto y concurrencia.
- GPU recomendadas: una A100 80 GB o H100 80 GB para servicio comodo; tambien posible en dos GPU de 48 GB con tensor parallelism.
- GPU de consumo: no cabe en RTX 4090 (24 GB) ni en GPUs de 32 GB; requiere al menos una GPU profesional de 48-80 GB.
- Despliegue: vLLM con el plugin CQ, mediante la imagen Docker `docker.io/thousandml/cq:4bit-main` o con Training Factory instalado; en Windows con WSL2 hay que activar `VLLM_WSL2_ENABLE_PIN_MEMORY=1`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.3-70B-Instruct-CQ-4bit (este) | 70B denso | No disponible | CQ 4-bit propietario | Llama 3.3 Community License | Hugging Face, requiere plugin CQ |
| meta-llama/Llama-3.3-70B-Instruct | 70B denso | 128.000 tokens | bf16/fp16 | Llama 3.3 Community License | Hugging Face, referencia oficial |
| Llama 3.1 70B Instruct | 70B denso | 128.000 tokens | bf16 y GGUF/AWQ de terceros | Llama 3.1 Community License | Hugging Face, ecosistema amplio |

La diferencia clave frente a los pesos oficiales es el formato: CQ exige el plugin de ThousandML, mientras que las cuantizaciones GGUF o AWQ de la comunidad funcionan con llama.cpp, Ollama o vLLM sin componentes adicionales. No hay datos de benchmarks que permitan comparar la calidad de CQ 4-bit con esas alternativas.

## Limitaciones y advertencias

- Hereda los sesgos y el riesgo de alucinacion del Llama 3.3 70B Instruct; no se documenta ninguna mitigacion adicional.
- La cuantizacion a 4 bits puede degradar tareas sensibles, especialmente razonamiento matematico o codigo; el autor solo garantiza un umbral de error por matriz, no una evaluacion de calidad extremo a extremo.
- Requiere el plugin CQ y, para los kernels nativos, una comprobacion de licencia de ThousandML (gratuita durante el acceso anticipado): no es un checkpoint portable a cualquier runtime.
- El uso comercial esta sujeto a la Llama 3.3 Community License y a la politica de uso aceptable de Meta, con sus umbrales de usuarios mensuales.
- El contador de parametros del Hub es enganoso; las herramientas que dimensionen el despliegue a partir de ese dato subestimaran gravemente los requisitos de memoria.
- El modelo tiene muy poca traccion (13 descargas, 0 likes) y una unica fuente de publicacion, sin validacion independiente conocida.
- No se especifican los idiomas soportados en esta ficha; conviene verificar el comportamiento en castellano antes de desplegarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thousandml/Llama-3.3-70B-Instruct-CQ-4bit
- Modelo base: https://huggingface.co/meta-llama/Llama-3.3-70B-Instruct
- Repositorio Training Factory: https://github.com/thousandml/training-factory
- Licencia de Training Factory: https://github.com/thousandml/training-factory/blob/main/LICENSE.md
- Incidencias y soporte: https://github.com/thousandml/training-factory/issues
- Contacto: contact@thousandml.com
