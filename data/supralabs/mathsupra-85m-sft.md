# SupraLabs/MathSupra-85M-SFT

## Resumen

MathSupra-85M-SFT es un modelo de lenguaje de 85 millones de parametros desarrollado por SupraLabs, especializado en razonamiento aritmetico y matematico. Se construye mediante ajuste fino supervisado (SFT) sobre el modelo base Supra2.6-Pro-Base, un modelo de investigacion de la propia compania que sirve como avance de su futura generacion Supra3. El modelo se entrena con 1.350 millones de tokens procedentes del dataset OpenMathInstruct-2 de NVIDIA.

La propuesta de valor es el despliegue local y en el borde (edge) de aplicaciones de calculo aritmetico en lenguaje natural, como interfaces conversacionales para calculadoras, hojas de calculo o aplicaciones de notas. Con solo 85 millones de parametros y un repositorio de 0,2 GB, el modelo cabe en practicamente cualquier GPU de consumo y puede ejecutarse en dispositivos con recursos limitados.

Es relevante ahora porque representa un ejemplo de modelo pequeno y especializado que compite en tareas aritmeticas concretas con modelos generalistas mas grandes, aunque con limitaciones claras de rango numerico y sin fases posteriores de alineacion (no ha pasado por DPO ni RL). El modelo es de tipo conversacional y de generacion de texto, con etiquetas think para razonamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo de lenguaje basado en transformer segun metadatos de pipeline text-generation; arquitectura concreta no especificada) |
| Parametros totales | 85.135.291 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 e INT8 (benchmarks publicados en ambas precisiones) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 (con requisito de seccion de creditos) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo (tipo de transformer, atencion, capas, dimensiones ocultas). Los metadatos indican que es un modelo de generacion de texto conversacional con codigo personalizado (custom_code) y que deriva del modelo base Supra2.6-Pro-Base de SupraLabs, presentado como un avance de investigacion hacia Supra3.

El entrenamiento corresponde a una fase de ajuste fino supervisado (SFT) sobre 1.350 millones de tokens del dataset OpenMathInstruct-2 de NVIDIA, orientado a instrucciones matematicas. El autor indica explicitamente que estos pesos no han pasado por DPO ni por ninguna forma de aprendizaje por refuerzo (RL); el modelo esta pensado para una fase posterior de MOPD (mezcla o destilacion de politicas, segun la terminologia del autor) con el modelo general Supra2.6 Pro. La model card menciona etiquetas think para el razonamiento, pero no se detalla el mecanismo de decodificacion especulativa ni otras innovaciones tecnicas.

## Capacidades

- Generacion de texto y razonamiento aritmetico en lenguaje natural (sumas, restas, multiplicaciones y divisiones simples).
- Razonamiento matematico basico orientado a calculo, con etiquetas think para trazas de razonamiento.
- Modelo conversacional (pipeline text-generation, tag conversational).
- Capacidad de calculo aritmetico en el borde (edge) por su tamano reducido.
- Soporte multilingue limitado al ingles.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso complejo.
- No se documenta capacidad de vision, audio ni otras modalidades.

## Casos de uso

- Interfaz en lenguaje natural para calculadoras: el modelo permite al usuario expresar operaciones aritmeticas en texto ("cuanto es 347 mas 892") y obtener el resultado, adecuado por su entrenamiento especifico en OpenMathInstruct-2 y su bajo coste de inferencia.
- Asistente de hojas de calculo: integrado como capa de interpretacion de formulas o consultas aritmeticas en aplicaciones de productividad, aprovechando que el modelo cabe en dispositivos locales.
- Aplicaciones de notas con calculo integrado: el modelo puede resolver operaciones simples dentro de un editor de notas sin depender de la nube, gracias a su tamano de 85M parametros.
- Despliegue en el borde (edge): ejecucion en dispositivos con recursos limitados (moviles, Raspberry Pi, mini-PC) para tareas de calculo offline, donde modelos de 0,5B o mayores no caben con holgura.
- Prototipado de pipelines de razonamiento matematico: util como punto de partida para experimentos de investigacion en modelos pequenos de razonamiento, dado que es un checkpoint SFT pensado para fases posteriores de MOPD.
- Educacion y tutoria aritmetica basica: generacion de explicaciones paso a paso para operaciones sencillas en ingles, con la cautela de que el modelo no ha pasado por RL y puede producir respuestas incorrectas.
- Evaluacion comparativa de modelos pequenos: sirve como referencia para medir el rendimiento aritmetico de modelos de menos de 100M parametros frente a alternativas de 139M a 0,5B.

## Benchmarks y rendimiento

Resultados publicados por el autor en cuantizacion de 8 bits frente a modelos comparables:

