# prabanta-dev/Hy-MT2-7B-JNS

## Resumen

Hy-MT2-7B-JNS es una conversión al formato JNS del modelo de traducción Hy-MT2-7B de Tencent, publicada por el usuario prabanta-dev. JNS es el formato de pesos nativo del motor de inferencia Janas-LLM, escrito en C, diseñado para ejecutar modelos en ordenadores convencionales con o sin GPU. El repositorio no contiene un modelo reentrenado ni podado: los pesos son los del GGUF cuantizado Q4_K_M de Tencent, reescritos en el orden de lectura de Janas-LLM mediante la herramienta `gguf2jns`.

El modelo base es un transformer denso de 7.000 millones de parámetros orientado a traducción automática, con una plantilla de conversación sin razonamiento ni herramientas. La relevancia de esta publicación es de nicho: sirve para validar la implementación de la arquitectura `hunyuan-dense` en Janas-LLM comparando sus logits con los de llama.cpp, y no para su uso en producción fuera de ese motor. El autor advierte que la versión actual de Janas y Brebus (2026-12-28) no es compatible y que hasta la siguiente release hace falta compilar la rama `develop`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (`hunyuan-dense`, según el autor) |
| Parametros totales | 7B (según el nombre del modelo base; no se detalla en la model card) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (heredada del GGUF de origen) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | JNS (4,62 GB, `hy-mt2-7b-q4km.jns`) |

## Arquitectura y entrenamiento

La model card no describe el entrenamiento del modelo base más allá de atribuirlo a Tencent (`tencent/Hy-MT2-7B`). La información disponible indica que se trata de un transformer denso de 7B con arquitectura identificada como `hunyuan-dense` y una plantilla de chat propia orientada exclusivamente a traducción, sin modo de razonamiento ni soporte de herramientas.

La conversión realizada por el autor no modifica los pesos: el fichero GGUF `Hy-MT2-7B-Q4_K_M.gguf` de Tencent (revisión `0924f827`, SHA-256 `9f962565...`) se reescribe con `gguf2jns` en el orden que espera Janas-LLM, conservando los metadatos. El autor documenta una validación de fidelidad numérica frente a llama.cpp (commit `4ce0974e7`) sobre el mismo fichero GGUF: en CPU token a token, el token más probable coincide en 288 de 300 posiciones; en bloques de 64, en 245 de 256; en GPU en bloques de 64, en 245 de 256; y en NPU con productos en FP16, en 250 de 256. Las posiciones discrepantes son empates con diferencias inferiores a 0,39 de logit. El tokenizador coincide en 749 de 749 tokens y la plantilla de chat en 36 de 36 conversaciones frente a la renderización con Jinja2.

## Capacidades

- Traducción automática de texto (pipeline `translation`).
- Generación de texto condicionada por la plantilla de chat del modelo base.
- Inferencia local en CPU, GPU y NPU a través de Janas-LLM.
- Ejecución en equipos de consumo mediante el formato JNS y cuantización Q4_K_M.
- Sin soporte de tool calling ni function calling (la plantilla no incluye herramientas).
- Sin modo de razonamiento (la plantilla no incluye etiquetas think).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Sin capacidades de visión ni audio documentadas.

## Casos de uso

- Validación de motores de inferencia: comparar los logits de Janas-LLM frente a llama.cpp sobre el mismo GGUF permite detectar errores de implementación en la arquitectura `hunyuan-dense`, el tokenizador o la plantilla de chat, como hace el propio autor con `llm_eval`.
- Traducción local en equipos sin GPU dedicada: el fichero Q4_K_M de 4,62 GB cabe en memoria RAM de un portátil convencional y se ejecuta en CPU con Janas-LLM, útil para traducciones puntuales sin conexión.
- Traducción en el borde con aceleración integrada: el autor valida ejecución en CPU, GPU Arc y NPU de un Intel Core Ultra 9 185H, lo que permite desplegar traducción en portátiles con aceleradores integrados.
- Desarrollo y depuración del formato JNS: sirve como caso de prueba reproducible para `gguf2jns` y para verificar que la conversión de GGUF a JNS conserva metadatos y comportamiento numérico.
- Integración en pipelines de traducción por lotes: al ser un modelo de 7B cuantizado a 4 bits, puede procesar documentos largos en servidores sin GPU mediante Janas-LLM, siempre que la licencia Apache 2.0 y las condiciones del modelo base lo permitan.
- Referencia para conversiones de otros modelos Hunyuan: el procedimiento documentado (GGUF de Tencent a JNS con `gguf2jns`) es replicable para otros modelos de la misma familia con arquitectura `hunyuan-dense`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor solo reporta métricas de fidelidad numérica frente a llama.cpp, no de calidad de traducción ni de velocidad:

