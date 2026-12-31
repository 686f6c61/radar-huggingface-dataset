# RuzgarVtr/Ruzgar-AI-Base-183M

## Resumen

Ruzgar-AI-Base-183M es un modelo de lenguaje causal (decoder-only) entrenado desde cero por el autor independiente RuzgarVtr. Emplea una arquitectura tipo GPT-2 con un tokenizador propio denominado RuzgarTokenizer32K, de vocabulario 32.000, y se entrena con el objetivo clasico de prediccion del siguiente token sobre el conjunto de datos TURK-AI-Dataset-v2.

El nombre indica un tamano aproximado de 183 millones de parametros, aunque la model card no lo declara explicitamente. El entrenamiento se realizo sobre 2 GPU Tesla T4, un hardware de gama profesional de generacion anterior, lo que sugiere un proyecto de investigacion o aprendizaje a pequena escala mas que un modelo orientado a produccion.

El repositorio aparece marcado como privado durante la formacion inicial y la revision de la licencia del dataset, por lo que la informacion publica disponible es minima: no se documentan licencia, idiomas, longitud de contexto, formato de pesos ni resultados de benchmarks. La relevancia actual es limitada y se reduce al interes como ejemplo de entrenamiento desde cero de un LM tipo GPT-2 en infraestructura modesta; cualquier evaluacion seria requiere datos que aun no se han publicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-2 (decoder-only, transformer causal) |
| Parametros totales | 183 millones (segun el nombre del modelo; no confirmado en la model card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | PyTorch (.pt); se cita `checkpoints/last.pt` |

Datos adicionales declarados en la model card:

| Parametro | Valor |
|---|---|
| Tokenizador | RuzgarTokenizer32K |
| Vocabulario | 32.000 tokens |
| Datos de entrenamiento | TURK-AI-Dataset-v2 |
| Objetivo de entrenamiento | Prediccion del siguiente token (next-token prediction) |
| Hardware de entrenamiento | 2x Tesla T4 |
| Tamano del repositorio | 9,3 GB |

## Arquitectura y entrenamiento

La arquitectura declarada es GPT-2: un transformer decoder-only con atencion causal y normalizacion LayerNorm en la variante estandar de GPT-2, sin mecanismos de mezcla de expertos ni componentes recurrentes o híbridos segun la informacion disponible. El modelo se entrena estrictamente con prediccion del siguiente token, sin que la model card mencione fases de ajuste fino supervisado, RLHF ni DPO.

El tokenizador es propio, con un vocabulario de 32.000 entradas, tipico de tokenizadores BPE subword de tamano medio. El corpus de entrenamiento es TURK-AI-Dataset-v2, del que no se publica numero de tokens, composicion, filtrado ni proporciones por idioma. El entrenamiento se llevo a cabo en 2 Tesla T4, lo que impone un limite claro de throughput y memoria (16 GB por GPU) y es coherente con un modelo del orden de 180M de parametros en precision mixta o FP16. El repositorio ocupa 9,3 GB, compatible con peso FP32 cercano a los 730 MB mas checkpoints intermedios y estados del optimizador. No se documenta ninguna innovacion tecnica adicional: ni decodificacion especulativa, ni atencion lineal, ni ventana deslizante.

## Capacidades

- Generacion de texto autoregresiva en el dominio cubierto por el dataset de entrenamiento.
- Prediccion del siguiente token (capacidad base; no se documentan tareas emergentes).
- No se declara soporte de tool calling ni function calling.
- No se declara soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingues: no disponibles; no se indican los idiomas del dataset TURK-AI-Dataset-v2.
- No se declara modo de razonamiento extendido ni etiquetas think.
- No se declaran capacidades de vision, audio ni multimodalidad.
- Comprension y generacion limitadas al contexto que fije la configuracion del modelo, que no se publica.

## Casos de uso

- Prototipado de investigacion en LM de pequena escala: el modelo sirve como linea base reproducible para estudios de scaling laws, tokenizadores personalizados (RuzgarTokenizer32K) o tecnicas de preentrenamiento, al ser un GPT-2 entrenado desde cero en hardware asequible.
- Experimentos de evaluacion de tokenizadores: permite comparar el impacto de un vocabulario de 32.000 tokens frente a tokenizadores BPE mas grandes o mas pequenos en perplejidad y eficiencia de codificacion sobre el corpus TURK-AI-Dataset-v2.
- Pruebas de fine-tuning: al ser un modelo de ~183M de parametros, el ajuste fino completo o con LoRA cabe en una unica GPU consumer de 16-24 GB, por lo que es util como banco de pruebas de metodos de tuning (LoRA, QLoRA, instruccion tipica) antes de escalar a modelos mayores.
- Generacion de texto en aplicaciones de baja latencia en CPU o GPU modestas: un modelo de este tamano puede ejecutarse en entornos sin GPU dedicada, adecuado para demos locales, conteo de perplejidad o generacion corta de texto.
- Investigacion sobre sesgos y comportamiento linguistico: util como objeto de estudio etnografico de un LM entrenado sobre un dataset turcoasiatico concreto, siempre que se publique la evaluacion correspondiente.
- Docencia y formacion: como ejemplo completo de pipeline de entrenamiento (tokenizador propio, dataset propio, 2x T4) para cursos o talleres de entrenamiento de LLM desde cero.
- Componente base para destilacion: al carecer de instruccion y de RLHF, solo es adecuado como modelo base sobre el que construir tareas especificas via fine-tuning.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,4 GB en FP16 (pesos de ~183M parametros) mas memoria de activaciones y cache KV, lo que situa el consumo total por debajo de 1-2 GB para contextos cortos. En FP32 el peso rondaria 0,73 GB.
- GPU recomendadas: el modelo se entrenó en 2x Tesla T4 (16 GB cada una); para inferencia son suficientes GPUs de 8 GB o menos, incluidas GTX/RTX consumer.
- Cabe en GPU consumer: si, con amplio margen (por ejemplo, RTX 3060, RTX 4060, RTX 4070, RTX 4090 o incluso GPUs integradas en funcion del contexto).
- Opciones de despliegue: no se documenta nada en la model card. Los pesos se citan como `.pt` (PyTorch), por lo que la ruta natural seria cargar el checkpoint en PyTorch/Hugging Face Transformers o converterlo a GGUF para llama.cpp/Ollama, conversiones por validar.
- Latencia y throughput estimados: no disponibles; no se ha publicado ningun dato de decoding speed ni de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ruzgar-AI-Base-183M | 183M (segun nombre; no confirmado) | no disponible | no disponible | no disponible | Repositorio en revision segun la model card |
| GPT-2 (124M, OpenAI) | 124M | 1.024 tokens | ampliamente documentado | MIT (variante publica en HF) | Publico |
| GPT-2 Medium (355M, OpenAI) | 355M | 1.024 tokens | ampliamente documentado | MIT (variante publica en HF) | Publico |
| SmolLM-135M (Hugging Face) | 135M | 2.048 tokens | publicados por el autor | Apache-2.0 | Publico |

La comparativa debe tomarse con cautela: los modelos publicos de referencia cuentan con cards completas, benchmarks y licencias claras, mientras que Ruzgar-AI-Base-183M no ofrece ninguno de esos datos en la informacion disponible. Se recomienda no usarlo como alternativa directa a modelos establecidos hasta que publique fichas tecnicas y licencia.

## Limitaciones y advertencias

- Licencia no disponible: no puede afirmarse que su uso comercial este permitido. La model card menciona expresamente una "revision de la licencia del dataset", lo que anade incertidumbre legal.
- Idiomas no disponibles: se desconoce si el modelo funciona en castellano, ingles u otros idiomas distintos de los presentes en TURK-AI-Dataset-v2.
- Longitud de contexto no publicada: no se puede dimensionar el uso en conversacion multi-turno ni en tareas con contexto largo.
- Sin ajuste por instrucciones: el objetivo es next-token prediction sin RLHF/DPO, por lo que se espera un modelo base que completa texto, no un asistente conversacional.
- Riesgo de alucinacion alto en modelos de ~183M en contexto libre; no se han publicado evaluaciones que permitan cuantificarlo.
- Sesgos: dependen del dataset TURK-AI-Dataset-v2, cuya composicion no se documenta; no es posible auditar sesgos.
- Repositorio en revision: el autor indica que es privado durante el entrenamiento inicial y la revision de licencia, por lo que el contenido puede cambiar o retirarse.
- Dato de parametros inferido del nombre: la model card no confirma el numero exacto de parametros, arquitectura de capas, dimensiones ni configuracion del transformer.
- Sin benchmarks ni demos: no hay evidencia cuantitativa de calidad, lo que impide recomendarlo para produccion.

## Enlaces

- Hugging Face: https://huggingface.co/RuzgarVtr/Ruzgar-AI-Base-183M
- No se han encontrado otros enlaces relevantes (paper, blog, repositorio, demo) en la informacion disponible.