| Benchmark | Supra Math 85M | BananaMind 139M* | GPT-X3 150M* | LFM2.5 230M | Qwen2.5 0.5B |
|---|---:|---:|---:|---:|---:|
| ArithMark 1 | 45% | 42% | 50% | 30% | 57% |
| ArithMark 2 | 65% | 33% | 70% | 31% | 66% |
| ArithMark 3 | 38% | 40% | 55% | 43% | 60% |
| GPT-3 / EleutherAI | 3% | 1% | 0,5% | 1% | 5,5% |
| BIG-Bench | 36% | 37% | 29,5% | 22,5% | 70,5% |
| GSM8K | 29,17% | 2,08% | 0%* | 37,5% | 60,42% |
| MathBench | 29,17% | 8,33% | 0%* | 41,67% | 37,5% |
| DeepMind | 7,41% | 0% | 0%* | 7,41% | 29,63% |
| **Media** | **31,59%** | **20,43%** | **25,63%*** | **26,76%** | **48,32%** |

*Valores normalizados. El autor senala que estos modelos mostraron patrones repetitivos de generacion (bucles de repeticion).

Comparativa de precision nativa (BF16 frente a INT8) del propio modelo:

| Benchmark | BF16 | INT8 |
|---|---:|---:|
| ArithMark 1 | 44% | 45% |
| ArithMark 2 | 65% | 65% |
| ArithMark 3 | 38% | 38% |
| GPT-3 / EleutherAI | 2,5% | 3% |
| BIG-Bench Arithmetic | 36,5% | 36% |
| GSM8K | 25% | 29,17% |
| MathBench Arithmetic | 37,5% | 29,17% |
| DeepMind Mathematics | 7,41% | 7,41% |
| **Media** | **31,99%** | **31,59%** |

Los datos muestran que el modelo supera a alternativas de 139M y 150M en media, pero queda por detras de Qwen2.5 0.5B (48,32% frente a 31,59%). La cuantizacion INT8 apenas degrada el rendimiento medio (31,59% frente a 31,99% en BF16).

## Requisitos de hardware

- VRAM estimada para inferencia: en BF16, aproximadamente 170 MB solo para pesos (85M x 2 bytes), mas overhead de activaciones y contexto; en INT8, aproximadamente 85 MB de pesos. En la practica, el modelo cabe en menos de 1 GB de VRAM.
- GPU recomendadas: cualquier GPU moderna con al menos 1-2 GB de VRAM; funciona en GPU de consumo como RTX 3060, RTX 4060, RTX 4090, y tambien en iGPU y CPU.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU de consumo actual y en muchos dispositivos embebidos.
- Opciones de despliegue: el modelo usa safetensors con codigo personalizado (custom_code), por lo que requiere cargar el codigo del repositorio; no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI. El despliegue recomendado por el autor es local.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Media benchmarks (8-bit) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MathSupra-85M-SFT | 85M | No disponible | 31,59% | Apache 2.0 | Hugging Face (SupraLabs) |
| BananaMind 139M | 139M | No disponible | 20,43% | No disponible | No disponible |
| GPT-X3 150M | 150M | No disponible | 25,63%* | No disponible | No disponible |
| LFM2.5 230M | 230M | No disponible | 26,76% | No disponible | No disponible |
| Qwen2.5 0.5B | 0,5B | No disponible en esta ficha | 48,32% | No disponible en esta ficha | Hugging Face |

MathSupra-85M-SFT es el modelo mas pequeno de la comparativa y obtiene la segunda mejor media, por delante de modelos de 139M, 150M y 230M, pero por detras de Qwen2.5 0.5B. Su ventaja principal es el tamano reducido para despliegue en el borde.

## Limitaciones y advertencias

- Solo SFT: los pesos no han pasado por DPO ni por RL, por lo que el autor advierte de comportamientos inesperados y respuestas incorrectas.
- Rango numerico limitado: el autor recomienda restringir las operaciones a sumas con resultado inferior a 2000, restas entre dos enteros positivos, multiplicaciones de hasta aproximadamente 16x16 y divisiones simples; con enteros mayores la precision cae.
- Riesgo de alucinacion: al ser un checkpoint SFT sin alineacion, puede generar respuestas plausibles pero incorrectas, especialmente fuera del rango recomendado.
- Idioma: solo ingles; no se garantiza un rendimiento adecuado en castellano u otros idiomas.
- Contexto: no se especifica la longitud de contexto soportada, lo que dificulta planificar conversaciones largas.
- Licencia: Apache 2.0, pero el autor exige anadir una seccion de creditos en el README del proyecto que use el modelo, indicando que es de SupraLabs y enlazando al repositorio.
- Codigo personalizado: el repositorio incluye custom_code, lo que puede complicar la integracion con frameworks de inferencia estandar.
- Madurez: es el primer modelo matematico de SupraLabs y el autor pide abrir discusiones ante comportamientos inesperados; los benchmarks son propios (ArithMark) y no verificados de forma independiente.
- Advertencia de la model card: los resultados de los benchmarks comparativos de GPT-X3 150M estan marcados como normalizados y con bucles de repeticion, lo que limita la comparabilidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/SupraLabs/MathSupra-85M-SFT
- Modelo base: https://huggingface.co/SupraLabs/Supra2.6-Pro-Base
- Dataset de entrenamiento: https://huggingface.co/datasets/nvidia/OpenMathInstruct-2
- Paper de OpenMathInstruct-2: https://arxiv.org/abs/2410.01560
