# Virtudant-AI/Mistral-Nemo-Instruct-2407

## Resumen

Mistral-Nemo-Instruct-2407 es un modelo de lenguaje de tipo transformer decoder-only de 12.247 millones de parametros, desarrollado conjuntamente por Mistral AI y NVIDIA. Se trata de la version afinada para instrucciones del modelo base Mistral-Nemo-Base-2407, y su objetivo es ofrecer un rendimiento superior al de modelos de tamano similar o inferior, manteniendose como un reemplazo directo del Mistral 7B original. El repositorio evaluado aqui es una publicacion de Virtudant-AI que redistribuye los pesos originales de Mistral AI bajo licencia Apache 2.0.

La relevancia del modelo radica en tres factores: una ventana de contexto entrenada de 128.000 tokens, un vocabulario ampliado de aproximadamente 128.000 tokens (2^17) y un entrenamiento con una proporcion significativa de datos multilingues y de codigo. Todo ello con una licencia permisiva (Apache 2.0) que facilita su uso comercial y su integracion en productos.

Arquitectonicamente es un transformer clasico con 40 capas, dimension de 5.120, atencion con 32 cabezas de consulta y 8 cabezas de clave/valor (GQA), funcion de activacion SwiGLU y embeddings rotatorios con theta de 1M. Su tamano contenido (12B) y su contexto extendido lo sitúan en un punto intermedio muy practico entre modelos pequenos de 7-8B y modelos grandes de 30B o mas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (SwiGLU, GQA, RoPE theta=1M) |
| Parametros totales | 12.247.782.400 (12,25B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128.000 tokens (entrenado) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos en safetensors; cuantizaciones GGUF/AWQ no listadas) |
| Idiomas soportados | en, fr, de, es, it, pt, ru, zh, ja |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 49,0 GB; incluye tekken.json y params.json para mistral-inference) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer decoder-only con 40 capas, dimension de modelo de 5.120, dimension oculta de 14.336, 32 cabezas de atencion y 8 cabezas de clave/valor, lo que aplica Grouped-Query Attention (GQA) para reducir el coste de memoria del KV cache durante la inferencia. Emplea SwiGLU como activacion, embeddings rotatorios con theta de 1.000.000 (lo que favorece la extrapolacion a contextos largos) y un vocabulario de aproximadamente 128.000 tokens (2^17), gestionado mediante el tokenizador Tekken de Mistral.

El modelo fue entrenado conjuntamente por Mistral AI y NVIDIA. La model card indica que se entreno con una ventana de contexto de 128.000 tokens y con una proporcion elevada de datos multilingues y de codigo, aunque no se especifica el numero exacto de tokens de entrenamiento ni la composicion detallada del dataset. No se detalla en la informacion disponible si se aplicaron tecnicas de RLHF o DPO especificas mas alla del proceso de afinado para instrucciones propio de la version Instruct. Tampoco se documentan innovaciones adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto y seguimiento de instrucciones en formato conversacional multi-turno.
- Razonamiento y respuesta a preguntas de conocimiento general (evaluado en MMLU, TriviaQA, NaturalQuestions, HellaSwag, Winogrande, OpenBookQA, CommonSenseQA y TruthfulQA).
- Generacion y comprension de codigo, gracias al entrenamiento con una proporcion relevante de datos de programacion.
- Soporte multilingue en ingles, frances, aleman, espanol, italiano, portugues, ruso, chino y japones.
- Soporte de function calling / tool calling, con API documentada mediante `mistral_common.protocol.instruct.tool_calls` (Function y Tool).
- Capacidad de procesar contextos muy largos (hasta 128.000 tokens), adecuada para documentos extensos y conversaciones prolongadas.
- Compatibilidad con los frameworks mistral-inference, transformers y NVIDIA NeMo.
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito (thinking mode) en la informacion disponible.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto largo gracias a sus 128.000 tokens de ventana, manteniendo el hilo de incidencias complejas y consultando historial extenso sin truncar.
- Generacion de codigo en produccion: soporta tool calling y puede integrarse en pipelines de CI/CD para autocompletar, revisar o generar pruebas, con un vocabulario amplio que mejora la tokenizacion de codigo.
- Analisis de documentos largos: resumen y extraccion de informacion de contratos, informes o expedientes que superan los 100.000 tokens, aprovechando el contexto extendido y el entrenamiento en contextos largos.
- Asistentes multilingues: despliegue en entornos con usuarios en espanol, frances, aleman, italiano, portugues, ruso, chino o japones, con rendimiento MMLU entre el 59% y el 64,6% en esos idiomas.
- Agentes con herramientas: construccion de agentes que invocan APIs externas (clima, busqueda, bases de datos) mediante function calling, encadenando varios pasos de razonamiento.
- Generacion aumentada por recuperacion (RAG): ingesta de fragmentos recuperados de gran tamano en el prompt y sintesis de respuestas con citas, gracias al contexto de 128k.
- Sustitucion directa de Mistral 7B: migracion de despliegues existentes a un modelo de mayor calidad manteniendo la misma familia y licencia Apache 2.0, sin reescribir integraciones.

