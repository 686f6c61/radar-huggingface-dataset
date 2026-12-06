# qda-lab/QDA-Qwen4-35B-A3B-Q4-GGUF

## Resumen

QDA-Qwen4-35B-A3B-Q4-GGUF es una cuantización en formato GGUF del modelo Qwen4-35B-A3B, un transformer de tipo mezcla de expertos (MoE) desarrollado por Qwen (Alibaba). La cuantización la publica qda-lab, un laboratorio que aplica un proceso automatizado de búsqueda de tipos de cuantización por tensor, descrito en el artículo "QDA: Closed-Loop LLM Quantization Design with Agents". El objetivo es ofrecer un archivo que corra en llama.cpp estándar con una pérdida de calidad mínima respecto al modelo en BF16.

El archivo principal pesa 36,2 GB y combina tipos IQ4_NL, Q4_K, Q5_K, Q6_K, Q8_0 y BF16 según la sensibilidad de cada tensor. Conserva la cabeza de predicción multi-token (MTP) del modelo base, lo que permite decodificación especulativa dentro de llama.cpp, y mantiene el soporte multimodal siempre que se use el mmproj del modelo original.

Su relevancia práctica es que permite ejecutar un MoE de 56.376.690.560 parámetros totales (35B en el nombre comercial, con 3B activos por token según la nomenclatura A3B) en hardware de gama alta para consumo o en una sola GPU de 48 GB, con un promedio de benchmarks que iguala al BF16 dentro del ruido de medición.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención lineal, hiperconexiones (hyper-connections), indexador QSA y cabeza MTP; pesos cuantizados en GGUF |
| Parametros totales | 56.376.690.560 (dato real de safetensors del modelo base) |
| Parametros activos | 3B (según la nomenclatura A3B del nombre; no confirmado en la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_NL (38 % de los pesos), Q4_K (23 %), Q5_K (23 %), Q6_K (13 %), Q8_0 (3 %), BF16 (0,1 %); expertos enrutados en Q4_K/Q5_K, proyecciones down de expertos en Q5_K/Q6_K, atención y expertos compartidos en Q8_0, indexador QSA y proyecciones PLE en BF16, cabeza de salida en Q6_K, embeddings y tabla n-gram PLE en IQ4_NL |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (igual que el modelo base) |
| Formato de pesos | GGUF (llama.cpp), archivo único de 36,2 GB |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con varias innovaciones: atención lineal en parte de las capas, hiperconexiones para el mezclado de representaciones, un indexador QSA (atención dispersa aprendida) y una cabeza de predicción multi-token (MTP) que permite decodificación especulativa. La cuantización conserva la cabeza MTP en 30 tensores dentro de `blk.40` (0,86 B de pesos, Q5_K), de modo que llama.cpp puede usarla para acelerar la generación.

El proceso de cuantización de qda-lab no es un simple redondeo: aplica GPTQ (damping 0,1, orden de activaciones estático, clipping con imatrix) directamente sobre las rejillas de cuantización de llama.cpp para los tensores de expertos enrutados, y búsqueda MSE de escalas de bloque más redondeo GPTQ para la tabla n-gram PLE, ponderada por sus dos consumidores. El resto de tensores se escriben desde el modelo BF16 con el cuantizador nativo de llama.cpp. La calibración usa 512 muestras de 4.096 tokens (semilla 1) procedentes de tres fuentes: filas del dataset qda-lab/qda-calibration-pools, trazas de razonamiento del propio modelo y rollouts multi-turno del modelo como agente de terminal en tareas disjuntas de Terminal-Bench. No se dispone de información sobre el entrenamiento original del modelo base (número de tokens, composición del dataset, RLHF/DPO).

## Capacidades

- Generación de texto conversacional y razonamiento en modo thinking (pass@1 promediado sobre 1 a 16 semillas en los benchmarks publicados).
- Razonamiento matemático de competición: AIME 2025 y HMMT Feb 2026 evaluados en la model card.
- Razonamiento científico y de conocimiento experto: GPQA-Diamond y MMLU-Pro.
- Generación de código: LiveCodeBench v6.
- Seguimiento de instrucciones: IFBench e IFEval.
- Capacidades multimodales (visión) heredadas del modelo base, siempre que se cargue el mmproj original.
- Decodificación especulativa mediante la cabeza MTP incluida en el archivo.
- Compatibilidad con endpoints (tag `endpoints_compatible`) y uso como modelo conversacional en llama.cpp con `--jinja`.
- Soporte de tool calling y agentes: la calibración incluye rollouts de agente de terminal, lo que indica uso previsto en flujos multi-paso, aunque la model card no detalla el formato de function calling.

## Casos de uso

- Razonamiento matemático asistido: el modelo obtiene 95,0 en AIME 2025 en esta cuantización, por lo que sirve para resolver problemas de competición y verificar demostraciones paso a paso en modo thinking.
- Generación de código en local: con 75,3 en LiveCodeBench v6, puede integrarse en un servidor llama.cpp dentro de una estación de trabajo para autocompletar, revisar y generar tests sin enviar código a la nube.
- Agente de terminal y automatización de tareas: la calibración se hizo con rollouts de agente de terminal, lo que respalda su uso en pipelines que ejecutan comandos y editan ficheros de forma iterativa.
- Asistente de investigación científica: 87,8 en GPQA-Diamond permite usarlo para preguntas de nivel doctorado en física, química y biología, con la ventaja de ejecución local para datos sensibles.
- Atención al cliente y conversación multi-turno: el formato GGUF con plantilla Jinja y el tag conversacional permiten desplegarlo en un servidor interno con contexto gestionado por llama.cpp; la longitud de contexto no está documentada en esta ficha.
- Evaluación de calidad de cuantizaciones: al publicar la comparación contra BF16 y contra unsloth UD-Q4_K_XL con las mismas semillas, sirve como referencia para equipos que eligen un GGUF para producción.
- Procesamiento de documentos con imágenes: usando el mmproj del modelo base, se puede desplegar un pipeline multimodal local para extraer información de capturas y PDF escaneados.

## Benchmarks y rendimiento

Resultados publicados en la model card (thinking mode, pass@1 promedio sobre 1 a 16 semillas, mismo muestreo y límites de tokens para todos):

| Benchmark | BF16 | QDA (esta cuantización) | unsloth UD-Q4_K_XL |
|---|---|---|---|
| AIME 2025 | 96,9 | 95,0 | 96,3 |
| HMMT Feb 2026 | 89,4 | 89,0 | 89,4 |
| GPQA-Diamond | 88,0 | 87,8 | 88,8 |
| IFBench | 51,7 | 53,5 | 54,0 |
| IFEval | 82,6 | 82,2 | 81,9 |
| MMLU-Pro | 84,9 | 84,6 | 84,7 |
| LiveCodeBench v6 | 75,2 | 75,3 | 71,6 |
| Promedio | 81,2 | 81,1 | 81,0 |

El autor afirma que las diferencias respecto a BF16 están dentro del ruido entre ejecuciones en todos los benchmarks, y que UD-Q4_K_XL queda por debajo de BF16 en LiveCodeBench por más que ese ruido. No se han publicado datos de latencia ni throughput.

## Requisitos de hardware

- VRAM estimada: el archivo pesa 36,2 GB, por lo que la inferencia completa requiere al menos ~38-40 GB de memoria disponible (pesos más caché KV y buffers de llama.cpp).
- GPU recomendadas: A100 80 GB, H100, L40S 48 GB, RTX A6000 48 GB o RTX 6000 Ada 48 GB. Cabe en una sola GPU de 48 GB con margen para contexto moderado.
- GPU de consumo: no cabe en RTX 4090 (24 GB) ni en RTX 5090 (32 GB) en una sola tarjeta; sería necesario repartir capas entre dos GPU o usar offload a RAM del sistema, con la consiguiente caída de velocidad.
- Despliegue: llama.cpp (compilación master ≥ 74e7f44, con soporte Qwen4), mediante `llama-server -hf qda-lab/QDA-Qwen4-35B-A3B-Q4-GGUF --jinja`. No se mencionan otros runtimes; al ser GGUF, Ollama u otros frontends basados en llama.cpp podrían usarlo si su versión incluye soporte Qwen4.
- Latencia y throughput: no disponibles en la información proporcionada. La cabeza MTP incluida puede reducir la latencia de decodificación mediante especulación, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| QDA-Qwen4-35B-A3B-Q4-GGUF (este) | 56,4 B totales, 3 B activos | no disponible | Apache-2.0 | GGUF, 36,2 GB | Promedio 81,1 en los benchmarks de la model card; incluye cabeza MTP |
| unsloth UD-Q4_K_XL de Qwen4-35B-A3B | 56,4 B totales, 3 B activos | no disponible | Apache-2.0 | GGUF, mismo tamaño (36,2 GB) | Promedio 81,0; peor en LiveCodeBench v6 (71,6 frente a 75,3) |
| Qwen4-35B-A3B en BF16 | 56,4 B totales, 3 B activos | no disponible | Apache-2.0 | safetensors | Promedio 81,2; requiere aproximadamente el doble de memoria que el GGUF Q4 |

No se dispone de información sobre otros modelos comparables de la misma categoría en la documentación proporcionada.

## Limitaciones y advertencias

- La cuantización introduce pérdidas medibles aunque pequeñas: AIME 2025 baja de 96,9 a 95,0 y GPQA-Diamond de 88,0 a 87,8 respecto a BF16; en tareas de razonamiento largo la degradación puede acumularse.
- Riesgo de alucinación inherente al modelo base; no se documentan tasas de error factual ni mecanismos de verificación.
- No se especifican los idiomas soportados; el uso en castellano no está validado por el autor.
- La longitud de contexto no está documentada en esta ficha; hay que consultar la model card del modelo base para planificar despliegues con contexto largo.
- Requiere una compilación reciente de llama.cpp (master ≥ 74e7f44); versiones anteriores no cargarán el archivo.
- Para visión es imprescindible descargar y configurar el mmproj del modelo base por separado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria independiente de los resultados publicados.
- Aunque la licencia es Apache-2.0, conviene revisar los términos del modelo base Qwen4-35B-A3B por si añaden condiciones adicionales de uso.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/qda-lab/QDA-Qwen4-35B-A3B-Q4-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Dataset de calibración: https://huggingface.co/datasets/qda-lab/qda-calibration-pools
- Artículo QDA: https://arxiv.org/abs/2611.23388
