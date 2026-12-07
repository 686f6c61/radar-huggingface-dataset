# ViorikaAI-org/microllama-re-50m-base

## Resumen

microllama-re-50m-base es un modelo de lenguaje causal en ingles entrenado desde cero por ViorikaAI-org, con 49.299.968 parametros y una arquitectura LlamaForCausalLM estandar. Se trata de un modelo base (no instruido) pensado como punto de partida para el modelo de chat `microllama-re-50m-chat`, y su interes es principalmente didactico y de investigacion: demuestra el ciclo completo de preentrenamiento a pequena escala sobre un corpus publico y filtrado.

El modelo emplea un vocabulario de 8192 tokens con tokenizador ByteLevel BPE, embeddings atados (tie_word_embeddings), hidden_size de 512, 16 capas y atencion con 8 cabezas y 2 cabezas KV (GQA). La longitud maxima de contexto es de solo 512 posiciones, lo que lo situa en la categoria de modelos experimentales para secuencias cortas.

Entrena con 750 millones de tokens de HuggingFaceFW/fineweb-edu (muestra sample-10BT), lo que equivale a unos 15,2 tokens por parametro, una proporcion muy por debajo de lo que se considera compute-optimal. La licencia es MIT, los pesos estan en safetensors y el repositorio ocupa 0,2 GB, por lo que es trivial ejecutarlo en cualquier GPU consumer. Sus limitaciones son explicitas en la model card: no sigue instrucciones ni tiene recall factual fiable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LlamaForCausalLM (transformer decoder-only) |
| Parametros totales | 49.299.968 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 512 tokens (max_position_embeddings) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; al ser 50M es viable FP32/FP16/BF16 sin cuantizar) |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | safetensors |

Otros detalles arquitectonicos: vocab_size 8192 (ByteLevel BPE), hidden_size 512, intermediate_size 1408, 16 capas, 8 cabezas de atencion, 2 cabezas KV, tie_word_embeddings activado.

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only con la topologia estandar de Llama: atencion multi-cabeza con grouped-query attention (8 cabezas de consulta y 2 de clave-valor), capas feed-forward con intermediate_size de 1408 (ratio aproximado 2,75x respecto a hidden_size) y embeddings de entrada y salida atados. No incorpora innovaciones como atencion lineal, SSM ni decodificacion especulativa; es una implementacion convencional a escala reducida.

El preentrenamiento usa 750 millones de tokens extraidos de HuggingFaceFW/fineweb-edu (muestra sample-10BT), con secuencias empaquetadas a longitud 512 y un batch efectivo de 131.072 tokens. El optimizador es AdamW con learning rate 7e-4, betas (0,9; 0,95) y weight decay 0,1. No se menciona en la informacion disponible el uso de RLHF, DPO ni ninguna fase de alineacion; se trata de un modelo puramente base.

## Capacidades

- Generacion de texto autoregresiva en ingles: continuacion de prompts cortos, hasta 512 tokens de contexto.
- Modelo base sin ajuste de instrucciones: no responde a formatos de chat ni a directivas.
- No dispone de tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento agentico.
- Capacidad multilingue limitada al ingles; el vocabulario BPE de 8192 tokens esta pensado para ese idioma.
- No tiene modo thinking, vision ni audio.
- Utilidad principal como banco de pruebas para experimentos de preentrenamiento, tokenizacion y arquitectura a pequena escala.

## Casos de uso

- Experimentacion academica con preentrenamiento desde cero: sirve para reproducir y comparar curvas de perdida con distintos hiperparametros (learning rate, batch efectivo, composicion del corpus) sin necesidad de grandes recursos de GPU.
- Prototipado de pipelines de generacion de texto: permite validar integraciones con transformers, text-generation-inference o endpoints compatibles usando un modelo de 0,2 GB que carga en segundos.
- Pruebas de tokenizadores y vocabularios BPE: con 8192 tokens y ByteLevel BPE, es util para estudiar el efecto del tamano de vocabulario en la calidad de la generacion en ingles.
- Generacion de texto creativo muy acotado: continuaciones de frases o parrafos cortos en ingles donde no se requiere precision factual, por ejemplo ejercicios de escritura automatica o demos.
- Benchmark de infraestructura de despliegue: al ser tan pequeno, sirve para medir latencia y throughput de frameworks (vLLM, llama.cpp, TGI) antes de escalar a modelos mayores.
- Base para fine-tuning supervisado: punto de partida para adaptar el modelo a una tarea concreta en ingles (clasificacion de texto, generacion de titulares) con coste computacional minimo.
- Educacion y divulgacion: ejemplo didactico de como se construye y entrena un modelo Llama a escala reducida, con todos los hiperparametros documentados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,2 GB en FP32 (49,3M parametros x 4 bytes), unos 0,1 GB en FP16/BF16. Con overhead de activaciones y cache KV (512 posiciones, 2 cabezas KV), el consumo total se mantiene por debajo de 1 GB.
- GPU recomendadas: cualquier GPU moderna es suficiente; no requiere A100 ni H100. Funciona en RTX 4090, RTX 3090, RTX 3060, T4 e incluso en CPU.
- Cabe en cualquier GPU consumer e integrada; tambien es viable en CPU con latencia aceptable para demos.
- Opciones de despliegue: transformers (referencia en la model card), text-generation-inference (el tag endpoints_compatible lo sugiere), llama.cpp, Ollama y vLLM (aunque vLLM esta optimizado para modelos mayores).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano, se espera generacion en tiempo real en GPU consumer.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| microllama-re-50m-base | 49,3M | 512 | MIT | Hugging Face |
| SmolLM-135M (HuggingFace) | 135M | 2048 | Apache 2.0 | Hugging Face |
| TinyLlama-1.1B | 1,1B | 2048 | Apache 2.0 | Hugging Face |
| GPT-2 small | 124M | 1024 | MIT | Hugging Face |

La comparativa se limita a parametros, contexto, licencia y disponibilidad porque no hay datos de benchmarks publicados para este modelo. Frente a SmolLM-135M y GPT-2 small, microllama-re-50m-base es aproximadamente la mitad o un tercio en parametros y reduce el contexto a 512 tokens, lo que lo hace menos capaz en tareas reales pero mas ligero y facil de entrenar desde cero.

## Limitaciones y advertencias

- No sigue instrucciones ni admite formato de chat; la model card lo declara explicitamente.
- Sin recall factual fiable: puede generar afirmaciones plausibles pero incorrectas; el riesgo de alucinacion es alto.
- Contexto muy corto (512 tokens), insuficiente para documentos largos o conversaciones multi-turno.
- Solo ingles; no se ha entrenado ni evaluado en castellano ni en otros idiomas.
- Entrenado con solo 750M tokens (~15,2 tokens por parametro), por debajo de lo compute-optimal; la calidad de generacion sera limitada.
- Posibles sesgos heredados de fineweb-edu, un corpus web filtrado por calidad educativa pero no exento de sesgos de genero, culturales o geograficos.
- Licencia MIT: permite uso comercial, pero el modelo no es adecuado para produccion por su falta de alineacion y su escasa capacidad.
- No hay informacion sobre evaluaciones de seguridad, red teaming ni filtros de contenido.

## Enlaces

- Hugging Face: https://huggingface.co/ViorikaAI-org/microllama-re-50m-base
- Dataset de entrenamiento: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Modelo de chat derivado (mencionado en la model card): `microllama-re-50m-chat` (no se proporciona URL directa en la informacion disponible)
