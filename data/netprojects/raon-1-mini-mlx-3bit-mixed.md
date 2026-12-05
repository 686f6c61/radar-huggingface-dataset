# netprojects/Raon-1-mini-MLX-3bit-mixed

## Resumen

Raon-1-mini es un modelo de lenguaje de arquitectura Mixture-of-Experts desarrollado por KRAFTON AI y entrenado desde cero. Cuenta con 28.800 millones de parametros totales y 4.300 millones activos por token, activando 6 de sus 128 expertos enrutados mas un experto compartido. Su ventana de contexto alcanza los 262.144 tokens y combina 18 capas de Raon Delta Attention con 7 capas de MLA con compuerta, una arquitectura hibrida propia del laboratorio. Esta orientado a conversacion en coreano y a tareas agenticas, con modo de razonamiento integrado y seis niveles de esfuerzo configurables.

El repositorio que nos ocupa es una cuantizacion de 3 bits mixta en formato MLX, pensada para Apple Silicon, realizada por NetProjects a partir de la publicacion MXFP8 de KRAFTON. Ocupa 14,4 GB en disco y esta disenada para caber en Macs de 24 GB de memoria unificada, lo que la convierte en la variante mas ligera de la familia. Incluye el modelo borrador DFlash2 para decodificacion especulativa y el codigo MLX propio de KRAFTON, con un pequeno ajuste de velocidad introducido por NetProjects.

La relevancia de esta ficha radica en que permite ejecutar un MoE de casi 33.000 millones de parametros en hardware de consumo Apple con una fidelidad de token top-1 del 93,9% respecto a los pesos bf16, a velocidades de hasta 252 tokens por segundo con decodificacion especulativa en un MacBook Pro M5 Max. Es una opcion practica para desarrolladores que trabajan en local sobre macOS y necesitan razonamiento y soporte multilingue sin depender de GPU dedicadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido: 18 capas Raon Delta Attention + 7 capas gated MLA |
| Parametros totales | 32.697.914.936 (segun safetensors); 28.800 millones segun model card |
| Parametros activos | 4.300 millones por token (6 de 128 expertos enrutados + 1 compartido) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | 3 bits mixta (expertos enrutados en 3-bit affine, group size 64; resto de capas lineales en 6-bit; cabeza de salida y embeddings en 8-bit; router, kv_b_proj y compuertas RDA en bf16) |
| Idiomas soportados | Coreano, ingles, japones, chino, espanol, frances y thai |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), con modelo borrador DFlash2 incluido en el repositorio |

## Arquitectura y entrenamiento

Raon-1-mini emplea una arquitectura Mixture-of-Experts con 128 expertos enrutados de los que se activan 6 por token, mas un experto compartido siempre activo. La columna vertebral combina dos tipos de atencion: 18 capas de Raon Delta Attention, una variante propia de atencion lineal, y 7 capas de MLA con compuerta (gated MLA), lo que da un total de 25 capas de atencion hibridas. Esta combinacion busca reducir el coste computacional en contextos largos manteniendo la calidad de recuperacion de informacion. El modelo fue entrenado desde cero por KRAFTON AI, no es un ajuste de un modelo previo.

La model card no detalla el numero exacto de tokens de entrenamiento ni la composicion del dataset, aunque si confirma que el modelo fue entrenado en coreano, ingles, japones, chino, espanol, frances y thai. Incorpora modo de razonamiento con seis niveles de esfuerzo (`none`, `low`, `medium`, `high`, `xhigh`, `max`) seleccionables por peticion, lo que sugiere un entrenamiento con etapas de RL o ajuste supervisado orientadas a controlar la profundidad del razonamiento. Esta variante concreta no ha sido reentrenada: es una cuantizacion de los pesos MXFP8 originales, con los expertos enrutados dequantizados exactamente antes de aplicar la cuantizacion de 3 bits y el resto de capas lineales en 6 bits.

## Capacidades

