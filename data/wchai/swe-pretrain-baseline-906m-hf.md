# wchai/swe-pretrain-baseline-906m-hf

## Resumen

swe-pretrain-baseline-906m-hf es un modelo de lenguaje entrenado desde cero por Wenhao Chai (wchai) exclusivamente sobre trazas de agentes de codigo, sin preentrenamiento general y sin modelo profesor. Forma parte del proyecto SWE-PreTrain, cuyo objetivo es estudiar si un modelo pequeno puede adquirir competencias de agente de software (edicion de ficheros, ejecucion de tests, uso de herramientas) sin depender de un LLM mayor que lo destile. El modelo realiza una unica pasada sobre una mezcla de 21 fuentes de datos con ventanas de contexto de 32.768 tokens, acumulando 64,65B tokens bajo el tokenizador de Llama 3.

Arquitectonicamente es un decoder denso de estilo Qwen3 (QK-norm, RoPE, SwiGLU, lm_head sin atar) al que se anade una RMSNorm extra en la salida de cada atencion y de cada MLP. Tiene 906,1M de parametros no de embedding y 1.431,4M totales, con pesos en float32. Este repositorio es la version en formato transformers del checkpoint original `wchai/swe-pretrain-baseline-906m`, con codigo de inferencia autocontenido.

Su relevancia es experimental: sirve como linea base para medir cuanto de la capacidad agentica se puede obtener solo con datos de dominio, sin corpus web general. En la metrica Dev AgenticBPB alcanza 0,0932 sobre 495 sesiones retenidas y 25/91 en el subconjunto de SWE-bench Verified, con una sola tentativa por tarea a temperatura 0,7.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder denso estilo Qwen3 (QK-norm, RoPE, SwiGLU, lm_head sin atar, RMSNorm extra en salida de atencion y MLP) |
| Parametros totales | 1.431,4M |
| Parametros activos | no aplica (modelo denso; 906,1M no de embedding) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en float32; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible (entrenado sobre trazas de codigo y agentes; no se declara cobertura multilingue) |
| Licencia | MIT para los pesos; tokenizador bajo Meta Llama 3 Community License |
| Formato de pesos | safetensors (repo en formato transformers) y model.pt en el repo original |

## Arquitectura y entrenamiento

El modelo es un decoder transformer denso con las innovaciones habituales de la familia Qwen3: normalizacion QK para estabilizar la atencion, RoPE para posiciones, activacion SwiGLU en el MLP y cabeza de salida no atada a los embeddings. Sobre esa base, el autor anade una RMSNorm adicional a la salida de cada bloque de atencion y de cada MLP. El tokenizador es el de Llama 3, con un vocabulario de 128.256 tokens.

El entrenamiento es deliberadamente restrictivo: no hay preentrenamiento general ni destilacion desde un profesor. Se hace una sola pasada sobre la mezcla SWE-PreTrain de 21 fuentes, en ventanas de 32.768 tokens, totalizando 64,65B tokens y 61.655 pasos de entrenamiento. No se documentan fases de RLHF, DPO ni ajuste supervisado posteriores en la informacion disponible. Una limitacion tecnica relevante es que el codigo de inferencia incluido no implementa KV cache: la generacion recalcula la secuencia completa en cada paso, lo que penaliza fuertemente el throughput en contextos largos.

## Capacidades

- Generacion de texto orientada a tareas de ingenieria de software: interpretar instrucciones, localizar codigo relevante y proponer parches.
- Formato de chat especifico de SWE-PreTrain, con cabeceras de rol compatibles con el tokenizador de Llama 3.
- Uso de herramientas en el dominio de agentes de codigo (tool calls con argumentos JSON), segun la metrica AgenticBPB definida sobre argumentos de llamadas.
- Razonamiento multi-paso dentro de una sesion de agente: lectura de ficheros, edicion y verificacion mediante tests.
- Capacidad de resolver tareas de SWE-bench Verified en una fraccion de los casos (25 de 91 en el subconjunto evaluado).
- No se documentan capacidades de vision, audio, thinking mode explicito ni soporte multilingue declarado.

## Casos de uso

