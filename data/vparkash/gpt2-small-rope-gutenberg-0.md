# vparkash/gpt2-small-rope-gutenberg.0

## Resumen

GPT-2 small con RoPE (`vparkash/gpt2-small-rope-gutenberg.0`) es una reimplementación desde cero en PyTorch del modelo GPT-2 small de 12 capas y 768 dimensiones ocultas, en la que se sustituyen los embeddings posicionales absolutos aprendidos por Rotary Position Embeddings (RoPE) aplicados a las consultas y claves de cada capa. Lo desarrolla el usuario vparkash y se publica bajo licencia MIT en Hugging Face, con código personalizado (`trust_remote_code=True`).

El modelo se ha entrenado desde cero sobre aproximadamente 5.200 millones de tokens extraídos de libros de Project Gutenberg, durante una única época y unos 10.000 pasos de optimizador, alcanzando una pérdida final de entrenamiento de aproximadamente 3,27. No es un modelo ajustado por instrucciones: es un modelo de continuación de texto con una ventana de contexto de 1.024 tokens.

Su relevancia es principalmente experimental y educativa: sirve como referencia reproducible para comparar el impacto de RoPE frente a embeddings posicionales absolutos en arquitecturas GPT-2 de escala pequeña, y como base para experimentos de investigación sobre codificación posicional, entrenamiento desde cero y despliegue de modelos con código personalizado en `transformers`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-2 decoder, pre-LayerNorm, MLP con GELU, RoPE (θ = 10000) aplicado a Q y K en cada capa |
| Parametros totales | 174.806.016 segun metadatos del Hub; 162M segun la model card (embeddings de entrada y salida no compartidos) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan cuantizaciones publicadas) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (tamano del repo: 0,7 GB) |

## Arquitectura y entrenamiento

La arquitectura es un decoder transformer estilo GPT-2 con normalizacion previa a cada subcapa (pre-LayerNorm), 12 capas, 12 cabezas de atencion y un tamano oculto de 768, con MLP de activacion GELU. La innovacion principal respecto al GPT-2 original es el uso de RoPE con θ = 10000, aplicado a las matrices de consulta y clave en todas las capas, en lugar de los embeddings posicionales absolutos aprendidos. El tokenizador es el BPE de GPT-2 con 50.257 tokens. Los embeddings de entrada y salida no estan compartidos, lo que explica la diferencia entre los 162M declarados en la model card y los 174,8M registrados en los metadatos del Hub.

El entrenamiento se realizo desde cero sobre libros de Project Gutenberg, con aproximadamente 5.200 millones de tokens y una sola epoca. Se ejecutaron unos 10.000 pasos de optimizador de aproximadamente 524.000 tokens cada uno (batch de 4 x 1.024 tokens con 128 pasos de acumulacion de gradiente). Se uso AdamW con β = (0,9, 0,95), weight decay de 0,1, tasa de aprendizaje maxima de 6e-4 con 715 pasos de calentamiento y decaimiento coseno hasta 6e-5, recorte de gradiente de 1,0, precision mixta bfloat16 y sin dropout. La perdida final promedio de los ultimos 100 pasos fue de aproximadamente 3,27. No se documenta ningun tipo de ajuste posterior (RLHF, DPO o SFT).

## Capacidades

- Generacion de texto autoregresiva en ingles mediante continuacion de prefijos.
- Modelado de lenguaje y puntuacion de secuencias (perplejidad) sobre texto en ingles.
- Razonamiento y matematicas: no se documentan capacidades especificas; al ser un modelo preentrenado de 162M sin ajuste por instrucciones, su rendimiento en tareas de razonamiento es limitado.
- Generacion de codigo: no documentada ni esperable a esta escala y con este corpus.
- Tool calling / function calling: no soportado.
- Agentes y razonamiento multi-paso: no soportado.
- Capacidades multilingues: solo ingles.
- Capacidades especiales: no dispone de modo de razonamiento, vision ni audio. La unica particularidad tecnica es el uso de RoPE en lugar de embeddings posicionales absolutos.

## Casos de uso

