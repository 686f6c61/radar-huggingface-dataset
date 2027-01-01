# plucky-fox-15-9916/meddroid-v9-anti-anchor-rank

## Resumen

MedDroid-v9 Anti-Anchor Rank es un ajuste fino (fine-tune) del modelo medico google/medgemma-4b-it, publicado por el usuario plucky-fox-15-9916 como un archivo GGUF con cuantizacion Q4_K_M. Su proposito declarado es el diagnostico diferencial con "anti-anchoring": el modelo se entrena con contraejemplos en los que la hipotesis de trabajo inicial es incorrecta (70% de los pares) frente a correcta (30%), para reducir el sesgo de anclaje del clinico o del propio sistema.

El ajuste se realizo a partir de un adaptador LoRA (CryptoGod97/meddroid-v9-lora) sobre MedGemma-4B-it, con 3.000 ejemplos deterministas (80% de diagnostico diferencial, 20% de preguntas y pruebas) durante una sola epoca con tasa de aprendizaje 3e-5 y perdida final de 0,3008. El repositorio ocupa 3,3 GB y los metadatos del Hub indican 3.880.263.168 parametros.

Es relevante ahora porque demuestra un patron de publicacion muy frecuente en el ecosistema: derivados medicos cuantizados en GGUF listos para ejecutarse en hardware de consumo, aunque con documentacion tecnica minima y sin evaluacion publicada. El acceso se distribuye bajo licencia Gemma, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de MedGemma-4B-it); no disponible el detalle exacto |
| Parametros totales | 3.880.263.168 |
| Parametros activos | no disponible (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q4_K_M (GGUF); no se listan otras variantes |
| Idiomas soportados | no disponibles |
| Licencia | Gemma |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de google/medgemma-4b-it, un modelo multimodal de la familia MedGemma orientado a tareas medicas, con 3.880.263.168 parametros. La informacion disponible no especifica el tipo de atencion, la posicion del RoPE ni la longitud de contexto del modelo base.

El ajuste fino se hizo con LoRA mediante el adaptador CryptoGod97/meddroid-v9-lora y se consolido en un unico archivo GGUF Q4_K_M. El dataset de entrenamiento consta de 3.000 ejemplos deterministas: un 80% corresponde a tareas de diagnostico diferencial, de los cuales el 70:30 son contraejemplos con diagnostico de trabajo incorrecto frente a correcto para entrenar el comportamiento anti-anclaje; el 20% restante son preguntas y pruebas. Se entreno durante 1 epoca con tasa de aprendizaje 3e-5, con una perdida final de 0,3008. No hay informacion sobre datos de RLHF, DPO, composicion por idioma ni longitud de las muestras.

## Capacidades

- Generacion de texto conversacional en el dominio medico, orientada a diagnostico diferencial.
- Razonamiento clinico estructurado con hipotesis de trabajo y contraste de hipotesis alternativas ("anti-anchoring").
- Respuesta a preguntas y seleccion de pruebas diagnosticas derivadas del subconjunto de entrenamiento (20% de ejemplos).
- Soporte de conversaciones multi-turno (etiqueta "conversational"); la longitud exacta de contexto no esta documentada.
- Compatibilidad con endpoints de inferencia del Hub (tag "endpoints_compatible").
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades multimodales (vision): no disponibles de forma confirmada para este fine-tune, aunque el modelo base sea MedGemma.
- Idiomas: no disponibles. El model card esta en ingles y no declara cobertura multilingue.

## Casos de uso

- Apoyo al diagnostico diferencial en asistencia clinica: el modelo se entrenaria para proponer y ordenar hipotesis de trabajo y, a continuacion, cuestionar su propia hipotesis inicial (anti-anchoring) antes de recomendar pruebas. Es adecuado porque el 80% del dataset de ajuste son ese tipo de tareas.
- Revision de casos con diagnostico previo potencialmente sesgado: dado un diagnostico de trabajo, se le pide enumerar alternativas plausibles y los datos que las decantarian. El entrenamiento con 70% de contraejemplos incorrectos esta disenado precisamente para esto.
- Educacion medica y simulacion de casos: tiene sentido usarlo como interlocutor en practicas de resolucion de casos, con un aviso a los docentes de que no sustituye la validacion clinica.
- Triage asistencial de primer nivel: sugerir que pruebas o preguntas adicionales solicitar antes de escalar al especialista, aprovechando el 20% de datos de preguntas y tests.
- Prototipos locales de software medico: al ser un GGUF Q4_K_M de 3,3 GB, se puede desplegar en estaciones de trabajo sin GPU dedicada como demo de funcionalidades de razonamiento clinico.
- Investigacion sobre anti-anclaje y sesgos cognitivos: el modelo es un sujeto de prueba barato para medir si el fine-tune reduce la tendencia a fijarse en la primera hipotesis.
- Generacion asistida de historiales y resumenes de caso: con contexto conversacional y etiqueta conversational, puede integrarse en pipelines de resumen clinico, siempre con revision humana.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato numerico de entrenamiento es la perdida final de 0,3008 en 3.000 ejemplos durante 1 epoca; no se reportan MMLU, MedQA, MedMCQA ni HumanEval, ni mediciones de anti-anclaje especificas.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo GGUF Q4_K_M pesa unos 3,3 GB, por lo que cabe en tarjetas con 6-8 GB de VRAM y en RAM de sistema de 8 GB con llama.cpp.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090 24 GB; para produccion, A10G, L4, L40S o A100 si se necesita throughput alto.
- Cabe en GPU de consumo: si, en cualquier GPU con 8 GB o mas de VRAM, y en CPU con cuantizacion Q4_K_M.
- Opciones de despliegue: llama.cpp, Ollama, y servidores compatibles con la API de OpenAI dados los tags gguf y endpoints_compatible; vLLM y TGI tambien pueden servir el modelo si se dispone de la version safetensors del modelo base o convertida.
- Latencia y throughput estimados: no disponibles; no hay mediciones publicadas. El tamano de ~3,88B de parametros en Q4_K_M permite inferencia interactiva en GPU de consumo, pero no se ofrecen cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| MedDroid-v9 Anti-Anchor Rank (este) | 3,88B | no disponible | Gemma | GGUF, Hugging Face |
| google/medgemma-4b-it | 3,88B aprox. | no disponible en la informacion dada | Gemma | Hugging Face (modelo base) |
| CryptoGod97/meddroid-v9-lora | no disponible | no disponible | no disponible | Adaptador LoRA |

No se dispone de datos de rendimiento clínico ni de benchmarks para ninguno de los modelos comparables en la informacion proporcionada, por lo que la comparativa se limita a parametros y disponibilidad. No se identifican otras alternativas con contrastacion objetiva en esta ficha.

## Limitaciones y advertencias

- Modelo de uso medico-potencial construido sobre un fine-tune de hackathon: no consta validacion clinica, ni evaluacion por pares, ni datos de seguridad. No debe usarse para decisiones por parte de profesionales de la salud.
- Riesgo alto de alucinacion: al ser un ajuste sobre 3.000 ejemplos y 1 epoca de entrenamiento, el sobreajuste es probable, con perdida final de 0,3008 muy baja para el tamano del dataset; puede repitar respuestas del conjunto de entrenamiento.
- Licencia Gemma: el uso comercial exige cumplir las restricciones de la licencia Gemma, incluida la politica de uso prohibido. Verificar antes de integrarlo en un producto.
- Idiomas no documentados: no se confirma que el fine-tune conserve las capacidades multilingues del modelo base; los 3.000 ejemplos son probablemente en ingles.
- Contexto y compatibilidad no documentados: no se indica la longitud de contexto, y no hay advertencias sobre el rendimiento del modelo en tareas fuera del subdominio de entrenamiento (por ejemplo, codigo o matematica).
- Sin contribuyentes, descargas ni imagenes: el repositorio tiene 0 descargas y 0 me gusta, lo que indica ausencia de uso y escrutinio por la comunidad.
- Al ser un GGUF Q4_K_M, existe perdida de precision frente al modelo base en tareas clinicas y en la robustez del comportamiento anti-anclaje.
- Comportamiento anti-anclaje no medido: no se ha evaluado si el modelo reduce de hecho el sesgo de anclaje en produccion; el dato de la perdida no lo demuestra.

## Enlaces

- Hugging Face: https://huggingface.co/plucky-fox-15-9916/meddroid-v9-anti-anchor-rank
- Modelo base: https://huggingface.co/google/medgemma-4b-it
- Adaptador LoRA mencionado en la model card: CryptoGod97/meddroid-v9-lora (URL exacta no disponible en la informacion proporcionada)
