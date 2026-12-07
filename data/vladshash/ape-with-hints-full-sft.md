# VladShash/ape-with-hints-full-sft

## Resumen

`ape-with-hints-full-sft` es un modelo de lenguaje de 4.022.468.096 parametros (aproximadamente 4 mil millones) publicado por el desarrollador VladShash en Hugging Face. Se trata de un ajuste fino supervisado (SFT, *supervised fine-tuning*) de tipo *full* —es decir, actualizando todos los pesos, no mediante LoRA o adaptadores— sobre el modelo `VladShash/ape-warm-start-extended-with-hints-cleaned-2ep`, que a su vez es un *warm start* del mismo autor. El prefijo `qwen3` en las etiquetas indica que la familia base es Qwen3, aunque el modelo card no lo confirma de forma explicita.

El modelo se ha entrenado con Llama Factory sobre un dataset de SFT que el autor no documenta, con 8 GPUs, dos epocas y una tasa de aprendizaje de 1e-5. La model card es la generada automaticamente por el *Trainer* de Transformers y no incluye descripcion, datos de entrenamiento, evaluacion ni casos de uso previstos; el campo `results` del *model-index* esta vacio.

Su relevancia practica es limitada: no hay benchmarks publicados, no se declaran idiomas soportados, la licencia es `other` sin texto visible y el repositorio tiene cero descargas en el momento de la consulta. Debe tratarse como un experimento de ajuste fino en fase temprana, no como un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3 segun etiquetas; no confirmado en la model card) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors, presumiblemente bf16/fp16) |
| Idiomas soportados | no disponible |
| Licencia | other (texto de licencia no disponible) |
| Formato de pesos | safetensors (libreria transformers) |
| Tamano del repositorio | 8,8 GB |
| Modelo base | VladShash/ape-warm-start-extended-with-hints-cleaned-2ep |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna. Las etiquetas del repositorio incluyen `qwen3` y el modelo base encadena dos fases: un *warm start* (`ape-warm-start-extended-with-hints-cleaned-2ep`) y este SFT completo. El recuento real de parametros en safetensors (4.022.468.096) es coherente con un transformer decoder-only de unos 4B parametros, pero no se especifica numero de capas, dimension oculta, cabezas de atencion ni si emplea atencion lineal, GQA u otras variantes.

El entrenamiento se realizo con Llama Factory en modo `full` (todos los pesos entrenables), sobre 8 dispositivos, con batch total de 8, dos epocas, learning rate 1e-5, scheduler coseno con 5 % de warmup, semilla 42 y optimizador AdamW fused (betas 0.9/0.999, epsilon 1e-8). No se documenta el volumen de tokens, la composicion del dataset de SFT, ni si hubo etapas de RLHF o DPO posteriores. Tampoco se indica ninguna innovacion tecnica (decodificacion especulativa, atencion lineal, etc.). Las versiones de framework son Transformers 4.57.6, PyTorch 2.9.0+cu130, Datasets 4.0.0 y Tokenizers 0.22.2.

## Capacidades

- Generacion de texto conversacional: el pipeline declarado es `text-generation` y las etiquetas incluyen `conversational`, por lo que el formato esperado son dialogos multi-turno.
- Ajuste fino supervisado sobre instrucciones: el nombre `full-sft` y la etiqueta `llama-factory` indican entrenamiento con pares instruccion-respuesta, aunque no se detalla el dataset.
- Herencia de capacidades del modelo base: al ser un fine-tune completo de un modelo de la familia Qwen3, es razonable esperar generacion de texto, razonamiento basico y codigo, pero **no hay evaluacion publicada que lo confirme**.
- Tool calling / function calling: no disponible (no se documenta).
- Soporte de agentes y razonamiento multi-paso: no disponible (no se documenta).
- Capacidades multilingues: no disponible (el campo de idiomas esta vacio).
- Modo *thinking*, vision o audio: no disponible (no se menciona ninguno).
- Etiquetas think: la model card no las menciona.

## Casos de uso

Dado que no hay benchmarks ni documentacion de capacidades, los casos siguientes son escenarios plausibles para un modelo conversacional de 4B ajustado por SFT, no aplicaciones validadas:

