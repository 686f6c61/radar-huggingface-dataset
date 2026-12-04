# webmp3/Sakura-Flint-v1.1-imatrix-GGUF

## Resumen

Sakura-Flint-v1.1-imatrix-GGUF es una cuantización comunitaria en formato GGUF del modelo RecursiveSI/flint-v1.1, publicada por el usuario webmp3. No se trata de un modelo entrenado desde cero, sino de una re-cuantización de un GGUF BF16 intermedio (ggml-org/Flint-v1.1-GGUF) aplicando una matriz de importancia (imatrix) calculada con llama-imatrix sobre un texto de calibración fijo. El objetivo es ofrecer variantes de menor tamaño que el checkpoint original de 79,6 GB en BF16, manteniendo la fidelidad de pesos en la medida de lo posible.

El modelo base cuenta con 39.785.287.456 parámetros (aproximadamente 39,8 mil millones) según los safetensors del repositorio original, y está etiquetado con arquitectura propietaria `flint`. Los idiomas declarados son inglés y chino. La licencia es Apache 2.0, lo que permite uso comercial con atribución.

La relevancia de esta ficha radica en que documenta una ruta de despliegue práctica para un modelo de casi 40 mil millones de parámetros en hardware de consumo, mediante cuatro cuantizaciones (Q2_K, Q3_K_M, Q4_K_M y Q5_K_M) que van de 14,7 GB a 28,3 GB. No obstante, el autor no aporta benchmarks de calidad, perplejidad ni evaluación de codificación, por lo que cualquier afirmación sobre degradación por cuantización debe tratarse con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `flint` (transformer, detalles internos no disponibles) |
| Parametros totales | 39.785.287.456 (39,8 B) |
| Parametros activos | no disponible (no se declara MoE) |
| Longitud de contexto | no disponible (el ejemplo de llama-server usa `-c 8192`) |
| Tipos de cuantizacion | Q2_K (14,7 GB), Q3_K_M (19,1 GB), Q4_K_M (24,2 GB), Q5_K_M (28,3 GB) |
| Idiomas soportados | inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (re-cuantizado desde GGUF BF16; el original también ofrece nvfp4) |

## Arquitectura y entrenamiento

El modelo base declara la arquitectura `flint`, sin que la información disponible detalle si se trata de un transformer denso, un MoE o una variante híbrida. El recuento de parámetros (39,8 B) y el tamaño BF16 de 79,6 GB son coherentes con un modelo denso de esa magnitud. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF, DPO o similar.

La innovación técnica de esta publicación no reside en el modelo, sino en el proceso de cuantización: se calculó una matriz de importancia (imatrix) con `llama-imatrix` sobre un texto de calibración fijo de 6144 bytes (inglés, alemán y chino, con código y formatos de datos, en dominio público), dividido en 11 fragmentos de 128 tokens. Esa matriz se aplicó durante la cuantización con los kernels GGML de llama.cpp. El autor advierte explícitamente que el texto de calibración es corto y que no reclama mejora de calidad sin un benchmark medido. Los tensores de normalización y otros se mantienen en F32 o tipos superiores según los presets de llama.cpp, como detalla la tabla de tipos por archivo de la model card.

## Capacidades

- Generación de texto conversacional en inglés y chino, según la etiqueta `conversational` del repositorio.
- Razonamiento general y respuesta a instrucciones, heredado del modelo base (sin evaluación publicada).
- Compatibilidad con endpoints OpenAI (`endpoints_compatible`), lo que permite integrarlo en servidores tipo `llama-server`.
- Ejecución local mediante llama.cpp, LM Studio y Ollama (con versiones que soporten la arquitectura `flint`).
- No se declaran capacidades de visión, audio, tool calling ni modo de razonamiento extendido en la información disponible.
- No se documentan capacidades específicas de agentes o razonamiento multi-paso.

## Casos de uso

