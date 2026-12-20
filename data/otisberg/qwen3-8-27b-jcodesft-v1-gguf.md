# otisberg/qwen3.8-27B-jcodeSFT-v1-GGUF

## Resumen

`otisberg/qwen3.8-27B-jcodeSFT-v1-GGUF` es la version cuantizada en formato GGUF del modelo `otisberg/qwen3.8-27B-jcodeSFT-v1`, un Qwen3.8-27B afinado en dos etapas para el lenguaje de programacion J (JSoftware). Lo publica el usuario `otisberg` y esta pensado para ejecutarse con `llama.cpp`, `llama-server`, Ollama y LM Studio, con soporte para las capas hibridas GatedDeltaNet de Qwen3.8.

El modelo parte de `unsloth/Qwen3.8-27B`, pasa por un preentrenamiento continuado (CPT) sobre documentacion de la wiki de JSoftware y codigo del repositorio de J, y despues por un SFT supervisado sobre 1.747 pares de preguntas y respuestas de J verificados contra `jconsole` 9.8. El repo GGUF ofrece tres cuantizaciones (Q8_0, UD-Q4_K_XL y Q4_K_M) generadas desde los pesos BF16 fusionados, con matriz de importancia oficial de Unsloth en los formatos de 4 bits.

Es relevante porque J es un lenguaje array terse y de nicho donde los modelos generalistas fallan con frecuencia en la sintaxis de primitivas y en el razonamiento sobre rangos y formas; un ajuste especifico con verificacion contra interprete cubre ese hueco y permite desplegarlo en hardware de consumo gracias a las cuantizaciones de 15-16 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con capas GatedDeltaNet (familia Qwen3.8), segun notas de uso del autor |
| Parametros totales | 27.320.697.856 (~27,3 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la ficha; el SFT se entreno con `max_seq_length=4096` |
| Tipos de cuantizacion | Q8_0, UD-Q4_K_XL (dinamica mixta de Unsloth), Q4_K_M |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 (heredada del modelo base) |
| Formato de pesos | GGUF (convertido con `llama.cpp` desde safetensors BF16 fusionados) |

## Arquitectura y entrenamiento

El modelo es un Qwen3.8-27B con arquitectura hibrida que combina capas GatedDeltaNet con capas de atencion y FFN; el autor indica que el LoRA de SFT apunto especificamente a esas capas. El linaje es: base `unsloth/Qwen3.8-27B` -> CPT `otisberg/qwen3.8-27B-jcodeCPT-v2` -> SFT `otisberg/qwen3.8-27B-jcodeSFT-v1`.

La etapa 1 (CPT) uso el dataset `otisberg/j_cpt_noarchive` con 11.570 filas de documentacion de la wiki de JSoftware y codigo del repositorio de J, con un LoRA BF16 fusionado a 16 bits tras 706 pasos y 2 epocas (train loss 1,1184; val loss 1,2914). La etapa 2 (SFT) uso `otisberg/j_sft_merged`, con 1.747 pares unicos de Q&A de J procedentes de `JPhrases`, `JforC`, Rosetta Code y Exercism, verificados contra J 9.8 `jconsole`. El LoRA tenia r=16, alpha=16, `max_seq_length=4096`, batch efectivo de 8 y LR coseno de 2e-4; se selecciono el checkpoint-400 (val loss 0,8430; train loss 0,6097) y se fusiono a BF16.

Las cuantizaciones GGUF se generaron con `llama.cpp`; `UD-Q4_K_XL` y `Q4_K_M` emplean la matriz de importancia oficial de Unsloth (`imatrix_unsloth.gguf`).

## Capacidades

- Generacion de texto y razonamiento general en ingles, heredados del Qwen3.8-27B base.
- Especializacion en el lenguaje de programacion J: sintaxis de primitivas, composicion tacit, verbos, adverbios y conjunciones, y explicacion de expresiones tersas.
- Generacion y explicacion de codigo J, incluyendo traduccion de fragmentos entre J y otros lenguajes cuando el dataset de SFT lo cubre.
- Conversacional: el repo esta etiquetado como `conversational` y las cuantizaciones estan pensadas para chat multi-turno.
- Compatible con tool calling mediante servidor MCP o herramienta externa: el autor recomienda emparejarlo con un `jconsole` en vivo para verificar comportamiento de rangos y formas en expresiones tacit complejas.
- Capacidades multilingues: limitadas al ingles segun la etiqueta `language: en`.
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito (etiquetas think) en la informacion disponible.

## Casos de uso

- Asistente de programacion en J: el modelo puede responder preguntas sobre primitivas, adverbios y composicion tacit con la sintaxis correcta, algo que los modelos generalistas suelen fallar; la verificacion contra `jconsole` en el SFT reduce errores de forma y rango.
- Generacion de codigo J en pipelines de analisis de datos: util para escribir verbos y expresiones encadenadas sobre arrays, con la ventaja de que el modelo ha visto codigo real del repositorio de J.
- Traduccion y modernizacion de codigo legacy en J: explicar y reescribir fragmentos de `JPhrases` o `JforC` en versiones modernas de J, ya que esas fuentes forman parte del dataset de SFT.
- Tutorizacion interactiva: conversaciones multi-turno para explicar expresiones tacit y su evaluacion paso a paso, apoyandose en la naturaleza conversacional del repo.
- Integracion con herramientas: conectado a un servidor MCP de `jconsole`, el modelo puede proponer una expresion, ejecutarla y corregirla segun el resultado real, lo que resulta adecuado para agentes de codigo en entornos J.
- Evaluacion de ejercicios tipo Exercism o Rosetta Code: el modelo ha sido entrenado con pares verificados de esas fuentes, por lo que puede resolver y revisar problemas de esos catalogos.
- Despliegue local en estaciones de trabajo: con la cuantizacion `Q4_K_M` (15,84 GB) o `UD-Q4_K_XL` (16,51 GB) cabe en GPUs de consumo de 24 GB y permite uso offline en entornos sin acceso a la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada por el autor son las perdidas de entrenamiento y validacion de cada etapa (CPT: train 1,1184 / val 1,2914; SFT: train 0,6097 / val 0,8430 en checkpoint-400).

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 27 GB para Q8_0 (27,05 GB de archivo), 16,5 GB para UD-Q4_K_XL y 15,8 GB para Q4_K_M, mas el overhead de contexto KV cache.
- GPU recomendadas: A100 40/80 GB o H100 para Q8_0 con contexto largo; RTX 4090 (24 GB) o RTX 3090 para UD-Q4_K_XL y Q4_K_M con contexto moderado.
- Cabe en GPU de consumo: si, en GPUs de 24 GB o mas con las cuantizaciones de 4 bits; Q8_0 requiere 32 GB o mas.
- Opciones de despliegue: `llama.cpp`, `llama-server`, Ollama, LM Studio, AMD Lemonade / Gufo; el autor indica compatibilidad con builds recientes que soporten las capas hibridas GatedDeltaNet de Qwen3.8.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| otisberg/qwen3.8-27B-jcodeSFT-v1-GGUF | ~27,3 B | no disponible (SFT a 4096) | Lenguaje J (CPT + SFT verificado) | Apache 2.0 | GGUF en Hugging Face |
| unsloth/Qwen3.8-27B | 27 B (familia) | no disponible | Generalista | Apache 2.0 (heredada) | Pesos base en Hugging Face |
| otisberg/qwen3.8-27B-jcodeCPT-v2 | 27 B (familia) | no disponible | Solo CPT sobre J, sin SFT | Apache 2.0 | Pesos BF16 en Hugging Face |
| otisberg/qwen3.8-27B-jcodeSFT-v1 | 27 B (familia) | no disponible | Version BF16 del SFT | Apache 2.0 | Safetensors en Hugging Face |

No se dispone de datos de benchmarks comparativos entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta especializado en J y en ingles; su rendimiento en otros idiomas o tareas generales puede degradarse respecto al Qwen3.8-27B base.
- La ventana de contexto efectiva no esta documentada; el SFT se entreno con 4096 tokens, por lo que contextos mucho mayores pueden degradar la calidad.
- Riesgo de alucinacion en sintaxis de J: el autor recomienda explicitamente emparejarlo con `jconsole` en vivo para expresiones tacit complejas y verificar rangos y formas.
- El dataset de SFT es pequeno (1.747 pares), lo que puede limitar la cobertura de casos raros o primitivas poco documentadas.
- Licencia Apache 2.0 heredada del base: permite uso comercial, pero conviene revisar las condiciones del modelo base `unsloth/Qwen3.8-27B` por si anade restricciones adicionales.
- Requiere builds recientes de `llama.cpp` con soporte para capas hibridas GatedDeltaNet; versiones antiguas pueden no cargar el modelo correctamente.
- El repo tiene 0 likes y 824 descargas en el momento de la ficha; es un modelo de nicho sin validacion comunitaria amplia.

## Enlaces

- Repositorio GGUF: https://huggingface.co/otisberg/qwen3.8-27B-jcodeSFT-v1-GGUF
- Modelo base SFT (BF16): https://huggingface.co/otisberg/qwen3.8-27B-jcodeSFT-v1
- Etapa CPT: https://huggingface.co/otisberg/qwen3.8-27B-jcodeCPT-v2
- Dataset CPT: https://huggingface.co/datasets/otisberg/j_cpt_noarchive
- Dataset SFT: https://huggingface.co/datasets/otisberg/j_sft_merged
- Modelo base original: https://huggingface.co/unsloth/Qwen3.8-27B
- Web de JSoftware: https://www.jsoftware.com/
