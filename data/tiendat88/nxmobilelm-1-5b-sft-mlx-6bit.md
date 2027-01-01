# Tiendat88/NxMobileLM-1.5B-SFT-mlx-6bit

## Resumen

NxMobileLM-1.5B-SFT-mlx-6bit es una cuantizacion de 6 bits en formato MLX del modelo NTQAI/NxMobileLM-1.5B-SFT, orientada a la inferencia en chips Apple Silicon mediante la libreria mlx-lm. La conversion la ha realizado el usuario de Hugging Face Tiendat88 y no tiene vinculacion con los autores originales del modelo base. El repositorio ocupa 1,3 GB (1,25 GB segun la model card) y se distribuye como safetensors bajo licencia MIT.

El modelo subyacente emplea una arquitectura qwen2, esta afinado para generacion de texto conversacional (SFT) y cubre cuatro idiomas: ingles, japones, coreano y vietnamita. La relevancia de esta variante concreta reside en que reduce el peso de 3,09 GB del original a 1,25 GB, lo que permite ejecutar un modelo de 1,5 B de parametros en portatiles y equipos de sobremesa con Apple Silicon sin GPU dedicada. La model card reporta metricas de deriva frente al original medidas sobre 13.797 tokens de vietnamita del conjunto FLEURS, y documenta un cambio de configuracion para corregir el criterio de parada de generacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo qwen2 (segun tag `qwen2` del repositorio) |
| Parametros totales | 1,5 B (segun el nombre del modelo; no verificado de forma independiente) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX de 6 bits (existe tambien una version MLX de 8 bits del mismo autor) |
| Idiomas soportados | Ingles (en), japones (ja), coreano (ko), vietnamita (vi) |
| Licencia | MIT |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

La ficha del repositorio solo indica mediante metadatos que la familia del modelo base es qwen2, una arquitectura transformer con atencion completa y mecanismos estándar de decodificacion autoregresiva. No se publican en la informacion disponible detalles sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF, DPO u otras tecnicas de alineacion, ni innovaciones especificas del modelo base. El sufijo "SFT" del nombre indica una fase de ajuste fino supervisado sobre una base previa, pero no se detalla el procedimiento.

La conversion a MLX de 6 bits no modifica el entrenamiento: aplica cuantizacion de pesos de 6 bits compatible con mlx-lm para Apple Silicon. Segun la model card, la cuantizacion introduce una deriva medible frente al modelo original en vietnamita: la perplejidad pasa de 21,20 a 21,55, la divergencia KL es 0,0214 y la coincidencia top-1 de token predicho es del 92,2 %. Para la variante de 8 bits del mismo autor, la perplejidad es 21,23, la KL 0,0015 y la coincidencia top-1 del 97,9 %. Ademas, la conversion anade `<|endoftext|>` a `eos_token_id`, porque la configuracion original lo omitia y la generacion no terminaba tras la respuesta.

## Capacidades

- Generacion de texto conversacional en ingles, japones, coreano y vietnamita, con plantilla de chat aplicable mediante `tokenizer.apply_chat_template`.
- Ejecucion local en Apple Silicon a traves de la libreria mlx-lm (API `load`/`generate` y modo interactivo `mlx_lm.chat`).
- Ajuste fino supervisado orientado a dialogos; el ejemplo de la model card muestra una pregunta simple de conocimiento general en vietnamita.
- No se documentan capacidades de vision, audio, tool calling, function calling, razonamiento en multiples pasos ni modo de pensamiento en la informacion disponible.
- No se documentan ventanas de contexto extendidas ni mecanismos de decodificacion especulativa.

## Casos de uso

- Asistente conversacional local en Mac: el modelo puede ejecutarse en bucle interactivo con `mlx_lm.chat` para prototipar un chatbot en un portatil Apple Silicon sin GPU dedicada, aprovechando que el paquete de pesos ocupa 1,25 GB.
- Atencion al cliente en vietnamita: la model card valida la calidad de la cuantizacion sobre texto vietnamita con 92,2 % de coincidencia top-1 respecto al original, por lo que es util para asistentes de soporte en ese idioma sobre hardware modesto.
- Procesamiento por lotes de texto en equipos de escritorio: la API de Python de mlx-lm permite integrar el modelo en scripts de generacion sobre Macs de desarrollo sin coste de API externa.
- Traduccion y asistencia multilingue entre ingles y lenguas asiaticas: el modelo declara soporte de en, ja, ko y vi, con especial atencion al vietnamita en las evaluaciones publicadas.
- Prototipado de aplicaciones de chat antes de pasar a un modelo mayor: al ser una cuantizacion del modelo SFT original con deriva acotada, permite validar plantillas de prompt y flujos conversacionales en local.
- Experimentacion educativa con cuantizacion MLX: la documentacion compara pesos originales, 8 bits y 6 bits con metricas de perplejidad y KL, lo que resulta util para estudiar el impacto de la cuantizacion en un modelo de 1,5 B.
- Despliegue en entornos sin conexion en equipos Apple: al ser un repositorio safetensors autocontenido con licencia MIT, se puede descargar una vez y ejecutar en local en un equipo Mac de desarrollo.

