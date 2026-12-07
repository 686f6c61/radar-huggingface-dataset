# shivansh292/climbmix-164m-nanochat

## Resumen
ClimbMix-164M es un modelo de lenguaje base de tipo causal, entrenado desde cero por el desarrollador independiente shivansh292 (identificado en la model card como estudiante de primer ano de informatica) siguiendo el estilo de SmolLM y utilizando el framework nanochat de Andrej Karpathy. Con 164,5 millones de parametros unicos, resuelve el problema de disponer de un modelo pequeno, reproducible y entrenable en hardware de consumo para experimentacion e investigacion educativa. Su relevancia radica en que todo el preentrenamiento se completo en una unica GPU consumer (RTX 5050 Mobile de 8 GB de VRAM) en aproximadamente 95 horas, lo que lo convierte en un caso practico de referencia sobre como llevar a cabo un preentrenamiento completo con recursos limitados.

El modelo emplea una arquitectura transformer de 32 capas con atencion GQA en proporcion 3:1, una dimension de embedding de 768 y una longitud de contexto de 2.048 tokens. Fue entrenado sobre unos 5.000 millones de tokens extraidos de FineWeb-Edu, con un tokenizador BPE propio de 50.304 entradas. Se distribuye bajo licencia MIT, lo que facilita su reutilizacion y estudio.

Es importante subrayar que se trata de un modelo base sin ajuste por instrucciones (sin SFT ni RLHF), por lo que funciona como completador de texto y no como asistente conversacional. Su interes es fundamentalmente educativo y de investigacion, no de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal decoder-only, 32 capas, estilo SmolLM/nanochat |
| Parametros totales | 164,5 M unicos (203,1 M en safetensors por duplicacion de embeddings atados) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens (atencion causal completa, patron L) |
| Tipos de cuantizacion | No disponible (solo se documenta el checkpoint en safetensors; no se publican versiones GGUF ni cuantizadas) |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (mas tokenizer.pkl y meta_009539.json) |

Detalles adicionales: dimension de embedding n_embd=768 (aspect ratio 24), atencion GQA con 12 cabezas de consulta y 4 de clave/valor (head_dim=64), tokenizador BPE rustbpe de 50.304 entradas entrenado sobre aproximadamente 10 GB de FineWeb-Edu.

## Arquitectura y entrenamiento
El modelo es un transformer causal decoder-only con 32 capas y n_embd=768. Usa Grouped Query Attention en proporcion 3:1 (12 cabezas de consulta frente a 4 de clave/valor, con head_dim de 64), una variante que reduce el coste de memoria del KV cache manteniendo capacidad expresiva. La atencion es causal completa sobre una ventana de 2.048 tokens. La tabla de embeddings de entrada y salida esta atada (tied embeddings), lo que explica la diferencia entre los 164,5 M de parametros unicos (125,8 M de pesos del transformer mas 38,6 M de embeddings atados) y los 203,1 M que muestra el visor de safetensors, que no admite punteros de memoria compartida y almacena la tabla dos veces.

El entrenamiento se realizo desde cero sobre aproximadamente 5.000 millones de tokens (9.539 pasos de 524.288 tokens cada uno, con device_batch_size=2), usando un tokenizador BPE propio de 50.304 entradas entrenado sobre unos 10 GB de FineWeb-Edu con doc_cap de 1.048.576. Todo el proceso se ejecuto en una RTX 5050 Mobile de 8 GB de VRAM durante 94,9 horas. No se documenta uso de RLHF, DPO ni ajuste por instrucciones; es un modelo puramente preentrenado. El mejor valor de validacion BPB fue 0,9301 (0,9420 en el paso final), con una perdida de entrenamiento final suavizada de 3,2125.

## Capacidades
- Generacion de texto por completado: produce continuaciones coherentes a nivel local a partir de un prompt, sin capacidad conversacional.
- Razonamiento y conocimiento general basico: limitado por su tamano y por los 5.000 millones de tokens de entrenamiento.
- Generacion de codigo y matematicas: no se documenta entrenamiento especifico ni capacidades destacadas en estas areas.
- Tool calling / function calling: no soportado (modelo base sin instrucciones ni formato de herramientas).
- Agentes y razonamiento multi-paso: no soportado.
- Capacidades multilingues: solo ingles.
- Capacidades especiales: ninguna (sin modo thinking, sin vision, sin audio).
- Decodificacion: requiere muestreo con penalizacion de repeticion; la decodificacion greedy entra casi siempre en bucles de repeticion.

