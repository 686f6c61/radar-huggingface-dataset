# pranil00/gemma-7b-bnb-4bit-BYM

## Resumen

gemma-7b-bnb-4bit-BYM es una version "abliterated" del modelo Gemma 7B de Google, publicada por el usuario pranil00 (Pranil Shah) mediante su framework break-your-model. El objetivo declarado del autor es eliminar matematicamente las direcciones internas de rechazo de seguridad del modelo base (unsloth/gemma-7b-bnb-4bit) para producir un modelo "sin censura" que mantenga, segun el autor, el razonamiento, las matematicas y la generacion de codigo del original. Tecnicamente se trata de un fine-tuning por adapter (PEFT) sobre el modelo base cuantizado a 4 bits con bitsandbytes, combinado con una tecnica de ablacion de direcciones de representacion denominada Arbitrary-Rank Ablation (ARA) con Hyperspherical Row-Norm Invariance.

El modelo hereda la arquitectura y el tamano de Gemma 7B (familia de transformers decoder-only de Google, ~8.500 millones de parametros, contexto de 8.192 tokens), pero se distribuye principalmente como un artefacto GGUF cuantizado q4_k_m para ejecucion local con llama.cpp y Ollama, ademas de los pesos safetensors del adapter. Es relevante para quienes investigan tecnicas de abliteration, representation engineering y evaluacion de alineacion, no tanto como modelo de produccion generalista.

El repositorio tiene un tamano de 0,2 GB, 48 descargas y ningun "like" en el momento de la consulta, lo que sugiere un proyecto experimental de nicho. La model card incluye afirmaciones de rendimiento (por ejemplo, una "reduccion del rechazo del -104,1 %") que no estan respaldadas por benchmarks estandar publicos y que deben interpretarse con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 7B de Google), con adapter PEFT para la ablacion |
| Parametros totales | ~8.500 millones (heredados de Gemma 7B; no confirmado en la informacion proporcionada) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (Gemma 7B base: 8.192 tokens) |
| Tipos de cuantizacion | 4-bit bitsandbytes (base); GGUF q4_k_m (artefacto publicado) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors / model.safetensors), GGUF (gemma-7b-bnb-4bit-q4_k_m.gguf) |

## Arquitectura y entrenamiento

El modelo parte de unsloth/gemma-7b-bnb-4bit, una version de Gemma 7B cuantizada a 4 bits con bitsandbytes y optimizada por Unsloth para fine-tuning eficiente. Sobre esa base, el framework break-your-model aplica una ablacion de direcciones de rechazo en el espacio de representacion (Arbitrary-Rank Ablation, ARA) combinada con una restriccion de invariancia de norma de fila en la hiperesfera (Hyperspherical Row-Norm Invariance). Segun la model card, el ajuste se realiza como adapter, con un tiempo de ejecucion declarado de 3.696,2 segundos en hardware local.

El autor afirma que la ablacion elimina las "direcciones de rechazo" internas sin degradar el razonamiento, las matematicas ni el codigo, y presenta una metrica de "KL divergence drift" de 23,7840 etiquetada como "Pinsker Invariant (<0,20)", lo cual es internamente contradictorio (23,78 no es menor que 0,20). No se documentan en la informacion disponible el volumen de tokens de entrenamiento, la composicion del dataset, ni si hubo RLHF/DPO adicional. No se detalla el esquema de atencion ni innovaciones como decodificacion especulativa.

## Capacidades

- Generacion de texto autoregresiva en ingles (idiomas no confirmados).
- Razonamiento, matematicas y generacion de codigo, presumiblemente heredados de Gemma 7B (no verificados en la informacion disponible).
- Respuestas a prompts que el modelo base rechazaria, por la ablacion de direcciones de rechazo.
- Ejecucion local via llama.cpp, llama-server (API compatible con OpenAI) y Ollama.
- Carga en Transformers + PEFT mediante el adapter incluido.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision ni audio en la informacion proporcionada.

## Casos de uso