- Investigacion sobre codificacion posicional: el modelo permite comparar directamente, frente a un GPT-2 small estandar, el efecto de RoPE en perplejidad, estabilidad de entrenamiento y extrapolacion posicional, al haberse entrenado con el mismo corpus y configuracion de referencia.
- Experimentos academicos de entrenamiento desde cero: sirve como linea base reproducible para estudiar el impacto del corpus (Gutenberg frente a otros), la tasa de aprendizaje o la acumulacion de gradiente en modelos de 162M de parametros.
- Generacion de texto literario de dominio publico: al haberse entrenado sobre libros de Gutenberg, el modelo continua pasajes con un estilo y vocabulario propios de literatura clasica en ingles, util para demos de generacion y estudio de estilos.
- Evaluacion de perplejidad en ingles: puede usarse como modelo de referencia para medir perplejidad sobre corpus literarios o comparar distribuciones de probabilidad entre modelos pequenos.
- Pruebas de integracion de codigo personalizado en `transformers`: su carga requiere `trust_remote_code=True`, por lo que es un caso practico para validar pipelines de despliegue que manejan arquitecturas `gpt2_rope` no nativas.
- Docencia y formacion en arquitecturas transformer: el modelo y su configuracion (12 capas, 12 cabezas, 768 ocultos, RoPE) son un ejemplo manejable para explicar mecanismos de atencion y codificacion posicional en un entorno real de Hugging Face.
- Generacion de texto en entornos con recursos muy limitados: con 162M de parametros cabe en GPUs de consumo y en CPU, lo que permite prototipos de continuacion de texto sin infraestructura dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento documentado es la perdida final de entrenamiento de aproximadamente 3,27 (promedio de los ultimos 100 pasos).

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,7 GB en fp32 (162M-175M de parametros x 4 bytes), unos 0,35 GB en fp16/bf16 y aproximadamente 0,2 GB en cuantizacion de 8 bits; el pico real depende del tamaño de batch y de la cache KV.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre es suficiente; no se requiere A100, H100 ni RTX 4090. Funciona en GPUs de consumo como GTX 1650, RTX 3060 o superiores, y tambien en CPU.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna, incluidas integradas con suficiente memoria compartida.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` es la via documentada. Al usar una arquitectura personalizada (`gpt2_rope`), no se garantiza compatibilidad directa con vLLM, TGI, llama.cpp u Ollama sin conversion o soporte adicional del codigo personalizado.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. La generacion por lotes requiere prompts de igual longitud, ya que no se soporta el padding por la izquierda.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Codificacion posicional | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| vparkash/gpt2-small-rope-gutenberg.0 | 162M (174,8M en metadatos) | 1.024 | RoPE (θ = 10000) | MIT | Hugging Face, codigo personalizado |
| GPT-2 small (OpenAI) | 124M | 1.024 | Embeddings posicionales absolutos aprendidos | MIT | Hugging Face (`gpt2`), nativo en `transformers` |
| GPT-2 medium (OpenAI) | 355M | 1.024 | Embeddings posicionales absolutos aprendidos | MIT | Hugging Face (`gpt2-medium`), nativo en `transformers` |

La comparativa se limita a estos modelos por ser las alternativas mas directas en la misma categoria (GPT-2 de escala pequena y contexto de 1.024 tokens). No hay datos de benchmarks publicados para el modelo de vparkash que permitan comparar rendimiento numerico frente a GPT-2 small o medium.

## Limitaciones y advertencias

- Modelo preentrenado sin ajuste por instrucciones ni filtrado de seguridad: continua texto, no sigue ordenes.
- Sesgos conocidos: al entrenarse sobre libros de dominio publico de Project Gutenberg, su estilo, vocabulario y vision reflejan principalmente literatura antigua en ingles, con los sesgos culturales y de genero propios de ese corpus.
- Riesgo de alucinacion: alto en tareas de hechos, ya que no tiene mecanismos de verificacion ni ajuste por preferencias; puede generar continuaciones plausibles pero incorrectas.
- Limitaciones de contexto e idioma: ventana de 1.024 tokens por pasada; con cache KV la generacion puede alargarse, pero la calidad mas alla de 1.024 tokens no esta probada. Solo soporta ingles.
- Restricciones de licencia: licencia MIT, por lo que se permite uso comercial, modificacion y redistribucion con atribucion; no obstante, el modelo no incluye garantias ni filtros de contenido.
- Caveat de produccion: requiere `trust_remote_code=True` para cargar el codigo personalizado, lo que implica ejecutar codigo del autor; conviene auditar dicho codigo antes de desplegarlo. Ademas, la generacion por lotes necesita prompts de igual longitud porque no se soporta el padding por la izquierda.
- Discrepancia de parametros: la model card indica 162M y los metadatos del Hub 174.806.016; conviene verificar el recuento real al planificar recursos.

## Enlaces

- Hugging Face: https://huggingface.co/vparkash/gpt2-small-rope-gutenberg.0
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion disponible.