## Benchmarks y rendimiento

Resultados publicados en la model card:

| Benchmark | Resultado |
|---|---|
| HellaSwag (0-shot) | 83,5% |
| Winogrande (0-shot) | 76,8% |
| OpenBookQA (0-shot) | 60,6% |
| CommonSenseQA (0-shot) | 70,4% |
| TruthfulQA (0-shot) | 50,3% |
| MMLU (5-shot) | 68,0% |
| TriviaQA (5-shot) | 73,8% |
| NaturalQuestions (5-shot) | 31,2% |

MMLU multilingue:

| Idioma | Resultado |
|---|---|
| Frances | 62,3% |
| Aleman | 62,7% |
| Espanol | 64,6% |
| Italiano | 61,3% |
| Portugues | 63,3% |
| Ruso | 59,2% |
| Chino | 59,0% |
| Japones | 59,0% |

No se han publicado en la informacion disponible resultados de HumanEval, GSM8K ni de benchmarks de codigo o matematicas.

## Requisitos de hardware

- VRAM estimada para inferencia: en precision BF16/FP16 los 12,25B parametros ocupan aproximadamente 24,5 GB, por lo que se necesita una GPU con 24 GB o mas (A100 40/80 GB, H100, L40S, RTX 4090 24 GB al limite).
- Cuantizacion: no se documentan cuantizaciones oficiales en la informacion disponible; para consumer GPU de 8-16 GB seria necesario generar cuantizaciones propias (por ejemplo GGUF de 4-8 bits) con llama.cpp u Ollama.
- GPU recomendadas: A100 80 GB o H100 para despliegues de produccion con contexto completo de 128k; RTX 4090 para inferencia en BF16 con contexto reducido o cuantizacion.
- Cabe en consumer GPU: si, en RTX 4090 (24 GB) en BF16 con contexto moderado; en GPUs de 16 GB o menos solo mediante cuantizacion.
- Opciones de despliegue: vLLM (libreria declarada en el repo), mistral-inference, transformers, NVIDIA NeMo; llama.cpp y Ollama no estan documentados oficialmente para estos pesos.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mistral-Nemo-Instruct-2407 | 12,25B | 128k | 68,0% (5-shot) | Apache 2.0 | Hugging Face (mistralai y mirrors) |
| Mistral 7B Instruct | 7,3B | 32k | no disponible en esta ficha | Apache 2.0 | Hugging Face |
| Llama 3 8B Instruct | 8,0B | 8k | no disponible en esta ficha | Llama 3 Community License | Hugging Face |

La comparativa se limita a datos de parametros, contexto y licencia; no se dispone en la informacion proporcionada de resultados de benchmarks de los modelos alternativos para contrastar directamente.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados explicitamente en la model card; como todo LLM entrenado con datos web, puede reproducir sesgos sociales, culturales y linguisticos.
- Riesgo de alucinacion: presente de forma inherente; el resultado de TruthfulQA (50,3%) sugiere margen de mejora en veracidad de afirmaciones factuales.
- Limitaciones de contexto: aunque entrenado a 128k, el rendimiento puede degradarse en los extremos de la ventana y el coste de memoria del KV cache crece linealmente con el contexto.
- Limitaciones de idioma: el rendimiento cae en ruso, chino y japones (en torno al 59% en MMLU) frente al espanol (64,6%) o el aleman (62,7%).
- Licencia: Apache 2.0 permite uso comercial, pero conviene verificar los terminos de Mistral AI y la atribucion requerida al redistribuir pesos.
- Caveat de produccion: este repositorio concreto es una redistribucion de Virtudant-AI con solo 139 descargas y 0 likes; para produccion se recomienda usar el repositorio oficial de mistralai y verificar la integridad de los pesos.
- No se documentan cuantizaciones oficiales ni resultados de benchmarks de codigo o matematicas, lo que limita la evaluacion en esos dominios.

## Enlaces

- Repositorio evaluado: https://huggingface.co/Virtudant-AI/Mistral-Nemo-Instruct-2407
- Modelo base: https://huggingface.co/mistralai/Mistral-Nemo-Base-2407
- Modelo Instruct oficial: https://huggingface.co/mistralai/Mistral-Nemo-Instruct-2407
- Blog de lanzamiento: https://mistral.ai/news/mistral-nemo/
- Repositorio mistral-inference: https://github.com/mistralai/mistral-inference
- Repositorio transformers: https://github.com/huggingface/transformers
- Repositorio NVIDIA NeMo: https://github.com/NVIDIA/NeMo
- Version NVIDIA del modelo: https://huggingface.co/nvidia/Mistral-NeMo-12B-Instruct
- Politica de privacidad de Mistral AI: https://mistral.ai/terms/
