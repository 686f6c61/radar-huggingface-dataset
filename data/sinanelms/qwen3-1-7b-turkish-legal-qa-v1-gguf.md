# sinanelms/Qwen3-1.7B-Turkish-Legal-QA-v1-GGUF

## Resumen

Qwen3-1.7B-Turkish-Legal-QA-v1-GGUF es la distribucion cuantizada en formato GGUF del modelo sinanelms/Qwen3-1.7B-Turkish-Legal-QA-v1, un ajuste fino de Qwen/Qwen3-1.7B orientado a preguntas y respuestas sobre derecho turco. Lo publica el desarrollador independiente sinanelms bajo licencia Apache 2.0 y esta pensado para ejecutarse en CPU y en sistemas con poca VRAM mediante llama.cpp u Ollama.

El modelo parte de la arquitectura transformer densa de Qwen3 con 1.720.574.976 parametros totales y se ha especializado mediante LoRA sobre un conjunto de 278.550 ejemplos de entrenamiento del dataset sinanelms/hukukisorularV2. El repositorio incluye tres cuantizaciones (Q8_0, Q5_K_M y Q4_K_M) con mediciones de rendimiento en CPU y metricas de calidad sobre un conjunto de prueba de 100 preguntas juridicas.

Su relevancia practica radica en que permite desplegar un asistente juridico en turco en hardware de consumo: la variante Q4_K_M ocupa 1,11 GB y alcanza 27,22 tokens por segundo en CPU, lo que lo hace viable para asistentes RAG legales en portatiles sin GPU dedicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen3-1.7B) con ajuste fino LoRA |
| Parametros totales | 1.720.574.976 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible (los ejemplos de uso emplean -c 4096) |
| Tipos de cuantizacion | Q8_0, Q5_K_M, Q4_K_M |
| Idiomas soportados | Turco (tr) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer densa de Qwen3-1.7B, con atencion por query/key/value y las innovaciones propias de la familia Qwen3, incluido el modo de razonamiento con etiquetas think que el autor recomienda desactivar en las plantillas de Ollama y en llama.cpp mediante --reasoning-budget 0. El ajuste fino se realizo con LoRA sobre el modelo base Qwen/Qwen3-1.7B empleando 278.550 ejemplos del dataset sinanelms/hukukisorularV2, centrado en preguntas juridicas turcas.

No se dispone de informacion sobre el numero total de tokens de entrenamiento, la composicion detallada del dataset ni si se aplicaron fases de RLHF o DPO. Las cuantizaciones GGUF se generaron a partir del modelo ajustado en BF16 y se acompanan de un fichero SHA256SUMS.txt para verificar la integridad de las descargas.

## Capacidades

- Generacion de texto conversacional en turco con especializacion en dominio juridico.
- Respuesta a preguntas sobre legislacion turca, incluyendo plazos procesales y referencias normativas (por ejemplo, plazos de la ley IYUK).
- Clasificacion y respuesta a preguntas de tipo si/no con alta exactitud en la variante Q8_0 (94,44 %, 17 de 18).
- Generacion de articulos y referencias legales (Exact Art F1 de 0,539 en Q8_0).
- Soporte de plantillas de chat conversacionales para Ollama y llama.cpp.
- Modo de razonamiento con etiquetas think disponible en el modelo base, desactivable por configuracion.
- No se documenta soporte de tool calling, agentes multi-paso, vision ni audio.

## Casos de uso

- Asistente juridico en linea para consultas sobre derecho turco: el modelo responde preguntas concretas sobre plazos y articulos con un F1 de leyes de 0,842 en Q8_0, adecuado para un primer nivel de orientacion.
- Sistema RAG sobre corpus legales: con Q4_K_M y llama-server el autor reporta un uso de solo 0,916 GiB de RAM privada en un asistente RAG completo, lo que permite integrarlo en portatiles.
- Despliegue en CPU sin GPU: la variante Q4_K_M alcanza 27,22 tokens por segundo en un AMD Ryzen 7 5700X, suficiente para interaccion conversacional fluida.
- Clasificacion de consultas juridicas de tipo si/no: la exactitud del 94,44 % en Q8_0 permite usarlo como filtro previo en flujos de triaje legal.
- Prototipado rapido con Ollama: el comando ollama run hf.co/sinanelms/... permite probar el modelo en minutos con el Modelfile incluido.
- Educacion y formacion juridica: respuestas explicativas sobre normativa turca para estudiantes, con la cautela de verificar siempre las referencias normativas.
- Integracion en herramientas de escritorio: el tamano reducido (1,11 GB en Q4_K_M) permite empaquetarlo en aplicaciones locales de consulta legal.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre el conjunto test_100 en CPU:

