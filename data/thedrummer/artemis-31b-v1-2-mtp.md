# TheDrummer/Artemis-31B-v1.2-MTP

## Resumen

Artemis-31B-v1.2-MTP es un drafter de predicción multi-token (MTP) desarrollado por TheDrummer para acelerar la inferencia de sus modelos Artemis 31B v1.2 y Spectre 37B v1. Se trata de un modelo auxiliar de decodificación especulativa construido a partir del drafter oficial de Gemma 4 31B de Google y afinado específicamente para que sus predicciones coincidan con la distribución de salida de los modelos de TheDrummer. No sustituye ni modifica el modelo principal: se carga en paralelo y propone tokens que el modelo grande verifica.

La relevancia del modelo es puramente de rendimiento. Según las mediciones del autor, el uso de este drafter eleva la velocidad de generación de Artemis 31B v1.2 de 44,2 a 102,4 tokens por segundo (Q8_0, llama.cpp, una RTX PRO 6000), frente a los 93,7 tokens por segundo que ofrece el drafter estándar de Google. La mejora se concentra en escritura creativa y roleplay, mientras que en código, matemáticas y salidas estructuradas el rendimiento es equivalente al drafter original.

El repositorio contiene únicamente los pesos del drafter (0,955 GB en BF16, 0,515 GB en Q8_0), no el modelo principal. Está publicado bajo licencia Gemma, heredada del modelo base de Google, y su uso está restringido a los modelos Artemis y Spectre para los que fue entrenado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Drafter de predicción multi-token (MTP) para decodificación especulativa, derivado del drafter de Gemma 4 31B |
| Parámetros totales | 469.518.596 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | BF16, Q8_0, Q4_0 (en el repo); Q6_K y Q5_K_M generables desde BF16 con `llama-quantize` |
| Idiomas soportados | no disponible |
| Licencia | gemma |
| Formato de pesos | safetensors (BF16) y GGUF (BF16, Q8_0, Q4_0) |

## Arquitectura y entrenamiento

El modelo es un drafter de decodificación especulativa basado en predicción multi-token. Su función es proponer varios tokens candidatos por paso, que el modelo principal (Artemis 31B v1.2 o Spectre 37B v1) verifica en paralelo; los tokens aceptados se incorporan a la salida sin coste adicional de generación. El autor parte del drafter oficial de Gemma 4 31B (`google/gemma-4-31B-it-assistant`) y lo afina para alinear sus predicciones con la distribución de Artemis 31B v1.2 y Spectre 37B v1.

No se han publicado detalles sobre el dataset de afinado, el número de tokens de entrenamiento ni la metodología exacta (RLHF, DPO u otra). El autor solo indica que el drafter fue "tuned so its guesses match what Artemis writes". El tamaño del checkpoint (469,5 M de parámetros) es coherente con un drafter ligero, aproximadamente un 1,5 % del tamaño del modelo principal de 31B.

## Capacidades

- Decodificación especulativa: propone hasta 3 tokens candidatos por paso (`--spec-draft-n-max 3`).
- Aceleración de inferencia sobre Artemis 31B v1.2 y Spectre 37B v1: no genera contenido propio, solo acelera al modelo principal.
- Mayor tasa de aceptación en escritura creativa y roleplay (55,8 % en Artemis, 53,8 % en Spectre).
- Compatibilidad con llama.cpp mediante `llama-server` y el flag `--spec-type draft-mtp`.
- No aporta capacidades nuevas de generación, razonamiento, código, matemáticas, visión, tool calling ni multilingüismo: todas ellas dependen del modelo principal.

## Casos de uso

- Despliegue de Artemis 31B v1.2 en producción con llama.cpp: cargar el drafter Q8_0 junto al modelo principal con `-md mtp-Artemis-31B-v1.2-Q8_0.gguf --spec-type draft-mtp` para multiplicar por más de dos el throughput (de 44,2 a 102,4 tok/s en la configuración medida).
- Servicio de roleplay o escritura creativa interactiva: es el escenario donde la tasa de aceptación es máxima (55,8 %), por lo que la latencia percibida por el usuario se reduce de forma más notable.
- Generación de narrativa larga por lotes: el incremento de tokens por segundo reduce el tiempo total de generación en pipelines de contenido creativo a gran escala.
- Aceleración de Spectre 37B v1: el mismo drafter sirve para el modelo de 37B, con una mejora de 37,1 a 85,2 tok/s.
- Inferencia en hardware de gama alta con presupuesto de VRAM ajustado: el drafter Q4_0 ocupa solo 0,349 GB y mantiene una tasa de aceptación del 54,7 %, lo que permite acelerar sin sacrificar apenas calidad.
- Evaluación comparativa de estrategias de decodificación especulativa: sirve como referencia para medir el impacto de un drafter afinado frente al drafter genérico de Google en un mismo modelo.

## Benchmarks y rendimiento

Mediciones del autor: 25 prompts, primeros 400 tokens de cada respuesta, GGUF Q8, llama.cpp, decodificación greedy, hasta 3 tokens de borrador, una RTX PRO 6000 de 96 GB.