- Despliegue local en estación de trabajo: cargar la variante Q4_K_M (24,2 GB) con `llama-server -c 8192` permite servir una API compatible con OpenAI en `http://127.0.0.1:8080/v1` para prototipos internos sin depender de la nube.
- Experimentación con modelos de ~40 B en hardware de consumo: la variante Q2_K (14,7 GB) cabe en GPUs con 16-24 GB de VRAM y permite evaluar el comportamiento del modelo base antes de invertir en infraestructura mayor.
- Chat conversacional bilingüe inglés-chino: adecuado para equipos que necesiten un asistente local en ambos idiomas, aunque sin garantías de calidad medidas por el autor.
- Integración en LM Studio u Ollama para pruebas de prompts y comparación cualitativa entre cuantizaciones, aprovechando la disponibilidad de cuatro niveles distintos del mismo checkpoint.
- Pipeline de evaluación interna: usar las cuatro variantes para medir la degradación por cuantización con el propio conjunto de validación de la organización, dado que el autor no publica métricas.
- Servicio de inferencia en CPU o GPU mixta con llama.cpp: la variante Q3_K_M (19,1 GB) permite repartir capas entre VRAM y RAM del sistema en equipos con 32 GB de memoria unificada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se reclama ningún benchmark de codificación, perplejidad ni puntuación de calidad, y que la única verificación realizada es que cada archivo GGUF se carga en llama.cpp y genera texto una vez.

## Requisitos de hardware

- VRAM estimada para inferencia (pesos + overhead de contexto):
  - Q2_K: ~15-17 GB.
  - Q3_K_M: ~19-21 GB.
  - Q4_K_M: ~25-27 GB.
  - Q5_K_M: ~29-31 GB.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 6000 Ada para las variantes Q4_K_M y Q5_K_M con contexto amplio; RTX 4090 (24 GB) solo para Q2_K y, con ajustes, Q3_K_M.
- Cabe en GPU de consumo: Q2_K en RTX 4090/3090 (24 GB) y GPUs de 16 GB con contexto reducido; Q3_K_M en 24 GB con contexto limitado. Q4_K_M y Q5_K_M requieren 32 GB o más de VRAM o descarga parcial a RAM.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`), LM Studio, Ollama. El autor no ha probado LM Studio ni Ollama.
- Latencia y throughput: no disponibles. Dependen del hardware y del número de capas descargadas a CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Sakura-Flint-v1.1-imatrix-GGUF | 39,8 B | no disponible | Apache 2.0 | GGUF | Cuantización comunitaria, sin benchmarks |
| RecursiveSI/flint-v1.1 (base) | 39,8 B | no disponible | Apache 2.0 | safetensors, GGUF, nvfp4 | Modelo original, sin datos de evaluación en la información disponible |
| Alternativas de ~40 B | no disponible | no disponible | no disponible | no disponible | No se dispone de información sobre modelos comparables en la búsqueda realizada |

## Limitaciones y advertencias

- No es una publicación oficial del autor del modelo base; es una cuantización comunitaria independiente.
- Ausencia total de benchmarks: no hay perplejidad, MMLU, HumanEval ni ninguna métrica que permita estimar la degradación introducida por la cuantización.
- El texto de calibración para la imatrix es muy corto (6144 bytes, 11 fragmentos de 128 tokens), lo que limita la representatividad de la matriz de importancia.
- Idiomas declarados solo inglés y chino; no se garantiza un comportamiento correcto en castellano.
- Riesgo de alucinación y sesgos: no evaluado ni documentado por el autor.
- Longitud de contexto no declarada; el ejemplo de servidor usa 8192 tokens, pero no debe asumirse como máximo.
- Compatibilidad dependiente de la versión de llama.cpp: se requiere una build que soporte la arquitectura `flint`; las pruebas se hicieron con el commit `19ff817fb25e9a1b838b1d7f9f4325f7bf9779c4`.
- Licencia Apache 2.0 permite uso comercial, pero la atribución al autor original (RecursiveSI) y al cuantizador debe mantenerse.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación por parte de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/webmp3/Sakura-Flint-v1.1-imatrix-GGUF
- Modelo base: https://huggingface.co/RecursiveSI/flint-v1.1
- GGUF BF16 de origen: https://huggingface.co/ggml-org/Flint-v1.1-GGUF
- Model card del commit de origen: https://huggingface.co/ggml-org/Flint-v1.1-GGUF/blob/1b02bc87634fcb7d93250afdd9f4303f7aa118c8/README.md
- llama.cpp: https://github.com/ggml-org/llama.cpp