| Metrica | Q8_0 | Q5_K_M | Q4_K_M |
|---|---|---|---|
| Tamano | 1,83 GB (1,71 GiB) | 1,26 GB (1,17 GiB) | 1,11 GB (1,03 GiB) |
| Velocidad CPU (t/s) | 17,05 | 23,32 | 27,22 |
| Token F1 (todas / dentro / no vistas) | 0,287 (0,324 / 0,251) | 0,290 (0,324 / 0,255) | 0,283 (0,311 / 0,255) |
| Law F1 | 0,842 | 0,802 | 0,821 |
| Exact Art F1 | 0,539 | 0,535 | 0,535 |
| Exactitud si/no | 94,44 % (17/18) | 83,33 % (15/18) | 88,89 % (16/18) |
| Repeticiones / cortes en 384 | 5 / 4 | 6 / 6 | 5 / 4 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: Q4_K_M requiere aproximadamente 1,03 GiB; Q5_K_M unos 1,17 GiB; Q8_0 unos 1,71 GiB. El autor reporta 0,916 GiB de RAM privada en llama-server con Q4_K_M para un asistente RAG completo.
- GPU recomendadas: cualquier GPU consumer con 2 GB o mas de VRAM (GTX 1650, RTX 3050, RTX 4060); en A100 o H100 el modelo esta sobredimensionado y no aprovecha el hardware.
- Cabe en GPU consumer: si, en practicamente todas las GPU modernas, e incluso en CPU pura.
- Opciones de despliegue: llama.cpp (llama-server), Ollama (con los Modelfile incluidos), y cualquier runtime compatible con GGUF.
- Latencia y throughput: 27,22 t/s (Q4_K_M), 23,32 t/s (Q5_K_M) y 17,05 t/s (Q8_0) en CPU AMD Ryzen 7 5700X segun el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-1.7B-Turkish-Legal-QA-v1-GGUF | 1,72 B | no disponible | QA juridico en turco | Apache 2.0 | GGUF en HF |
| Qwen3-4B-Turkish-Legal-QA-v1-GGUF (mismo autor) | 4 B aprox. | no disponible | QA juridico en turco | Apache 2.0 | GGUF en HF |
| Qwen3-0.6B-Turkish-Legal-QA-v1-GGUF (mismo autor) | 0,6 B aprox. | no disponible | QA juridico en turco | Apache 2.0 | GGUF en HF |
| Qwen3-1.7B base | 1,72 B | no disponible | Proposito general multilingue | Apache 2.0 | safetensors/GGUF en HF |

El autor publica variantes de 0,6 B y 4 B con el mismo enfoque juridico turco, lo que permite escalar en calidad o en requisitos de hardware segun el caso de uso.

## Limitaciones y advertencias

- Especializado exclusivamente en turco y en derecho turco; su rendimiento fuera de ese dominio o idioma no esta documentado y previsiblemente sera deficiente.
- Riesgo de alucinacion en referencias normativas: aunque el Exact Art F1 es de 0,539, mas de la mitad de las referencias a articulos no son exactas, por lo que no debe usarse como fuente legal definitiva.
- El Token F1 global es bajo (0,283-0,290), lo que indica respuestas frecuentemente parciales o imprecisas fuera de las preguntas de tipo si/no.
- Se observan repeticiones y cortes en generaciones largas (5-6 repeticiones y 4-6 cortes en 384 casos), lo que puede afectar a respuestas extensas.
- No se documenta la longitud de contexto efectiva; los ejemplos usan 4096 tokens, por lo que no se recomienda asumir ventanas mayores.
- El modo de razonamiento con etiquetas think debe desactivarse explicitamente para el uso previsto.
- Licencia Apache 2.0 permite uso comercial, pero la responsabilidad sobre el contenido juridico generado recae en el integrador.
- El modelo tiene un unico autor independiente y solo 512 descargas en el momento de la consulta, sin validacion externa de terceros.

## Enlaces

- Repositorio GGUF: https://huggingface.co/sinanelms/Qwen3-1.7B-Turkish-Legal-QA-v1-GGUF
- Modelo base ajustado (BF16 + LoRA): https://huggingface.co/sinanelms/Qwen3-1.7B-Turkish-Legal-QA-v1
- Dataset de entrenamiento: https://huggingface.co/datasets/sinanelms/hukukisorularV2
- Variante 4B v4: https://huggingface.co/sinanelms/Qwen3-4B-2507-Turkish-Legal-QA-v4-GGUF
- Variante 4B v1: https://huggingface.co/sinanelms/Qwen3-4B-Turkish-Legal-QA-v1-GGUF
- Variante 0.6B v1: https://huggingface.co/sinanelms/Qwen3-0.6B-Turkish-Legal-QA-v1-GGUF
- Variante Gemma4-E2B v4: https://huggingface.co/sinanelms/Gemma4-E2B-Turkish-Legal-QA-v4-GGUF
- Modelo base original: https://huggingface.co/Qwen/Qwen3-1.7B