| Modelo | Drafter | Tokens aceptados | Tokens por segundo |
|---|---|---|---|
| Artemis 31B v1.2 | ninguno | n/a | 44,2 |
| Artemis 31B v1.2 | Google stock | 47,9 % | 93,7 |
| Artemis 31B v1.2 | este drafter | 55,8 % | 102,4 |
| Spectre 37B v1 | ninguno | n/a | 37,1 |
| Spectre 37B v1 | Google stock | 47,0 % | 78,7 |
| Spectre 37B v1 | este drafter | 53,8 % | 85,2 |

Rendimiento por cuantización del drafter (modelo principal Artemis 31B v1.2 Q8_0):

| Cuantización | Tamaño | Tokens aceptados | Diferencia vs Q8_0 | Tokens por segundo |
|---|---|---|---|---|
| BF16 | 0,955 GB | 55,8 % | 0,0 | 99,7 |
| Q8_0 | 0,515 GB | 55,8 % | n/a | 102,4 |
| Q6_K | 0,401 GB | 55,4 % | -0,3 | 102,8 |
| Q5_K_M | 0,377 GB | 55,5 % | -0,2 | 102,8 |
| Q4_K_M | 0,353 GB | 55,1 % | -0,7 | 102,4 |
| Q4_0 | 0,349 GB | 54,7 % | -1,1 | 102,4 |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) para este modelo, ya que no es un modelo generativo autónomo.

## Requisitos de hardware

- VRAM del drafter: 0,955 GB en BF16, 0,515 GB en Q8_0, 0,349 GB en Q4_0. Se suma a la VRAM ocupada por el modelo principal.
- VRAM total: la suma del modelo principal (Artemis 31B v1.2 o Spectre 37B v1) más el drafter. Para Artemis 31B en Q8_0 y drafter Q8_0 se necesitan aproximadamente 34-35 GB, lo que requiere GPU de 48 GB o superior.
- GPU recomendadas: RTX PRO 6000 (96 GB, configuración usada por el autor), A100 80 GB, H100, RTX 6000 Ada 48 GB. En GPUs de 24 GB (RTX 4090) solo cabría el modelo principal en cuantizaciones bajas y el drafter en Q4_0.
- Despliegue: exclusivamente llama.cpp (`llama-server`) según la documentación del autor, con `--spec-type draft-mtp`, `--spec-draft-n-max 3` y `--spec-draft-ngl 999`.
- Throughput medido: 102,4 tok/s con Artemis 31B Q8_0 y drafter Q8_0 en una RTX PRO 6000; 85,2 tok/s con Spectre 37B.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Función | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Artemis-31B-v1.2-MTP (este) | Drafter MTP afinado | 469,5 M | Acelerar Artemis 31B v1.2 y Spectre 37B v1 | gemma | Hugging Face |
| Drafter stock de Gemma 4 31B | Drafter MTP genérico | no disponible | Acelerar Gemma 4 31B y finetunes | gemma | Hugging Face (Google) |
| Artemis 31B v1.2 | Modelo generativo | 31B (nominal) | Generación de texto | gemma | Hugging Face |
| Spectre 37B v1 | Modelo generativo | 37B (nominal) | Generación de texto | gemma | Hugging Face |

La comparación relevante es con el drafter stock de Google: sobre Artemis, este drafter acepta un 55,8 % de tokens frente al 47,9 % del stock (7,9 puntos más) y alcanza 102,4 tok/s frente a 93,7. Sobre Spectre, la ventaja es de 53,8 % frente a 47,0 % y 85,2 frente a 78,7 tok/s. En un finetune no relacionado, el autor reporta que este drafter fue ligeramente peor que el stock.

## Limitaciones y advertencias

- Específico para Artemis 31B v1.2 y Spectre 37B v1: en Gemma 4 31B base y en finetunes no relacionados debe usarse el drafter stock de Google; el autor confirma que en otro finetune este drafter fue ligeramente peor.
- No es un modelo generativo: no puede usarse de forma autónoma para texto, código, matemáticas ni ninguna otra tarea.
- Ganancia limitada en código, matemáticas y salidas estructuradas: el autor indica que rinde "about the same as the stock drafter" en esos dominios.
- Licencia Gemma: el uso comercial está sujeto a los términos de la licencia Gemma de Google, no a una licencia permisiva tipo Apache o MIT.
- Dependencia de llama.cpp: la documentación solo cubre el despliegue con `llama-server`; no se mencionan vLLM, TGI ni Ollama.
- Sin datos publicados sobre sesgos, alucinación, idiomas soportados ni longitud de contexto del drafter.
- Los benchmarks son del autor, con 25 prompts y decodificación greedy en una única GPU; no hay validación independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TheDrummer/Artemis-31B-v1.2-MTP
- Modelo principal Artemis 31B v1.2: https://huggingface.co/TheDrummer/Artemis-31B-v1.2
- Modelo principal Spectre 37B v1: https://huggingface.co/TheDrummer/Spectre-37B-v1
- Drafter stock de Gemma 4 31B: https://huggingface.co/google/gemma-4-31B-it-assistant
