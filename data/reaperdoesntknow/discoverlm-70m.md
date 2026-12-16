# reaperdoesntknow/DiscoverLM-70M

## Resumen

DiscoverLM-70M es un modelo de lenguaje causal de 69,1 millones de parametros desarrollado por el usuario reaperdoesntknow y publicado en Hugging Face. Su propuesta principal es sustituir la atencion estandar por producto escalar (Q·Kᵀ) por una atencion basada en distancia de Mahalanobis negativa al cuadrado, con una penalizacion que fuerza el cumplimiento de la desigualdad triangular durante el entrenamiento. El modelo se presenta como una implementacion de referencia de la arquitectura Mixture-of-Attentions (MoA), con enrutado top-2 entre cuatro caminos de atencion por token.

El modelo tiene 69,1 M de parametros totales, un vocabulario de 48.000 tokens con tokenizador propio y una longitud de contexto de 1.024 tokens. Se ha entrenado con SFT (TRL) sobre tres conjuntos de datos: Opus-4.6-Reasoning-3000x-filtered, UltraData-Math y alpaca-cleaned, con un total de 262.144 tokens vistos en 512 pasos. Esta orientado exclusivamente al ingles y se distribuye bajo licencia CC.

Su relevancia es principalmente experimental: no compite en capacidad con modelos de su misma escala entrenados de forma convencional, sino que sirve para validar si una atencion con garantias geometricas explicitas (desigualdad triangular regularizada) puede aprender enrutados estables y reducir la varianza de la perdida. La varianza de la perdida se reduce a la mitad a lo largo del entrenamiento (sigma de 0,291 a 0,142).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Attentions (MoA): 4 bloques MoA con 4 caminos de atencion enrutados top-2, HyperFFN de 3 ramas, BlackHoleRoPE y cabeza LM con mezcla MoA propia |
| Parametros totales | 69.130.608 (69,1 M) |
| Parametros activos | No es MoE; el enrutado top-2 opera sobre caminos de atencion y ramas de FFN, no sobre expertos con parametros separados |
| Longitud de contexto | 1.024 tokens (longitud maxima de secuencia en entrenamiento) |
| Tipos de cuantizacion | No disponible (el autor no publica variantes cuantizadas; los pesos se distribuyen en safetensors) |
| Idiomas soportados | Ingles (en) |
| Licencia | CC |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

La arquitectura se organiza en cuatro bloques MoA. Cada bloque combina cuatro caminos paralelos: convolucion local depthwise, atencion metrica global multi-cabeza (64 cabezas), mezcla de canales con compuertas y atencion metrica multi-query (64 consultas). Un router aprendido selecciona los dos caminos principales por posicion de token y unas compuertas de caracteristicas escalan la salida de cada camino antes de la mezcla, seguida de conexion residual y DropPath. La atencion metrica calcula pesos a partir de la distancia de Mahalanobis negativa al cuadrado con una metrica diagonal aprendida por cabeza (espacio de cabeza de 8 dimensiones), con origen de bola aprendible y radio adaptativo para poda dispersa; los pares fuera de la bola se enmascaran antes del softmax. La desigualdad triangular se impone mediante un regularizador sobre ternas aleatorias muestreadas durante el entrenamiento (lambda = 0,01, 64 muestras por lote).

El bloque de alimentacion hacia delante, HyperFFN, tiene tres ramas: MLP de canales SwiGLU, convolucion causal depthwise separable y cuello de botella de bajo rango con compuertas, tambien enrutadas top-2 por token. La codificacion posicional BlackHoleRoPE aplica perturbaciones de fase aprendidas desde una base de Fourier compacta, manteniendo rotaciones unitarias en Q y K y una compuerta de energia acotada en [0,5; 2,0] sobre las amplitudes de V. La cabeza LM ejecuta su propia mezcla MoA (32 cabezas, head_dim = 16) antes de proyectar a logits con una transformacion SwiGLU y pesos atados al embedding de entrada. El reparto de parametros es: embedding (24,6 M, 35,5 %), bloques MoA (28,9 M, 41,8 %), HyperFFN (4,2 M, 6,1 %), cabeza LM MoA (10,8 M, 15,6 %) y RoPE y normalizaciones (0,6 M, 0,9 %).

El entrenamiento se realizo con SFT mediante TRL, optimizador AdamW, tasa de aprendizaje de 3e-4 con decaimiento coseno hasta 0, tamano de lote 4, longitud maxima de 1.024 tokens, 512 pasos, 8 epocas y 262.144 tokens vistos, en precision fp32 sobre una NVIDIA H100 (Colab). Los datos provienen de Opus-4.6-Reasoning-3000x-filtered (razonamiento multi-paso), UltraData-Math (problemas matematicos) y alpaca-cleaned (seguimiento de instrucciones general). No se menciona RLHF ni DPO.

## Capacidades

