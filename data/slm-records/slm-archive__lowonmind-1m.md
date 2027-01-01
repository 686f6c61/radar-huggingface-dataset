# SLM-Records/SLM-Archive__LowOnMind-1M

## Resumen

LowOnMind-1M es un modelo de lenguaje decoder-only de 985.152 parametros, entrenado desde cero (pretrained from scratch) sobre 200 millones de tokens del subconjunto sample-10BT de `HuggingFaceFW/fineweb-edu`. Lo publica DedeProGames y lo archiva el repositorio SLM-Records bajo la etiqueta tematica "lowonmind", orientada al estudio de los limites de escalado en modelos de lenguaje extremadamente pequenos.

El experimento es controlado: emplea el mismo tokenizador (vocabulario byte-level de 1024 tokens), el mismo dataset, el mismo presupuesto de tokens, el mismo schedule de entrenamiento y el mismo aspect ratio que LowOnMind-300k, variando unicamente el numero de parametros (3,3x). Eso permite comparar directamente ambos modelos en perdida de validacion y en benchmarks de continuacion de texto.

Su relevancia es metodologica mas que practica: documenta con cifras como el escalado en regimenes sub-1M de parametros mejora la formacion de palabras y la perdida, pero deja practicamente intacta la capacidad de razonamiento. El modelo es principalmente de utilidad para investigacion sobre eficiencia, tokenizacion y limites de escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con GQA, SwiGLU, RMSNorm y embeddings atados |
| Parametros totales | 985.152 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | No disponible (pesos nativos en float16; el repo esta en safetensors) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda de DynamicMind-Mini e incorpora Grouped Query Attention (GQA) con 6 cabezas de query y 2 de key/value, head_dim de 16, SwiGLU con `intermediate_size` de 256, RMSNorm, embeddings atados de vocabulario 1024 y QK-Norm por cabeza. Usa RoPE precalculada con reexpansion automatica y proyecciones residuales inicializadas con `std / sqrt(2 * num_layers)`. Dispone de 9 capas ocultas con `hidden_size` de 96 y un aspect ratio de 10,7, identico al del modelo de 300k.

El entrenamiento consume 200M tokens en 6.103 pasos de 32.768 tokens, con longitud de secuencia 512, batch de 64, optimizador AdamW (betas 0,9 y 0,95, weight decay 0,1), learning rate pico de 1,5e-3 con decaimiento coseno hasta 1,5e-4, 250 pasos de warmup, grad clip 1,0 y precision float16 con GradScaler. Se ejecuto en una Tesla T4 en 11 minutos de reloj. La relacion de 203 tokens por parametro queda por debajo de la optimalidad Chinchilla y las curvas de perdida de entrenamiento y validacion se mantuvieron alineadas, lo que indica que el modelo esta limitado por parametros, no por datos.

## Capacidades

- Generacion de texto en ingles mediante continuacion autoregresiva.
- Formacion de palabras: con un vocabulario byte-level de 1024 tokens, cada palabra se ensambla a partir de fragmentos; el autor reporta una tasa de palabras reales del 98,0% frente al techo de 98,4% del propio corpus.
- Cambio de registro superficial segun el prompt: un prompt encabezado por una fecha produce formato de bibliografia y un prompt directivo produce prosa de tipo normativo.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingues limitadas al ingles.
- Sin modo de razonamiento, vision ni audio.

## Casos de uso

- Investigacion sobre leyes de escalado: sirve como punto de comparacion controlado frente a LowOnMind-300k para medir el efecto del numero de parametros con todo lo demas constante.
- Estudio de tokenizacion byte-level: permite analizar cuantos tokens necesita el modelo para ensamblar palabras y hasta donde llega la formacion de morfologia a 1M de parametros.
- Evaluacion de benchmarks de continuacion: util para validar pipelines de evaluacion de probabilidad condicional de tokens en modelos diminutos.
- Prototipado educativo de transformers: 985.152 parametros entrenados en 11 minutos en una T4 lo convierten en un ejemplo reproducible para ensenar entrenamiento from scratch.
- Pruebas de despliegue de bajo consumo: permite validar infraestructura de inferencia (llama.cpp, librerias de transformers) con requisitos de memoria minimos.
- Generacion de texto sin sentido como linea base negativa: util para comprobar que un pipeline de evaluacion detecta fallos de coherencia antes de escalar a modelos mayores.

## Benchmarks y rendimiento

Resultados del autor sobre `BananaMind/BananaMind-Base-Bench-1.1` (350 items, continuacion en ingles, seleccion por mayor log-probabilidad condicional media):

