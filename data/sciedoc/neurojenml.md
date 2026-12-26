# sciedoc/neurojenml

## Resumen

NeuroJenML es un adaptador LoRA (PEFT) publicado por el usuario sciedoc sobre el modelo base google/medgemma-4b-it. Su proposito declarado es predecir patologia central (encefalica) a partir de hallazgos perifericos de la enfermedad de Alzheimer, segun se describe en la model card. No es un modelo completo entrenado desde cero, sino un ajuste fino ligero que reutiliza los pesos multimodales y medicos de MedGemma-4B-it.

El adaptador se entreno durante 2 epocas sobre 950 ejemplos, con una configuracion LoRA de rango 16, alpha 32 y factor de escalado 2.0x. La model card reporta una perdida de entrenamiento de 0.8266 y una perdida de validacion de 0.43995, lo que sugiere un ajuste razonablemente convergente, aunque sin metricas clinicas (sensibilidad, especificidad, AUC) publicadas.

Su relevancia radica en el nicho: adaptar un modelo medico de ~4B de parametros a una tarea concreta de neuroimagen y Alzheimer con coste de entrenamiento minimo, y empaquetarlo como adaptador PEFT de 2.2 GB. La informacion publicada es muy escasa: no hay licencia, idiomas, benchmarks ni especificaciones de contexto declaradas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformador multimodal google/medgemma-4b-it |
| Parametros totales | 4B en el modelo base (no disponible el numero exacto de parametros entrenables del adaptador) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base google/medgemma-4b-it, no declarada en la ficha) |
| Tipos de cuantizacion | No disponible en el adaptador; depende del modelo base y del backend de inferencia |
| Idiomas soportados | No disponibles en la ficha (heredados del modelo base, no declarados) |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT, libreria peft) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA sobre google/medgemma-4b-it, un modelo medico multimodal de la familia Gemma/MedGemma. La configuracion del adaptador es r=16, alpha=32, con escalado 2.0x. Al ser un adaptador PEFT, no redefine la arquitectura del transformador base: inyecta matrices de bajo rango en capas seleccionadas del modelo original.

El entrenamiento consistio en 2 epocas sobre 950 ejemplos (SFT), con perdida final de entrenamiento 0.8266 y perdida de validacion 0.43995094299316406. No se documentan la composicion del dataset, el regimen de datos, el uso de RLHF/DPO, ni innovaciones tecnicas adicionales. No hay informacion sobre el proceso de generacion de etiquetas ni sobre la validacion clinica del objetivo "patologia central a partir de hallazgos perifericos de Alzheimer".

## Capacidades

- Prediccion de patologia central a partir de hallazgos perifericos asociados a Alzheimer, segun el objetivo declarado en la model card.
- Hereda del modelo base MedGemma-4B-it las capacidades multimodales (texto e imagen medica), aunque la ficha del adaptador no las documenta de forma explicita.
- Generacion de texto y razonamiento medico en la medida en que lo soporte el modelo base.
- Soporte de tool calling / function calling: no disponible (no declarado).
- Soporte de agentes y razonamiento multi-paso: no disponible (no declarado).
- Capacidades multilingues: no disponibles (no declaradas).
- Capacidades especiales (modo de razonamiento, vision, audio): no disponibles en la ficha; la vision se infiere del modelo base pero no esta documentada para el adaptador.

## Casos de uso