- Linea base de investigacion en agentes de codigo: sirve para comparar recetas de preentrenamiento desde cero frente a modelos destilados, usando Dev AgenticBPB y SWE-bench como metricas de referencia.
- Estudio de dominio estrecho: permite medir cuanto rendimiento agentico se obtiene solo con trazas de agentes, sin corpus web general, en un entorno controlado de 32.768 tokens de contexto.
- Generacion de parches en entornos de evaluacion reproducibles: el modelo puede proponerse como candidato en pipelines de evaluacion tipo SWE-bench con una tentativa por tarea y temperatura 0,7.
- Prototipado de asistentes de reparacion de tests: dado un fallo en un fichero de tests, el modelo puede generar una propuesta de cambio dentro de una sesion de agente, siempre con revision humana.
- Experimentacion academica sobre tokenizadores y formatos de chat: al usar el tokenizador de Llama 3 y un formato propio documentado, es util para estudiar el efecto del formato en el rendimiento de agentes pequenos.
- Reproduccion de resultados: el codigo de inferencia en PyTorch plano y los pesos en safetensors permiten reproducir las cifras publicadas sin dependencias de kernels personalizados.
- No se recomienda como asistente de codigo en produccion general: su entrenamiento restringido y la ausencia de KV cache lo hacen inadecuado para cargas interactivas de baja latencia.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| Dev AgenticBPB (495 sesiones Dev) | 0,0932 | Bits por byte UTF-8 sobre argumentos JSON de tool calls; menor es mejor |
| SWE-bench Verified, subset91 (pass@1) | 25 / 91 | Una tentativa por tarea, temperatura 0,7 |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni comparaciones numericas directas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia en float32: aproximadamente 5,7 GB solo para pesos, mas activaciones; el repo ocupa 5,7 GB.
- En bfloat16 (activaciones en CUDA, como en entrenamiento y evaluacion) los pesos pueden reducirse a unos 2,9 GB, aunque los pesos publicados son float32.
- GPU recomendadas: una RTX 4090 (24 GB) o A100/H100 son suficientes por memoria; cualquier GPU consumer con 8-12 GB puede alojar los pesos, pero el calculo sin KV cache limita el throughput.
- Cabe en GPU consumer: si, en tarjetas con al menos 8 GB para pesos en float32 y margen para activaciones.
- Opciones de despliegue: transformers con `trust_remote_code=True` y el codigo incluido (`modeling_swe_pretrain.py`); no se documentan soportes para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la ausencia de KV cache implica recalcular la secuencia completa en cada token generado, lo que degrada el rendimiento en contextos largos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| swe-pretrain-baseline-906m-hf | 1.431,4M totales (906,1M no embedding) | 32.768 | Preentrenamiento desde cero solo con trazas de agentes | MIT (pesos); tokenizador Llama 3 | Hugging Face |
| Qwen3 (variantes pequenas) | no disponible en la informacion | no disponible | Preentrenamiento general + postentrenamiento | no disponible | no disponible |
| Llama 3 (variantes pequenas) | no disponible en la informacion | no disponible | Preentrenamiento general | Meta Llama 3 Community License | no disponible |

No se dispone en la informacion proporcionada de datos numericos comparables de parametros, contexto o rendimiento de alternativas; la comparativa se limita a la categoria y el enfoque.

## Limitaciones y advertencias

- Entrenado sin preentrenamiento general: el conocimiento del mundo y el rendimiento fuera del dominio de agentes de codigo son previsiblemente muy limitados.
- Riesgo de alucinacion en parches y llamadas a herramientas: el modelo puede generar argumentos JSON o cambios de codigo plausibles pero incorrectos; requiere verificacion con tests.
- Sin KV cache en el codigo de inferencia: la generacion es lenta en secuencias largas y no apta para cargas interactivas.
- Cobertura multilingue no declarada: el uso en idiomas distintos del ingles no esta garantizado.
- Licencia mixta: los pesos son MIT, pero el tokenizador esta bajo Meta Llama 3 Community License, con obligaciones adicionales para uso comercial; revisar `LICENSE-Llama-3.txt` y `NOTICE-Llama-3.txt`.
- Formato de chat propio: el modelo espera el formato SWE-PreTrain documentado en `docs/DATA_FORMAT.md`; usarlo con otros formatos degrada los resultados.
- Resultados de SWE-bench limitados a un subconjunto de 91 tareas y una sola tentativa: no deben extrapolarse a rendimiento general en produccion.
- Sin datos publicados de sesgos, toxicidad ni evaluaciones de seguridad.

## Enlaces

- Hugging Face: https://huggingface.co/wchai/swe-pretrain-baseline-906m-hf
- Checkpoint original: https://huggingface.co/wchai/swe-pretrain-baseline-906m
- Blog: https://wenhaochai.com/blogs/swe-pretrain.html
- Experimentos: https://wenhaochai.com/exps/swe-pretrain.html
- Codigo y datos: https://github.com/wenhaochai/swe-pretrain
- Foro del proyecto: https://github.com/wenhaochai/swe-pretrain-swarm
