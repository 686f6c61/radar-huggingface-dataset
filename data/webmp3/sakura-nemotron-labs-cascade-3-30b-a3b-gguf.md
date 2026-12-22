# webmp3/Sakura-Nemotron-Labs-Cascade-3-30B-A3B-GGUF

## Resumen

Sakura-Nemotron-Labs-Cascade-3-30B-A3B-GGUF es una cuantizacion comunitaria en formato GGUF del modelo Nemotron-Labs-Cascade-3-30B-A3B de NVIDIA, un transformer de tipo Mixture-of-Experts con 30.000 millones de parametros totales y unos 3.000 millones activos por token, disenado para razonamiento, programacion agentica y uso de herramientas. La cuantizacion la publica el usuario webmp3 bajo la marca "Sakura" y no es una release oficial de NVIDIA.

El paquete ofrece seis variantes entre 17,9 GB (Q2_K) y 33,6 GB (Q8_0), generadas con llama-quantize de llama.cpp a partir del GGUF BF16 de bartowski y, en cinco de los seis casos, con la importance matrix publicada por ese mismo autor. El objetivo es permitir la ejecucion del modelo en llama.cpp con hardware mas modesto que el necesario para los pesos BF16 originales.

Su relevancia practica radica en que reduce la barrera de entrada para probar un MoE de 30B orientado a agentes y tool calling en entornos locales, aunque el autor advierte explicitamente de que no ha medido la calidad ni la velocidad de ninguno de los ficheros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (transformer), segun la model card del modelo base |
| Parametros totales | 31.577.940.288 (~31,6B) |
| Parametros activos | ~3B (segun denominacion "30B-A3B" del modelo base) |
| Longitud de contexto | No disponible en la informacion proporcionada (el ejemplo de ejecucion usa `-c 32768`) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q3_K_M, Q2_K |
| Idiomas soportados | Ingles (`en`) |
| Licencia | openmdw-1.1 (OpenMDW License Agreement v1.1) |
| Formato de pesos | GGUF |
| Tamano del repositorio | 155,4 GB (conjunto de todos los ficheros) |
| Herramienta de cuantizacion | llama.cpp release b13560 (commit 336d4593b161582f2783fda26c5c381f1ec10533) |
| Importance matrix | Si, en Q6_K, Q5_K_M, Q4_K_M, Q3_K_M y Q2_K (bartowski, revision c7f1d2f6a84b); Q8_0 sin imatrix |

## Arquitectura y entrenamiento

La informacion disponible describe el modelo base como un Mixture-of-Experts de 30.000 millones de parametros con 3.000 millones activos, orientado a razonamiento, programacion agentica y tool use. No se proporcionan en esta ficha datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO; esos detalles corresponden a la model card de NVIDIA, referenciada pero no incluida aqui.

En cuanto al proceso de cuantizacion, los ficheros se generaron desde el GGUF BF16 de bartowski/Nemotron-Labs-Cascade-3-30B-A3B-GGUF con el `llama-quantize` sin modificar de llama.cpp. Cinco variantes emplean una importance matrix (imatrix) calculada y publicada por bartowski, con SHA-256 `0987ddd33efbc42117a38cc10becb465eb33fb03013f4efd762360939336c28c`; la variante Q8_0 se genero sin imatrix. El autor publica los SHA-256 de los seis ficheros para verificacion de integridad.

## Capacidades

- Generacion de texto en ingles con soporte de modo conversacional (chat template incluido en los ficheros GGUF).
- Razonamiento y resolucion de problemas en varios pasos, segun la orientacion del modelo base.
- Programacion agentica y generacion de codigo.
- Tool calling / function calling, con formato documentado en la model card del modelo original.
- Uso como agente en flujos multi-paso.
- Compatibilidad con endpoints (`endpoints_compatible` en los metadatos del Hub).
- Ejecucion mediante llama.cpp (`llama-server`, `llama-cli`, `--jinja`, `-cnv`).
- No dispone de vision: el modelo es solo texto y no hay proyector visual.
- Capacidades multilingues limitadas al ingles.

## Casos de uso

