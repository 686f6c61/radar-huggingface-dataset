# Outlier-Ai/Qwen2.5-Coder-32B-Instruct-MLX-4bit

## Resumen

Qwen2.5-Coder-32B-Instruct-MLX-4bit es una conversion cuantizada a 4 bits en formato MLX del modelo Qwen/Qwen2.5-Coder-32B-Instruct, publicada por Outlier-Ai para ejecucion local en Apple Silicon (M1, M2, M3, M4) mediante el framework MLX de Apple. El modelo original es un transformer denso de 32B parametros especializado en generacion y comprension de codigo, desarrollado por el equipo Qwen de Alibaba, con soporte de instrucciones, tool calling y conversaciones multi-turno.

La relevancia de esta conversion radica en que reduce el peso en disco y en memoria del modelo a aproximadamente 18,4 GB, lo que permite ejecutar un modelo de 32B en Macs con memoria unificada de 24-32 GB sin depender de la nube. Mantiene la licencia Apache 2.0 del modelo base y la plantilla de chat original, y es compatible con `mlx-lm` 0.31.x. Es una opcion practica para desarrolladores que quieren un asistente de codigo offline y privado en hardware Apple.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen2) |
| Parametros totales | 32B (segun el modelo base Qwen2.5-Coder-32B-Instruct) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | 4-bit MLX (group size 64, simetrica) |
| Idiomas soportados | en, zh, fr, es, pt, de, it, ru, ja, ko, ar, vi, th, nl, pl |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX 4-bit), con config.json, tokenizer y chat_template.jinja |

## Arquitectura y entrenamiento

La conversion deriva del modelo base Qwen2.5-Coder-32B-Instruct, un transformer denso de la familia Qwen2 con 32.000 millones de parametros, ajustado para instrucciones y tareas de codigo. El repositorio de Outlier-Ai no modifica los pesos originales: solo cambia el formato en disco a safetensors cuantizados a 4 bits con group size 64 y cuantizacion simetrica, junto con la plantilla de chat y el tokenizer, para que sea cargable directamente con `mlx-lm`.

No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si el modelo base empleo RLHF o DPO. Tampoco se documentan innovaciones tecnicas adicionales en esta conversion mas alla de la propia cuantizacion MLX 4-bit, que reduce el espacio de memoria a costa de una ligera perdida de precision numerica respecto a los pesos en bf16/fp16.

## Capacidades

- Generacion de texto y codigo en multiples lenguajes de programacion.
- Completado de codigo (code completion) y generacion de codigo a partir de instrucciones en lenguaje natural.
- Razonamiento conversacional multi-turno con plantilla de chat tipo instruct.
- Soporte de tool calling / function calling, segun los tags del repositorio.
- Capacidades multilingues en 15 idiomas, incluido el castellano.
- Uso en modo offline y on-device sin conexion a la nube.
- Ejemplos de uso incluidos en la model card: comprobacion de numeros primos en Python, consultas SQL con JOIN y refactorizacion con deteccion de bugs.

## Casos de uso

