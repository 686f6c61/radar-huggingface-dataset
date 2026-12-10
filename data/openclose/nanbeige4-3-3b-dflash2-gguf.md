# openclose/Nanbeige4.3-3B-DFlash2-GGUF

## Resumen

Nanbeige4.3-3B-DFlash2-GGUF es un repositorio empaquetado que reúne, en un único lugar, el modelo Nanbeige4.3-3B en cuantización 4 bits (Q4_K_M) junto con su borrador de decodificación especulativa DFlash2 convertido a GGUF. Ambos componentes son desarrollados por el equipo Nanbeige y publicados bajo licencia Apache 2.0; el autor de este repositorio (openclose) no modifica los pesos más allá de la conversión de formato del borrador. El objetivo es facilitar el despliegue en llama.cpp de la decodificación especulativa sin tener que descargar y convertir artefactos por separado.

El modelo principal es un transformer conversacional de aproximadamente 872 millones de parámetros según los safetensors del modelo base, aunque la nomenclatura comercial lo etiqueta como "3B" (la cifra hace referencia a la familia, no al recuento exacto de parámetros del checkpoint publicado). El borrador DFlash2 es un modelo auxiliar de menor tamaño que propone tokens candidatos que el modelo principal verifica en paralelo, acelerando la generación.

La relevancia de este paquete es práctica: permite obtener aceleraciones medibles en inferencia local. Según las mediciones del autor en una RTX 3060 de 12 GB con llama.cpp b13084, el sistema consume unos 6,3 GB de VRAM y alcanza aproximadamente 72 tokens/s en prosa y 150-160 tokens/s en código y razonamiento con el modo thinking desactivado, frente a unos 60 tokens/s sin el borrador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo principal) + borrador de decodificacion especulativa DFlash2 |
| Parametros totales | 872.445.184 (modelo principal, segun safetensors); borrador: no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 16.384 tokens en la configuracion de ejemplo del autor (contexto maximo nativo: no disponible) |
| Tipos de cuantizacion | Q4_K_M (modelo principal), Q8_0 (borrador DFlash2) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo principal Nanbeige4.3-3B es un transformer denso de tipo decoder-only orientado a conversacion. El repositorio no documenta el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; esa informacion remite a la model card oficial del modelo base. El componente DFlash2 es un modelo borrador de decodificacion especulativa: genera propuestas de tokens que el modelo principal valida en una sola pasada, reduciendo el numero de pasos de decodificacion secuencial.

La innovacion tecnica destacable es la integracion de decodificacion especulativa en llama.cpp mediante el tipo de borrador `draft-dflash2`, con un maximo de 7 tokens propuestos por paso (`--spec-draft-n-max 7`). El borrador se convirtio con `convert_hf_to_gguf.py` usando el directorio del modelo principal como referencia (`--target-model-dir`), lo que garantiza compatibilidad de vocabulario y configuracion entre ambos artefactos.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento y codigo: el autor reporta mayores tasas de tokens/s en estas tareas con el borrador activo (150-160 tokens/s frente a 72 en prosa).
- Modo thinking: la model card menciona la posibilidad de desactivarlo; con thinking off se obtienen las cifras de rendimiento citadas.
- Decodificacion especulativa integrada en llama.cpp para acelerar la inferencia.
- Compatibilidad con endpoints (`endpoints_compatible` en los tags), lo que sugiere uso via API compatible con OpenAI.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible.
- Vision o audio: no disponible.
- Soporte multilingue: no disponible.

## Casos de uso

- Asistente conversacional local: desplegar el par modelo+borrador con `llama-server` permite servir un chatbot en una GPU de consumo con contexto de 16K tokens y latencia reducida gracias a la decodificacion especulativa.
- Generacion de codigo asistida en el editor: con 150-160 tokens/s en tareas de codigo, el modelo es adecuado para autocompletado y generacion de fragmentos en herramientas tipo plugin que consulten un endpoint local compatible.
- Prototipado de aplicaciones con API compatible OpenAI: el tag `endpoints_compatible` permite apuntar clientes existentes al servidor llama.cpp sin reescribir integraciones.
- Evaluacion de tecnicas de decodificacion especulativa: el repositorio sirve como referencia reproducible para medir el impacto de DFlash2 en throughput y calidad frente a decodificacion estandar.
- Inferencia en hardware modesto: con unos 6,3 GB de VRAM en una RTX 3060, encaja en estaciones de trabajo con GPUs de gama media para tareas de procesamiento de texto por lotes.
- Razonamiento ligero en local: para tareas de analisis y respuesta con cadenas de razonamiento cortas, el modo thinking combinado con el borrador ofrece un equilibrio entre calidad y velocidad en equipos sin aceleradores de datacenter.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El autor solo reporta metricas de velocidad medidas en una RTX 3060 (12 GB) con llama.cpp b13084:

