# nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-GGUF

## Resumen

NVIDIA-Nemotron-Labs-Dory2.0-4B-GGUF es la version cuantizada en formato GGUF (BF16) del modelo Dory2.0-4B de NVIDIA, un modelo de lenguaje de 4.116 millones de parametros disenado para razonamiento general con huella reducida. Su rasgo diferencial es una arquitectura hibrida de Gated Delta Product (GDP) y atencion con recurrencia latente elastica ("Elastic Latent Recurrence"): un bloque compartido de capas se aplica repetidamente k veces (de 1 a 4) en tiempo de inferencia, de modo que un unico checkpoint puede servir distintos presupuestos de computo y precision sin reentrenar ni cambiar de modelo.

La relevancia de Dory2.0 radica en que el computo adicional por token se invierte en razonamiento en espacio latente en lugar de en secuencias de salida mas largas, lo que reduce el coste por tarea resuelta y permite competir con modelos de mayor tamano en tareas de agentes y matematicas. Incluye tecnicas como cache KV de ultimo bucle, decodificacion autoespeculativa (el mismo checkpoint redacta con k=1 y verifica con k mayor) y una ventana de contexto de hasta 256K tokens. Esta disponible en BF16, NVFP4 y GGUF, y su uso esta permitido tanto comercial como no comercial bajo licencia OpenMDW-1.1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de lenguaje hibrido con Gated Delta Product (GDP) y atencion, con recurrencia latente elastica (bloque compartido ejecutado k veces) |
| Parametros totales | 4.116.202.816 (aproximadamente 4B) |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | Hasta 256K tokens |
| Tipos de cuantizacion | GGUF en BF16; el modelo base esta disponible tambien en BF16 y NVFP4 |
| Idiomas soportados | Ingles |
| Licencia | OpenMDW-1.1 (openmdw.ai/license/1-1/) |
| Formato de pesos | GGUF (via llama.cpp); disponibles BF16 y NVFP4 en el modelo base |

## Arquitectura y entrenamiento

Dory2.0-4B emplea una arquitectura hibrida que combina Gated Delta Product (GDP) con capas de atencion y una estructura de recurrencia latente elastica: un bloque de entrada de 14 capas, un bloque compartido de 24 capas que se ejecuta k veces (k de 1 a 4, elegido por peticion) y un bloque de salida de 14 capas antes de la cabeza LM. En cada iteracion se reinyecta la salida del bloque de entrada (h^in) y se recibe una condicion de bucle (c_i) que codifica la posicion y el presupuesto de iteraciones. El modelo fue entrenado con datos de preentrenamiento de `nvidia/nemotron-pre-training-datasets` y postentrenamiento con `nvidia/nemotron-post-training-v3`; la model card no detalla el numero de tokens ni si se emplearon tecnicas concretas de RLHF o DPO. Si se documenta el entrenamiento con Elastic Latent Recurrence y el ajuste del numero de bucles en inferencia.

Entre las innovaciones tecnicas destacan el cache KV de ultimo bucle (mantiene una unica cache por capa de atencion recurrente, de modo que la memoria de KV de atencion se queda en la huella de un solo bucle independientemente de k), la decodificacion autoespeculativa (el checkpoint redacta tokens con k=1 y los verifica con un k mayor, sin modelo borrador separado) y la eficiencia de tokens en razonamiento, que traslada el computo extra al espacio latente en lugar de alargar las salidas.

## Capacidades

- Generacion de texto y razonamiento general en ingles.
- Razonamiento matematico avanzado (AIME25, AIME26, IMO-AnswerBench) y razonamiento de codigo/ingenieria (SWE-bench Verified).
- Razonamiento agente y de multiples pasos (evaluado en τ³-Banking y GDPval).
- Ajuste elastico del computo de razonamiento por peticion (k entre 1 y 4) para equilibrar precision y coste.
- Decodificacion autoespeculativa integrada para acelerar la generacion.
- Cache KV de ultimo bucle para controlar la memoria de atencion a contexto largo (hasta 256K tokens).
- Formato conversacional y compatible con endpoints; ejecutable con llama.cpp.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Razonamiento matematico asistido: el modelo puede resolver problemas competitivos (AIME, IMO) y activar k=4 para maximizar precision cuando la latencia no es critica, o k=1–2 en modo interactivo, con un unico checkpoint.
- Agentes financieros y de gestion de tareas (τ³-Banking): soporta razonamiento multi-paso y llamadas a herramientas en flujos de atencion al cliente con contexto largo gracias a su ventana de hasta 256K tokens.
- Asistencia de ingenieria de software: con el modo de alto bucle (k=4) alcanza 65.5 en SWE-bench Verified, adecuado para generacion y correccion de codigo en pipelines de CI/CD donde se prima la tasa de exito sobre el coste por token.
- Despliegue en local o en el borde: en formato GGUF y con 4B de parametros cabe en GPUs de consumo, por lo que sirve para asistentes de escritorio ejecutados con llama.cpp u Ollama.
- Razonamiento de documentos largos (AA-LCR): la ventana de 256K tokens y el cache KV de ultimo bucle permiten analizar documentos extensos sin disparar la memoria de atencion.
- Optimizacion de coste por tarea resuelta: en produccion de alto volumen se puede fijar k=2, que segun NVIDIA reduce el coste por tarea resuelta en la mayoria de benchmarks frente a k=1.
- Autoservicio de razonamiento con presupuesto variable: un mismo servicio puede ofrecer niveles de "esfuerzo" (1 a 4 bucles) al usuario final sin desplegar varios modelos.

