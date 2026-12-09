# yuu1ch13/Musasabi-27B-GGUF

## Resumen

Musasabi-27B-GGUF es la distribucion cuantizada en formato GGUF de Musasabi-27B, un modelo de codigo y agentes de codigo derivado por ajuste fino supervisado y RL a partir de Qwen/Qwen3.8-27B. Lo desarrolla el autor independiente yuu1ch13 como parte del proyecto MomongaCode, un entorno de agente de codificacion pensado para ejecutarse localmente. Su objetivo es ofrecer un modelo de aproximadamente 27.000 millones de parametros que quepa en maquinas con 32 GB de RAM unificada (Mac Apple Silicon) o en GPU de consumo con cuantizacion de 4 bits, manteniendo un comportamiento disciplinado en el uso de herramientas (tool calling) y en la verificacion mediante shell.

El modelo se distribuye bajo licencia Apache-2.0, heredada del modelo base, y esta disponible en varias cuantizaciones (Q4_K_M, IQ4_XS, Q5_K_M) generadas con calibracion imatrix. Incluye ademas un proyector de vision en BF16 (mmproj), lo que sugiere que conserva la capacidad multimodal del modelo base Qwen3.8-27B. El contexto de trabajo documentado es de 32.768 tokens, configurado en el Modelfile de Ollama.

La relevancia actual del modelo radica en su enfoque: en lugar de competir por tamano bruto, optimiza la fiabilidad operativa de agentes de codigo en hardware modesto, con metricas de formato de tool call del 100% y mejoras notables en razonamiento de ejecucion (CRUXEval) frente al modelo base. No obstante, la informacion publica es limitada en cuanto a idiomas soportados y detalles de arquitectura interna.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen/Qwen3.8-27B; detalles internos no disponibles) |
| Parametros totales | 26.895.998.464 (~26,9 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32.768 tokens (segun Modelfile de Ollama) |
| Tipos de cuantizacion | Q4_K_M, IQ4_XS, Q5_K_M (GGUF); proyector de vision en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base; repo de adaptadores LoRA separado) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.8-27B, un transformer denso de aproximadamente 26,9 mil millones de parametros. Sobre esa base se aplico un entrenamiento en dos etapas. La primera fue un QLoRA SFT con 474 muestras verificadas: 212 trayectorias agenticas de codificacion multi-turno verificadas en sandbox, 131 repeticiones de sintesis de codigo con etiquetas think y 131 repeticiones de trazas de ejecucion con etiquetas think. El dataset se descontamino frente a HumanEval+, MBPP+, CRUXEval y BigCodeBench-Hard, se congelo el subconjunto visual.*, se aplico mascara de perdida solo sobre el turno del asistente y se entrenaron 2 epocas.

La segunda etapa consistio en un GRPO con recompensa verificable y contraste unicamente: rollouts multi-turno en sandbox en linea, calificados por oraculos de tests unitarios y de integracion ocultos, con anclaje KL respecto al modelo SFT y filtrado de rollouts contrastivos (exito/fallo) a lo largo de 20 actualizaciones efectivas de politica. La exportacion se hizo mediante fusion BF16 en CPU, calibracion con llama-imatrix (--chunks 64 -c 512) y cuantizacion con llama-quantize, lo que da lugar a las variantes GGUF con imatrix. No se documentan innovaciones arquitectonicas propias; las mejoras provienen del post-entrenamiento.

## Capacidades

- Generacion de codigo en multiples lenguajes, con enfasis en sintesis de funciones y resolucion de problemas de programacion.
- Razonamiento de ejecucion: prediccion de salidas de codigo (CRUXEval-O) y de resultados de ejecucion (CRUXEval-I).
- Uso disciplinado de herramientas: formato de tool call correcto en el 100% de los casos del holdout de MomongaCode, con plantilla XML de tool call.
- Comportamiento agentico multi-paso: planificacion y ejecucion de tareas con verificacion mediante bash.
- Modo de razonamiento con etiquetas think, heredado del modelo base y reforzado en el entrenamiento.
- Capacidad multimodal potencial: el repo incluye mmproj-BF16.gguf (proyector de vision de Qwen3.8-27B), aunque la model card no detalla su uso.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Integracion con Ollama y llama.cpp mediante Modelfile con num_ctx 32768.

## Casos de uso