- Asistente de codigo local en Mac: ejecutar el modelo con `mlx-lm` para autocompletar y generar funciones en Python, JavaScript o SQL sin enviar codigo a servicios externos, aprovechando la cuantizacion 4-bit para caber en memoria unificada de 24-32 GB.
- Revision y refactorizacion de codigo en el editor: integrar el modelo en un flujo de trabajo local (por ejemplo, via un plugin que invoque `mlx_lm.generate`) para detectar bugs y proponer mejoras de legibilidad, como en el ejemplo de la model card.
- Generacion de consultas SQL: traducir preguntas de negocio a SQL (por ejemplo, "top 10 usuarios por valor de compra en los ultimos 90 dias") en un entorno privado, util para equipos que no pueden subir esquemas de base de datos a la nube.
- Automatizacion de tareas de desarrollo con tool calling: conectar el modelo a herramientas locales (ejecucion de tests, lectura de ficheros) para construir agentes de codigo de un solo paso o multi-paso en pipelines de CI/CD.
- Documentacion tecnica y docstrings: generar docstrings, comentarios y documentacion a partir de fragmentos de codigo, aprovechando el soporte multilingue para documentar en castellano o en otros idiomas europeos.
- Prototipado offline en entornos sin red: usar el modelo en portatiles Mac en escenarios con conectividad limitada o requisitos de confidencialidad, como auditorias de seguridad o desarrollo en entornos aislados.
- Soporte a la ensenanza de programacion: explicar fragmentos de codigo y proponer ejercicios en castellano, con la ventaja de que el modelo corre integramente en el equipo del usuario.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni metricas equivalentes para esta conversion cuantizada.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio ocupa 18,4 GB, por lo que se recomienda al menos 24 GB de memoria unificada para cargar los pesos con margen para el contexto y el sistema; 32 GB o mas es lo aconsejable para contextos largos.
- GPU recomendadas: Apple Silicon M1, M2, M3 y M4 (MacBook Air, MacBook Pro, Mac mini, Mac Studio), segun los tags del repositorio.
- Cabe en GPU de consumo: si, en equipos Apple Silicon con memoria unificada suficiente; no esta pensado para GPUs NVIDIA en este formato.
- Opciones de despliegue: `mlx-lm` 0.31.x (linea de comandos y API Python); no se mencionan vLLM, llama.cpp, Ollama ni TGI para este repositorio concreto.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-Coder-32B-Instruct-MLX-4bit (este) | 32B | no disponible | Apache 2.0 | MLX 4-bit safetensors | Hugging Face, 236 descargas |
| Qwen/Qwen2.5-Coder-32B-Instruct (base) | 32B | no disponible | Apache 2.0 | safetensors (bf16/fp16) | Hugging Face |
| Qwen2.5-Coder-14B-Instruct-MLX-4bit (Outlier-Ai) | 14B | no disponible | Apache 2.0 | MLX 4-bit safetensors | Hugging Face, 816 descargas |
| Qwen2.5-Coder-7B-Instruct-MLX-4bit (Outlier-Ai) | 7B | no disponible | Apache 2.0 | MLX 4-bit safetensors | Hugging Face, 1.450 descargas |

La comparativa se limita a variantes de la misma familia; no se dispone de datos de rendimiento para comparar con alternativas de otros desarrolladores.

## Limitaciones y advertencias

- La cuantizacion a 4 bits introduce perdida de precision respecto al modelo base en bf16/fp16; el impacto exacto en calidad no esta documentado en la informacion disponible.
- Riesgo de alucinacion inherente a los modelos de lenguaje, especialmente en APIs o librerias poco conocidas; conviene validar el codigo generado con tests.
- La longitud de contexto no se especifica en la informacion proporcionada, por lo que no se puede garantizar el comportamiento en ventanas largas.
- El modelo esta empaquetado para Apple Silicon con MLX; no es directamente utilizable en GPUs NVIDIA ni en entornos Linux/Windows sin reconversion.
- La model card indica que la conversion no se distribuye en la app Outlier y que los numeros mencionados provienen de experimentos internos, no de tests de release.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda consultar la model card del modelo base para restricciones adicionales.
- El repositorio tiene un numero bajo de descargas (236) y likes (1), lo que reduce la evidencia comunitaria sobre su estabilidad en produccion.
- El contenido de la model card incluye promocion comercial de la app Outlier y enlaces con parametros de seguimiento; no debe interpretarse como informacion tecnica.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Outlier-Ai/Qwen2.5-Coder-32B-Instruct-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-32B-Instruct
- Conversion 7B: https://huggingface.co/Outlier-Ai/Qwen2.5-Coder-7B-Instruct-MLX-4bit
- Conversion 14B: https://huggingface.co/Outlier-Ai/Qwen2.5-Coder-14B-Instruct-MLX-4bit
- DeepSeek-R1-Distill-Qwen-7B (MLX 4-bit): https://huggingface.co/Outlier-Ai/DeepSeek-R1-Distill-Qwen-7B-MLX-4bit
- Outlier-Core-27B (MLX 4-bit): https://huggingface.co/Outlier-Ai/Outlier-Core-27B-MLX-4bit
- Outlier-Nano-4B (MLX 4-bit): https://huggingface.co/Outlier-Ai/Outlier-Nano-4B-MLX-4bit
- App Outlier: https://outlier.host/
- Benchmarks de la app Outlier: https://outlier.host/data/
