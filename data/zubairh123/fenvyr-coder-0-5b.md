# zubairH123/fenvyr-coder-0.5b

## Resumen

Fenvyr Coder 0.5B es un ajuste fino de Qwen/Qwen2.5-Coder-0.5B-Instruct orientado a la reparacion automatica de programas (bug fixing y program repair). Lo desarrolla zubairH123 como modelo base del asistente de programacion gratuito Fenvyr, y su proposito es corregir codigo erroneo de forma local, sin conexion a internet, en un portatil modesto.

El modelo parte de un transformer decoder-only de 494 millones de parametros con 0,5B de tamano nominal. Se distribuye unicamente en formato GGUF para su uso con llama.cpp y Fenvyr, con cuantizacion Q4_K_M para reducir el peso a aproximadamente 0,4 GB. La licencia es Apache 2.0, lo que permite uso comercial sin restricciones adicionales.

Su relevancia ahora es practica: demuestra que un ajuste LoRA muy economico (rank 16, unos 25 minutos en dos GPU T4) sobre un modelo de 0,5B puede multiplicar por casi cuatro la tasa de reparaciones correctas en Python (de 11/164 a 63/164 en HumanEvalPack) y por doce en JavaScript (de 4/163 a 49/163), manteniendo la inferencia completamente offline y en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen2.5-Coder-0.5B-Instruct); no disponible el detalle de atencion y capas |
| Parametros totales | 494.032.768 (0,5B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (unica variante publicada en la model card) |
| Idiomas soportados | no disponible (la model card no declara lista de idiomas; los ejemplos de entrenamiento son codigo en varios lenguajes) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer decoder-only de Qwen2.5-Coder-0.5B-Instruct y se ha afinado con LoRA de rango 16 sobre 11.948 ejemplos recorridos dos veces, en unos 25 minutos sobre dos GPU NVIDIA T4 en Kaggle. El conjunto de entrenamiento combina pequenos commits de correccion de errores en C, C++, Rust, Go, JavaScript, React, TypeScript, Python y Java procedentes de CommitPackFT (licencia MIT), junto con programas de Python de MBPP (licencia CC-BY-4.0) que se rompieron deliberadamente. La perdida en ejemplos no vistos bajo de 0,185 a 0,102 tras el ajuste.

No se documenta ningun cambio en la arquitectura base, ni uso de decodificacion especulativa, atencion lineal o tecnicas de RLHF/DPO. El ajuste es puramente supervisado (SFT mediante LoRA) y el notebook de Kaggle publicado por el autor recoge todos los pasos del proceso.

## Capacidades

- Generacion de texto y conversacion de un solo turno o multi-turno en formato chat (tag conversational y endpoints_compatible).
- Reparacion de codigo con errores en Python y JavaScript, con resultados medidos en HumanEvalPack y en 24 tareas reservadas de Fenvyr.
- Correccion de pequeños diffs y commits en C, C++, Rust, Go, JavaScript, React, TypeScript, Python y Java (los lenguajes de CommitPackFT usados en el entrenamiento), aunque no hay evaluacion publicada para C, C++, Java, TypeScript ni React.
- Uso en modo offline con llama.cpp y con el asistente Fenvyr, sin dependencias de red.
- Integracion como backend de texto en pipelines compatibles con GGUF (llama.cpp, Fenvyr y cualquier programa que abra ficheros GGUF).
- Capacidades de razonamiento extendido, tool calling, function calling, agentes o vision: no disponibles o no documentadas en la model card.

## Casos de uso

- Reparacion local de errores en scripts Python y JavaScript: el modelo recibe el fragmento de codigo con el error y devuelve una version corregida, con la ventaja de que funciona sin conexion y en un portatil basico gracias a su peso de 0,4 GB en Q4_K_M.
- Asistente integrado en Fenvyr para developers: el flujo `fenvyr` + `/model fenvyr-coder-0.5b` permite sustituir el modelo por defecto en el asistente, que verifica cada propuesta con el compilador o los tests reales antes de aplicarla.
- Pre-verificacion de parches en pipelines CI: puede usarse como primer filtro para proponer correcciones de commits pequenos antes de pasar a un modelo mayor o a revision humana, reduciendo el coste computacional.
- Educacion y ensenanza de programacion: el modelo puede senalar y corregir errores en ejercicios cortos de Python y JavaScript de forma privada, sin enviar el codigo a servicios en la nube.
- Limpieza masiva de repositorios heredados: aplicar el modelo sobre conjuntos de diffs o commits historicos en C, C++, Go, Rust o Java (los lenguajes del dataset de entrenamiento) para generar propuestas de reparacion que luego se validan con los tests del proyecto.
- Prototipado en entornos con restricciones de conectividad (aulas, laboratorios, entornos air-gapped): al correr con llama.cpp y GGUF, no requiere descargas en tiempo de ejecucion y encaja en ordenadores sin GPU dedicada.
- Generacion de tests o ejemplos de codigo con errores para entrenamiento interno: los datos de MBPP rotos de forma deliberada que se usaron en el entrenamiento sugieren que el modelo puede servir para crear pares bug/fix en procesos de evaluacion de otros modelos.

## Benchmarks y rendimiento

Los unicos resultados publicados en la model card son las tasas de reparacion correcta (un intento, mismo prompt) frente al modelo base Qwen2.5-Coder-0.5B-Instruct:

| Benchmark | Qwen2.5-Coder-0.5B-Instruct | Fenvyr Coder 0.5B |
|---|---|---|
| HumanEvalPack, Python (reparados de 164) | 11/164 | 63/164 |
| HumanEvalPack, JavaScript (reparados de 163) | 4/163 | 49/163 |
| Fenvyr, 24 tareas reservadas, varios intentos | 14/24 | 18/24 |
| Total en 327 programas (un intento) | 15/327 | 112/327 |

Ademas, la model card senala que el ajuste hizo pasar 100 programas de incorrectos a correctos y 3 de correctos a incorrectos en el conjunto de evaluacion. No se han publicado resultados de benchmark para MMLU, GSM8K, HumanEval clasico ni para C, C++, Java, TypeScript o React.

## Requisitos de hardware

- VRAM estimada: aproximadamente 0,5-1 GB para inferencia en Q4_K_M, suficiente para cualquier GPU reciente y tambien para CPU.
- GPU recomendadas: cualquier GPU consumer con >= 1 GB de VRAM (por ejemplo, NVIDIA RTX 3050 o GTX 1650), asi como Jetson y Apple Silicon en modo Metal de llama.cpp. No requiere A100 ni H100.
- Cabe en GPU de consumo basica: si, incluida la mayoria de iGPU modernas al usar llama.cpp en Q4_K_M.
- Opciones de despliegue: llama.cpp y cualquier runtime que abra GGUF (llama.cpp CLI, servidores compatibles con la API de OpenAI, y el asistente Fenvyr via `npm install -g fenvyr`). El repo del modelo pesa 0,4 GB.
- Latencia y throughput estimados: no disponibles; el autor solo documenta que el entrenamiento LoRA completo tomo 25 minutos en dos GPU T4.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Rendimiento en reparacion | Disponibilidad |
|---|---|---|---|---|---|
| Fenvyr Coder 0.5B | 0,5B | no disponible | Apache 2.0 | 63/164 Python, 49/163 JavaScript (HumanEvalPack) | Solo GGUF |
| Qwen2.5-Coder-0.5B-Instruct (base) | 0,5B | no disponible | Apache 2.0 | 11/164 Python, 4/163 JavaScript (misma evaluacion) | Safetensors + GGUF en el Hub |
| Qwen2.5-Coder-1.5B-Instruct | 1,5B | no disponible | Apache 2.0 | no evaluado con el mismo protocolo de reparacion | Safetensors + GGUF |
| modelos generales de ~0,5B (p.ej. familia Qwen2.5-0.5B) | 0,5B | no disponible | Apache 2.0 | no disponible para reparacion | Safetensors + GGUF |

La ventaja especifica de Fenvyr Coder 0.5B es la mejora de casi cuatro veces en HumanEvalPack Python y de doce veces en JavaScript respecto a su modelo base, manteniendose en el mismo tamano. La contrapartida es que solo se publica la cuantizacion Q4_K_M, no hay versiones en safetensors ni Q5/Q6/Q8, y no se compara con modelos mayores en el mismo protocolo.

## Limitaciones y advertencias

- El autor advierte que el modelo puede equivocarse y sonar seguro; recomienda validar cada cambio con el compilador o los tests del proyecto o dejar que Fenvyr lo haga.
- La evaluacion publicada solo cubre Python y JavaScript; no hay mediciones para C, C++, Java, TypeScript ni React pese a estar incluidos en el entrenamiento.
- Los programas evaluados son cortos; los proyectos reales son mas dificiles de corregir.
- En el ajuste se repararon 100 programas pero se rompieron 3, es decir, existe regresion en una pequena fraccion de los casos.
- La model card no declara lista de idiomas soportados ni longitud de contexto; para entornos que dependan de un contexto amplio, no hay datos publicados.
- Sesgos conocidos del modelo: no disponibles; al heredarse de Qwen2.5-Coder-0.5B-Instruct, los sesgos del modelo base pueden persistir sin que se documenten aqui.
- Riesgo de alucinacion: el autor lo confirma y recomienda uso con verificacion, especialmente en sustituciones de codigo en produccion.
- Restricciones de licencia: Apache 2.0 permite uso comercial y modificacion con atribucion; los datasets usados (CommitPackFT MIT, MBPP CC-BY-4.0) exigen conservar sus avisos.
- En la fecha de la ficha el modelo tiene 0 descargas y 0 likes en el Hub y fue modificado en 2026-12-30, por lo que su adopcion comunitaria es inexistente y el soporte a largo plazo no esta garantizado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zubairH123/fenvyr-coder-0.5b
- GGUF Q4_K_M: https://huggingface.co/zubairH123/fenvyr-coder-0.5b/resolve/main/fenvyr-coder-0.5b-q4_k_m.gguf
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-0.5B-Instruct
- Repositorio Fenvyr: https://github.com/Zubair-hussain/FENVYR
- Notebook de entrenamiento: https://www.kaggle.com/code/zubairhussain786/fenvyr-coder-0-5b
- Dataset CommitPackFT: https://huggingface.co/datasets/bigcode/commitpackft
- Dataset MBPP: https://huggingface.co/datasets/google-research-datasets/mbpp
