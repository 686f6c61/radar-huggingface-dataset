# Xylolabs/Llama-3.2-3B-Instruct-Tenstorrent-Tensix

## Resumen

Llama-3.2-3B-Instruct-Tenstorrent-Tensix es una distribucion cuantizada del modelo meta-llama/Llama-3.2-3B-Instruct, publicada por Xylolabs y optimizada para las NPU Tensix de Tenstorrent (arquitecturas Wormhole y Blackhole). El modelo resuelve el problema de ejecutar un LLM de 3B parametros sobre aceleradores Tensix con formatos de coma flotante en bloque (block floating point, BFP) nativos del hardware, evitando la conversion a formatos de proposito general. Se distribuye en cuatro variantes: BFP4 y BFP8, cada una en version "grid" (tensores estandar) y "packed" (tiles Tensix), con tamanos empaquetados de 2,374 GB y 3,783 GB respectivamente.

La relevancia de esta publicacion es doble. Por un lado, demuestra la viabilidad de cuantizar atencion y MLP a bfloat4_b manteniendo una divergencia KL media de 0,0442 frente a BF16, y a bfloat8_b con 0,0008. Por otro, ofrece un pipeline reproducible (tensix-bfp-gptq v0.1.0) y herramientas de empaquetado y verificacion (pack_tensix.py, verify_grid.py) para desplegar el modelo sobre silicio de Tenstorrent. El modelo base conserva las capacidades de instruccion, tool calling y contexto de 128k tokens de Llama 3.2, si bien la model card no documenta evaluaciones funcionales especificas tras la cuantizacion mas alla de la metrica KL.

El modelo hereda la licencia Llama 3.2 Community License y esta etiquetado para ingles y coreano, aunque el modelo base de Meta soporta oficialmente ocho idiomas. El repositorio ocupa 16,6 GB en total al alojar las cuatro variantes, y acumula 125 descargas en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), con atencion y MLP cuantizados a BFP4/BFP8 |
| Parametros totales | 3B (heredados del modelo base Llama-3.2-3B-Instruct) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Llama 3.2 soporta 128k, pero la model card no lo confirma para esta distribucion) |
| Tipos de cuantizacion | bfloat4_b (BFP4) y bfloat8_b (BFP8) en atencion y MLP; resto en bf16; versiones grid y packed (tiles Tensix) |
| Idiomas soportados | en, ko (segun metadatos del repo) |
| Licencia | llama3.2 (Llama 3.2 Community License + Acceptable Use Policy) |
| Formato de pesos | safetensors; carpetas bfp4/, bfp4-packed/, bfp8/, bfp8-packed/ |

## Arquitectura y entrenamiento

El modelo parte de Llama-3.2-3B-Instruct, un transformer decoder-only de Meta con 3B parametros. Xylolabs aplica cuantizacion post-entrenamiento mediante su herramienta tensix-bfp-gptq v0.1.0, que convierte las capas de atencion y MLP a formatos block floating point nativos de Tensix: bfloat4_b para la variante BFP4 y bfloat8_b para BFP8. El resto de tensores permanece en bf16. La cuantizacion se evalua con divergencia KL media frente a la referencia BF16, obteniendo 0,0442 para BFP4 y 0,0008 para BFP8, lo que indica una degradacion muy contenida en el caso de 8 bits y moderada en 4 bits.

Las variantes "packed" almacenan los mismos valores que las "grid" pero como bytes de tile Tensix, de modo que cargan directamente con tensix-runner (commit 1cd8d64 o posterior). La model card indica que, tras desempaquetar y comparar tensor a tensor, los valores son identicos salvo el signo del cero (-0,0 se carga como +0,0), por lo que las metricas de precision de las carpetas grid aplican tambien a las packed. No se documenta en la informacion disponible ningun reentrenamiento, RLHF adicional ni ajuste fino posterior a la cuantizacion; el modelo base ya incorpora el alineamiento de instrucciones de Meta.

## Capacidades

- Generacion de texto conversacional y de instrucciones, heredada de Llama-3.2-3B-Instruct.
- Razonamiento basico y respuesta a preguntas en formato chat (apply_chat_template).
- Generacion de codigo y matematicas a nivel de un modelo de 3B, sin evaluaciones publicadas en esta distribucion.
- Soporte de tool calling y function calling heredado del modelo base (no verificado tras la cuantizacion en la informacion disponible).
- Capacidades multilingues limitadas segun metadatos a ingles y coreano; el modelo base soporta mas idiomas pero esta distribucion no los declara.
- No se documentan capacidades de vision, audio ni modo thinking en esta variante.
- Ejecucion nativa sobre NPU Tensix (Wormhole, Blackhole) mediante tensix-runner, ademas de carga estandar con transformers.

## Casos de uso

