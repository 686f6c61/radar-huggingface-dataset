# Xylolabs/Llama-3.2-1B-Instruct-DX-M1

## Resumen

Llama-3.2-1B-Instruct-DX-M1 es un paquete cuantizado en INT8 del modelo meta-llama/Llama-3.2-1B-Instruct, publicado por Xylolabs y empaquetado en formato DXNN v9 para su ejecución sobre el acelerador NPU DEEPX DX-M1 mediante el runtime dx-open-runtime. No es un modelo entrenado desde cero, sino una conversión de pesos del modelo base de Meta (revisión `9213176726f5`) optimizada para inferencia en hardware edge.

El paquete resuelve un problema muy concreto: desplegar un LLM de 1.000 millones de parámetros en un acelerador NPU de bajo consumo (DX-M1 en formato M.2) con un footprint de memoria de 1,16 GiB en decodificación y 2,07 GiB en prefill con S=16. Es relevante para desarrolladores que trabajan en inferencia edge, donde el objetivo no es maximizar calidad sino encajar el modelo en un presupuesto de memoria y potencia muy restringido con latencias medibles.

El repositorio ocupa 2,8 GB e incluye el pack de pesos, los grafos de ejecución y los artefactos de prefill. La librería declarada es `dxrt` y la licencia es Llama 3.2 Community License, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2, modelo base) |
| Parametros totales | 1.000 millones (1B, segun modelo base) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible en la ficha; el ejemplo de uso emplea `--ctx 512` |
| Tipos de cuantizacion | INT8 (DXNN v9) |
| Idiomas soportados | No disponibles (heredados de Llama 3.2: ingles principalmente, con soporte multilingue limitado) |
| Licencia | Llama 3.2 Community License |
| Formato de pesos | Pack DXNN v9 (dxrt), con directorios `pack`, `graphs` y `prefill_s16` |
| Tamano del repositorio | 2,8 GB |
| Libreria | dxrt |
| Modelo base | meta-llama/Llama-3.2-1B-Instruct (revision 9213176726f5) |
| Hardware objetivo | DEEPX DX-M1 (NPU edge, formato M.2) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo base Llama-3.2-1B-Instruct de Meta: un transformer decoder-only de 1.000 millones de parámetros con atención causal estándar. Xylolabs no entrena el modelo; aplica un pipeline de cuantización a INT8 y empaquetado en formato DXNN v9 para el compilador y runtime de DEEPX. El repositorio de herramientas asociado se denomina `tensix-bfp-gptq`, lo que sugiere el uso de GPTQ para la cuantización, aunque la ficha no detalla la metodología exacta.

Los artefactos de ejecución incluyen grafos compilados y un directorio de prefill con S=16 (`prefill_s16`), lo que indica que el pack está especializado para una longitud de prefill concreta. No se dispone de información sobre datos de entrenamiento, número de tokens, composición del dataset ni si el modelo base recibió RLHF o DPO; esos detalles corresponden a la model card original de Meta, no a este repositorio.

## Capacidades

- Generación de texto en inglés y capacidades multilingües limitadas heredadas de Llama 3.2.
- Razonamiento básico, respuesta a preguntas y generación de código de complejidad baja, propias de un modelo de 1B.
- Instrucciones conversacionales (variante Instruct del modelo base).
- No se documenta soporte de tool calling, function calling ni agentes en la model card de este repositorio.
- No se documenta modo de razonamiento extendido (etiquetas think) ni capacidades de visión o audio.
- Inferencia determinista con decodificación greedy en los benchmarks publicados (128 tokens de entrada y 128 de salida).

## Casos de uso

- Inferencia edge en dispositivos con NPU DEEPX DX-M1: el pack está compilado específicamente para ese acelerador y permite ejecutar un LLM de 1B con 1,16 GiB de footprint en decodificación, adecuado para dispositivos embebidos o industriales con presupuesto de memoria ajustado.
- Asistentes locales sin conexión: al tratarse de un modelo de 1B cuantizado a INT8, puede desplegarse en entornos sin acceso a la nube para tareas de resumen, clasificación o respuesta a preguntas simples.
- Clasificación y extracción de información: con 24,83 tok/s de decodificación en DX-M1, es viable procesar lotes de textos cortos para etiquetado, extracción de entidades o filtrado de contenido.
- Generación de texto en aplicaciones de bajo consumo: el perfil de memoria y el formato M.2 del acelerador lo hacen apto para dispositivos con restricciones térmicas y de potencia.
- Prototipado de pipelines de LLM en NPU: sirve como referencia para validar el runtime dx-open-runtime y el compilador DXNN antes de portar modelos mayores.
- Evaluación comparativa de cuantización INT8: los benchmarks publicados (WikiText-2, Chat KL, answer check) permiten medir la degradación de calidad frente al modelo base en un caso concreto.

