# vxltxrllc/vxtral-loopus-4b

## Resumen

vxtral-loopus-4b es un modelo de generacion de texto de la familia "vxtral", desarrollado por el usuario vxltxrllc y publicado en Hugging Face con acceso restringido (gated). Se trata de un modelo base afinado a partir de mistralai/Voxtral-Mini-3B-2507 y de un derivado propio (vxltxrllc/voxtral-mini-3b-text-llama), con 4.015.331.329 parametros de pesos completos y un tamano de repositorio de 8,0 GB en formato safetensors.

La propuesta tecnica distintiva es la arquitectura "loopus" de profundidad recurrente (recurrent-depth), una variante que reutiliza bloques del transformer en lugar de apilar capas independientes, lo que permite aumentar la profundidad efectiva de computo sin incrementar proporcionalmente el numero de parametros. El modelo se distribuye bajo licencia Apache 2.0 y esta orientado a generacion de texto conversacional, con soporte declarado para ocho idiomas (ingles, ruso, aleman, espanol, frances, japones, tailandes y chino), aunque el campo de idioma del Hub solo lista "en".

Su relevancia actual es limitada pero ilustrativa: se trata de un experimento de investigacion de bajo perfil (24 descargas, 1 like) que explora tecnicas de profundidad recurrente sobre un backbone multimodal reconvertido a texto, con codigo personalizado (custom_code) que requiere confiar en implementaciones remotas para cargarlo en transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con profundidad recurrente ("loopus", recurrent-depth), codigo personalizado |
| Parametros totales | 4.015.331.329 (aproximadamente 4,02 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se listan GGUF ni cuantizaciones precalculadas) |
| Idiomas soportados | en, ru, de, es, fr, ja, th, zh (segun tags; el campo de idioma del Hub solo indica "en") |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Acceso | restringido (gated), requiere aceptar condiciones en Hugging Face |
| Libreria | transformers (con custom_code) |
| Modelo base | mistralai/Voxtral-Mini-3B-2507 y vxltxrllc/voxtral-mini-3b-text-llama |
| Dataset de entrenamiento | HuggingFaceFW/fineweb (segun tag) |
| Tamano del repositorio | 8,0 GB |

## Arquitectura y entrenamiento

El modelo se construye sobre mistralai/Voxtral-Mini-3B-2507, un modelo de la familia Voxtral de Mistral AI, y sobre un derivado intermedio del propio autor (voxtral-mini-3b-text-llama) que adapta ese backbone a generacion de texto pura. La innovacion principal es la capa "loopus" de profundidad recurrente: en lugar de un stack convencional de capas con pesos independientes, el modelo aplica de forma iterada un mismo bloque (o conjunto de bloques) un numero configurable de veces, de modo que la profundidad de computo puede ajustarse en inferencia sin cambiar el numero de parametros. Este enfoque es el mismo principio que popularizaron trabajos como Universal Transformers o, mas recientemente, modelos con "looped" o "recurrent depth" como Geiping et al. (2025).

El entrenamiento parte de pesos preentrenados y utiliza HuggingFaceFW/fineweb como dataset de ajuste segun los metadatos del Hub. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion exacta del dataset, la existencia de fases de RLHF, DPO o SFT supervisado, ni sobre tecnicas auxiliares como decodificacion especulativa. El modelo se etiqueta como "base-model", lo que sugiere que no ha pasado por un ajuste de instrucciones completo, aunque tambien lleva la etiqueta "conversational".

## Capacidades

- Generacion de texto autoregresiva en modo conversacional.
- Razonamiento de multiples pasos mediante profundidad recurrente configurable (el numero de iteraciones del bloque "loopus" puede ajustarse, segun la arquitectura declarada).
- Soporte multilingue declarado para ocho idiomas: ingles, ruso, aleman, espanol, frances, japones, tailandes y chino.
- Capacidad de codigo y matematicas: no disponible (no se documenta ni se aportan benchmarks).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes: no disponible.
- Modo "thinking" o etiquetas think: no disponible en la informacion proporcionada.
- Vision y audio: no disponible; aunque el backbone Voxtral-Mini-3B-2507 es multimodal, este derivado se publica como modelo de generacion de texto.
- Capacidades especiales adicionales: no disponible.

## Casos de uso

