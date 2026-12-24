# wrspatii/Utamastra-2

## Resumen
Utamastra-2 es un modelo de lenguaje causal de 124,28 millones de parametros, desarrollado por wrspatii (WRSPATI) y entrenado desde cero sobre un corpus bilingue en ingles e indonesio, matematicas y codigo Python. Emplea la arquitectura propietaria Kanasra-Ha v4 (`KanasraHaModel`), que introduce un mecanismo de desplazamiento de canales (`HaShift25Function`) sobre el eje de secuencia en el 25% de las dimensiones ocultas, combinado con RoPE, SwiGLU, RMSNorm y atencion de producto escalar escalada de PyTorch.

El modelo es relevante como ejemplo de entrenamiento completamente desde cero en hardware de gama media: se entreno con 2 GPU NVIDIA Tesla T4 (14,56 GB cada una) en DDP, alcanzando un checkpoint de 884,7 millones de tokens vistos de los aproximadamente 1,88 mil millones previstos. Incluye un tokenizador BPE propio de 32.768 tokens y una longitud de contexto de 1.024 tokens.

Se publica con licencia Apache 2.0 en formato safetensors con codigo personalizado (`custom_code`), orientado a experimentacion en generacion de texto bilingue y modelado de lenguaje base, no a instrucciones o conversacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Kanasra-Ha v4 (`KanasraHaModel`), causal LM con HaShift25Function (desplazamiento del 25% de dimensiones ocultas en el eje de secuencia) |
| Parametros totales | 124.278.528 (~124,28 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en float16) |
| Idiomas soportados | Ingles (en), indonesio (id) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (~474,09 MB); repo de 8,5 GB |

Especificaciones adicionales: 14 capas, dimension oculta 768, 12 cabezas de atencion, FFN SwiGLU de dimension 2048, RMSNorm con eps 1e-6, RoPE con theta 10.000,0, vocabulario de 32.768 tokens con tokenizador BPE propio (`utamastra2_bpe_32k.json`), weight tying entre `lm_head.weight` y `tok_emb.weight`, y precision float16.

## Arquitectura y entrenamiento
El modelo sigue un diseno de transformer causal con una modificacion especifica del autor: `HaShift25Function`, que desplaza el 25% de las dimensiones ocultas a lo largo del eje de secuencia. Sobre esa base se combinan RoPE para la informacion posicional, activacion SwiGLU en el bloque feed-forward, normalizacion RMSNorm y atencion de producto escalar escalada de PyTorch con `is_causal=True`. El vocabulario de 32.768 tokens se gestiona con un tokenizador BPE entrenado por el autor.

El preentrenamiento se realizo sobre fragmentos binarios empaquetados en uint16 del dataset `wrspatii/lila-1B`, con un total de 1.879.668.225 tokens repartidos en ingles educativo (800 M, 42%), matematicas (500 M, 26%), libros educativos (300 M, 16%), Wikipedia en indonesio (250.701.445, 14%) y codigo Python educativo (28.966.780, 2%). La optimizacion uso Fused AdamW con betas (0,9, 0,95), weight decay 0,1, recorte de gradientes 1,0, batch micro de 4 secuencias por GPU, acumulacion de gradientes de 8 pasos y 65.536 tokens efectivos por paso, con pico de learning rate 5e-4, minimo 5e-5, 600 pasos de warmup y decaimiento coseno previsto hasta 28.600 pasos. El checkpoint guardado corresponde al paso 13.500 (~884,7 M tokens vistos), a ~22.044 tokens por segundo de velocidad media. No se documenta ninguna fase de RLHF, DPO o ajuste por instrucciones.

## Capacidades
- Generacion de texto autoregresiva en ingles e indonesio con ventana de contexto de 1.024 tokens.
- Modelado de lenguaje base: continuacion de texto, puntuacion de secuencias y calculo de perplejidad.
- Modelado conjunta de contenido matematico y codigo Python, dado que ambos dominios representan el 28% del corpus de preentrenamiento.
- Vocabulario y tokenizador multilingues propios (32.768 tokens) adaptados al ingles y al indonesio.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes o razonamiento multi-paso: no disponible; el modelo es un LM base sin ajuste post-pretraining.
- Capacidades de vision o audio: no disponibles.
- Modo thinking o etiquetas think: no disponible.

## Casos de uso
- Continuacion de texto y prototipado en ingles e indonesio: el modelo sirve para generar texto base y evaluar la calidad del tokenizador BPE propio en corpus bilingues, aprovechando su vocabulario compartido de 32.768 tokens.
- Investigacion academica sobre arquitecturas alternativas: ideal para replicar o analizar el efecto de `HaShift25Function` frente a atencion estandar, ya que el codigo y los pesos estan disponibles con licencia Apache 2.0.
- Puntuacion de perplejidad para filtrar datos: con 1.024 tokens de contexto y pesos compactos, puede ejecutarse sobre corpus de matematicas, ingles educativo o Wikipedia en indonesio para detectar muestras de baja calidad antes de otros entrenamientos.
- Generacion asistida de codigo Python educativo: el 2% del corpus es Python educativo, por lo que el modelo puede completar fragmentos simples de codigo en contextos de ensenanza, siempre con revision humana.
- Experimentos de fine-tuning de bajo coste: con 124 M de parametros y ~474 MB de pesos en float16, es viable ajustarlo en una unica GPU de consumo para tareas de dominio especifico como resumen o clasificacion ligera.
- Despliegue educativo en entornos con recursos limitados: cabe en GPU de 4-8 GB en float16 o cuantizado, lo que facilita demos locales y docencia sobre inferencia autoregresiva.
- Generacion de texto en indonesio para contenidos divulgativos: con 250,7 M tokens de Wikipedia en indonesio en el preentrenamiento, es adecuado para tareas exploratorias de continuacion o resumen de estilo enciclopedico.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor solo reporta perdida de validacion y perplejidad durante el preentrenamiento:

