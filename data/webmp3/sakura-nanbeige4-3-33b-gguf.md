# webmp3/Sakura-Nanbeige4.3-33B-GGUF

## Resumen

Sakura-Nanbeige4.3-33B-GGUF es una cuantización comunitaria en formato GGUF del modelo Nanbeige4.3-33B, publicado por el usuario webmp3 en Hugging Face. No se trata de un modelo entrenado desde cero, sino de una conversión a cuantización de un checkpoint existente: el autor parte de un GGUF BF16 intermedio generado por bartowski a partir de los safetensors originales de Nanbeige, y lo recuantiza con los presets estándar de llama.cpp (Q2_K, Q3_K_M, Q4_K_M y Q5_K_M).

El modelo subyacente, Nanbeige4.3-33B, es un transformer de arquitectura `llama` con 33.118.977.024 parámetros (aproximadamente 33,1 mil millones), afinado a partir de Nanbeige4.3-33B-Base. Está orientado a conversación y declara soporte para inglés y chino. Esta cuantización resulta relevante porque reduce el peso del modelo desde los 66,2 GB del BF16 hasta los 12,7 GB de la variante Q2_K, lo que permite ejecutarlo en hardware de consumo y en entornos con VRAM limitada.

La ficha del repositorio es transparente sobre el proceso: no se ejecutó calibración con matriz de importancia, se conservan ciertos tensores (normalización) en F32 y se verificó la validez estructural de cada archivo GGUF junto con una prueba real de inferencia en llama.cpp. La licencia declarada es Apache 2.0, heredada del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | llama (transformer decoder-only) |
| Parametros totales | 33.118.977.024 (~33,1 B) |
| Parametros activos | no disponible (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_M, Q4_K_M, Q5_K_M (GGUF) |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (origen en safetensors, bfloat16) |

## Arquitectura y entrenamiento

La arquitectura del modelo base es `llama`, un transformer decoder-only de aproximadamente 33,1 mil millones de parámetros. El checkpoint original se distribuye en safetensors en bfloat16 y fue afinado (relación `finetune`) a partir de Nanbeige4.3-33B-Base. No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO.

Esta publicación concreta no entrena ni modifica los pesos semánticamente: realiza una recuantización a partir de un GGUF BF16 intermedio (producido por bartowski, con SHA-256 verificado). El proceso emplea los presets de llama.cpp sin calibración con matriz de importancia, por lo que algunos tensores (por ejemplo, los pesos de normalización) se mantienen en F32 y otros se almacenan en tipos superiores al nominal. Por ejemplo, el archivo Q4_K_M contiene 313 tensores en Q4_K y 53 en Q6_K, además de 105 en F32. Cada archivo fue validado estructuralmente y probado con una generación real de texto en llama.cpp build b11669.

## Capacidades

- Generación de texto conversacional en inglés y chino, según los idiomas declarados.
- Conversación multi-turno (etiqueta `conversational` en el repositorio).
- Compatibilidad con endpoints de API compatibles con OpenAI a través de llama-server.
- Ejecución local mediante llama.cpp, LM Studio y Ollama.
- Razonamiento y código: no se documentan capacidades específicas ni benchmarks que las respalden en la información disponible.
- Tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente o razonamiento multi-paso: no disponible.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Despliegue local en estaciones de trabajo con GPU de consumo: la variante Q4_K_M (20,1 GB) o Q3_K_M (16,3 GB) permite ejecutar un modelo de 33 B en GPUs con 24 GB de VRAM, útil para prototipado sin depender de servicios en la nube.
- Chat conversacional en inglés y chino: el modelo está etiquetado como conversacional y soporta ambos idiomas, por lo que encaja en asistentes bilingües para equipos que trabajan con documentación en chino e inglés.
- Servicio de inferencia compatible con OpenAI: mediante `llama-server -hf webmp3/Sakura-Nanbeige4.3-33B-GGUF:Q4_K_M` se expone una API en `/v1`, lo que permite integrarlo en aplicaciones existentes que ya consumen la interfaz de OpenAI sin cambios de código.
- Entornos con recursos muy limitados: la variante Q2_K (12,7 GB) posibilita cargar el modelo en equipos con 16 GB de VRAM o incluso en configuraciones con offload parcial a CPU, a costa de una pérdida de calidad no medida.
- Evaluación comparativa de cuantizaciones: al ofrecer cuatro niveles con hashes verificados y tipos de tensor documentados, sirve para estudiar el impacto de la cuantización en la calidad de salida de un modelo de 33 B.
- Experimentación académica y reproducibilidad: los SHA-256 de los archivos y del binario de llama.cpp empleado permiten reproducir exactamente las pruebas de inferencia declaradas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se reclama ningún benchmark de código, perplejidad ni puntuación de calidad, salvo los valores medidos que figuran en la propia ficha (tamaños de archivo y verificación de inferencia).

## Requisitos de hardware

- VRAM estimada para inferencia (incluye overhead de contexto, orientativo):
  - Q2_K: ~12,7 GB de pesos; requiere alrededor de 14-16 GB de VRAM para contexto moderado.
  - Q3_K_M: ~16,3 GB de pesos; requiere alrededor de 18-20 GB de VRAM.
  - Q4_K_M: ~20,1 GB de pesos; requiere alrededor de 22-24 GB de VRAM.
  - Q5_K_M: ~23,5 GB de pesos; requiere alrededor de 26-28 GB de VRAM.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 6000 Ada para las variantes mayores con contexto amplio; RTX 4090 (24 GB) para Q3_K_M y Q4_K_M con contexto contenido.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) para Q3_K_M y Q4_K_M; en GPUs de 16 GB solo con Q2_K o con offload parcial a CPU.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), LM Studio, Ollama. vLLM y TGI no están documentados para este repositorio GGUF en la información disponible.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Sakura-Nanbeige4.3-33B-GGUF (esta ficha) | ~33,1 B | no disponible | GGUF (Q2_K a Q5_K_M) | Apache 2.0 | Cuantización comunitaria de Nanbeige4.3-33B; sin benchmarks publicados |
