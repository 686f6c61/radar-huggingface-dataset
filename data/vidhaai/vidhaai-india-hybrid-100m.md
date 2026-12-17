# VIDHAAI/VIDHAAI-INDIA-Hybrid-100M

## Resumen

VIDHAAI-INDIA-Hybrid-100M es un modelo de lenguaje de 100 millones de parametros entrenado desde cero por VIDHAAI, orientado al ambito educativo y construido sobre un corpus de ingles NCERT (grados 6 a 12). Se trata de un modelo byte-level, es decir, opera directamente sobre bytes (vocabulario de 256 tokens) en lugar de sobre un tokenizador subword, lo que elimina dependencias de tokenizadores externos y permite procesar cualquier secuencia de bytes.

La arquitectura combina un transformer clasico con componentes de tipo Mamba (convoluciones y compuertas), junto con RMSNorm, SwiGLU y RoPE, sin mezcla de expertos. El modelo se encuentra en una fase temprana de entrenamiento: solo ha visto 2,1 millones de palabras en una unica pasada, con una perdida de 0,968 en la parte entrenada y 1,422 en datos no vistos, lo que indica que ha aprendido formato y estructura linguistica pero aun no produce respuestas correctas.

Su relevancia actual es limitada como modelo de produccion, pero resulta interesante como experimento abierto de entrenamiento desde cero de un modelo hibrido byte-level de tamano reducido, con licencia MIT y publicacion transparente de metricas de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con convolucion/compuerta tipo Mamba, RMSNorm, SwiGLU, RoPE, sin MoE |
| Parametros totales | 100.154.112 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | no disponible (pesos en PyTorch; cuantizacion a GGUF/INT8 no documentada) |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | PyTorch (safetensors no confirmado; repo de 0,4 GB) |

## Arquitectura y entrenamiento

El modelo tiene 13 capas, dimension oculta de 768 y 12 cabezas de atencion. La arquitectura es un transformer hibrido que incorpora modulos de convolucion y compuerta inspirados en Mamba, lo que reduce el coste de atencion a secuencias largas y aporta un sesgo inductivo de tipo estado-espacial. Emplea RMSNorm en lugar de LayerNorm, SwiGLU como funcion de activacion en el bloque feed-forward y RoPE (rotary position embeddings) para codificar posiciones. No utiliza mezcla de expertos (MoE), por lo que todos los parametros estan activos en cada paso.

El entrenamiento se ha realizado desde cero sobre el dataset NCERT de ingles (grados 6 a 12), con 2,1 millones de palabras procesadas en una unica pasada y por fragmentos (chunks). No se documenta el uso de RLHF, DPO ni fine-tuning de instrucciones. La perdida reportada es de 0,968 en el conjunto entrenado y 1,422 en datos no vistos, una brecha que sugiere sobreajuste incipiente y, sobre todo, un volumen de entrenamiento muy bajo para un modelo de 100M. El autor indica que el modelo seguira entrenandose y actualizandose en el mismo repositorio.

## Capacidades

- Generacion de texto en ingles a nivel de bytes, sin tokenizador subword.
- Aprendizaje de formato y estructura linguistica basica (segun el autor, ha aprendido lenguaje y formato).
- Capacidad de continuacion de texto sobre contenido educativo NCERT.
- Sin soporte documentado de tool calling ni function calling.
- Sin soporte documentado de agentes ni razonamiento multi-paso.
- Multilingue: no; solo ingles.
- Sin modo de pensamiento (thinking), vision ni audio.
- Ventana de contexto muy corta (512 tokens), lo que limita tareas de contexto largo.

## Casos de uso

- Experimentacion academica en arquitecturas hibridas byte-level: el modelo sirve como banco de pruebas para estudiar el comportamiento de modulos tipo Mamba combinados con atencion en modelos pequenos, con licencia MIT y pesos abiertos.
- Fine-tuning educativo sobre curriculo NCERT: al estar entrenado sobre grados 6 a 12, puede usarse como punto de partida para ajuste supervisado en tareas de preguntas y respuestas escolares, aunque requiere mucho mas entrenamiento previo.
- Investigacion sobre tokenizacion byte-level: permite comparar el rendimiento de un vocabulario de 256 bytes frente a tokenizadores BPE en tareas de generacion, sin dependencias externas.
- Prototipado de pipelines de generacion en PyTorch: su tamano de 100M y contexto de 512 lo hacen ligero para pruebas de integracion en entornos de desarrollo con GPU consumer.
- Estudio de curvas de aprendizaje y sobreajuste: las metricas publicadas (0,968 vs 1,422) permiten analizar la brecha train/test en modelos pequenos entrenados en una sola pasada.
- Base para destilacion o continuacion de preentrenamiento: puede servir como inicializacion para experimentos de continuacion de entrenamiento con mas datos y mayor contexto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta perdida de entrenamiento (0,968) y de validacion en datos no vistos (1,422), sin evaluaciones estandar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 0,4 GB de pesos mas activaciones; en FP16/BF16 alrededor de 0,2 GB. Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM (RTX 3060, RTX 4090, A100, H100); el modelo no requiere hardware de datacenter.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna e incluso en CPU.
- Opciones de despliegue: PyTorch nativo (el repo es de 0,4 GB en formato PyTorch); no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, y al ser byte-level y con arquitectura hibrida no es compatible directamente con motores estandar sin adaptacion.
- Latencia y throughput estimados: no disponibles; al ser un modelo de 100M y contexto de 512, la inferencia en GPU consumer deberia ser de milisegundos por token, pero no hay datos publicados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| VIDHAAI-INDIA-Hybrid-100M | 100M | 512 | MIT | Hugging Face | Byte-level, hibrido Mamba/transformer, entrenamiento minimo (2,1M palabras) |
| GPT-2 small | 124M | 1024 | MIT | Hugging Face | Transformer clasico, tokenizador BPE, entrenado con WebText |
| TinyLlama-1.1B | 1.1B | 2048 | Apache 2.0 | Hugging Face | Transformer denso, mucho mas entrenado y con instrucciones |
| Mamba-130M | 130M | no disponible | Apache 2.0 | Hugging Face | Arquitectura SSM pura, sin atencion |

La comparativa es orientativa: VIDHAAI-INDIA-Hybrid-100M se diferencia por su tokenizacion byte-level y su naturaleza hibrida, pero su volumen de entrenamiento es ordenes de magnitud inferior al de los modelos de referencia, por lo que su rendimiento practico no es comparable.

## Limitaciones y advertencias

- Modelo en fase temprana de entrenamiento: el propio autor advierte que las respuestas aun no son correctas.
- Entrenado con solo 2,1 millones de palabras en una pasada, muy por debajo de lo necesario para un modelo de 100M; alta probabilidad de alucinacion y salidas incoherentes.
- Contexto maximo de 512 tokens, insuficiente para tareas de contexto largo o conversaciones multi-turno extensas.
- Solo ingles; no soporta castellano ni otros idiomas.
- Sesgos potenciales derivados del corpus NCERT (contenido educativo indio en ingles), no evaluados.
- Licencia MIT: permite uso comercial, pero la calidad actual del modelo no lo hace apto para produccion sin entrenamiento adicional.
- No hay soporte documentado en motores de inferencia estandar (vLLM, llama.cpp, Ollama), lo que complica el despliegue.
- No se han publicado evaluaciones de seguridad, sesgo ni benchmarks estandar.

## Enlaces

- Hugging Face: https://huggingface.co/VIDHAAI/VIDHAAI-INDIA-Hybrid-100M