- Generacion de texto y conversacion multi-turno con contexto de hasta 262.144 tokens.
- Razonamiento con seis niveles de esfuerzo configurables por peticion, incluido modo sin razonamiento (`none`) para chat simple.
- Razonamiento matematico y cientifico de alto nivel, con resultados destacados en AIME 2026, HMMT Feb 2026 y GPQA Diamond.
- Soporte de tool calling y function calling, con configuraciones preparadas para Hermes Agent, Pi y OpenCode.
- Capacidades agenticas y de razonamiento multi-paso, incluida busqueda web (BrowseComp Plus).
- Multilinguee en siete idiomas: coreano, ingles, japones, chino, espanol, frances y thai.
- Decodificacion especulativa mediante el modelo borrador DFlash2 incluido en el repositorio.
- Cabeza de salida opcional de dos etapas, tal como describe la documentacion MLX de KRAFTON.
- Servidor compatible con la API de OpenAI que acepta el parametro `reasoning_effort`.

## Casos de uso

- Asistencia de codigo en local sobre macOS: el modelo soporta tool calling y esfuerzo de razonamiento `none` para autocompletado rapido, lo que permite integrarlo en editores o terminales sin conexion a la nube, aprovechando los 133 tokens por segundo en decodificacion plana y hasta 252 con DFlash2.
- Agentes autonomos con busqueda y multiples pasos: su rendimiento en BrowseComp Plus (55,9) y MultiChallenge (64,9) lo hace adecuado para pipelines agenticos que requieren encadenar llamadas a herramientas y mantener contexto largo entre pasos.
- Atencion al cliente multilinguee: al cubrir coreano, ingles, japones, chino, espanol, frances y thai, puede gestionar conversaciones multi-turno con contexto extenso en un unico modelo desplegado en un Mac de 24 GB.
- Razonamiento matematico y cientifico asistido: con esfuerzo `high` o superior y `presence_penalty` 0, es util para resolver problemas de competicion o verificar derivaciones, gracias a sus resultados en AIME y GPQA.
- Procesamiento de documentos largos: la ventana de 262.144 tokens permite resumir o extraer informacion de contratos, informes o libros completos en una sola pasada sin fragmentacion.
- Prototipado e investigacion en Apple Silicon: al ser un build MLX de 14,4 GB, sirve para experimentar con un MoE de gran tamano en un portatil sin GPU dedicada, usando el servidor compatible con OpenAI para pruebas de integracion.
- Traduccion y generacion de contenido en coreano: el modelo fue entrenado especificamente para conversacion en coreano, lo que lo hace adecuado para tareas de localizacion y redaccion en ese idioma con calidad superior a modelos genericos.

## Benchmarks y rendimiento

Los datos de benchmarks corresponden a KRAFTON y fueron medidos sobre su publicacion original, no sobre esta cuantizacion de 3 bits.

| Benchmark | Resultado |
|---|---|
| AIME 2026 | 96,7 |
| HMMT Feb 2026 | 87,1 |
| GPQA Diamond | 86,0 |
| MultiChallenge | 64,9 |
| BrowseComp Plus | 55,9 |

Fidelidad de la cuantizacion y velocidad (segun NetProjects, MacBook Pro M5 Max de 128 GB, prompt de codigo de 400 tokens con esfuerzo `none`):

| Build | Tamano | Top-1 vs bf16 | Decodificacion plana | Decodificacion DFlash2 |
|---|---|---|---|---|
| 6-bit (recomendado) | 24,0 GB | 97,8% | 118 tok/s | 184 tok/s |
| 8-bit | 30,1 GB | 97,4% | 105 tok/s | 81 tok/s |
| 3-bit mixta | 14,4 GB | 93,9% | 133 tok/s | 252 tok/s |

## Requisitos de hardware