| Prueba | Coincidencia con llama.cpp |
|---|---|
| CPU, token a token | 288 de 300 posiciones |
| CPU, bloques de 64 | 245 de 256 |
| GPU, bloques de 64 | 245 de 256 |
| NPU (FP16), bloques de 64 | 250 de 256 |
| GPU y NPU, bloques de 64 | 250 de 256 |
| Tokenizador | 749 de 749 tokens |
| Plantilla de chat (Jinja2) | 36 de 36 conversaciones |

El autor indica expresamente que no se midieron cifras de velocidad.

## Requisitos de hardware

- VRAM/RAM estimada: el fichero JNS ocupa 4,62 GB en disco; en inferencia Q4_K_M se necesita aproximadamente esa cantidad más el espacio de trabajo del contexto (no cuantificado en la model card).
- GPU recomendadas: no disponibles. El autor solo valida en la GPU integrada Arc de un Intel Core Ultra 9 185H.
- Cabe en GPU de consumo: sí, con 6-8 GB de VRAM es suficiente para el peso Q4_K_M; no se documentan pruebas en RTX 4090, A100 ni H100.
- Despliegue: exclusivamente mediante Janas-LLM (motor en C de prabanta-dev/janas), en CPU, GPU o NPU. No es compatible con llama.cpp, vLLM, Ollama ni TGI, ya que el formato JNS solo lo lee Janas-LLM.
- Latencia y throughput: no disponibles; el autor no midió velocidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Motor compatible |
|---|---|---|---|---|---|
| Hy-MT2-7B-JNS | 7B (denso) | No disponible | JNS (Q4_K_M) | Apache 2.0 | Janas-LLM |
| tencent/Hy-MT2-7B | 7B (denso) | No disponible | Safetensors (original) | Apache 2.0 | Transformers, vLLM, TGI |
| tencent/Hy-MT2-7B-GGUF | 7B (denso) | No disponible | GGUF (Q4_K_M y otras) | Apache 2.0 | llama.cpp, Ollama |

La diferencia entre los tres no es de arquitectura ni de entrenamiento, sino de formato y motor de ejecución: Hy-MT2-7B-JNS es una reescritura del GGUF de Tencent para Janas-LLM. Para uso general en producción, el GGUF original o los safetensors son preferibles por compatibilidad de herramientas.

## Limitaciones y advertencias

- Incompatibilidad con la versión actual de Janas y Brebus (2026-12-28) y anteriores: requiere compilar la rama `develop` hasta la siguiente release.
- El fichero JNS solo lo lee Janas-LLM; no funciona con llama.cpp, Ollama, vLLM ni otros motores estándar.
- Modelo exclusivamente de traducción: su plantilla no soporta razonamiento ni herramientas, por lo que no debe usarse como asistente general.
- No se han publicado evaluaciones de calidad de traducción (BLEU, COMET u otras) en la información disponible.
- Riesgo de alucinación en traducción no cuantificado; el autor no documenta sesgos ni limitaciones idiomáticas.
- La conversión no fue validada en velocidad; solo en fidelidad de logits.
- Licencia Apache 2.0 heredada del modelo base, con obligación de atribución a Tencent y al proyecto Janas; la licencia GPL-3.0-or-later del motor Janas-LLM no se aplica a estos ficheros.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso comunitario ni soporte.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/prabanta-dev/Hy-MT2-7B-JNS
- Modelo base: https://huggingface.co/tencent/Hy-MT2-7B
- GGUF de origen: https://huggingface.co/tencent/Hy-MT2-7B-GGUF
- Motor Janas (rama develop): https://github.com/prabanta-dev/janas/tree/develop
- Repositorio Janas: https://github.com/prabanta-dev/janas
