# PeerReveal/PeerReveal-Generator-NatureComm

## Resumen

PeerReveal-Generator-NatureComm es un modelo de generacion de texto afinado a partir de Qwen/Qwen3.5-9B por el grupo PeerReveal (autores Zi Li, Andre V. Duarte y Lei Li, Laboratorio Lei Li). Su proposito es generar revisiones por pares (peer reviews) de articulos de Nature Communications que resulten dificiles de detectar como generadas por IA por un panel de detectores. Se trata, por tanto, de un modelo adversarial disenado como fuente de datos de entrenamiento para sistemas de deteccion de texto generado por IA en el contexto de la revision cientifica.

El modelo se entrena con GRPO (Group Relative Policy Optimization) sobre el modelo base Qwen3.5-9B, en la iteracion 39 del bucle adversarial descrito en el articulo arXiv:2611.33555. Su relevancia radica en que sirve como generador adversario para investigar y mejorar la deteccion de revisiones escritas por IA, un problema creciente en la integridad editorial cientifica. Los pesos se distribuyen en formato Hugging Face (safetensors) y son compatibles con Transformers, vLLM y SGLang.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-9B; detalles internos no disponibles) |
| Parametros totales | No disponible (el recuento de parametros del repo no esta verificado; no se infiere del tamano de pesos) |
| Parametros activos | No aplica / no disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato Hugging Face) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B, un transformer de la familia Qwen3.5, y se afina mediante GRPO, un metodo de optimizacion por politica con recompensas de grupo. El objetivo de entrenamiento es adversarial: las revisiones generadas se evaluan con un panel de detectores de texto IA, y la recompensa favorece las revisiones que los detectores clasifican como dificiles de identificar como generadas por IA. La version publicada corresponde a la iteracion 39 de este proceso, segun la model card.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases adicionales de RLHF o DPO mas alla del propio GRPO. El modelo esta especializado en el dominio de revisiones por pares de articulos de Nature Communications y en idioma ingles. El codigo de entrenamiento, la configuracion y los recursos asociados estan disponibles en el repositorio GitHub LeiLiLab/PeerReveal-AI-Text-Detection, en el directorio `adversarial/`.

## Capacidades

- Generacion de revisiones por pares en ingles para articulos de Nature Communications, con estilo y estructura propios de una revision cientifica.
- Generacion de texto adversarial optimizada para evadir detectores de texto generado por IA (panel de detectores).
- Capacidades heredadas del modelo base Qwen3.5-9B (generacion de texto general, razonamiento y codigo) no estan documentadas especificamente para este afinado.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles segun la model card.
- Modo de razonamiento (thinking): no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion en deteccion de texto IA: generar revisiones adversariales para entrenar y evaluar detectores de revisiones escritas por IA, tal como propone el articulo PeerReveal. El modelo esta disenado explicitamente como fuente de datos adversarial.
- Evaluacion de robustez de detectores: usar las revisiones generadas como conjunto de prueba para medir la tasa de falsos negativos de detectores comerciales o academicos en el dominio de revision por pares.
- Estudio de integridad editorial: analizar que caracteristicas estilisticas de las revisiones generadas las hacen mas o menos detectables, para informar politicas editoriales.
- Benchmarking de modelos generadores en dominio cientifico: comparar la calidad y detectabilidad de revisiones generadas por distintos modelos base frente a este generador afinado.
- Analisis de sesgos de detectores: comprobar si los detectores penalizan sistematicamente ciertos estilos de escritura cientifica (por ejemplo, revisiones concisas o muy tecnicas) al enfrentarlos a este generador.
- Reproducibilidad de investigacion: replicar los experimentos del articulo arXiv:2611.33555 con los pesos publicados y el codigo del repositorio `adversarial/`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni metricas de deteccion cuantitativas para esta iteracion concreta.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El tamano del repo es de 19,3 GB, lo que da una cota inferior aproximada del espacio en disco de los pesos en safetensors, pero no se infiere la VRAM necesaria a partir de ese dato.
- GPU recomendadas: no disponible. Al ser un modelo derivado de Qwen3.5-9B, se espera que requiera GPUs de gama alta (por ejemplo, A100, H100) o GPUs de consumo con cuantizacion, pero no hay datos confirmados en la informacion proporcionada.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: Transformers, vLLM y SGLang, segun la model card. No se menciona soporte de llama.cpp ni Ollama.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PeerReveal-Generator-NatureComm | No disponible | No disponible | No disponible | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-9B (modelo base) | 9B (segun nombre) | No disponible | No disponible | No disponible en la informacion | Hugging Face |
| Alternativas de generacion adversarial de revisiones | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas de la misma categoria. El unico comparable directo identificable es el modelo base Qwen/Qwen3.5-9B, del que este modelo es un afinado con GRPO adversarial.

## Limitaciones y advertencias

- Uso restringido: la model card indica explicitamente que se publica para investigacion en deteccion de revisiones escritas por IA y que no debe usarse para escribir revisiones en procesos reales de revision por pares.
- Sesgos conocidos: no disponibles en la informacion proporcionada; al estar entrenado sobre revisiones de Nature Communications, puede reflejar sesgos de ese dominio y estilo editorial.
- Riesgo de alucinacion: no documentado; como modelo generativo de texto, es susceptible de generar contenido factualmente incorrecto, especialmente en afirmaciones tecnicas sobre articulos.
- Limitaciones de contexto e idioma: solo ingles; longitud de contexto no disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la model card restringe el uso a investigacion en deteccion; conviene respetar esa indicacion etica aunque la licencia no la imponga legalmente.
- Caveat para produccion: el modelo esta optimizado para evadir detectores, por lo que su uso en produccion para generar revisiones reales seria contrario al proposito declarado y podria tener implicaciones de integridad academica.
- El recuento de parametros del repositorio no esta verificado; no se deben inferir tamanos de pesos ni requisitos de VRAM a partir de el.

## Enlaces

- Hugging Face: https://huggingface.co/PeerReveal/PeerReveal-Generator-NatureComm
- Articulo: https://arxiv.org/abs/2611.33555
- Repositorio GitHub: https://github.com/LeiLiLab/PeerReveal-AI-Text-Detection
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