## Benchmarks y rendimiento

La model card reporta los siguientes datos medidos sobre 13.797 tokens de texto vietnamita procedente de frases del conjunto de test FLEURS, comparando la cuantizacion con el modelo original. Son metricas de deriva frente al original, no de calidad de respuesta.

| Version | Tamano | Perplejidad (menor es mejor) | KL (menor es mejor) | Coincidencia top-1 (mayor es mejor) |
|---|---|---|---|---|
| Original NTQAI/NxMobileLM-1.5B-SFT | 3,09 GB | 21,20 | no disponible | no disponible |
| MLX 8 bits | 1,64 GB | 21,23 | 0,0015 | 97,9 % |
| MLX 6 bits (esta ficha) | 1,25 GB | 21,55 | 0,0214 | 92,2 % |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, y las metricas anteriores no se han medido para idiomas distintos del vietnamita.

## Requisitos de hardware

- Tamano en disco de los pesos: 1,25 GB para la cuantizacion de 6 bits; el repositorio completo ocupa 1,3 GB.
- Plataforma: orientado a Apple Silicon mediante MLX. No se documenta ejecucion en CUDA, ROCm ni CPU generica.
- VRAM estimada: no se publica una cifra concreta; por el tamano de pesos (1,25 GB) mas la cache de contexto y las activaciones, la carga completa en memoria unificada seria de orden de 2-3 GB, pero es una estimacion no verificada en la informacion disponible.
- Equipos compatibles: Macs con chip de la serie M de Apple; no hay datos publicados sobre modelos concretos recomendados.
- Templates de despliegue: exclusivamente mlx-lm (`mlx_lm.chat` o la API de Python `load`/`generate`). No se documentan vLLM, llama.cpp, Ollama, TGI ni otros motores.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Formato / cuantizacion | Tamano | Idioma principal evaluado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| NTQAI/NxMobileLM-1.5B-SFT | 1,5 B | safetensors original | 3,09 GB | vietnamita | MIT | Hugging Face |
| Tiendat88/NxMobileLM-1.5B-SFT-mlx-8bit | 1,5 B | MLX 8 bits | 1,64 GB | vietnamita | MIT | Hugging Face |
| Tiendat88/NxMobileLM-1.5B-SFT-mlx-6bit | 1,5 B | MLX 6 bits | 1,25 GB | vietnamita | MIT | Hugging Face |

No se han identificado en la informacion disponible modelos externos de la misma categoria y tamano con los que establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- La conversion es comunitaria (Tiendat88) y no esta respaldada por los autores originales de NTQAI/NxMobileLM-1.5B-SFT; los fallos de la cuantizacion deben reportarse frente a la version original.
- Las metricas de deriva (perplejidad 21,55, KL 0,0214, coincidencia top-1 92,2 %) se han medido unicamente sobre vietnamita; el impacto de la cuantizacion en ingles, japones y coreano no esta documentado.
- El modelo base tiene 1,5 B de parametros, por lo que cabe esperar una tasa apreciable de alucinaciones y menor precision en razonamiento, matematicas y tareas de conocimiento que modelos de mayor tamano; no se ha publicado ninguna evaluacion en esa direccion.
- Los sesgos del modelo original se heredan; la model card no documenta un analisis de sesgos.
- El soporte de contexto no esta documentado, por lo que no debe asumirse una ventana mayor que la del modelo base sin verificacion.
- La conversion modifica la configuracion del modelo base al anadir `<|endoftext|>` a `eos_token_id`; integraciones que dependan de la configuracion original deben revisar este cambio.
- La licencia MIT permite uso comercial y modificacion sin restricciones documentadas, pero la informacion sobre el modelo base y su procedencia de datos de entrenamiento no se detalla en esta ficha.
- No hay constancia de que el repositorio se ejecute en plataformas distintas de Apple Silicon.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Tiendat88/NxMobileLM-1.5B-SFT-mlx-6bit
- Modelo original: https://huggingface.co/NTQAI/NxMobileLM-1.5B-SFT
- Variante MLX de 8 bits: https://huggingface.co/Tiendat88/NxMobileLM-1.5B-SFT-mlx-8bit
- Libreria mlx-lm: https://github.com/ml-explore/mlx-lm
- Documentacion de MLX: no disponible