| Nanbeige/Nanbeige4.3-33B | ~33,1 B | no disponible | safetensors (BF16) | Apache 2.0 | Modelo original; referencia de calidad frente a las cuantizaciones |
| bartowski/Nanbeige_Nanbeige4.3-33B-GGUF | ~33,1 B | no disponible | GGUF (BF16 y otras) | Apache 2.0 | Fuente directa de esta recuantización; incluye el BF16 de partida |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- No se han publicado benchmarks, perplejidad ni evaluaciones de calidad para ninguna de las cuantizaciones; el degradado de calidad respecto al BF16 es desconocido.
- La cuantización se realizó sin calibración con matriz de importancia, lo que puede afectar más a la calidad que las cuantizaciones calibradas.
- Idiomas limitados a inglés y chino; no se declara soporte de castellano ni de otros idiomas.
- Longitud de contexto no documentada; el ejemplo de llama-server emplea `-c 8192`, pero no se confirma el máximo soportado por el modelo base.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado evaluaciones de fidelidad.
- Sesgos conocidos: no documentados en la información disponible.
- Licencia Apache 2.0: permite uso comercial y redistribución con atribución; debe conservarse la atribución a Nanbeige y a los autores intermedios de la cadena de cuantización.
- Esta es una publicación comunitaria no oficial; el autor original no la respalda.
- LM Studio y Ollama no fueron probados por el autor de la cuantización; requieren versiones cuyo llama.cpp incluya la arquitectura `llama`.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/webmp3/Sakura-Nanbeige4.3-33B-GGUF
- Modelo original: https://huggingface.co/Nanbeige/Nanbeige4.3-33B
- Model card del original en el commit referenciado: https://huggingface.co/Nanbeige/Nanbeige4.3-33B/blob/c1093c501cc6460427c0ac634db7223d0450c0ee/README.md
- Modelo base declarado: https://huggingface.co/Nanbeige/Nanbeige4.3-33B-Base
- GGUF de origen (bartowski): https://huggingface.co/bartowski/Nanbeige_Nanbeige4.3-33B-GGUF
