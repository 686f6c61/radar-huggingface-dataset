# OhRats/d1-Omni-2B-Water

## Resumen

OhRats/d1-Omni-2B-Water es una coleccion de cuatro checkpoints cuantizados por calibracion de Fisher mediante el formato Water Trellis2D, derivados del modelo base LiquidAI/d1-Omni-2B (2B parametros, familia Liquid AI, BF16). El repositorio tiene 16,9 GB y fue creado el 21 de diciembre de 2026 por el autor OhRats, con la libreria `water` como dependencia de ejecucion.

El problema que resuelve es la reduccion de huella de memoria y de coste de inferencia de un modelo de 2.000 millones de parametros manteniendo fidelidad frente al original: los cuatro niveles (4.0b, 5.0b, 6.0b y 8.0b) ocupan entre 2,0 y 2,7 GiB de pesos y permiten ejecutar el modelo en una RTX 3090 con un contexto de hasta 125K tokens y cache K4V2 en 4,2-4,9 GiB de VRAM.

Su relevancia ahora es practica: muestra un compromiso cuantitativo documentado (top-1 y divergencia KL sobre 4.088 tokens de WikiText-2 reservados) y un throughput medido en GPU de consumo. Las etiquetas del repositorio indican que es un finetune de LiquidAI/d1-Omni-2B orientado a cuantizacion. La licencia no esta declarada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base LiquidAI/d1-Omni-2B, 2B parametros, BF16) |
| Parametros totales | 2B (heredado del modelo base) |
| Parametros activos | No disponible |
| Longitud de contexto | 125K tokens (segun la tabla de VRAM del autor) |
| Tipos de cuantizacion | Water Trellis2D calibrado por Fisher: niveles 4.0b, 5.0b, 6.0b y 8.0b |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | Formato propietario Water (checkpoints en el repo; suma 16,9 GB); requiere el runtime `water` |
| Tamano de pesos | 2,0 GiB (4.0b), 2,2 GiB (5.0b), 2,3 GiB (6.0b), 2,7 GiB (8.0b) |

## Arquitectura y entrenamiento

Son checkpoints cuantizados, no un modelo entrenado desde cero: parten de LiquidAI/d1-Omni-2B en BF16 y aplican una asignacion Trellis2D con un unico multiplicador lagrangiano por checkpoint. La calibracion se hace mediante sensibilidad de Fisher, lo que reparte el presupuesto de bits por capas en funcion de su impacto en la distribucion de salida. Los cuatro niveles intercambian tamano y fidelidad: de 2,0 a 2,7 GiB por checkpoint.

No se documenta en la model card el numero de tokens de entrenamiento, la composicion del dataset del modelo original, ni la existencia de RLHF o DPO. Tampoco se describen innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, etc.). Las etiquetas del repo incluyen `trellis2d`, `quantization` y `base_model:finetune`, lo que confirma que el trabajo es de compresion y posible ajuste fino sobre el modelo base.

## Capacidades

- Generacion de texto y modelado de lenguaje con el modelo base de 2B.
- Ejecucion a 125K tokens de contexto con cache K4V2 en RTX 3090 (según la tabla de VRAM).
- Cuantizacion seleccionable por calidad: top-1 de 82,2% (4.0b) hasta 96,5% (8.0b) sobre WikiText-2.
- Throughput medido en RTX 3090: 334, 315, 297 y 276 tok/s para 4.0b, 5.0b, 6.0b y 8.0b respectivamente.
- Capacidades de vision, tool calling, agentes, audio o modo "thinking": no disponibles en la informacion proporcionada.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Servicio de chat en GPU de consumo: desplegar el checkpoint 5.0b (2,2 GiB de pesos, 4,4 GiB de VRAM con 125K de contexto) en una RTX 3090 para conversacion interactiva a 315 tok/s.
- RAG de documentos largos: aprovechar la ventana de 125K tokens para indexar y resumir contratos o informes completos sin troceado agresivo.
- Generacion de codigo en local: usar el checkpoint 8.0b (96,5% top-1) para mantener la maxima fidelidad al modelo original en un entorno sin GPU de datacenter.
- Evaluacion comparativa de cuantizaciones: los cuatro niveles y sus metricas publicadas (top-1, KL sobre 4.088 tokens de WikiText-2) permiten medir el efecto de cada presupuesto de bits en tareas propias.
- Inferencia por lotes en servidor pequeno: el checkpoint 4.0b (2,0 GiB, 334 tok/s) es adecuado para clasificacion, enrutado o generacion corta donde prima el throughput sobre la precision.
- Prototipado en portatil con GPU: cargar el checkpoint 4.0b con 4,2 GiB de VRAM en una RTX 3090 o tarjeta equivalente para pruebas locales.
- Exportacion a entornos edge: los pesos de 2,0-2,7 GiB reducen el traslado de 2,7 GiB BF16 y facilitan el despliegue en hardware con VRAM limitada.