- Generacion de texto causal en ingles con vocabulario de 48.000 tokens.
- Razonamiento multi-paso basico, condicionado por el conjunto Opus-4.6-Reasoning-3000x-filtered.
- Resolucion de problemas matematicos elementales, condicionada por UltraData-Math.
- Seguimiento de instrucciones generales, condicionada por alpaca-cleaned.
- Atencion dispersa mediante poda por bola y enrutado top-2 de caminos, con coste computacional reducido frente a atencion densa completa.
- Capacidades de tool calling y function calling: no disponibles.
- Soporte de agentes y razonamiento multi-paso autonomo: no disponible como caracteristica declarada.
- Capacidades multilingues: solo ingles.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Investigacion sobre atencion geometrica: el modelo sirve como banco de pruebas para validar si la regularizacion de la desigualdad triangular produce enrutados estables. Su tamano de 69 M permite iterar rapido en una sola GPU y comparar curvas de perdida y varianza frente a un transformer estandar equivalente.
- Experimentos academicos de interpretabilidad: las 64 cabezas con espacio de 8 dimensiones y origen de bola aprendible permiten analizar como se distribuyen las distancias entre tokens y que pares quedan fuera de la bola, algo dificil de estudiar en modelos de miles de millones de parametros.
- Prototipado de enrutado top-2 en FFN y atencion: HyperFFN y la mezcla MoA permiten estudiar el comportamiento de routers dispersos y compuertas de caracteristicas en un modelo pequeno, antes de escalar la idea a arquitecturas mayores.
- Generacion de texto en ingles para tareas muy acotadas y de baja exigencia: con 262.144 tokens de entrenamiento y 80,8 % de precision de token, puede usarse en demos de generacion condicionada por instrucciones simples, siempre con expectativas limitadas.
- Educacion y divulgacion tecnica: el modelo y su model card documentan de forma explicita una alternativa a la atencion por producto escalar, por lo que es util como ejemplo didactico de arquitecturas experimentales.
- Evaluacion de despliegue en entornos con recursos muy limitados: al tener 69,1 M de parametros y pesos en safetensors, cabe en CPU y en GPU de gama baja para pruebas de integracion con transformers y endpoints compatibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor solo reporta metricas de entrenamiento:

| Epoca | Perdida media | Perdida minima | Desviacion tipica | Precision de token |
|---|---|---|---|---|
| 1 | 2,887 | 2,285 | 0,291 | 59,2 % |
| 2 | 2,324 | 1,651 | 0,259 | 63,4 % |
| 3 | 1,931 | 1,232 | 0,211 | 68,4 % |
| 4 | 1,616 | 1,012 | 0,201 | 74,4 % |
| 5 | 1,432 | 0,954 | 0,169 | 77,0 % |
| 6 | 1,211 | 0,677 | 0,180 | 79,0 % |
| 7 | 1,075 | 0,599 | 0,151 | 80,1 % |
| 8 | 1,014 | 0,718 | 0,142 | 80,8 % |

Mejor paso individual: paso 393, con perdida 0,599 y precision de token 88,4 %. La desviacion tipica de la perdida se reduce de 0,291 a 0,142 a lo largo del entrenamiento.

## Requisitos de hardware

- VRAM estimada para inferencia: en fp32, aproximadamente 0,28 GB solo para pesos (69,1 M x 4 bytes), mas activaciones y cache KV; en fp16/bf16, unos 0,14 GB de pesos. El repositorio ocupa 0,6 GB, lo que sugiere pesos en fp32 junto con otros artefactos.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente; el autor entreno en una NVIDIA H100, pero por tamano el modelo cabe holgadamente en RTX 3060, RTX 4090, A100 o H100.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna e incluso en CPU.
- Opciones de despliegue: transformers (libreria declarada), endpoints compatibles segun los tags del Hub; no se declara soporte de vLLM, llama.cpp, Ollama ni TGI, y no hay variantes GGUF publicadas.
- Latencia y throughput estimados: no disponibles. Con 1.024 tokens de contexto y 69,1 M de parametros, el coste por token es bajo, pero el autor no publica mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DiscoverLM-70M | 69,1 M | 1.024 | MoA con atencion metrica y HyperFFN | CC | Hugging Face (reaperdoesntknow/DiscoverLM-70M) |
| GPT-2 small | 124 M | 1.024 | Transformer decoder clasico | MIT | Hugging Face (openai-community/gpt2) |
| SmolLM2-135M | 135 M | 2.048 | Transformer decoder | Apache 2.0 | Hugging Face (HuggingFaceTB/SmolLM2-135M) |
| Qwen2.5-0.5B | 494 M | 32.768 | Transformer decoder con GQA | Apache 2.0 | Hugging Face (Qwen/Qwen2.5-0.5B) |

No hay datos de benchmarks publicados para DiscoverLM-70M que permitan comparar rendimiento numericamente con estos modelos. La comparativa se limita a parametros, contexto, licencia y disponibilidad.

## Limitaciones y advertencias

- Entrenamiento muy corto: 262.144 tokens vistos y 512 pasos con lote 4. La calidad resultante sera muy inferior a la de modelos del mismo tamano entrenados con miles de millones de tokens.
- Precision de token del 80,8 % al final del entrenamiento, insuficiente para la mayoria de aplicaciones en produccion.
- Contexto limitado a 1.024 tokens, lo que restringe conversaciones multi-turno y documentos largos.
- Solo ingles; no hay soporte multilingue declarado.
- Riesgo alto de alucinacion y de incoherencia en tareas fuera del dominio de los datos de SFT (razonamiento, matematicas basicas e instrucciones generales).
- Licencia CC: no se especifica la variante exacta (CC BY, CC BY-NC, etc.) en la informacion disponible, por lo que debe verificarse antes de cualquier uso comercial.
- Arquitectura experimental: la atencion metrica con regularizacion de la desigualdad triangular no cuenta con validacion externa ni con comparativas publicadas frente a transformers estandar.
- El tokenizador es propio (48.000 tokens) y no se documenta su compatibilidad con herramientas del ecosistema, lo que puede complicar la integracion en pipelines existentes.
- El modelo se publica con fines de investigacion; no hay garantias de estabilidad, soporte ni mantenimiento por parte del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/DiscoverLM-70M
- Dataset Opus-4.6-Reasoning-3000x-filtered: https://huggingface.co/datasets/nohurry/Opus-4.6-Reasoning-3000x-filtered
- Dataset UltraData-Math: https://huggingface.co/datasets/openbmb/UltraData-Math
- Dataset alpaca-cleaned: https://huggingface.co/datasets/yahma/alpaca-cleaned