- Agente de codificacion local: ejecutar un agente que edita archivos, lanza comandos bash y verifica resultados en un portatil con 32 GB de RAM unificada, usando Q4_K_M (15,59 GiB) y contexto de 32K; el modelo esta entrenado especificamente para este bucle de verificacion.
- Auditoria de repositorios: analizar directorios completos (por ejemplo, packages/context/src/) con prompts de hasta 23.000 tokens, como se documenta en las pruebas de latencia del autor, para detectar problemas y proponer parches.
- Generacion de codigo en pipelines de CI/CD: integrar el modelo via Ollama o llama.cpp en un paso de revision automatizada que comprueba formato de tool call y ejecuta tests, aprovechando su 100% de precision de formato en el holdout.
- Asistente de refactorizacion en IDE: con IQ4_XS (14,27 GiB) para dejar margen de RAM cuando se ejecutan IDE y compilaciones pesadas en paralelo, manteniendo contexto de 32K.
- Ensenanza y practica de depuracion: usar el modo think para mostrar trazas de razonamiento de ejecucion y explicar por que un fragmento de codigo produce una salida concreta (utilidad directa de CRUXEval-I/O).
- Prototipado de herramientas de analisis estatico: emplear el modelo como motor de razonamiento sobre trazas de ejecucion para generar casos de prueba o identificar rutas no cubiertas.
- Despliegue en estaciones de trabajo sin GPU dedicada: al ser GGUF con soporte Metal y CPU, permite inferencia en Apple Silicon y en equipos x86 con RAM suficiente, sin depender de CUDA.

## Benchmarks y rendimiento

Resultados publicados por el autor, evaluados con el mismo harness (temperature=0.0, top_p=0.95, plantilla de contexto de 32k) y cuantizacion Q4_K_M / UD-Q4_K_M:

| Modelo | Momonga holdout | Fmt acc | HumanEval+ | MBPP+ | CRUXEval-I | CRUXEval-O | BigCodeBench-Hard |
|---|---:|---:|---:|---:|---:|---:|---:|
| Musasabi-27B | 58,3% (7/12) | 100,0% | 89,0% (146/164) | 76,5% (289/378) | 91,6% (733/800) | 91,2% (730/800) | 23,6% (35/148) |
| DaisyRose-27B | 33,3% (4/12) | 75,0% | 87,2% (143/164) | 78,6% (297/378) | 66,9% (535/800) | 81,9% (655/800) | 19,6% (29/148) |
| Qwen3.8-27B (base) | 50,0% (6/12) | 91,7% | 87,8% (144/164) | 77,5% (293/378) | 70,2% (562/800) | 83,5% (668/800) | 18,9% (28/148) |
| Qwen4-35B-A3B (referencia, 35,2 GB) | 83,3% (10/12) | 100,0% | 89,0% (146/164) | 77,5% (293/378) | 89,4% (715/800) | 90,8% (726/800) | 23,0% (34/148) |

Rendimiento medido en un Apple M1 Pro (32 GiB de memoria unificada, ~200 GB/s), macOS 27.0, Ollama 0.40.21, con Q4_K_M al 100% en VRAM Metal:

| Contexto (num_ctx) | Tokens de prompt | Memoria pico Ollama (RSS / VRAM) | Restante de 32 GiB | TTFT en caliente (prefill) | Velocidad de decodificacion |
|---|---:|---:|---:|---:|---:|
| 8K (8192) | 6.183 | 15,8 GiB (15,7 GiB VRAM) | ~16,2 GiB | 110,5 s (56,0 tok/s) | 6,8 tok/s |
| 32K (32768) | 23.129 | 17,3 GiB (17,3 GiB VRAM) | ~14,7 GiB | 431,5 s (53,6 tok/s) | 6,5 tok/s |

La carga en frio del modelo es de aproximadamente 168 s. Pasar de 8K a 32K de contexto anade unos 1,6 GiB de KV cache. En un Mac ocupado con 12-15 GiB de base, el sistema llega a ~29,8 GiB en pico.

## Requisitos de hardware

