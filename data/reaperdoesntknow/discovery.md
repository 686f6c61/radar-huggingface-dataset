# reaperdoesntknow/Discovery

## Resumen

DiscoverLM-70M-Base es un modelo de lenguaje causal de 70 millones de parametros desarrollado por el usuario reaperdoesntknow y publicado en Hugging Face bajo el identificador `reaperdoesntknow/Discovery`. Su propuesta principal es sustituir la atencion estandar basada en producto escalar (Q·Kᵀ) por una atencion metrica basada en distancia de Mahalanobis negativa al cuadrado, con un regularizador que impone la desigualdad triangular durante el entrenamiento. El modelo se presenta como una implementacion de referencia de la arquitectura Mixture-of-Attentions (MoA).

La arquitectura combina cuatro caminos paralelos por bloque (convolucion local, atencion metrica global con 64 cabezas, mezcla de canales con compuertas y atencion metrica multi-query) seleccionados mediante un router top-2 por token, mas una FFN de tres ramas (HyperFFN) y una cabeza de lenguaje que tambien aplica una mezcla de atenciones antes de proyectar al vocabulario. El tokenizador es propio, con un vocabulario de 48.000 tokens y tokens especiales para roles de chat y etiquetas think.

Es relevante ahora por su caracter experimental: propone una alternativa geometricamente motivada a la atencion estandar en un modelo pequeno y entrenado con datos de razonamiento, matematicas e instrucciones. El repo ocupa 0,3 GB, tiene 1.489 descargas y no registra likes en el momento de la consulta. No se han publicado resultados de benchmarks ni detalles sobre el numero de tokens de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con Mixture-of-Attentions (MoA): 4 bloques, atencion metrica (Mahalanobis), router top-2 por token, HyperFFN de 3 ramas, BlackHoleRoPE y cabeza LM con mezcla de atenciones |
| Parametros totales | 70.569.408 segun metadatos del Hub (69,1M segun desglose de la model card) |
| Parametros activos | No disponible (el router top-2 es por token, no se indica el numero de parametros activos efectivos) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan variantes GGUF ni cuantizaciones oficiales) |
| Idiomas soportados | Ingles (en) |
| Licencia | cc (Creative Commons, sin version especificada) |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo se organiza en cuatro bloques MoA. En cada bloque, cuatro caminos procesan la secuencia en paralelo: una convolucion depthwise local, atencion metrica multi-cabeza completa con 64 cabezas (cada una con espacio de cabeza de 8 dimensiones, escalado diagonal aprendido, origen de bola aprendido y radio adaptativo para poda dispersa), mezcla de canales con compuertas y atencion metrica multi-query con 64 consultas. Un router aprendido selecciona las dos rutas mas adecuadas por posicion de token y unas compuertas de caracteristicas escalan la salida de cada ruta antes de combinarlas, con conexion residual y DropPath. La FFN, denominada HyperFFN, tiene tres ramas (SwiGLU, convolucion causal depthwise separable y cuello de botella low-rank con compuertas) tambien enrutadas con seleccion top-2. La cabeza de lenguaje ejecuta una mezcla de atenciones propia (32 cabezas, head_dim=16) y una transformacion SwiGLU antes de proyectar a los 48.000 logits, con pesos atados al embedding de entrada.

El mecanismo distintivo es la atencion metrica: en lugar de Q·Kᵀ, las consultas atienden a las claves mediante distancia de Mahalanobis negativa al cuadrado bajo una metrica diagonal aprendida, y un regularizador sobre tripletas aleatorias muestreadas durante el entrenamiento penaliza violaciones de la desigualdad triangular (d(a,c) ≤ d(a,b) + d(b,c)). Las parejas fuera de la bola adaptativa se enmascaran antes del softmax. La codificacion posicional, BlackHoleRoPE, aplica perturbaciones de fase aprendidas desde una base de Fourier compacta manteniendo rotaciones unitarias en Q y K, y limita la energia de V con una compuerta acotada en [0,5, 2,0]. El presupuesto de parametros se reparte en 24,6M para el embedding atado, 28,9M para los bloques MoA, 4,2M para la HyperFFN compartida, 10,8M para la cabeza LM y 0,6M para RoPE y normalizaciones.

El entrenamiento documentado es de ajuste supervisado (tags `trl` y `sft`) sobre tres datasets: `nohurry/Opus-4.6-Reasoning-3000x-filtered` (razonamiento multi-paso), `openbmb/UltraData-Math` (resolucion de problemas matematicos) y `yahma/alpaca-cleaned` (seguimiento de instrucciones general). No se indican el numero de tokens, la composicion exacta del dataset, la duracion del entrenamiento ni si hubo fases de RLHF o DPO. Tampoco se detalla el proceso de construccion del tokenizador de 48.000 tokens.

## Capacidades

- Generacion de texto autoregresiva en ingles con un tokenizador propio de 48.000 entradas.
- Razonamiento multi-paso y resolucion de problemas matematicos como dominios objetivo del ajuste SFT.
- Seguimiento de instrucciones generales, segun el dataset alpaca-cleaned.
- Formato de chat estructurado mediante tokens especiales: `<|system|>`, `<|user|>`, `<|assistant|>`, `<|think|>`, `<|reasoning|>`, `<|bos|>`, `<|eos|>` y `<|pad|>`, lo que permite marcar fases de razonamiento interno con las etiquetas think.
- Enrutamiento disperso por token en atencion y FFN, con poda por bola adaptativa en la atencion metrica.
- No se documentan capacidades de vision, audio, tool calling, function calling ni uso como agente autonomo.

