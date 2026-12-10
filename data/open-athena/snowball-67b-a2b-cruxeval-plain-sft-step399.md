# open-athena/Snowball-67B-A2B-CruxEval-Plain-SFT-Step399

## Resumen

Snowball-67B-A2B-CruxEval-Plain-SFT-Step399 es un checkpoint de ajuste fino supervisado (SFT) publicado por el proyecto open-athena dentro del ecosistema Marin. Se trata del brazo "plain SFT" de un experimento de destilación con un único experto: el modelo base (el estudiante B, Snowball-67B-A2B-10T-Mixed-RLVR-Sync-Step92) se ajusta sobre la primera muestra generada por el experto E para cada uno de los 1.600 prompts de CruxEval, sin filtrar por corrección. El resultado es un modelo de 67.078.882.816 parámetros totales con arquitectura MoE dispersa (denominada grug_moe en el ecosistema Marin).

El interés del checkpoint es metodológico: forma parte de un estudio controlado sobre destilación de un solo experto y su transferencia a tareas de razonamiento y código, con evaluación congelada mediante Evalchemy y vLLM. El checkpoint seleccionado corresponde al paso 399 de entrenamiento, tras 4 épocas (400 actualizaciones de batch 16) sobre 32 H100, con un coste declarado de 61,6 H100-hora.

La relevancia práctica es acotada: es un artefacto de investigación con 18 descargas y sin pipeline declarado, pensado para reproducir y auditar el experimento más que para despliegue en producción. La licencia Apache 2.0 facilita su reutilización, pero la información pública sobre idiomas, cuantizaciones y formato más allá de safetensors es escasa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE dispersa (tag grug_moe, ecosistema Marin); transformer con mezcla de expertos |
| Parametros totales | 67.078.882.816 |
| Parametros activos | no disponible (la nomenclatura A2B sugiere del orden de 2B activos, sin confirmacion en la model card) |
| Longitud de contexto | 32.768 tokens en evaluacion; contexto nativo de entrenamiento no disponible |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors sin cuantizar) |
| Idiomas soportados | no disponible (heredados del tokenizer y chat template del modelo base B) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (shards), con config.json, generation_config.json, tokenizer y chat_template.jinja |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del estudiante B (Snowball-67B-A2B-10T-Mixed-RLVR-Sync-Step92, commit fdc3c3c5), un MoE de 67B parámetros totales. La receta de SFT es explícita: AdamW con LR 1e-6, betas 0.9/0.999, weight decay 0, grad clip 1.0, bias del router congelado, 4 épocas (400 actualizaciones de batch 16), entrenado con Levanter sobre 32 H100 (61,6 H100-hora). El tokenizer y la plantilla de chat son los del modelo B, sin modificar.

Los datos de entrenamiento son la primera muestra del experto E para cada uno de los 1.600 prompts de CruxEval, incluyendo las respuestas incorrectas (de ahí "plain", frente a variantes filtradas por corrección). No se documenta el volumen total de tokens ni la composición del dataset más allá de esta descripción. No se menciona RLHF ni DPO en esta etapa; el modelo base ya incorpora una fase previa de RLVR ("Mixed-RLVR") según su nombre. La innovación destacable es el diseño experimental de destilación de un único experto con evaluación congelada y comparaciones pareadas documentadas.

## Capacidades

- Generación de texto y razonamiento de propósito general, heredados del modelo base.
- Razonamiento matemático: puntuaciones de 94,0 en GSM8K y 92,6 en MATH500 con el evaluador congelado.
- Generación y razonamiento sobre código: CruxEval con media de dos pasadas de 73,9 / 72,0.
- Modo "thinking" activado durante la evaluación (etiquetas think en la plantilla de chat).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible; los idiomas dependen del tokenizer del modelo base.
- Capacidades especiales (visión, audio): no disponible; no se documentan.

## Casos de uso

- Investigación en destilación de modelos: reproducir el experimento de un solo experto con los mismos datos (1.600 prompts de CruxEval) y comparar con las variantes filtradas por corrección del mismo proyecto.
- Evaluación de metodologías de SFT: usar el checkpoint como referencia controlada para medir el efecto de incluir muestras incorrectas en el conjunto de entrenamiento.
- Razonamiento matemático en pipelines de verificación: con 94,0 en GSM8K y 92,6 en MATH500, es adecuado para generar soluciones paso a paso que luego se validan con un verificador simbólico.
- Generación de código en tareas de completado y reparación: los resultados de CruxEval (73,9 / 72,0) lo hacen útil para experimentos de síntesis de código y evaluación de salidas, no tanto para producción crítica.
- Estudio de la dinámica de checkpoints: al ser un paso concreto (399) de una serie, sirve para analizar cómo evoluciona el rendimiento a lo largo del entrenamiento.
- Base para ajustes posteriores: al estar en safetensors y con licencia Apache 2.0, puede servir como punto de partida para SFT o DPO específicos de dominio en entornos de investigación.
- Auditoría de artefactos de entrenamiento: el modelo incluye procedencia verificada por sha256 y un informe de experimento con contabilidad de GPU-hora, útil para trabajos de reproducibilidad.