- Experimentacion en investigacion sobre profundidad recurrente: el modelo sirve como banco de pruebas para medir como varia la calidad de generacion al aumentar el numero de iteraciones del bloque "loopus" en inferencia, sin reentrenar. Es adecuado porque expone la profundidad como hiperparametro de computo.
- Generacion de texto conversacional multilingue en prototipos: con soporte declarado para ocho idiomas, puede emplearse en demos de chat en espanol, frances, aleman o japones, aunque la falta de benchmarks obliga a validar la calidad real por idioma antes de cualquier uso serio.
- Fine-tuning ligero sobre dominio especifico: al ser un modelo base de 4 B con licencia Apache 2.0 y pesos safetensors, es viable aplicar LoRA o QLoRA sobre corpus propios (por ejemplo, documentacion tecnica en espanol) en una unica GPU de 24 GB.
- Estudio comparativo de arquitecturas: util para comparar frente a transformers densos de tamano similar (3-4 B) el coste/beneficio de la profundidad recurrente en terminos de latencia y calidad.
- Generacion de texto en entornos con restricciones de memoria: con 4 B de parametros, cabe cuantizado en 8 bits en GPUs consumer de 8-12 GB, lo que permite desplegarlo en estaciones de trabajo sin infraestructura de datacenter.
- Base para destilacion o adaptacion a tareas de clasificacion y resumen: al ser un modelo base, puede afinarse para tareas concretas de NLP (resumen, extraccion de entidades) con datasets pequenos.
- Evaluacion de la cadena de dependencias de modelos derivados: permite analizar como se comporta un backbone multimodal (Voxtral) reconvertido a texto puro, util para quienes estudian transferencia entre modalidades.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 8 GB solo para pesos (4,02 B x 2 bytes), mas overhead de activaciones y cache KV; en la practica, entre 9 y 12 GB segun longitud de contexto.
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 4-5 GB de pesos, total alrededor de 6-8 GB.
- VRAM estimada en cuantizacion de 4 bits: aproximadamente 2-2,5 GB de pesos, total alrededor de 4-5 GB (si se generan pesos GGUF/AWQ, no disponibles en el repo).
- GPU recomendadas: NVIDIA A100 40/80 GB o H100 para despliegue de produccion con contexto largo; RTX 4090 (24 GB) para inferencia comoda en FP16; RTX 3090 (24 GB) equivalente.
- Cabe en GPU consumer: si, en RTX 4090, 3090, 4080 (16 GB) en FP16, y en GPUs de 8-12 GB (RTX 3060 12 GB, RTX 4070) con cuantizacion de 8 o 4 bits.
- Opciones de despliegue: transformers con custom_code (requiere trust_remote_code=True y acceso gated); vLLM, llama.cpp, Ollama y TGI no estan confirmados para esta arquitectura loopus con codigo personalizado, por lo que su compatibilidad es no disponible.
- Latencia y throughput estimados: no disponible. La profundidad recurrente anade un coste de computo proporcional al numero de iteraciones del bloque, por lo que la latencia dependera del valor configurado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Acceso |
|---|---|---|---|---|---|
| vxtral-loopus-4b | 4,02 B | no disponible | Transformer con profundidad recurrente (loopus) | Apache 2.0 | Gated |
| mistralai/Voxtral-Mini-3B-2507 (base) | ~3 B | no disponible en esta ficha | Transformer multimodal (audio/texto) | no disponible en esta ficha | Publico |
| Qwen2.5-3B | 3,09 B | 32.768 tokens (ampliable) | Transformer denso | Apache 2.0 (variantes) | Publico |
| Llama-3.2-3B | 3,21 B | 131.072 tokens | Transformer denso | Llama 3.2 Community License | Gated |
| Gemma-2-2B | 2,61 B | 8.192 tokens | Transformer denso | Gemma Terms of Use | Gated |

La comparativa se limita a modelos de tamano similar; no se dispone de datos de rendimiento del modelo evaluado, por lo que la comparacion es estructural (parametros, contexto, licencia) y no de calidad. La ventaja diferencial de vxtral-loopus-4b es la profundidad recurrente configurable; sus desventajas son la ausencia de benchmarks publicados, el acceso gated y la dependencia de codigo personalizado.

## Limitaciones y advertencias

- Ausencia total de benchmarks publicados: no hay evidencia cuantitativa de calidad en MMLU, HumanEval, GSM8K ni en tareas multilingues, por lo que no es apto para produccion sin evaluacion propia.
- Modelo base: la etiqueta "base-model" indica que probablemente no ha recibido un ajuste de instrucciones completo; puede requerir prompting cuidadoso o fine-tuning antes de uso conversacional.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que anade friccion a pipelines automatizados y despliegues en CI.
- Codigo personalizado: la carga exige trust_remote_code=True, lo que implica ejecutar codigo del autor del repositorio; riesgo de seguridad y de rotura con actualizaciones de transformers.
- Idiomas: aunque se declaran ocho idiomas, el campo de idioma del Hub solo indica "en" y no hay evaluacion por idioma; la calidad en espanol, japones, tailandes o chino es desconocida.
- Longitud de contexto no documentada: no se puede planificar su uso en tareas de contexto largo (RAG, analisis de documentos extensos) sin medirla.
- Riesgo de alucinacion: inherente a modelos de 4 B sin ajuste de instrucciones; especialmente alto en tareas factuales y multilingues.
- Sesgos: no hay informacion sobre composicion del dataset de ajuste (solo se cita fineweb), por lo que no se pueden caracterizar sesgos conocidos.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Voxtral-Mini-3B-2507 puede tener condiciones propias que no se detallan en la informacion disponible; conviene verificar la cadena de licencias antes de uso comercial.
- Popularidad muy baja (24 descargas, 1 like): no hay comunidad que haya validado el modelo, y el mantenimiento del repositorio no esta garantizado.
- Compatibilidad de despliegue incierta: la arquitectura loopus con codigo personalizado puede no ser soportada por vLLM, llama.cpp, Ollama o TGI, limitando las opciones de servido en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/vxltxrllc/vxtral-loopus-4b
- Modelo base: https://huggingface.co/mistralai/Voxtral-Mini-3B-2507
- Modelo intermedio: https://huggingface.co/vxltxrllc/voxtral-mini-3b-text-llama
- Dataset citado: https://huggingface.co/datasets/HuggingFaceFW/fineweb
- Paper de referencia sobre profundidad recurrente (Geiping et al., 2025): no disponible en la informacion proporcionada
- Blog, demo o repositorio adicionales: no disponible en la informacion proporcionada
