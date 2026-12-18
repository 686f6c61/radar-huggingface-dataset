# Walkowicz/kairos-phronesis-2.0-mini-mlx

## Resumen

Kairos Phronesis 2.0 Mini es un ajuste fino (finetune) del modelo LiquidAI/d1-2B de 1,92 mil millones de parametros, orientado a la toma de decisiones ("decision model") con un enfoque que el autor denomina "system-one". Lo distribuye el usuario Walkowicz bajo licencia Apache 2.0 y en formato nativo MLX, pensado especificamente para Apple Silicon. El modelo es multimodal (image-text-to-text), bilingue ingles-portugues de Brasil y emplea un esquema de entrenamiento que combina SFT sobre logits de ranura (slot_logits), GRPO con RLVR y calibracion.

El modelo se presenta como una variante optimizada para tareas de decision con capacidad de abstencion activa (active-abstention) y calibracion de confianza. Su contexto declarado es de 128K tokens y se exporta en tres variantes de cuantizacion (bf16, 8 bits y 5 bits) con cuantizacion afin de grupo 64 (g=64), incluyendo 308 tensores nativos de vision y proyector integrados en linea, de modo que no requiere un archivo mmproj separado en MLX.

La relevancia de esta ficha es limitada: el repositorio registra 0 descargas y 0 "likes" en el momento de la consulta, y la model card esta mayoritariamente en formato HTML embebido, con datos de benchmarks referidos a pruebas internas del autor (Decision Index, Hanno DecisionBench, Gauntlet 2.0) en lugar de benchmarks estandar de la comunidad. Se trata, por tanto, de una publicacion reciente y poco validada externamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base LiquidAI/d1-2B; la model card no detalla la arquitectura interna) |
| Parametros totales | 1,92B |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 128K tokens |
| Tipos de cuantizacion | bf16, 8 bits, 5 bits (cuantizacion afin MLX, grupo g=64) |
| Idiomas soportados | Ingles (en) y portugues de Brasil (pt-BR); reparto declarado 50,0 % EN / 50,0 % PT-BR "zero-leakage" |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato nativo MLX; libreria mlx) |
| Tamano del repositorio | 7,2 GB |
| Modalidad | Multimodal image-text-to-text (308 tensores de vision/proyector integrados) |
| Modelo base | LiquidAI/d1-2B |

## Arquitectura y entrenamiento

La model card no describe en detalle la arquitectura interna del modelo base LiquidAI/d1-2B; la informacion disponible indica unicamente que se trata de un ajuste fino del modelo d1-2B de LiquidAI con 1,92B de parametros y una ventana de contexto de 128K tokens. El pipeline declarado es image-text-to-text, con 308 tensores nativos de vision y proyector integrados en linea (sin archivo mmproj separado en la distribucion MLX).

El entrenamiento del ajuste se describe como una combinacion de tres componentes: SFT sobre logits de ranura (slot_logits SFT), GRPO con RLVR (Group Relative Policy Optimization con Reinforcement Learning from Verifiable Rewards) y un proceso de calibracion. La model card menciona tambien "active-abstention" y "calibration" como capacidades entrenadas, asi como un reparto bilingue declarado de 50,0 % ingles y 50,0 % portugues de Brasil con "zero-leakage". No se proporcionan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni detalles sobre el proceso de RLVR mas alla de las etiquetas mencionadas.

## Capacidades

- Generacion de texto y razonamiento orientado a la toma de decisiones ("decision model", enfoque "system-one").
- Capacidad multimodal de imagen a texto (pipeline image-text-to-text), con tensores de vision y proyector integrados.
- Abstencion activa (active-abstention): el modelo puede declinar responder cuando no tiene informacion suficiente, segun la model card.
- Calibracion de confianza, entrenada explicitamente segun la model card.
- Bilinguismo ingles / portugues de Brasil con reparto declarado 50,0 % / 50,0 %.
- Soporte de cuantizacion en bf16, 8 bits y 5 bits para despliegue en Apple Silicon via MLX.
- No se menciona en la informacion disponible soporte de tool calling, function calling, agentes multi-paso, modo de razonamiento explicito (thinking mode) ni capacidades de audio.

## Casos de uso

- Toma de decisiones con abstencion en entornos de bajo riesgo: el modelo puede emplearse en flujos donde, ante entradas ambiguas o fuera de dominio, debe abstenerse en lugar de responder; la model card declara capacidad de "active-abstention" y calibracion, lo que encaja con triaje de solicitudes.
- Clasificacion y enrutamiento de solicitudes en portugues de Brasil: al estar entrenado con un reparto bilingue declarado 50,0 % EN / 50,0 % PT-BR, es adecuado para sistemas de atencion al cliente o enrutamiento en mercados lusofonos.
- Analisis de imagenes con descripcion textual en local: el pipeline image-text-to-text con tensores de vision integrados permite procesar imagenes en un Mac con Apple Silicon sin dependencias de servidor externo.
- Despliegue en portatiles Apple Silicon: las variantes 5 bits y 8 bits en formato MLX estan pensadas para ejecucion local en chips de la serie M, util para prototipado y demos sin GPU dedicada.
- Evaluacion de decisiones bajo incertidumbre: el enfoque "system-one" y las metricas internas de Decision Index y Hanno DecisionBench sugieren uso en tareas de decision rapida con puntuacion de confianza, aunque la validacion externa es escasa.
- Experimentacion en investigacion sobre calibracion y abstencion: el modelo documenta un pipeline de SFT + GRPO RLVR + calibracion que puede servir como referencia reproducible para estudios de calibracion en modelos pequenos.