## Benchmarks y rendimiento

| Benchmark | Dory2.0-4B (K=1) | K=2 | K=3 | K=4 |
|---|---|---|---|---|
| AIME25 | 74.8 | no disponible | no disponible | 94.6 |
| SWE-bench Verified | 47.1 | no disponible | no disponible | 65.5 |

La model card indica que, con cuatro bucles, Dory2.0-4B obtiene la puntuacion mas alta entre los modelos comparados en τ³-Banking, AIME25, AIME26, IMO-AnswerBench y AA-LCR, y lo contrasta con Qwen3.5 4B, Qwen3.5 9B, Gemma4 12B, Gemma4 26B-A4B y Qwen3.6 35B-A3B. No obstante, los valores completos de esa tabla no aparecen en la informacion disponible (la tabla de la model card aparece truncada en GDPval), por lo que no se pueden reproducir aqui mas cifras. No se han publicado resultados de otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: al tratarse de un modelo de 4.116 millones de parametros en BF16 (aproximadamente 8,2 GB de pesos), con cuantizacion GGUF de menos bits (Q4/Q5/Q8) la huella puede reducirse a unos 2,5–5 GB; la model card no publica cifras exactas de VRAM por cuantizacion.
- GPU recomendadas: para BF16, GPUs con al menos 12–16 GB (RTX 4090, L4, A10); para cuantizaciones reducidas cabe en GPUs de consumo de gama media.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en cuantizacion GGUF reducida (el repositorio GGUF suministrado es BF16, por lo que la cuantizacion adicional debe generarse).
- Opciones de despliegue: llama.cpp (libreria principal declarada), Ollama y otros runners compatibles con GGUF; el modelo base ofrece BF16 y NVFP4 para vLLM/TGI en GPUs NVIDIA.
- Latencia y throughput: no disponible en la informacion proporcionada; si se documenta que la decodificacion autoespeculativa acelera la generacion y que k=2 reduce el coste por tarea resuelta en la mayoria de benchmarks.
- Memoria: el cache KV de ultimo bucle mantiene la huella de atencion en la de un solo bucle aunque se usen mas iteraciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Dory2.0-4B | 4,1B | 256K | AIME25 94,6 y SWE-bench Verified 65,5 con K=4 | OpenMDW-1.1 | GGUF, BF16, NVFP4 |
| Qwen3.5 4B | no disponible | no disponible | Inferior a Dory2.0-4B (K=4) segun la model card | no disponible | no disponible |
| Gemma4 12B | 12B (aprox.) | no disponible | Inferior a Dory2.0-4B (K=4) segun la model card | no disponible | no disponible |
| Qwen3.6 35B-A3B | 35B (MoE, A3B) | no disponible | Comparado en la model card; Dory2.0-4B (K=4) gana en AIME25, AIME26, IMO-AnswerBench, τ³-Banking y AA-LCR | no disponible | no disponible |

## Limitaciones y advertencias

- Solo soporta ingles; no se indica cobertura multilingue.
- Es un modelo pequeno (4B): el rendimiento en tareas generales fuera de los benchmarks declarados puede ser inferior al de modelos mucho mas grandes, especialmente en contextos largos y con k bajo.
- Riesgo de alucinacion inherente a modelos de lenguaje de este tamano; no se documentan tasas concretas.
- El GGUF del repositorio es BF16 (24,7 GB de tamano de repo en total, no de un unico archivo de pesos), por lo que para uso en GPU de consumo hay que generar cuantizaciones menores.
- La licencia OpenMDW-1.1 permite uso comercial y no comercial, pero conviene revisar sus terminos completos para casos de redistribucion o uso en productos derivados.
- El rendimiento escala con el numero de bucles: k=4 mejora precision a costa de mas computo por token; no hay cifras publicadas de latencia real en produccion.
- Los datos de corte (cutoff) de preentrenamiento y postentrenamiento figuran como pendientes ("TODO") en la model card.
- La compatibilidad con tool calling y function calling no se detalla explicitamente en la informacion disponible.

## Enlaces

- Modelo Hugging Face: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-GGUF
- Modelo base BF16: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16
- Informe tecnico (arXiv): https://arxiv.org/abs/2612.47240
- Segundo articulo referenciado (arXiv): https://arxiv.org/abs/2610.12582
- Blog post: https://research.nvidia.com/labs/nemotron/dory2.0/
- Pagina de desarrollador Nemotron: https://developer.nvidia.com/nemotron
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
- Texto de la licencia: https://raw.githubusercontent.com/OpenMDW/OpenMDW/refs/heads/main/1.1/LICENSE.OpenMDW-1.1
- Discord NVIDIA AI Developer: https://discord.gg/9xpKQtVvrk