| Checkpoint | Tokens vistos | Perdida de validacion | Perplejidad |
|---|---:|---:|---:|
| Step 500 | 32,8 M | 5,2100 | 183,10 |
| Step 2.000 | 131,1 M | 3,6970 | 40,33 |
| Step 5.000 | 327,7 M | 3,3917 | 29,72 |
| Step 8.000 | 524,3 M | 3,1592 | 23,55 |
| Step 11.000 | 720,9 M | 2,8878 | 17,95 |
| Step 11.500 | 753,7 M | 3,13 | no disponible (dato truncado en la model card) |

La serie no es monotona: hay repuntes en los pasos 4.000 (3,4663) y 9.500 (3,1566). El ultimo checkpoint con perplejidad completa es el paso 11.000 (17,95), mientras que el checkpoint guardado es el 13.500.

## Requisitos de hardware
- VRAM para inferencia en float16: aproximadamente 0,5-1 GB para pesos (474 MB) mas la cache KV; con 14 capas, 12 cabezas y contexto de 1.024 tokens, la cache es del orden de decenas a cientos de MB segun el tamano de lote.
- GPU recomendadas: cualquiera con 4 GB o mas, incluidas NVIDIA T4 (las usadas en entrenamiento) o una RTX 3050/4060 de 8 GB para inferencia comoda con lotes mayores.
- Cabe en GPU de consumo: si, en tarjetas con 4-8 GB de VRAM; incluso es viable en CPU con llama.cpp si se convierte a GGUF, aunque no se publican pesos GGUF.
- Opciones de despliegue: transformers con `trust_remote_code=True` (requiere `custom_code`), y despliegue estandar de PyTorch; vLLM, llama.cpp, Ollama o TGI solo si se adaptan o convierten los pesos, dado que la arquitectura es personalizada.
- Latencia y throughput estimados: el entrenamiento corrio a ~22.044 tokens/s con 2x T4 y batch efectivo de 65.536 tokens; no se publican cifras de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Rendimiento publicado |
|---|---:|---:|---|---|---|
| Utamastra-2 | 124,28 M | 1.024 tokens | en, id | Apache 2.0 | Perplejidad 17,95 en paso 11.000 |
| GPT-2 small (referencia) | 124 M | 1.024 tokens | en | MIT | Perplejidad no aplicable por diferencias de corpus |
| Pythia-160M | 160 M | 2.048 tokens | en | Apache 2.0 | Perplejidad dependiente del corpus, no comparable |
| SmolLM-135M | 135 M | 2.048 tokens | en | Apache 2.0 | Benchmarks publicados, no comparables por tarea |

La comparativa es orientativa: Utamastra-2 destaca por el soporte bilingue en indonesio y por su arquitectura personalizada, pero su contexto de 1.024 tokens y su falta de benchmarks publicos lo sitúan por detras de modelos de tamano similar ampliamente evaluados.

## Limitaciones y advertencias
- Solo es un modelo base preentrenado: no se ha aplicado RLHF, DPO ni ajuste por instrucciones, por lo que no debe usarse como asistente conversacional sin fine-tuning.
- La perplejidad reportada se calcula sobre su propio corpus de validacion (`wrspatii/lila-1B`), lo que impide comparar directamente con otros modelos.
- El entrenamiento se detuvo en el paso 13.500 de los 28.600 previstos, por lo que el modelo esta parcialmente entrenado.
- La serie de perdida de validacion no es monotona y el ultimo registro completo de perplejidad corresponde al paso 11.000; el dato de 11.500 esta truncado.
- El contexto maximo es de 1.024 tokens, muy corto para tareas de documentacion larga o conversaciones multi-turno extensas.
- La cobertura de idiomas se limita a ingles e indonesio; el espanol no forma parte del corpus documentado.
- El codigo Python representa solo un 2% del corpus, por lo que la calidad en generacion de codigo sera limitada.
- Aunque la licencia es Apache 2.0, la arquitectura personalizada exige `trust_remote_code=True` y supone ejecutar codigo del autor; conviene revisarlo antes de produccion.
- Riesgo de alucinacion tipico de un LM base: no dispone de mecanismos de verificacion ni de tool calling.
- Sesgos no evaluados: el autor no publica analisis de sesgos en los corpus en ingles, indonesio, matematicas o libros educativos.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/wrspatii/Utamastra-2
- Perfil del autor en Hugging Face: https://hf.co/wrspatii
- Dataset de preentrenamiento: https://huggingface.co/datasets/wrspatii/lila-1B
- Web del autor: https://wrspati.ai.id