| Categoria | LowOnMind-1M | LowOnMind-300k | Delta | Elo (1M) |
|---|---:|---:|---:|---:|
| language_completion | 52,0% | 46,0% | +6,0 pp | 937 |
| logical_reasoning | 28,0% | 24,0% | +4,0 pp | 925 |
| context_tracking | 24,0% | 14,0% | +10,0 pp | 770 |
| code_completion | 20,0% | 14,0% | +6,0 pp | 851 |
| world_knowledge | 22,0% | 22,0% | +0,0 pp | 752 |
| quantitative | 28,0% | 32,0% | -4,0 pp | 913 |
| commonsense | 28,0% | 34,0% | -6,0 pp | 786 |

Resumen global:

| Metrica | LowOnMind-1M | LowOnMind-300k |
|---|---:|---:|
| Elo global | 843 | 833 |
| Elo de nivel azar | 805 | 805 |
| Precision bruta | 28,9% | 26,6% |
| IC 95% | [24,1%, 33,6%] | [22,0%, 31,2%] |
| z frente a azar | +1,67 | +0,69 |

Metricas de validacion:

| Metrica | LowOnMind-300k | LowOnMind-1M | Delta |
|---|---:|---:|---:|
| Perdida de validacion | 3,2982 | 2,9908 | -0,3074 |
| Perplejidad de validacion | 27,06 | 19,90 | -7,16 |
| Bits por caracter | 2,030 | 1,836 | -0,194 |

No hay resultados de MMLU, HumanEval ni GSM8K publicados para este modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: por debajo de 10 MB en float16 tan solo por los pesos; en la practica, el coste dominante es el contexto y el runtime de PyTorch.
- GPU recomendadas: cualquier GPU consumer o incluso CPU; el entrenamiento se realizo en una Tesla T4.
- Cabe sobradamente en GPU consumer (RTX 4090, RTX 3060, integradas modernas) y en Raspberry Pi.
- Opciones de despliegue: libreria `transformers` con `trust_remote_code=True` (el repo usa custom_code); la conversion a GGUF para llama.cpp u Ollama es viable aunque no se documenta en la model card.
- Latencia y throughput: no disponibles; el entrenamiento completo en T4 requirio 11 minutos para 200M tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Elo en BananaMind Base 1.1 | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| LowOnMind-1M | 985.152 | 512 | 843 | Apache 2.0 | SLM-Records y DedeProGames |
| LowOnMind-300k | 296.960 | 512 | 833 | Apache 2.0 | DedeProGames |
| DynamicMind-Mini | no disponible | no disponible | no disponible | no disponible | DedeProGames |

El autor no referencia otros modelos comparables en la informacion disponible.

## Limitaciones y advertencias

- Ausencia de significado y de continuidad referencial: la propia model card lo afirma explicitamente. El texto generado es superficialmente plausible pero semanticamente vacio.
- Rendimiento global practicamente indistinguible del azar: Elo de 843 frente a 805 de nivel azar, con un z de solo +1,67 en una muestra de 350 items; el IC 95% roza el nivel de azar.
- Empeoramiento en cuantitativo (-4 pp) y commonsense (-6 pp) al escalar de 300k a 1M, congruente con ruido estadistico en una muestra pequena.
- Vocabulario de 1024 tokens byte-level: cada palabra se ensambla desde fragmentos, lo que produce palabras inventadas como `sculieness`, `lockholm`, `paradigmar` o `prefection`.
- Solo ingles y solo continuacion de texto; el alcance funcional real es minimo.
- Licencia Apache 2.0: uso comercial permitido sin restricciones relevantes, pero sin garantia de idoneidad en produccion.
- No apto para produccion: la tasa baja de precision en las categorias evaluadas y la ventana de 512 tokens limitan cualquier integracion operativa seria.
- Uso de `trust_remote_code=True`: al depender de codigo personalizado del repositorio, se recomienda auditar el codigo antes de la ejecucion.

## Enlaces

- Hugging Face: https://huggingface.co/SLM-Records/SLM-Archive__LowOnMind-1M
- Modelo original: https://huggingface.co/DedeProGames/LowOnMind-300k
- Arquitectura heredada: https://huggingface.co/DedeProGames/DynamicMind-Mini
- Dataset de entrenamiento: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset de evaluacion: https://huggingface.co/datasets/BananaMind/BananaMind-Base-Bench-1.1
- Perfil del autor: https://huggingface.co/DedeProGames