- VRAM o memoria unificada estimada: 14,4 GB de pesos, por lo que encaja en Macs con 24 GB de memoria unificada; se recomienda al menos 24 GB para margen de contexto y cache KV.
- Hardware objetivo: Apple Silicon exclusivamente (formato MLX). No es compatible con CUDA ni con GPUs NVIDIA directamente.
- Cabe en consumer GPU de Apple: si, en Macs de 24 GB o mas; el build de 6 bits requiere 24 GB solo para pesos y el de 8 bits 30,1 GB.
- Opciones de despliegue: script `raon_mlx_model.py` incluido (generacion y servidor compatible con OpenAI), `mlx-lm` con `trust_remote_code=True`, y `python -m mlx_lm server` (soporta tool calling pero ignora `reasoning_effort`).
- Versiones fijadas: `mlx==0.32.4`, `mlx-lm==0.32.2`, `transformers==5.20.1`, Python 3.11 o superior.
- Latencia y throughput: 133 tok/s en decodificacion plana y 252 tok/s con DFlash2 en un M5 Max de 128 GB; cifras indicativas que dependen del prompt y de la tasa de aceptacion de tokens borrador.
- Variable de entorno `RAON_BATCHED_AFFINE_VERIFY=0` para revertir al chequeo fila a fila original de KRAFTON.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Formato / disponibilidad |
|---|---|---|---|---|
| Raon-1-mini MLX 3-bit mixed (esta ficha) | 32,7 B / 4,3 B | 262.144 | Apache 2.0 | MLX safetensors, 14,4 GB |
| Raon-1-mini MLX 6-bit (NetProjects) | 32,7 B / 4,3 B | 262.144 | Apache 2.0 | MLX safetensors, 24,0 GB |
| Raon-1-mini MLX 8-bit (NetProjects) | 32,7 B / 4,3 B | 262.144 | Apache 2.0 | MLX safetensors, 30,1 GB |
| KRAFTON/Raon-1-mini-mlx (4-bit NVFP4 oficial) | 32,7 B / 4,3 B | 262.144 | Apache 2.0 | MLX, build oficial de KRAFTON |

No se dispone en la informacion proporcionada de comparaciones con modelos de otros laboratorios (por ejemplo, otros MoE de tamano similar); los unicos datos comparables son las distintas cuantizaciones de la misma familia Raon-1-mini.

## Limitaciones y advertencias

- La cuantizacion de 3 bits reduce la fidelidad al 93,9% de coincidencia top-1 con los pesos bf16, inferior al 97,8% del build de 6 bits; puede degradar tareas sensibles a la precision numerica o al razonamiento fino.
- El modelo esta disenado para Apple Silicon y MLX; no hay soporte CUDA, GGUF ni llama.cpp en esta publicacion, lo que limita su despliegue en servidores con GPU NVIDIA.
- La model card no detalla sesgos conocidos ni la composicion exacta del dataset de entrenamiento, por lo que no es posible evaluar riesgos de sesgo de forma documentada.
- Riesgo de alucinacion inherente a los modelos generativos, especialmente en modo `none` o con esfuerzo bajo; se recomienda verificar salidas en contextos de produccion.
- El rendimiento en espanol esta soportado por el entrenamiento multilinguee, pero el foco principal es el coreano; la calidad relativa en espanol no esta cuantificada en la informacion disponible.
- La decodificacion especulativa con DFlash2 puede diferir de la generacion plana por empates de redondeo poco frecuentes, como en cualquier decodificacion especulativa.
- El ajuste de NetProjects en `raon_mlx_model.py` (verificacion por lotes de las capas afines) es una modificacion del codigo original de KRAFTON; para comportamiento identico al oficial, usar `RAON_BATCHED_AFFINE_VERIFY=0`.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar los terminos del modelo base KRAFTON/Raon-1-mini por si hubiera condiciones adicionales no reflejadas en esta ficha.

## Enlaces

- Repositorio de esta cuantizacion: https://huggingface.co/netprojects/Raon-1-mini-MLX-3bit-mixed
- Modelo base: https://huggingface.co/KRAFTON/Raon-1-mini
- Build oficial MLX 4-bit NVFP4 de KRAFTON: https://huggingface.co/KRAFTON/Raon-1-mini-mlx
- Build MLX 6-bit de NetProjects: https://huggingface.co/netprojects/Raon-1-mini-MLX-6bit
- Build MLX 8-bit de NetProjects: https://huggingface.co/netprojects/Raon-1-mini-MLX-8bit
- NetProjects: https://netprojects.com