## Benchmarks y rendimiento

El autor publica las siguientes metricas sobre 4.088 tokens de WikiText-2 reservados y throughput en RTX 3090:

| Quant | Tamano | VRAM @ 125K (K4V2) | Top-1 | KL | RTX 3090 |
|---|---:|---:|---:|---:|---:|
| 4.0b | 2,0 GiB | 4,2 GiB | 82,2% | 0,064 | 334 tok/s |
| 5.0b | 2,2 GiB | 4,4 GiB | 87,3% | 0,031 | 315 tok/s |
| 6.0b | 2,3 GiB | 4,6 GiB | 92,3% | 0,013 | 297 tok/s |
| 8.0b | 2,7 GiB | 4,9 GiB | 96,5% | 0,002 | 276 tok/s |

No hay datos de MMLU, HumanEval, GSM8K ni de agentes en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 4,2 GiB (4.0b), 4,4 GiB (5.0b), 4,6 GiB (6.0b) y 4,9 GiB (8.0b) con contexto de 125K y cache K4V2.
- GPU medida: RTX 3090 (24 GiB) como referencia de todos los numeros publicados.
- Cabe en GPU de consumo: si, en RTX 3090 y tarjetas de 24 GiB; con los niveles mas bajos tambien en tarjetas de 8-12 GiB si se reduce el contexto.
- Despliegue: runtime Water (repositorio github.com/OhRats-Technologies/water) con `python -m water.serving.http_api --model-dir ./d1-omni-2b/4.0b`. No consta soporte de vLLM, llama.cpp, Ollama ni TGI para este formato.
- Throughput: 334 tok/s (4.0b), 315 tok/s (5.0b), 297 tok/s (6.0b) y 276 tok/s (8.0b) en RTX 3090. Latencia no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OhRats/d1-Omni-2B-Water | 2B | 125K | Water Trellis2D (4 niveles) | No disponible | Hugging Face, runtime Water |
| LiquidAI/d1-Omni-2B (base) | 2B | No disponible | BF16 | No disponible | HF |
| Otras cuantizaciones del 2B | 2B | No disponible | No disponible | No disponible | No disponible |

No se han publicado comparativas con modelos externos en la informacion disponible.

## Limitaciones y advertencias

- La licencia no esta declarada, por lo que el uso comercial no puede confirmarse; hay que consultar la licencia del modelo base LiquidAI/d1-Omni-2B antes de producción.
- Las metricas de calidad se limitan a top-1 y KL sobre WikiText-2; no hay evaluaciones en razonamiento, codigo, matemáticas ni multilingüismo.
- El nivel 4.0b tiene top-1 de 82,2% y KL 0,064, lo que supone degradacion notable frente al BF16 original.
- El formato Water no es compatible con los ecosistemas estándar (GGUF, safetensors, TensorRT, vLLM); el despliegue obliga al runtime propietario del autor.
- No se documentan sesgos, idiomas ni riesgos de alucinacion del modelo base.
- Repositorio joven: 0 descargas y 0 likes en el momento de la consulta.
- El contexto de 125K se asocia a una cache K4V2 concreta; otras configuraciones cambian la VRAM necesaria.

## Enlaces

- Hugging Face: https://huggingface.co/OhRats/d1-Omni-2B-Water
- Modelo base: https://huggingface.co/LiquidAI/d1-Omni-2B
- Runtime Water: https://github.com/OhRats-Technologies/water
- Grafica Pareto: pareto.png (incluida en el repositorio)