- Investigacion en neuroimagen del Alzheimer: el adaptador puede aplicarse sobre MedGemma-4B-it para inferir patologia central a partir de marcadores perifericos en cohortes de estudio, con la cautela de que no hay validacion clinica publicada.
- Prototipado academico de pipelines PEFT: sirve como ejemplo reproducible de ajuste fino LoRA sobre un modelo medico de 4B con solo 950 ejemplos y 2 epocas, util para disenar experimentos similares.
- Herramientas de apoyo a la investigacion traslacional: integrar el adaptador en un cuaderno o servicio interno para explorar correlaciones entre hallazgos perifericos y patologia central en conjuntos de datos propios.
- Evaluacion comparativa de adaptadores medicos: como referencia en estudios que comparen distintas estrategias de ajuste fino (LoRA vs full fine-tuning) sobre MedGemma-4B-it.
- Generacion de hipotesis asistida: usar el modelo para producir descripciones o hipotesis sobre casos que despues revisa un especialista, siempre como apoyo y no como diagnostico.
- Formacion y docencia en IA medica: material para ensenar el flujo completo de un adaptador PEFT medico, desde el entrenamiento hasta el despliegue con la libreria peft.
- Integracion en entornos de investigacion con GPU modesta: al ser un adaptador sobre un modelo de 4B, permite experimentar con recursos de inferencia contenidos frente a modelos medicos de mayor tamano.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada es la perdida de entrenamiento (0.8266) y la perdida de validacion (0.43995094299316406), que no constituyen benchmarks comparables con MMLU, HumanEval, GSM8K ni con metricas clinicas de diagnostico.

## Requisitos de hardware

- VRAM estimada para inferencia: depende del modelo base google/medgemma-4b-it. Un modelo de 4B en precision completa (fp16/bf16) requiere aproximadamente 8-10 GB solo para pesos, mas memoria para activaciones y KV cache; con cuantizacion de 4 bits puede bajar a unos 3-4 GB, aunque el adaptador en si no declara cuantizaciones.
- GPU recomendadas: no especificadas en la ficha. Por tamano del modelo base, encajan GPUs de 16 GB o mas (RTX 4090, A100 40/80 GB, H100) para inferencia comoda en bf16; GPUs de 8-12 GB pueden servir con cuantizacion del modelo base.
- Cabe en GPU de consumo: previsiblemente si, en GPUs de 16 GB o superiores con el modelo base en bf16, o en GPUs de 8-12 GB con cuantizacion; no hay datos oficiales que lo confirmen.
- Opciones de despliegue: la libreria declarada es peft, por lo que el flujo natural es cargar google/medgemma-4b-it y aplicar el adaptador con peft. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI; el formato safetensors del adaptador es compatible con librerias del ecosistema Transformers.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sciedoc/neurojenml | Adaptador LoRA sobre 4B | No disponible | Perdida de validacion 0.43995; sin benchmarks | No disponible | Hugging Face (185 descargas) |
| google/medgemma-4b-it | 4B | No disponible en esta ficha | No disponible en esta ficha | No disponible en esta ficha | Hugging Face (modelo base) |
| Alternativas PEFT medicos comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de informacion suficiente para comparar con alternativas concretas de la misma categoria. La unica referencia solida es el propio modelo base google/medgemma-4b-it, del que este adaptador hereda arquitectura y capacidades.

## Limitaciones y advertencias

- Informacion muy escasa: la ficha no declara licencia, idiomas, contexto, cuantizaciones ni benchmarks, lo que dificulta evaluar su idoneidad en produccion.
- Ausencia de validacion clinica: no hay metricas de sensibilidad, especificidad, AUC ni validacion externa del objetivo "patologia central a partir de hallazgos perifericos de Alzheimer".
- Riesgo de alucinacion: al tratarse de un modelo de lenguaje medico, puede generar afirmaciones plausibles pero incorrectas; cualquier salida debe ser revisada por un especialista.
- Sesgos conocidos: no documentados; al heredar el modelo base y entrenarse con solo 950 ejemplos, el riesgo de sesgo por composicion del dataset es alto y no evaluado.
- Restricciones de licencia: la licencia no esta disponible, por lo que no puede asumirse uso comercial sin verificacion previa con el autor y con los terminos del modelo base.
- Solo 950 ejemplos y 2 epocas: el ajuste es muy ligero, con riesgo de sobreajuste o de generalizacion limitada a poblaciones distintas de las del conjunto de entrenamiento.
- Dependencia del modelo base: el adaptador no funciona de forma autonoma; requiere google/medgemma-4b-it y la libreria peft, con los requisitos de hardware del modelo base.
- Uso previsto: el adaptador no esta pensado ni validado para diagnostico clinico directo; debe tratarse como material de investigacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sciedoc/neurojenml
- Modelo base: https://huggingface.co/google/medgemma-4b-it
- Libreria PEFT: https://huggingface.co/docs/peft
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