## Benchmarks y rendimiento

Benchmarks publicados por el autor sobre DEEPX DX-M1 M.2 (`dx_open_llm`, `dxm1-open 3.2.2`, 128 tokens de entrada / 128 de salida, greedy, mediana de 10 ejecuciones):

| Metrica | Valor |
|---|---|
| Footprint (decodificacion) | 1,16 GiB |
| Footprint (prefill S=16) | 2,07 GiB |
| TTFT | 266,3 ms |
| Velocidad de decodificacion | 24,83 tok/s (40,28 ms/tok) |
| WikiText-2 KL | 0,04779 (90,0%) |
| Chat KL | 0,12428 (89,0%) |
| Answer check | 23/33 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria: 1,16 GiB en decodificación y 2,07 GiB con prefill S=16 según los benchmarks del autor.
- Hardware objetivo: NPU DEEPX DX-M1 en formato M.2. No se documenta ejecución en GPU convencional.
- No cabe en GPU consumer mediante este pack: los pesos están en formato DXNN v9 propietario, no en safetensors ni GGUF.
- Despliegue: runtime `dx-open-runtime` (rama `feat/dx-llm-supergraphs`), binario `dx_open_llm` compilado con Cargo. El ejemplo de uso emplea `--threads 6`, `--fast` y `--fast-math`.
- Latencia y throughput: TTFT de 266,3 ms y 24,83 tok/s en DX-M1 M.2 con la configuración indicada.
- Alternativa para GPU: usar el modelo base `meta-llama/Llama-3.2-1B-Instruct` con vLLM, llama.cpp, Ollama o TGI, aunque no forma parte de este repositorio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware |
|---|---|---|---|---|---|
| Llama-3.2-1B-Instruct-DX-M1 | 1B | No disponible (ejemplo con ctx 512) | DXNN v9 INT8 | Llama 3.2 Community | DEEPX DX-M1 |
| meta-llama/Llama-3.2-1B-Instruct | 1B | 128K (modelo base) | safetensors | Llama 3.2 Community | GPU/CPU |
| Llama-3.2-1B-Instruct (GGUF INT8/INT4) | 1B | 128K | GGUF | Llama 3.2 Community | CPU/GPU via llama.cpp |

La comparativa se limita al modelo base y sus cuantizaciones estándar, ya que no se dispone de datos de otros packs DXNN comparables en la información proporcionada.

## Limitaciones y advertencias

- Modelo de 1B parámetros: capacidad de razonamiento y conocimiento factual limitada en comparación con modelos de mayor tamaño.
- Riesgo de alucinación inherente a modelos pequeños, agravado por la cuantización INT8.
- El pack está especializado para DEEPX DX-M1; no es portable a GPU o CPU sin reconvertir los pesos.
- La cuantización INT8 introduce degradación medible: WikiText-2 KL de 0,04779 (90,0%) y Chat KL de 0,12428 (89,0%) frente al modelo base.
- El answer check de 23/33 indica que aproximadamente un 30% de las respuestas evaluadas no superan la comprobación.
- Licencia Llama 3.2 Community: restricciones de uso comercial y obligaciones de atribución según el Acceptable Use Policy de Meta.
- Proyecto comunitario independiente, no afiliado ni respaldado por DEEPX Co., Ltd.
- Idiomas soportados no documentados en este repositorio; el modelo base está optimizado para inglés.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; sin validación comunitaria extensa.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Llama-3.2-1B-Instruct-DX-M1
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-1B-Instruct
- Runtime: https://github.com/XylolabsInc/dx-open-runtime
- Repositorio de herramientas de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- Licencia Llama 3.2: https://www.llama.com/llama3_2/use-policy
- Benchmarks del pack: BENCHMARKS.md y MANIFEST.json en el repositorio de Hugging Face