- Asistente de programacion en local: con Q4_K_M (24,5 GB) se puede ejecutar en una GPU con 24 GB de VRAM y usar el modelo para autocompletado, refactorizacion y explicacion de codigo sin salida a servicios externos.
- Agentes con tool calling: el modelo base esta orientado a uso de herramientas, por lo que las variantes Q5_K_M o Q6_K permiten construir agentes que invocan APIs o funciones en pipelines propios.
- Razonamiento multi-paso en servidor interno: desplegando con `llama-server --jinja -c 32768` se obtiene un endpoint compatible con clientes que hablan el formato de chat de llama.cpp.
- Prototipado en CPU: la variante Q2_K (17,9 GB) se cargo correctamente en un entorno solo CPU con 16 GB de RAM mediante memory mapping, lo que sirve para pruebas funcionales basicas aunque con perdida de calidad esperada.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye seis niveles de cuantizacion con hashes verificables, util para medir el impacto de la cuantizacion en tareas de codigo y tool use.
- Integracion en entornos con RAM/VRAM limitada: Q3_K_M (19,8 GB) y Q4_K_M (24,5 GB) cubren el rango de estaciones de trabajo con una sola GPU consumer de gama alta.
- Investigacion sobre MoE eficientes: al activar solo ~3B de parametros por token, el modelo permite estudiar el equilibrio entre calidad y coste computacional en despliegues locales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible para estos ficheros GGUF. El autor indica que los benchmarks publicados del modelo original estan en la model card de NVIDIA y que describen el modelo original, no las cuantizaciones.

La unica prueba de inferencia reportada es cualitativa: en un runner solo CPU con 16 GB de RAM, leyendo el fichero Q2_K mediante memory mapping, llama.cpp completo el prompt "Question: What is the capital of France? Answer:" con la respuesta "Paris". El resto de ficheros no fueron probados por el autor y no se han medido calidad ni velocidad.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia (tamano del fichero, sin contar overhead de contexto KV):
  - Q8_0: 33,6 GB
  - Q6_K: 33,5 GB
  - Q5_K_M: 26,0 GB
  - Q4_K_M: 24,5 GB
  - Q3_K_M: 19,8 GB
  - Q2_K: 17,9 GB
- GPU recomendadas: no disponibles en la informacion proporcionada. Por tamano de fichero, Q4_K_M encaja en GPUs de 24 GB o mas (por ejemplo, RTX 4090 o A5000) y Q8_0/Q6_K requieren 40 GB o mas (A100 40GB, A6000 48GB, H100).
- GPU consumer: Q3_K_M y Q2_K son las unicas variantes que podrian caber en GPUs de 16-20 GB; Q4_K_M exige al menos 24 GB. No hay confirmacion del autor sobre estos encajes.
- Despliegue: llama.cpp (`llama-server`, `llama-cli`), con soporte de `--jinja` y `-cnv`. No se mencionan vLLM, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles. El autor declara no haber medido velocidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Sakura-Nemotron-Labs-Cascade-3-30B-A3B-GGUF (este) | ~31,6B totales, ~3B activos | No disponible | openmdw-1.1 | GGUF (6 cuantizaciones) | Cuantizacion comunitaria, sin mediciones de calidad |
| nvidia/Nemotron-Labs-Cascade-3-30B-A3B | ~31,6B totales, ~3B activos | No disponible | openmdw-1.1 | Pesos originales (BF16) | Modelo base oficial de NVIDIA |
| bartowski/Nemotron-Labs-Cascade-3-30B-A3B-GGUF | ~31,6B totales, ~3B activos | No disponible | openmdw-1.1 | GGUF + imatrix | Origen del BF16 GGUF y de la importance matrix usados aqui |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- El autor no ha medido la calidad de ninguna de las cuantizaciones; cuanto menor es el fichero, mayor perdida de calidad esperada (especialmente en Q3_K_M y Q2_K).
- No hay mediciones de velocidad ni de latencia.
- Solo se probo el fichero Q2_K, y unicamente con un prompt trivial; el resto de variantes no han sido verificadas por el autor.
- Modelo solo texto: no hay soporte de vision ni proyector multimodal.
- Idioma limitado al ingles.
- Licencia openmdw-1.1: es necesario revisar sus terminos antes de uso comercial; el autor remite al texto oficial de la licencia.
- No es una release oficial de NVIDIA; posibles diferencias de comportamiento frente al modelo base no estan documentadas.
- Las notas de sesgo, explicabilidad, privacidad y seguridad de NVIDIA no se reproducen en esta ficha y deben consultarse en el repositorio original.
- La longitud de contexto no esta confirmada en la informacion disponible; el ejemplo de ejecucion usa 32768 tokens, pero no se garantiza como maximo del modelo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/webmp3/Sakura-Nemotron-Labs-Cascade-3-30B-A3B-GGUF
- Modelo base: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- GGUF BF16 e importance matrix de bartowski: https://huggingface.co/bartowski/Nemotron-Labs-Cascade-3-30B-A3B-GGUF/tree/c7f1d2f6a84bee199e8f31f2d7ae92b308beb1f5
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