- Prototipado de asistentes conversacionales: un modelo de 4B en safetensors puede cargarse con `transformers` y servir como base para experimentar con dialogos multi-turno antes de invertir en modelos mayores.
- Generacion de respuestas en dominios acotados: si el dataset de SFT estaba especializado (el nombre `ape` sugiere un proyecto concreto), el modelo podria emplearse para respuestas dentro de ese dominio, previa validacion manual.
- Investigacion sobre fine-tuning completo: sirve como referencia reproducible de un SFT full con Llama Factory (hiperparametros documentados) para comparar con variantes LoRA.
- Evaluacion comparativa de checkpoints: al existir un modelo base intermedio (`ape-warm-start-extended-with-hints-cleaned-2ep`), permite medir el efecto de una segunda fase de SFT sobre el mismo *warm start*.
- Despliegue en hardware modesto para pruebas: 4B parametros en bf16 ocupan unos 8 GB, por lo que cabe en GPUs de consumo para inferencia de prueba.
- Generacion de texto offline en entornos controlados: con llama.cpp u Ollama (previa conversion a GGUF) podria ejecutarse localmente, aunque la calidad no esta verificada.

## Benchmarks y rendimiento

El *model-index* de la model card declara `results: []`, es decir, no hay resultados de benchmarks publicados. La seccion de resultados de entrenamiento del *Trainer* tambien esta vacia.

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en bf16/fp16, aproximadamente 8 GB solo para pesos, mas KV cache y activaciones (10-12 GB en la practica con contexto moderado). En cuantizacion de 8 bits, unos 4-5 GB; en 4 bits, unos 2,5-3 GB.
- GPU recomendadas: A100 40/80 GB o H100 para servicio de alta concurrencia; L40S o A10G para despliegue en cloud; RTX 4090/3090 (24 GB) sobradas para una sola instancia en bf16.
- GPU de consumo: cabe en RTX 4090, RTX 3090, RTX 4080 (16 GB) e incluso en GPUs de 8 GB si se cuantiza a 4 bits.
- Opciones de despliegue: `transformers` (libreria declarada), vLLM y TGI (la etiqueta `text-generation-inference` y `endpoints_compatible` estan presentes), llama.cpp/Ollama tras conversion a GGUF (no hay GGUF publicado en el repo).
- Latencia y throughput: no disponible; no se han publicado mediciones.

## Comparativa con modelos similares

No hay datos de rendimiento de este modelo, por lo que la comparacion se limita a caracteristicas estructurales. Los modelos alternativos citados son referencias de la misma categoria (4B, licencia abierta, uso general), no comparaciones de calidad validadas.

| Modelo | Parametros | Contexto | Licencia | Formato | Benchmarks publicados |
|---|---|---|---|---|---|
| ape-with-hints-full-sft | 4,02B | no disponible | other | safetensors | no |
| Qwen3-4B (referencia de familia) | ~4B | no disponible en esta ficha | Apache 2.0 (segun el modelo original) | safetensors, GGUF | si, en su model card oficial |
| Llama 3.2 3B Instruct | ~3,2B | 128k (segun model card oficial) | Llama 3.2 Community License | safetensors, GGUF | si, en su model card oficial |
| Phi-4-mini (3,8B) | ~3,8B | 128k (segun model card oficial) | MIT | safetensors, GGUF | si, en su model card oficial |

La ventaja de este modelo frente a las alternativas es unicamente la posibilidad de reproducir su pipeline de SFT; en documentacion, licencia clara, contexto declarado y evaluacion queda por detras de los tres modelos citados.

## Limitaciones y advertencias

- Ausencia total de evaluacion: no hay benchmarks, ni resultados de validacion, ni metricas de perdida reportadas; la calidad es desconocida.
- Model card incompleta: el autor no ha rellenado descripcion, usos previstos, datos de entrenamiento ni limitaciones (el texto generado por el Trainer lo indica explicitamente).
- Licencia `other` sin texto visible: no se puede confirmar si el uso comercial esta permitido; hay que contactar con el autor antes de cualquier despliegue productivo.
- Idiomas no declarados: se desconoce el soporte multilingue real; no asumir castellano sin probarlo.
- Contexto no documentado: no se puede planificar atencion a documentos largos ni conversaciones extensas.
- Riesgo de alucinacion: inherente a cualquier modelo de lenguaje; sin evaluacion no hay forma de acotarlo.
- Sesgos: no documentados; el dataset de SFT es desconocido, por lo que no se puede auditar su composicion.
- Trazabilidad de la cadena de fine-tunes: depende de un modelo intermedio del mismo autor con documentacion igualmente escasa, lo que dificulta atribuir comportamientos a cada fase.
- Sin comunidad: cero descargas y cero *likes* en el momento de la consulta; no hay issues ni discusiones que ayuden a resolver dudas.
- Advertencia de produccion: no recomendado para uso en produccion sin una evaluacion propia exhaustiva y sin aclarar la licencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/VladShash/ape-with-hints-full-sft
- Modelo base (warm start): https://huggingface.co/VladShash/ape-warm-start-extended-with-hints-cleaned-2ep
- Llama Factory (framework de entrenamiento): https://github.com/hiyouga/LLaMA-Factory
- Transformers (libreria): https://github.com/huggingface/transformers
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la busqueda web realizada.