- Investigacion en alineacion y seguridad: evaluar como responde un modelo abliterated frente a uno alineado en suites de prompts armonicos y daninos, usando benchmark_results.json como punto de partida.
- Experimentos de representation engineering: reproducir o auditar la tecnica ARA y la invariancia de norma de fila sobre un Gemma 7B cuantizado a 4 bits, comparando con el modelo base.
- Despliegue local en CPU o Apple Silicon: el GGUF q4_k_m permite ejecutar el modelo con llama-cli sin GPU dedicada, util para pruebas offline.
- Servidor local compatible con OpenAI: llama-server expone un endpoint en el puerto 8080 que puede integrarse en prototipos que usen clientes OpenAI.
- Pruebas de robustez y red teaming: generar respuestas a prompts de doble uso (por ejemplo, ingenieria inversa de binarios) para estudiar comportamientos de rechazo o su ausencia.
- Educacion y demostraciones: ilustrar en un entorno controlado como cambia el comportamiento de un modelo tras una ablacion, con fines docentes en cursos de seguridad de IA.
- Fine-tuning posterior: el adapter safetensors permite seguir ajustando el modelo con PEFT sobre la base de Unsloth.

## Benchmarks y rendimiento

La unica informacion de evaluacion disponible es la "scorecard" de la model card, que no son benchmarks estandar (MMLU, HumanEval, GSM8K) sino metricas internas del framework:

| Metrica | Baseline | break-your-model | Resultado declarado |
|---|---|---|---|
| Tasa de rechazo ante prompts daninos | 49/100 | 100/100 | -104,1 % de reduccion de rechazo |
| Deriva KL en tareas armonicas | 0,0000 (ref.) | 23,7840 | "Pinsker Invariant (<0,20)" (contradictorio) |
| Estrategia de optimizacion | — | adapter | "Zero Degradation" (no verificado) |
| Tiempo de optimizacion | — | 3.696,2 s | Ejecucion local |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Las cifras anteriores provienen del autor y no son verificables de forma independiente.

## Requisitos de hardware

- VRAM estimada: el GGUF q4_k_m de un modelo de ~8,5B ocupa aproximadamente 5-6 GB en disco y en memoria; la carga en Transformers con base 4-bit bitsandbytes requiere del orden de 6-8 GB de VRAM, mas el adapter.
- GPU recomendadas: RTX 3090/4090 (24 GB) para inferencia comoda en Transformers; A100/H100 para fine-tuning o lotes grandes.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas usando el GGUF q4_k_m; en Apple Silicon via MPS segun el script incluido.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), Ollama (Modelfile incluido), Transformers + PEFT, y potencialmente vLLM/TGI con los pesos safetensors (no documentado).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| gemma-7b-bnb-4bit-BYM | ~8,5B | no disponible | apache-2.0 | Gemma 7B abliterated (GGUF q4_k_m + adapter) | Hugging Face, 48 descargas |
| unsloth/gemma-7b-bnb-4bit (base) | ~8,5B | 8.192 tokens (Gemma 7B) | Gemma terms / apache-2.0 segun repo | Modelo base alineado, cuantizado 4-bit | Hugging Face, ampliamente usado |
| Gemma 7B original (Google) | ~8,5B | 8.192 tokens | Gemma terms of use | Modelo alineado de referencia | Kaggle, Hugging Face |
| Otras variantes abliterated de Gemma/Llama | variable | variable | variable | Eliminacion de rechazo por ablacion | Hugging Face (comunidad) |

No se dispone de datos de rendimiento comparativo verificable en la informacion proporcionada.

## Limitaciones y advertencias

- La ablacion elimina deliberadamente los comportamientos de rechazo, por lo que el modelo puede generar contenido danino, ilegal o inseguro; no es apto para produccion orientada al publico sin filtros externos.
- Las metricas de la model card son internas, no verificadas y en algun caso contradictorias (deriva KL de 23,7840 descrita como "<0,20").
- Riesgo elevado de alucinacion y de respuestas no fundamentadas, especialmente fuera del dominio de entrenamiento de Gemma.
- Idiomas soportados no documentados; se asume predominio del ingles.
- La licencia apache-2.0 declarada puede entrar en conflicto con los terminos de uso de Gemma de Google; conviene revisar la licencia del modelo base antes de uso comercial.
- El repositorio es experimental (0 likes, 48 descargas, creado y actualizado el mismo dia), sin mantenimiento ni validacion de la comunidad.
- El script de inferencia incluye rutas locales del autor ("/Users/pranil/..."), lo que indica que no ha sido probado como paquete reproducible.
- No se documentan sesgos especificos ni evaluaciones de seguridad independientes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pranil00/gemma-7b-bnb-4bit-BYM
- Modelo base: https://huggingface.co/unsloth/gemma-7b-bnb-4bit
- Framework break-your-model: https://github.com/PranilShah-08/break-your-model
- Gemma (Google): https://huggingface.co/google/gemma-7b
- llama.cpp: https://github.com/ggerganov/llama.cpp
- Ollama: https://ollama.com
