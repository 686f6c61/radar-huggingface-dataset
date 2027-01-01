# prabanta-dev/granite-4.2-3b-JNS

## Resumen

Granite 4.2 3B JNS es una conversión del modelo Granite 4.2 3B de IBM al formato JNS, el formato propietario del motor de inferencia Janas-LLM, desarrollado dentro del proyecto Janas. El modelo original es un transformer de 3.000 millones de parámetros diseñado para generación de texto, razonamiento y uso de herramientas (tool calling), y esta versión mantiene los pesos cuantizados en Q4_K_M (procedentes del GGUF oficial de IBM) sin reentrenamiento ni poda.

La relevancia de esta ficha es acotada: el artefacto solo puede leerse con Janas-LLM, el motor en C del proyecto Janas, pensado para equipos convencionales con o sin GPU (e incluso NPU). El autor documenta una validación numérica frente a llama.cpp sobre una conversación de 300 tokens: coincidencia del token más probable en 288 de 300 posiciones en CPU token a token, y 246 de 256 en bloques de 64 en CPU, GPU y NPU, con una distancia media de logits de 0,24.

No es un modelo nuevo ni un fine-tune: es un cambio de contenedor y de orden de lectura de los pesos. Su utilidad depende por completo de la adopción de Janas-LLM, y el propio autor advierte de que la arquitectura `granite` no se reconoce en la versión estable del motor (2026-12-28) y requiere la rama `develop`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (arquitectura `granite`, según el campo de compatibilidad del motor) |
| Parametros totales | 3.000 millones (3B, según el nombre del modelo base) |
| Parametros activos | No aplica (no es MoE; no disponible en la información proporcionada) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (único archivo publicado, `granite-4.2-3b-q4km.jns`) |
| Idiomas soportados | No disponible (la model card cita una prueba con texto en nueve sistemas de escritura, sin listar idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | JNS (formato de Janas-LLM); convertido desde GGUF Q4_K_M de IBM |

## Arquitectura y entrenamiento

El modelo base, `ibm-granite/granite-4.2-3b`, es un transformer de 3.000 millones de parámetros de la familia Granite 4.2 de IBM. La model card de esta conversión no detalla la arquitectura interna (número de capas, atención, heads o contexto nativo), pero sí indica que el motor lee la arquitectura `granite` y que el modelo razona bajo petición y llama a herramientas en su propia notación XML. No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

La conversión no implica entrenamiento: la model card afirma explícitamente que «nothing was retrained or pruned». El archivo JNS proviene de `granite-4.2-3b-Q4_K_M.gguf` (revisión `c40945d7`, SHA-256 `e0406663…`), cuantizado por IBM, y fue reescrito con la herramienta `gguf2jns` de Janas-LLM en el orden de lectura del motor, arrastrando los metadatos del GGUF. El artefacto resultante ocupa 2,24 GB (el repositorio, 2,2 GB) y tiene SHA-256 `be3418e9…`.

## Capacidades

- Generación de texto conversacional en el formato de plantilla de chat del modelo.
- Razonamiento bajo petición (la model card indica que «the model reasons on request»).
- Llamada a herramientas (tool calling) en una notación XML propia del modelo.
- Renderizado de la plantilla de chat: Janas-LLM interpreta la plantilla como Jinja2 (36 de 36 conversaciones verificadas).
- Tokenización consistente con llama.cpp: 1.085 de 1.085 tokens coincidentes en texto con nueve sistemas de escritura, emoji, espacios repetidos y marcas combinantes.
- Ejecución en CPU, GPU Arc y NPU (Intel AI Boost) en el caso de prueba del autor.
- No se documentan capacidades de visión, audio, ni modo de pensamiento explícito con etiquetas think.

## Casos de uso

- Pruebas de paridad numérica de motores: usar el archivo JNS para contrastar los logits de Janas-LLM contra llama.cpp sobre el mismo GGUF. Es el uso documentado con datos concretos (288 de 300 posiciones coincidentes en CPU token a token).
- Despliegue en equipos sin GPU dedicada: el modelo en Q4_K_M ocupa 2,24 GB y Janas-LLM está escrito en C, lo que permite ejecutarlo en un portátil con CPU Intel Core Ultra 9 185H, el hardware del benchmark del autor.
- Aceleración híbrida CPU/GPU/NPU: el autor reporta coherencia de salida (246 de 256 en bloques de 64) al repartir capas entre CPU, GPU Arc y NPU, escenario habitual en ultrabooks con NPU integrada.
- Evaluación de tool calling en notación XML: útil si el pipeline del usuario ya consume llamadas a herramientas en el esquema XML de Granite y quiere migrar el motor de inferencia sin tocar el parser.
- Prototipado de asistentes conversacionales locales: para desarrolladores que requieren inferencia 100 % on-device sin dependencias de CUDA ni de runtimes de Python.
- Integración en herramientas de CI para comparar tokenizadores: el caso documentado de verificación del tokenizador (1.085 de 1.085) sirve como test de regresión al integrar nuevos modelos o actualizar el motor.

Conviene tener en cuenta que el proyecto Janas no publica cifras de velocidad, por lo que estos casos no pueden presupuestarse en latencia todavía.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible (MMLU, HumanEval, GSM8K u otros). El único dato de rendimiento publicado es una verificación numérica frente a llama.cpp (commit `4ce0974e7`) sobre una conversación de 300 tokens generada por el propio Granite 4.2 3B:

| Dispositivo (Intel Core Ultra 9 185H, Arc GPU, NPU AI Boost) | Token más probable igual a llama.cpp |
|---|---:|
| CPU, token a token | 288 de 300 |
| CPU, bloques de 64 | 246 de 256 |
| GPU (productos), bloques de 64 | 246 de 256 |
| GPU, pasada completa | logits idénticos byte a byte a los de la CPU |
| NPU, 40 de 40 capas en FP16, bloques de 64 | 246 de 256 |
| GPU y NPU combinadas, bloques de 64 | 246 de 256 |

La distancia media de los logits frente a llama.cpp es de 0,24. De las 12 posiciones discrepantes, 10 son empates (los dos tokens más probables de llama.cpp difieren en menos de 0,5 logits) y 2 no lo son (diferencia de 0,92 y 1,67). Las capas en NPU (FP16) se alejan de la CPU de Janas-LLM 0,25 de media, magnitud comparable a la distancia frente a llama.cpp. El autor subraya que estas cifras validan los números, no la velocidad: no se midió velocidad para este modelo.

## Requisitos de hardware

- VRAM/almacenamiento del archivo: 2,24 GB en Q4_K_M (formato JNS).
- Cabe en GPU de consumo: sí, con 2,24 GB de pesos cualquier GPU con 4 GB o más de VRAM es suficiente en términos de memoria; no se han validado modelos concretos (RTX 4090, RTX 4060, etc.) en la información disponible.
- GPU de datacenter (A100, H100): no se menciona soporte ni pruebas; no disponible.
- Pruebas de referencia del autor: Intel Core Ultra 9 185H con iGPU Arc y NPU AI Boost, con reparto de capas (40 de 40 capas en el NPU en FP16).
- Motor de despliegue: exclusivamente Janas-LLM (proyecto Janas, escrito en C); no es compatible con llama.cpp, vLLM, Ollama ni TGI, que no leen el formato JNS. La rama `develop` es necesaria hasta que la arquitectura `granite` se añada a la versión estable.
- Latencia y throughput: no disponibles; el autor indica explícitamente que no se han medido cifras de velocidad.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Motor compatible |
|---|---|---|---|---|---|
| `prabanta-dev/granite-4.2-3b-JNS` | ~3B | No disponible | JNS (Q4_K_M, 2,24 GB) | Apache 2.0 | Solo Janas-LLM |
| `ibm-granite/granite-4.2-3b` | ~3B | No disponible | Safetensors / GGUF | Apache 2.0 | Transformers, llama.cpp, vLLM, etc. |
| `ibm-granite/granite-4.2-3b-GGUF` (Q4_K_M) | ~3B | No disponible | GGUF | Apache 2.0 | llama.cpp y derivados |

Ambos modelos originales están referenciados explícitamente en la model card como origen de los pesos. No se dispone de datos de benchmarks que permitan comparar rendimiento cuantitativo con ellos ni con alternativas de terceros; cualquier comparación de calidad sería especulativa.

## Limitaciones y advertencias

- Formato propietario: los archivos solo los lee Janas-LLM; no se pueden cargar en llama.cpp, vLLM, Ollama, TGI ni Transformers.
- Incompatibilidad con versiones estables: no funciona con Janas/Brebus en la versión 2026-12-28 ni anteriores; requiere la rama `develop`.
- Verificación parcial: la paridad frente a llama.cpp se comprobó a 288 de 300 posiciones; 12 difieren, dos de ellas por más de 0,5 logits (0,92 y 1,67), no solo por empates.
- Sensibilidad al orden de las sumas: el autor advierte de que este modelo es sensible al orden de las operaciones, de modo que el reparto de capas entre CPU, GPU y NPU cambia los resultados (distancia de 0,25 entre NPU FP16 y CPU de Janas-LLM).
- Sin datos de rendimiento: no hay cifras de latencia ni throughput publicadas; no es apto para presupuestos de producción sin medición previa.
- Sin datos de sesgo, alucinación ni idiomas soportados en la información disponible; la prueba de tokenización con nueve sistemas de escritura no acredita calidad multilingüe generativa.
- Proyecto incipiente: 0 descargas y 0 likes en el momento de la ficha; no hay evidencia de uso en producción.
- Licencia: Apache 2.0 permite uso comercial, pero el motor Janas-LLM es GPL-3.0-or-later; el autor aclara que la licencia del motor no aplica a estos archivos. Conviene revisar la compatibilidad si se distribuye el motor junto con los pesos.
- El repositorio no incluye datos de configuración de contexto, por lo que no se puede verificar el límite de ventana nativo del modelo.
- Riesgo de deriva por cuantización: esta ficha no incluye medición de degradación de calidad respecto al modelo en FP16; no disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/prabanta-dev/granite-4.2-3b-JNS
- Modelo base: https://huggingface.co/ibm-granite/granite-4.2-3b
- GGUF oficial: https://huggingface.co/ibm-granite/granite-4.2-3b-GGUF
- Repositorio del motor Janas (rama develop): https://github.com/prabanta-dev/janas/tree/develop
- Repositorio principal de Janas: https://github.com/prabanta-dev/janas