## Casos de uso

- Prototipado e investigacion de atencion metrica: el modelo sirve como implementacion de referencia de MoA para experimentar con distancias de Mahalanobis, regularizacion de la desigualdad triangular y poda por bola en un entorno de 70M parametros que cabe en una sola GPU.
- Generacion de texto en ingles en entornos con recursos limitados: con 70M parametros y 0,3 GB de pesos, puede ejecutarse en CPU o en GPU consumer para tareas de autocompletado o generacion de parrafos cortos.
- Fine-tuning academico sobre dominios especificos: su tamano permite ciclos rapidos de SFT (la model card documenta entrenamiento con TRL) para estudiar como la geometria metrica afecta a la transferencia en tareas de matematicas o razonamiento.
- Experimentos de formato de chat y cadenas de razonamiento: los tokens `<|think|>` y `<|reasoning|>` permiten entrenar y evaluar modelos que separan razonamiento interno de respuesta final en un modelo pequeno.
- Ablaciones de BlackHoleRoPE y codificacion posicional: al ser un modelo pequeno con componentes diferenciados (perturbaciones de fase aprendidas, compuerta de energia en V), es adecuado para estudios controlados de extrapolacion posicional.
- Educacion y demostraciones tecnicas: el modelo puede usarse para ilustrar en clase o en articulos como se implementa una atencion alternativa al producto escalar y como se integra un router top-2 por token.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye una comparativa cualitativa frente a transformers estandar (criterio de atencion, garantia geometrica, codificacion posicional, dispersidad, combinacion de cabezas, FFN y cabeza LM), pero sin cifras de MMLU, HumanEval, GSM8K ni evaluaciones de perplejidad.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,3 GB en fp32 segun el tamano del repo; en fp16/bf16 alrededor de 0,15 GB de pesos, mas memoria para activaciones y cache KV (no documentada por la ausencia de longitud de contexto).
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4070, RTX 4090) es sobrada para inferencia; tambien puede ejecutarse en CPU. No se requieren A100 ni H100.
- Cabe en GPU consumer: si, con amplio margen.
- Opciones de despliegue: la model card muestra carga con `transformers` (`AutoTokenizer` y una clase `MoAMetricLM` del modulo `MoA`, no incluida en el repo estandar de transformers). No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI; la arquitectura personalizada (atencion metrica, router, BlackHoleRoPE) hace improbable el soporte directo en motores genericos sin portar el codigo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Atencion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DiscoverLM-70M-Base (este) | 70,6M | no disponible | Metrica (Mahalanobis) con router top-2, 4 bloques | cc | Hugging Face, transformers con modulo `MoA` propio |
| GPT-2 small | 124M | 1.024 tokens | Producto escalar, 12 bloques | MIT | transformers, llama.cpp, vLLM |
| GPT-Neo 125M | 125M | 2.048 tokens | Producto escalar, 12 bloques | MIT | transformers, llama.cpp |
| Pythia-70M | 70M | 2.048 tokens | Producto escalar, 6 bloques | Apache 2.0 | transformers, llama.cpp, vLLM |

La comparativa se basa en datos publicos de los modelos alternativos; para DiscoverLM-70M-Base no hay datos de contexto ni de rendimiento que permitan una comparacion cuantitativa. Frente a Pythia-70M, de tamano equivalente, la diferencia principal es la arquitectura experimental y la ausencia de soporte en motores de inferencia establecidos. Los modelos comparables no incluyen benchmarks de este modelo en la informacion disponible.

## Limitaciones y advertencias

- Solo soporta ingles; no hay evidencia de capacidades multilingues.
- La longitud de contexto no esta documentada, lo que impide planificar aplicaciones que dependan de ventanas largas.
- Riesgo de alucinacion y de errores factuales propio de un modelo de 70M entrenado con SFT sobre datasets de instrucciones y matematicas; no se han publicado evaluaciones de fidelidad.
- Sesgos conocidos: no disponibles. Los datasets de origen (alpaca-cleaned, UltraData-Math, Opus-4.6-Reasoning) no se han analizado en la model card.
- La licencia es "cc" sin version especificada; conviene verificar las condiciones exactas antes de uso comercial.
- El codigo de inferencia requiere un modulo `MoA` (`MoAMetricLM`, `MoAMetricConfig`) que no forma parte de transformers; no se indica donde se distribuye, lo que puede dificultar la reproducibilidad.
- El identificador del repo (`reaperdoesntknow/Discovery`) no coincide con el nombre usado en los ejemplos de la model card (`reaperdoesntknow/DiscoverLM-70M`), lo que puede provocar errores al cargar el modelo.
- La model card esta incompleta: el bloque de ejemplo de chat queda cortado y no hay datos de entrenamiento (tokens, hiperparametros, hardware).
- No se documenta soporte de tool calling ni de agentes; no debe asumirse.
- El uso de etiquetas think en las salidas requiere que el consumidor las procese o las elimine; no se describe un modo de control explicito.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/reaperdoesntknow/Discovery
- Dataset de razonamiento: https://huggingface.co/datasets/nohurry/Opus-4.6-Reasoning-3000x-filtered
- Dataset de matematicas: https://huggingface.co/datasets/openbmb/UltraData-Math
- Dataset de instrucciones: https://huggingface.co/datasets/yahma/alpaca-cleaned
- Paper, blog, repositorio de codigo y demo: no disponibles en la informacion proporcionada.