## Casos de uso
- Investigacion educativa sobre preentrenamiento: sirve como caso reproducible de entrenamiento completo desde cero en una GPU consumer, util para cursos y tutoriales sobre como funciona el preentrenamiento a nivel interno.
- Experimentacion con el framework nanochat: permite estudiar y modificar la arquitectura (GQA, embeddings atados, tokenizador rustbpe) en un modelo de escala manejable.
- Generacion de texto de relleno y prototipado: mediante completado de prompts con muestreo (temperatura 0,8, top_k 40, penalizacion de repeticion 1,15) se pueden generar textos de prueba para pipelines de datos o interfaces.
- Base para ajuste fino posterior (fine-tuning): al ser un modelo base pequeno y con licencia MIT, es un punto de partida economico para experimentar con SFT o LoRA en tareas concretas en ingles.
- Docencia sobre tokenizacion: el tokenizador BPE propio de 50.304 entradas y su reproducibilidad determinista permiten ilustrar el funcionamiento de la tokenizacion y su impacto en el entrenamiento.
- Pruebas de infraestructura de inferencia: su tamano permite validar scripts de carga de safetensors, fallbacks de atencion (SDPA en CPU) y flujos de despliegue ligero antes de escalar a modelos mayores.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica de rendimiento documentada es la perplejidad en bits por byte (BPB) sobre validacion: 0,9301 como mejor valor y 0,9420 en el paso final, junto con una perdida de entrenamiento suavizada de 3,2125.

## Requisitos de hardware
- VRAM estimada para inferencia: muy reducida; un modelo de 164,5 M de parametros en precision completa ocupa aproximadamente 0,7 GB en safetensors, y en fp16 alrededor de 0,33 GB de pesos, por lo que cabe holgadamente en cualquier GPU consumer moderna.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente; se entreno en una RTX 5050 Mobile de 8 GB. Tambien puede ejecutarse en CPU mediante el fallback SDPA incluido en el script de la model card.
- Cabe en GPU consumer: si, en practicamente todas las GPU consumer actuales e incluso en CPU.
- Opciones de despliegue: el autor proporciona un script en PyTorch con torch, safetensors y tiktoken, con fallback a SDPA si no hay FlashAttention. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, ni versiones GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| ClimbMix-164M | 164,5 M | 2.048 | Ingles | MIT | Base, entrenado desde cero en GPU consumer |
| SmolLM-135M (HuggingFace) | 135 M | 2.048 | Ingles | Apache 2.0 | Referencia de estilo; entrenado a mayor escala |
| GPT-2 small (OpenAI) | 124 M | 1.024 | Ingles | MIT | Referencia historica de modelos pequenos |
| nanochat (Karpathy) | Variable | Variable | Ingles | MIT | Framework sobre el que se construye este modelo |

No se dispone de datos de benchmarks comparativos en la informacion proporcionada; la comparacion se limita a parametros, contexto y licencia.

## Limitaciones y advertencias
- Modelo base sin ajuste por instrucciones: no responde a instrucciones ni mantiene conversaciones; solo completa texto.
- Alucinaciones frecuentes y confiadas: la propia model card cita ejemplos como "Andreessen Nikola Tesla" o afirmaciones incorrectas sobre botanica.
- Bucles de repeticion: la decodificacion greedy casi siempre se atasca; es necesario usar muestreo con penalizacion de repeticion.
- Contexto muy limitado: 2.048 tokens, insuficiente para tareas de contexto largo.
- Solo ingles: no soporta castellano ni otros idiomas de forma fiable.
- Escala reducida: conocimiento y razonamiento limitados por 164,5 M de parametros y 5.000 millones de tokens de entrenamiento.
- Licencia MIT: permite uso comercial, pero la calidad del modelo hace desaconsejable su uso en produccion sin ajuste previo.
- Sesgos: no se documenta una evaluacion de sesgos; al entrenarse sobre FineWeb-Edu es probable que herede sesgos del corpus web filtrado.
- Sin soporte de herramientas ni agentes: no apto para pipelines que requieran function calling.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/shivansh292/climbmix-164m-nanochat
- Repositorio nanochat de Andrej Karpathy: https://github.com/karpathy/nanochat