## Benchmarks y rendimiento

Los unicos datos disponibles son metricas internas del autor recogidas en la model card; no se han publicado resultados en benchmarks estandar de la comunidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

| Metrica | Resultado | Referencia / nota |
|---|---|---|
| 14-Task DI Public Probe | 71,41 | Base: 71,73 |
| 5-Task DI | 61,68 | — |
| Unseen DI | 59,31 | — |
| Hanno DecisionBench | 76,92 % (23.900) | — |
| 43-Task Macro | 70,16 % | Frozen: 68,91 % |
| Gauntlet 2.0 (80 casos) | 97,50 % | Base: 75,00 % |
| Gauntlet 2.0 Twins | 7/7 | — |
| Gauntlet 2.0 Abstain | 14/14 | — |
| Paridad MLX (g=64) | 0,0000 / 0,0000 | Cosine de dequantizacion 8-bit y 5-bit |

Advertencia: estas metricas proceden de pruebas definidas por el propio autor y no han sido verificadas de forma independiente en la informacion disponible. No se han publicado resultados de benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa 7,2 GB e incluye las tres variantes (bf16, 8 bits y 5 bits). Como referencia orientativa para un modelo de 1,92B, la variante bf16 rondaria los 3,8 GB de pesos y las cuantizadas 8/5 bits serian sustancialmente menores, pero no se confirman cifras exactas en la informacion disponible.
- GPU recomendadas: el modelo esta distribuido en formato MLX, por lo que el objetivo declarado es Apple Silicon (chips de la serie M). No se mencionan GPU NVIDIA en esta distribucion; la model card enlaza una edicion GGUF/CUDA separada en Walkowicz/kairos-phronesis-2.0-mini.
- Cabe en GPU de consumo: si, en equipos Apple Silicon con memoria unificada suficiente; no se confirman requisitos minimos concretos en la informacion disponible.
- Opciones de despliegue: libreria MLX (formato nativo); para CUDA/GGUF se remite al repositorio hermano Walkowicz/kairos-phronesis-2.0-mini. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible para esta variante MLX.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos comparativos verificados en la informacion proporcionada. La unica referencia directa es el modelo base del que deriva.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Kairos Phronesis 2.0 Mini (MLX) | 1,92B | 128K | Apache 2.0 | safetensors (MLX) | Finetune con SFT + GRPO RLVR + calibracion; multimodal |
| LiquidAI/d1-2B (base) | 1,92B (segun model card) | No disponible | No disponible | No disponible | Modelo base del finetune |
| Walkowicz/kairos-phronesis-2.0-mini | No disponible | No disponible | Apache 2.0 (segun enlace) | GGUF / CUDA | Edicion hermano para CUDA/GGUF |

No se han identificado en la informacion disponible otros modelos comparables de la misma categoria con datos verificables.

## Limitaciones y advertencias

- Validacion externa practicamente inexistente: 0 descargas y 0 "likes" en el momento de la consulta; los benchmarks son internos del autor y no han sido replicados de forma independiente.
- Riesgo de alucinacion: no se documentan evaluaciones de alucinacion en la informacion disponible; el enfoque de abstencion activa mitiga parcialmente este riesgo, pero no se aportan tasas de error.
- Sesgos conocidos: no disponibles.
- Limitaciones de idioma: solo se declaran ingles y portugues de Brasil; no hay datos sobre rendimiento en castellano u otros idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base LiquidAI/d1-2B, cuya licencia no se detalla en la informacion disponible.
- Caveat de despliegue: esta distribucion es nativa MLX (Apple Silicon); para CUDA o GGUF debe acudirse al repositorio hermano.
- La model card esta mayoritariamente en HTML embebido, lo que dificulta la extraccion automatica de detalles tecnicos; parte de la informacion (arquitectura interna, datos de entrenamiento, requisitos exactos de memoria) no esta disponible.

## Enlaces

- Repositorio Hugging Face (MLX): https://huggingface.co/Walkowicz/kairos-phronesis-2.0-mini-mlx
- Repositorio hermano GGUF / CUDA: https://huggingface.co/Walkowicz/kairos-phronesis-2.0-mini
- Auditoria de benchmarks (BENCHMARK.md): https://huggingface.co/Walkowicz/kairos-phronesis-2.0-mini-mlx/blob/main/BENCHMARK.md
- Modelo base: https://huggingface.co/LiquidAI/d1-2B