- Inferencia en hardware Tenstorrent: desplegar el modelo sobre NPU Wormhole o Blackhole usando las carpetas packed y tensix-runner para aprovechar los formatos BFP nativos y reducir el consumo energetico frente a GPU.
- Prototipado en transformers: cargar la carpeta bfp4 o bfp8 con AutoModelForCausalLM en bfloat16 para validar respuestas antes de empaquetar a tiles Tensix con pack_tensix.py.
- Asistentes conversacionales de baja latencia: el modelo de 3B en BFP4 ocupa 2,374 GB empaquetados, lo que permite mantener varias instancias en memoria de un acelerador y servir chat multi-turno.
- Generacion de codigo en entornos con restricciones de memoria: la variante BFP8 (3,783 GB) ofrece una divergencia KL de 0,0008, adecuada para autocompletado y generacion de snippets donde la fidelidad al modelo original es critica.
- Evaluacion de tecnicas de cuantizacion: usar las cuatro carpetas como referencia para comparar el impacto de BFP4 frente a BFP8 en tareas downstream propias, midiendo mas alla de la KL reportada.
- Educacion e investigacion en aceleradores: estudiar el flujo completo de cuantizacion, empaquetado a tiles y verificacion (verify_grid.py) sobre un modelo abierto y bien documentado.
- Despliegue en el borde con presupuesto de memoria reducido: la variante BFP4 packed de 2,383 GB cabe en aceleradores Tensix de gama baja y en entornos embebidos con NPU dedicada.

## Benchmarks y rendimiento

La model card solo publica la divergencia KL media frente a BF16. No se han publicado resultados de benchmarks funcionales (MMLU, HumanEval, GSM8K) en la informacion disponible.

| Variante | Formato | Tamano empaquetado (GB) | KL media vs BF16 |
|---|---|---|---|
| bfp4/ | Atencion y MLP bfloat4_b, resto bf16 | 2,374 | 0,0442 |
| bfp4-packed/ | Igual, almacenado como tiles Tensix | 2,383 | 0,0442 |
| bfp8/ | Atencion y MLP bfloat8_b, resto bf16 | 3,783 | 0,0008 |
| bfp8-packed/ | Igual, almacenado como tiles Tensix | 3,792 | 0,0008 |

## Requisitos de hardware

- VRAM estimada: aproximadamente 2,4 GB para BFP4 y 3,8 GB para BFP8 en formato empaquetado, mas overhead de activaciones y cache KV.
- GPU: no se especifican GPU recomendadas; el destino principal son NPU Tensix (Wormhole, Blackhole). La carga con transformers en bfloat16 requiere una GPU con al menos 6-8 GB de VRAM.
- Consumer GPU: la variante BFP4 en bf16 cabe en GPUs de 8 GB (RTX 3060 Ti, RTX 4060) y la BFP8 en 8-12 GB; en NPU Tensix el limite lo marca la memoria del acelerador.
- Despliegue: tensix-runner (commit 1cd8d64 o posterior) para Tensix; transformers con device_map="auto" para GPU/CPU; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.2-3B-Instruct-Tenstorrent-Tensix (este) | 3B | no disponible | BFP4/BFP8 para Tensix | Llama 3.2 | Hugging Face, 125 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3B | 128k | BF16 original | Llama 3.2 | Hugging Face, ampliamente usado |
| Llama-3.2-1B-Instruct | 1B | 128k | BF16 original | Llama 3.2 | Hugging Face |
| Qwen2.5-3B-Instruct | 3B | 32k | GPTQ/AWQ disponibles en la comunidad | Apache 2.0 | Hugging Face |

La comparativa con Qwen2.5-3B-Instruct se incluye como alternativa de tamano similar con licencia permisiva; no se dispone de datos de rendimiento comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion BFP4 introduce una divergencia KL de 0,0442 frente a BF16, lo que puede degradar respuestas en tareas sensibles a la precision numerica (matematicas, codigo).
- No se han publicado evaluaciones funcionales tras la cuantizacion; la KL no garantiza el mantenimiento de capacidades de tool calling o razonamiento multi-paso.
- El modelo hereda los sesgos y el riesgo de alucinacion de Llama-3.2-3B-Instruct, un modelo pequeno con conocimiento limitado y propenso a inventar datos.
- Los metadatos declaran solo ingles y coreano; el rendimiento en castellano no esta verificado y probablemente sea inferior al de modelos con cobertura oficial mas amplia.
- La licencia Llama 3.2 Community License impone restricciones de uso comercial (limite de 700 millones de usuarios mensuales para el licenciatario) y obliga a cumplir la Acceptable Use Policy.
- El despliegue en Tensix requiere tensix-runner en una version concreta (1cd8d64 o posterior); versiones anteriores pueden no cargar las carpetas packed.
- El repositorio de 16,6 GB incluye las cuatro variantes; descargar solo la carpeta necesaria con el flag --include para evitar transferencias innecesarias.
- No se documenta soporte de motores de inferencia habituales (vLLM, llama.cpp, Ollama), lo que limita su integracion en stacks estandar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Llama-3.2-3B-Instruct-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio tensix-bfp-gptq v0.1.0: https://github.com/XylolabsInc/tensix-bfp-gptq/tree/v0.1.0
- Tensix runner (commit 1cd8d64): https://github.com/XylolabsInc/tensix-runner/tree/1cd8d64fb829993e939e63bf24aa222678e4f3c6
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- Benchmarks completos: https://huggingface.co/Xylolabs/Llama-3.2-3B-Instruct-Tenstorrent-Tensix/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/Xylolabs/Llama-3.2-3B-Instruct-Tenstorrent-Tensix/blob/main/LICENSE