| Metrica | Sin borrador | Con borrador DFlash2 |
|---|---|---|
| Throughput en prosa | ~60 tokens/s | ~72 tokens/s |
| Throughput en codigo y razonamiento | no disponible | 150-160 tokens/s |
| VRAM ocupada | no disponible | ~6,3 GB |

## Requisitos de hardware

- VRAM estimada: aproximadamente 6,3 GB con Q4_K_M (modelo) + Q8_0 (borrador) y cache KV en q8_0, segun la medicion del autor.
- GPU recomendadas: RTX 3060 12 GB (verificada por el autor); cualquier GPU con 8 GB o mas de VRAM deberia ser suficiente para esta configuracion.
- Cabe en GPU de consumo: si, al menos en RTX 3060 y modelos superiores con 8-12 GB.
- Opciones de despliegue: llama.cpp (llama-server) con flags `-ngl 99 -fa on -c 16384 -ctk q8_0 -ctv q8_0 --jinja -md <borrador> --spec-type draft-dflash2 --spec-draft-n-max 7`. Otras herramientas (vLLM, TGI, Ollama) no estan documentadas para este par en la informacion disponible.
- Latencia y throughput: ~72 tokens/s en prosa y 150-160 tokens/s en codigo/razonamiento con thinking desactivado en RTX 3060.

## Comparativa con modelos similares

No se dispone de datos de benchmarks del modelo base en la informacion proporcionada, por lo que no es posible establecer una comparativa de rendimiento rigurosa. A nivel de categoria, se trata de un modelo denso de menos de 1.000 millones de parametros en formato GGUF, comparable en despliegue a otros modelos pequenos conversacionales de la misma franja (por ejemplo, familias de 1-3B en GGUF), pero no se dispone de sus especificaciones exactas ni de resultados medidos para contrastar.

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| Nanbeige4.3-3B (este repo) | 872 M | 16K en config. de ejemplo | Apache 2.0 | GGUF |
| Alternativas de 1-3B en GGUF | no disponible | no disponible | no disponible | GGUF |

## Limitaciones y advertencias

- La cifra "3B" del nombre no coincide con los 872 millones de parametros del checkpoint; conviene verificar el recuento real antes de dimensionar hardware.
- No hay informacion sobre sesgos, datos de entrenamiento ni evaluaciones de seguridad del modelo base en este repositorio.
- Riesgo de alucinacion inherente a modelos de este tamano; no se han publicado evaluaciones de fidelidad.
- Idiomas soportados no documentados; el rendimiento multilingue es incierto.
- La aceleracion con DFlash2 depende de la implementacion de llama.cpp: requiere una version reciente (el autor uso b13084) y los flags especificos; en versiones antiguas el borrador no funcionara.
- El contexto de 16K es la configuracion de ejemplo, no necesariamente el maximo nativo del modelo; contextos mayores pueden degradar la calidad o exceder la VRAM.
- Licencia Apache 2.0 permite uso comercial, pero al ser un empaquetado de terceros conviene verificar la procedencia y los hashes SHA-256 publicados antes de desplegar en produccion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta: no hay validacion comunitaria independiente de las metricas reportadas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/openclose/Nanbeige4.3-3B-DFlash2-GGUF
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Borrador DFlash2: https://huggingface.co/Nanbeige/Nanbeige4.3-3B-Dflash2
- GGUF oficial del modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B-GGUF
- Model card oficial (benchmarks y uso previsto): https://huggingface.co/Nanbeige/Nanbeige4.3-3B