- VRAM/RAM para inferencia: Q4_K_M ocupa 15,59 GiB; IQ4_XS, 14,27 GiB; Q5_K_M, 18,00 GiB. El proyector de vision anade 0,87 GiB.
- Memoria total recomendada: 32 GB de RAM unificada o VRAM para Q4_K_M con contexto de 32K; con IQ4_XS queda margen para IDE y compilaciones.
- GPU recomendadas: el autor solo documenta Apple Silicon (M1 Pro, 32 GiB). Para CUDA se espera mejora sustancial por mayor ancho de banda, pero no hay cifras publicadas; GPU discretas con 16-24 GB de VRAM (RTX 4090, A100, H100) son candidatas razonables para Q4_K_M, sin datos medidos.
- Cabe en GPU de consumo: si, en tarjetas con al menos 16 GB de VRAM para Q4_K_M/IQ4_XS; en Apple Silicon con 32 GB unificados esta verificado.
- Opciones de despliegue: Ollama (recomendado, con Modelfile incluido y plantilla XML de tool call), llama.cpp, y descarga directa desde Hugging Face via ollama run hf.co/... . vLLM y TGI no estan documentados para este repo GGUF.
- Latencia y throughput: en M1 Pro, 6,5-6,8 tok/s de decodificacion y TTFT en caliente de 110,5 s (8K) a 431,5 s (32K); prefill de ~54-56 tok/s.
- Almacenamiento: el repo completo ocupa 52,3 GB; basta descargar el archivo de cuantizacion deseado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Momonga holdout | CRUXEval-I | BigCodeBench-Hard | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---:|---|---|
| Musasabi-27B | ~26,9 mil M | 32K | 58,3% | 91,6% | 23,6% | Apache-2.0 | GGUF en HF y Ollama |
| DaisyRose-27B | ~27 mil M (no confirmado) | no disponible | 33,3% | 66,9% | 19,6% | no disponible | GGUF Q4_K_M |
| Qwen3.8-27B (base) | ~26,9 mil M | no disponible | 50,0% | 70,2% | 18,9% | Apache-2.0 (heredada) | safetensors y GGUF |
| Qwen4-35B-A3B | 35 mil M totales (MoE) | no disponible | 83,3% | 89,4% | 23,0% | no disponible | GGUF UD-Q4_K_M (35,2 GB) |

Musasabi supera al base y a DaisyRose en el holdout agentico, CRUXEval y BigCodeBench-Hard, pero queda por detras de Qwen4-35B-A3B en el holdout (58,3% frente a 83,3%), aunque le supera ligeramente en CRUXEval-I. El modelo de referencia de 35B no cabe en 32 GB de RAM, lo que define el nicho de Musasabi.

## Limitaciones y advertencias

- El holdout agentico tiene solo 12 tareas, por lo que la diferencia de 58,3% frente a 50,0% del base es estadisticamente fragil (7 frente a 6 aciertos).
- BigCodeBench-Hard al 23,6% sigue siendo bajo en terminos absolutos: no es un modelo para codigo de produccion sin revision humana.
- No se documentan sesgos conocidos ni evaluaciones de seguridad; el entrenamiento se centra en codigo y agentes, no en alineacion general.
- Riesgo de alucinacion en APIs y librerias, especialmente en tareas fuera del dominio de entrenamiento (474 muestras SFT, 20 actualizaciones de GRPO: dataset pequeno).
- Idiomas soportados no disponibles; el entrenamiento parece orientado a ingles por los benchmarks, sin garantias para castellano.
- Contexto limitado a 32K en la configuracion recomendada; prompts mas largos requieren ajustar num_ctx y mas memoria.
- Rendimiento en M1 Pro bajo: 6,5 tok/s de decodificacion y TTFT de varios minutos con 32K, poco adecuado para interaccion en tiempo real.
- Licencia Apache-2.0 permite uso comercial, pero se recomienda verificar las condiciones del modelo base Qwen3.8-27B y de los datos de entrenamiento, no detallados.
- El repo tiene 0 likes y 2.446 descargas: ecosistema pequeno, sin validacion independiente de los benchmarks publicados por el autor.
- La capacidad de vision (mmproj) no esta documentada en cuanto a uso ni calidad; no asumirla en produccion sin pruebas.

## Enlaces

- Repositorio GGUF: https://huggingface.co/yuu1ch13/Musasabi-27B-GGUF
- Repo de adaptadores LoRA, datos y metricas: https://huggingface.co/yuu1ch13/Musasabi-27B
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Proyecto MomongaCode: https://github.com/yuuichieguchi/MomongaCode
- Registro Ollama: https://ollama.com/yuu1ch13/musasabi
