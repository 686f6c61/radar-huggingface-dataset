# SLM-Records/BananaMind__BananaMind-2-Micro

## Resumen

BananaMind 2 Micro es un modelo de lenguaje causal de tipo base (completion, no ajustado a instrucciones) desarrollado por SLM-Records, con 2.933.193 parámetros y entrenado desde cero sobre 74.998.349.824 tokens. Su objetivo es explorar la eficiencia de parámetros en el régimen de modelos de menos de 3 millones de parámetros, un nicho donde la mayoría de los modelos públicos rondan los 5-8 millones.

La arquitectura es un transformer causal convencional con mejoras concretas: GQA (4 cabezas de consulta y 2 de clave/valor), normalización QK pre-RoPE, SwiGLU, RMSNorm, embeddings de entrada y salida atados con un vocabulario de 2.048 tokens y una ventana de contexto de 4.096 tokens. Incorpora además un "refresh path" propietario con convolución depthwise estrictamente causal de kernel 9 y reinyección de la embedding del token, que requiere `trust-remote-code`.

Es relevante ahora porque demuestra que con un presupuesto de entrenamiento muy contenido (3 horas y 19 minutos en 8 GPU RTX PRO 6000 Blackwell) y el optimizador Muon para matrices, se puede superar a modelos de casi el doble de tamaño en precisión por parámetro en benchmarks de base. Está publicado con licencia Apache 2.0, lo que facilita su uso y estudio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con GQA, pre-RoPE QK norm, SwiGLU, RMSNorm y refresh path (convolución depthwise causal, kernel 9) |
| Parametros totales | 2.933.193 (metadatos del Hub: 3.195.328) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens |
| Tipos de cuantizacion | no disponible (solo se publican pesos en safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (requiere `trust-remote-code` por código personalizado) |

## Arquitectura y entrenamiento

El modelo tiene 9 capas, dimensión oculta de 128, dimensión intermedia de 512, 4 cabezas de consulta y 2 de clave/valor con dimensión de cabeza 32, vocabulario de 2.048 tokens con embeddings atados y RoPE con theta 100.000. El refresh path lee la salida de atención como señal desacoplada (detached), combina una proyección aprendida con una convolución depthwise estrictamente causal de kernel 9 y aplica una compuerta sobre la proyección de la embedding original; el escalar residual aprendido se inicializó a cero. En generación con caché, el historial de la convolución se transporta junto a la caché de clave/valor de cada capa.

El entrenamiento consumió 74,998,349,824 tokens con un currículo en cinco tramos: el peso de FineWeb-Edu baja del 55% al 30%, DCLM del 30% al 12%, mientras Cosmopedia v2 sube del 6% al 15%, FinePhrase del 4% al 18%, FineMath del 4% al 21% y NPSet2 del 1% al 4%. Se usó `torch.optim.Muon` estándar para los parámetros matriciales (LR pico 0,05) y AdamW para embeddings y parámetros unidimensionales (LR pico 0,004), en autocast bfloat16, sobre 8 GPU NVIDIA RTX PRO 6000 Blackwell Server Edition durante 11.973 segundos. No se indica en la información disponible que haya habido RLHF, DPO ni ajuste por instrucciones.

## Capacidades

- Generación de texto por continuación (modelo base, no chat ni instrucciones).
- Razonamiento lógico y cuantitativo básico; es su categoría más fuerte en Base Bench junto con completado de código (Elo 927 en código, 911 en razonamiento lógico).
- Completado de código, con datos de entrenamiento que incluyen NPSet2 (Python educativo).
- Aritmética elemental evaluada mediante ArithMark 2.0 y 3.0.
- Seguimiento de contexto dentro de una ventana de 4.096 tokens.
- Capacidad multilingüe: limitada al inglés según los metadatos del modelo.
- No se documentan tool calling, function calling, modo agente, razonamiento multi-paso guiado, visión ni audio.

## Casos de uso

- Experimentación en investigación sobre eficiencia de parámetros: sirve como línea base reproducible para estudiar arquitecturas sub-3M y comparar con modelos de 5-8M con el mismo protocolo de evaluación (Base Bench).
- Completado de código en entornos muy restringidos: con 2,9M de parámetros y un vocabulario de 2.048 tokens puede ejecutarse en CPU o dispositivos embebidos para autocompletar fragmentos cortos de Python en herramientas de edición locales.
- Clasificación y puntuación por verosimilitud: al ser un modelo base, puede usarse con probabilidad de continuación para ranking de respuestas o detección de texto anómalo en flujos de datos, aprovechando su bajo coste por inferencia.
- Prototipado educativo de transformers: la implementación personalizada (GQA, RoPE, SwiGLU, refresh path) con 9 capas y dimensión 128 lo hace apto para docencia sobre arquitecturas modernas en un modelo que cabe en pocos MB.
- Pruebas de currículos de datos: su tabla de currículo documentada (FineWeb-Edu, DCLM, Cosmopedia, FinePhrase, FineMath, NPSet2) permite replicar experimentos sobre mezcla de datos de entrenamiento sin gran infraestructura.
- Generación de texto de baja latencia en edge: la ventana de 4.096 tokens y el tamaño reducido permiten desplegarlo en dispositivos con poca memoria para tareas de continuación de texto cortas, como etiquetado o relleno de plantillas.
- Evaluación comparativa de optimizadores: el uso documentado de Muon con LR 0,05 frente a AdamW con LR 0,004 permite usarlo como referencia al validar otros optimizadores en modelos pequeños.

## Benchmarks y rendimiento

Resultados del checkpoint final. Base Bench 1.1 y ArithMark usan probabilidad de continuación bruta, no respuestas generadas.

| Benchmark | Metrica | Resultado |
|---|---|---|
| BananaMind Base Bench 1.1 | Overall Elo | 874 |
| BananaMind Base Bench 1.1 | Precisión bruta | 34,57% (121/350) |
| BananaMind Base Bench 1.1 | Precisión ponderada | 32,39% |
| ArithMark 2.0 | Accuracy | 24,92% (623/2.500) |
| ArithMark 3.0 | `acc_norm` | 34,00% (340/1.000) |
| ArithMark 3.0 | Precisión bruta | 33,70% (337/1.000) |

Base Bench por categoría (Elo): completado de lenguaje 898, sentido común 860, conocimiento del mundo 899, seguimiento de contexto 815, cuantitativo 837, razonamiento lógico 911, completado de código 927.

Comparativa con modelos pequeños (salvo indicación, `acc_norm`):

| Modelo | Parametros | ARC Easy | ARC Challenge | PIQA | HellaSwag | ArithMark 2 | ArithMark 3 | Base Bench Elo | Base Bench accuracy |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BananaMind 2 Micro | 2.933.193 | 33,12% | 21,93% | 53,21% | 28,27% | 24,92% | 34,00% | 874 | 34,57% |
| GPT-S2-5M | 5.384.258 | 33,42% | 22,18% | 56,42% | 27,64% | 27,20% | 28,30% | 883 | 35,71% |
| GPT-S-5M | 5.158.464 | 32,83% | 21,42% | 57,07% | 27,42% | 27,04% | 29,20% | 889 | 37,14% |
| CMA-1M-Mini | 958.692 | 29,25% | 21,93% | 54,84% | 29,36% | no disponible | no disponible | 812 | 27,43% |

Eficiencia de parámetros (puntos porcentuales sobre el azar de 4 opciones por cada 100.000 parámetros), métrica propia del autor:

| Modelo | Parametros | Accuracy | Sobre azar | Puntos / 100K params |
|---|---:|---:|---:|---:|
| BananaMind 2 Micro | 2.933.193 | 34,57% | 9,57 | 0,326 |
| Syn-2.6M | 2.604.210 | 32,57% | 7,57 | 0,291 |
| GPT-S-5M | 5.158.464 | 37,14% | 12,14 | 0,235 |
| cma-8M | 7.849.161 | 40,86% | 15,86 | 0,202 |
| GPT-S2-5M | 5.384.258 | 35,71% | 10,71 | 0,199 |
| Supra-Mini-v5-8M | 7.867.584 | 36,29% | 11,29 | 0,144 |
| Ant-5M | 4.713.344 | 25,43% | 0,43 | 0,009 |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita, pero con 2,93M de parámetros en bfloat16 los pesos ocupan aproximadamente 6 MB; en FP32, unos 12 MB. La caché KV para 4.096 tokens con 2 cabezas KV y dimensión de cabeza 32 en 9 capas es de aproximadamente 4,7 MB por secuencia en bfloat16.
- GPU recomendadas: cualquier GPU consumer es suficiente; no se requiere A100 ni H100. El propio entrenamiento se hizo en 8 RTX PRO 6000 Blackwell, mucho más de lo necesario para inferencia.
- Cabe en GPU consumer y también en CPU, telefonía y dispositivos embebidos con unos pocos MB de memoria.
- Opciones de despliegue: la model card solo referencia `transformers` con `trust-remote-code`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI; al requerir código personalizado, el soporte de esos motores no está garantizado.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Base Bench accuracy | Base Bench Elo |
|---|---:|---:|---|---:|---:|
| BananaMind 2 Micro | 2.933.193 | 4.096 | Apache 2.0 | 34,57% | 874 |
| GPT-S2-5M | 5.384.258 | no disponible | no disponible | 35,71% | 883 |
| GPT-S-5M | 5.158.464 | no disponible | no disponible | 37,14% | 889 |
| CMA-1M-Mini | 958.692 | no disponible | no disponible | 27,43% | 812 |

BananaMind 2 Micro obtiene la mayor eficiencia por parámetro de la comparativa (0,326 puntos por 100K parámetros) y supera claramente a CMA-1M-Mini en accuracy absoluta con el triple de parámetros, aunque queda por debajo en ARC Easy, PIQA y HellaSwag frente a los modelos de 5M y pierde en ArithMark 2.0 frente a GPT-S2-5M y GPT-S-5M. Gana en ArithMark 3.0 (34,00% frente a 28,30% y 29,20%).

## Limitaciones y advertencias

- Es un modelo base de completado: no sigue instrucciones, no mantiene formato de chat y produce continuaciones de texto, no respuestas.
- Tamaño muy reducido: 2,93M de parámetros con vocabulario de 2.048 tokens implica calidad de lenguaje y conocimiento del mundo muy limitados; las puntuaciones de benchmark rondan el 30-35%, cerca del azar en tareas de cuatro opciones (25%).
- Riesgo de alucinación alto por la ausencia de conocimiento factual y de alineación.
- Ventana de contexto de 4.096 tokens; el seguimiento de contexto es la categoría más débil en Base Bench (Elo 815).
- Solo inglés; no hay soporte documentado de otros idiomas.
- Requiere `trust-remote-code`: ejecutar el código personalizado del repositorio conlleva riesgos de seguridad que conviene auditar antes de usarlo en producción.
- Licencia Apache 2.0 permite uso comercial y modificación, siempre con las atribuciones y avisos que exige la licencia.
- No se documentan cuantizaciones, latencia ni throughput en producción; para uso real en aplicaciones de chat o agentes no es adecuado.

## Enlaces

- Hugging Face: https://huggingface.co/SLM-Records/BananaMind__BananaMind-2-Micro
- GPT-S2-5M: https://huggingface.co/AxiomicLabs/GPT-S2-5M
- GPT-S-5M: https://huggingface.co/AxiomicLabs/GPT-S-5M
- CMA-1M-Mini: https://huggingface.co/User01110/CMA-1M-Mini
- Syn-2.6M: https://huggingface.co/fromziro/Syn-2.6M
- cma-8M: https://huggingface.co/SupraLabs/cma-8M
- Supra-Mini-v5-8M: https://huggingface.co/SupraLabs/Supra-Mini-v5-8M
- Ant-5M: https://huggingface.co/GODELEV/Ant-5M
- Datasets citados: HuggingFaceFW/fineweb-edu, mlfoundations/dclm-baseline-1.0, HuggingFaceTB/smollm-corpus, HuggingFaceFW/finephrase, HuggingFaceTB/finemath, AxiomicLabs/NPset-2-Python-Edu (todos en Hugging Face)
