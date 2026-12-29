# OhRats/Qwen3.5-9B-Water

## Resumen

OhRats/Qwen3.5-9B-Water es un conjunto de cuantizaciones del modelo Qwen/Qwen3.5-9B, un modelo de lenguaje de 9.000 millones de parametros desarrollado por Qwen (Alibaba). El autor, OhRats, publica el modelo como una coleccion de "packs" cuantizados mediante su herramienta propia Water: cinco variantes identificadas por su tamano en memoria (3.0b, 4.0b, 5.0b, 6.0b y 8.0b), desde 4,92 GiB hasta 9,65 GiB en disco. Todos los packs usan realimentacion de error a partir de las activaciones del propio modelo y empaquetan tambien los tokens de embedding y la cabeza de salida.

La relevancia del proyecto es practica: ofrece un compromiso graduado entre memoria ocupada y fidelidad de prediccion frente al modelo original, medido con dos metricas publicadas (Top-1 y KL divergence sobre 2.046 tokens de WikiText-2). La licencia del pack y los idiomas soportados no estan declarados en la informacion disponible.

Se trata de un repositorio de cuantizacion experimental, con 0 descargas y 0 likes en el momento de la consulta, publicado el 21 de diciembre de 2026 y actualizado el 27 del mismo mes. El repositorio ocupa 74,6 GB, consistente con contener las cinco variantes completas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (derivada de Qwen/Qwen3.5-9B) |
| Parametros totales | 9.000 millones (modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Water: variantes 3.0b, 4.0b, 5.0b, 6.0b y 8.0b |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible (packs de la libreria `water`) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura del modelo base mas alla de la referencia a Qwen/Qwen3.5-9B; no hay datos sobre tipo de atencion, composicion del dataset, numero de tokens de entrenamiento ni procesos de ajuste como RLHF o DPO.

Lo que si describe es el proceso de cuantizacion: los packs se generan con la herramienta Water y cada variante aplica realimentacion de error empleando las activaciones reales del modelo, no estimaciones estaticas. Los tokens de embedding y la cabeza de salida se empaquetan junto con el resto de los pesos. La autoevaluacion se realizo sobre 2.046 tokens de WikiText-2, midiendo el acuerdo Top-1 con el modelo original y la divergencia KL entre sus distribuciones. La tabla publicada refleja una progresion monotona: la variante 3.0b alcanza 87,3 % de Top-1 con KL 0,077, mientras la 8.0b llega a 97,9 % con KL 0,002.

## Capacidades

- Generacion de texto autoregresiva y prediccion de siguiente token, como modelo base Qwen3.5-9B.
- Razonamiento, codigo y matematicas: capacidades presumibles del modelo base, no documentadas en la informacion disponible.
- Tool calling y function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Modo *thinking* o vision: no disponible.

## Casos de uso

- Servicio de chat en GPU de consumo: ejecutar el pack 4.0b (5,73 GiB) en una RTX 4090 con la herramienta Water, manteniendo un 92,2 % de Top-1 frente al modelo sin cuantizar.
- Despliegue en GPU de 16 GB con margen para contexto: usar el pack 3.0b (4,92 GiB) y reservar el resto de VRAM para KV cache en cargas de produccion con ventanas largas.
- Evaluacion de calidad de cuantizacion: replicar el protocolo de WikiText-2 (2.046 tokens, Top-1 y KL) para validar si un pack concreto cumple el umbral de fidelidad exigido antes de pasar a produccion.
- Prototipado rapido en un portatil con RTX 4080 o similar: el pack 6.0b (7,34 GiB) ofrece 96,3 % de Top-1 sin ocupar toda la VRAM.
- Inferencia con exigencia de paridad casi exacta: el pack 8.0b (9,65 GiB) minimiza la divergencia (KL 0,002) cuando el coste de memoria no es restrictivo, por ejemplo en estaciones de trabajo con A6000 o H100.
- Fine-tuning ligero sobre el modelo base y distribucion de packs: reutilizar los scripts de Water (`water start`) para estandarizar el empaquetado en un pipeline interno de modelos.
- Benchmarking interno de cuantizadores: comparar Water frente a otras tecnicas mediante las mismas metricas publicadas y un conjunto de validacion propio.

## Benchmarks y rendimiento

Metricas publicadas por el autor sobre 2.046 tokens de WikiText-2:

| Variante | Tamano en disco | Top-1 | KL |
|---|---:|---:|---:|
| 3.0b | 4,92 GiB | 87,3 % | 0,077 |
| 4.0b | 5,73 GiB | 92,2 % | 0,028 |
| 5.0b | 6,53 GiB | 94,5 % | 0,013 |
| 6.0b | 7,34 GiB | 96,3 % | 0,006 |
| 8.0b | 9,65 GiB | 97,9 % | 0,002 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al menos el tamano del pack en GiB, mas KV cache y overhead del runtime; los packs van de 4,92 GiB (3.0b) a 9,65 GiB (8.0b).
- GPUs recomendadas: NVIDIA con al menos 8 GB para el pack 3.0b; los packs 6.0b y 8.0b requieren 12-16 GB o mas segun la longitud de contexto. El autor indica que Water se ejecuta en GPUs NVIDIA.
- Cabe en GPU de consumo: los packs 3.0b, 4.0b y, con margen ajustado, 5.0b en tarjetas de 8-12 GB; 6.0b y 8.0b en tarjetas de 16-24 GB como RTX 4080/4090.
- Opciones de despliegue: Water (instalacion via `curl -fsSL https://water.ohrats.party/install.sh | sh`, con `water update` necesario si se instalo antes del 26 de diciembre de 2026) y `water start qwen3.5-9b:3.0b`. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| OhRats/Qwen3.5-9B-Water | 9B base; packs de 4,92 a 9,65 GiB | no disponible | no disponible | Hugging Face, 0 descargas |
| Qwen/Qwen3.5-9B (modelo base) | 9B | no disponible | no disponible | Hugging Face |
| Otras cuantizaciones de Qwen3.5-9B | 9B | no disponible | no disponible | no disponible |

No se dispone de datos de benchmark comparativos publicados frente a otras tecnicas de cuantizacion.

## Limitaciones y advertencias

- Sesgos del modelo base no documentados en la informacion disponible.
- Riesgo de alucinacion propio de los modelos de lenguaje; las variantes de menor tamano (3.0b, 4.0b) presentan una divergencia medible respecto al original (KL 0,077 y 0,028), lo que puede amplificar errores en tareas sensibles.
- La evaluacion se limita a 2.046 tokens de WikiText-2; no hay validacion en codigo, matematicas ni idiomas distintos del ingles.
- Licencia no declarada: no puede asumirse uso comercial sin verificarla con el autor y con la licencia del modelo base Qwen/Qwen3.5-9B.
- Dependencia de una herramienta especifica (Water) y de GPUs NVIDIA; sin soporte documentado en otros runtimes.
- Repositorio de 74,6 GB: la descarga completa incluye las cinco variantes, no solo una.
- Software reciente y con cambios: si Water se instalo antes del 26 de diciembre de 2026 es necesario ejecutar `water update`.
- El paquete incluye tokens de embedding y cabeza de salida cuantizados, lo que puede introducir errores adicionales en vocabularios grandes.

## Enlaces

- Hugging Face: https://huggingface.co/OhRats/Qwen3.5-9B-Water
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Repositorio de Water: https://github.com/OhRats-Technologies/water
- Instalador: https://water.ohrats.party/install.sh