## Benchmarks y rendimiento

Evaluador congelado: Evalchemy (commit ae362881), vLLM sobre H100x8, contexto de 32.768 tokens, límite de generación de 30.720 tokens, thinking activado, muestreo sin semilla a temperatura 1.0.

| Benchmark | Resultado |
|---|---|
| CruxEval (media de dos pasadas) | 73,9 / 72,0 |
| GSM8K | 94,0 |
| MATH500 | 92,6 |

No se han publicado en la información disponible resultados comparativos con otros modelos en estos mismos benchmarks, ni desgloses por categoría.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Con 67.078.882.816 parámetros en safetensors, en BF16 el peso ronda los 134 GB, por lo que requiere al menos 2 GPU de 80 GB o una configuración multi-GPU equivalente; con cuantización a 8 bits bajaría a unos 67 GB y a 4 bits a unos 34 GB, aunque no se publican ficheros GGUF ni cuantizaciones oficiales.
- GPU recomendadas: H100 (la evaluación se hizo con H100x8) y A100 de 80 GB en configuraciones multi-GPU. No se documenta soporte verificado en RTX 4090.
- ¿Cabe en GPU de consumo? No en su formato actual de safetensors BF16; requeriría cuantización propia no publicada.
- Opciones de despliegue: vLLM es la vía validada por el autor para evaluación. llama.cpp, Ollama y TGI no están documentados para este checkpoint y requerirían conversión a GGUF.
- Latencia y throughput: no disponibles; el autor solo reporta el coste de entrenamiento (61,6 H100-hora), no métricas de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Snowball-67B-A2B-CruxEval-Plain-SFT-Step399 | 67,1B | 32.768 en evaluacion | Apache 2.0 | Hugging Face, 18 descargas |
| Snowball-67B-A2B-10T-Mixed-RLVR-Sync-Step92 (base) | 67,1B (mismo estudiante B) | no disponible | Apache 2.0 (segun el modelo derivado) | Hugging Face |
| Variantes filtradas por correccion del mismo experimento | 67,1B | 32.768 en evaluacion | Apache 2.0 | Referenciadas en el informe del issue 9920 |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada, por lo que no es posible una comparación cuantitativa de rendimiento. Tampoco se identifican alternativas externas de la misma categoría con datos verificables.

## Limitaciones y advertencias

- Es un artefacto de investigación con muy baja adopción (18 descargas, 0 likes); no hay evidencia de uso en producción ni de robustez fuera de los benchmarks evaluados.
- El entrenamiento incluye respuestas incorrectas del experto E sin filtrar, lo que puede reforzar errores de razonamiento y aumentar el riesgo de alucinación en dominios fuera de CruxEval, GSM8K y MATH500.
- Sesgos conocidos: no documentados en la model card; al no declararse idiomas soportados, el comportamiento multilingüe es incierto.
- La longitud de contexto validada es de 32.768 tokens solo en evaluación; no se especifica el contexto nativo de entrenamiento ni garantías más allá de ese límite.
- No se publican cuantizaciones oficiales (GGUF, AWQ, GPTQ); desplegarlo en hardware limitado exige convertir y validar los pesos por cuenta propia.
- El checkpoint corresponde al paso 399 de una serie; no se documenta si es el mejor de la serie ni qué criterio de selección se aplicó más allá de la denominación "selected checkpoint".
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías y la model card incluye una cláusula de uso ético y responsable que conviene revisar antes de integrarlo.
- El origen S3 fue eliminado el 2026-10-17; la reproducibilidad depende de los pesos en Hugging Face y de la verificación por sha256 frente al commit 3e34be3f.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/open-athena/Snowball-67B-A2B-CruxEval-Plain-SFT-Step399
- Modelo base: https://huggingface.co/open-athena/Snowball-67B-A2B-10T-Mixed-RLVR-Sync-Step92/tree/fdc3c3c5fff489d3fb04dcbc2387c179b1bf3fab
- Informe del experimento (issue de Marin): https://github.com/marin-community/marin/issues/9920
- Comentario con el informe detallado: https://github.com/marin-community/marin/issues/9920#issuecomment-6076348127
- Evaluador Evalchemy (commit congelado): https://github.com/marin-community/evalchemy/commit/ae362881cf53f869a6ad52c8a59fa17343c0b5f8
