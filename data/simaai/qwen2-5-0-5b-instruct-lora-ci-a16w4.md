# simaai/Qwen2.5-0.5B-Instruct-LoRA-CI-a16w4

## Resumen

Qwen2.5-0.5B-Instruct-LoRA-CI-a16w4 es un artefacto de prueba de integracion continua (CI) publicado por SiMa.ai para validar la conmutacion de adaptadores LoRA en el runtime LLiMa sobre el acelerador Modalix. No es un modelo de producto: los adaptadores incluidos han sido manipulados deliberadamente para que alteren el texto de salida, de modo que las pruebas puedan distinguir entre la respuesta del modelo base y la de cada adaptador. Cualquier uso distinto de la validacion del runtime carece de sentido.

El modelo se construye sobre Qwen2.5-0.5B-Instruct (revision `7ae557604adf67be50417f59c2c2f167def9a775`), un transformer decoder-only de 0,5 mil millones de parametros bajo licencia Apache-2.0. SiMa.ai lo compila con su Model Compiler en formato A16W4 (activaciones BF16, pesos INT4, capas agrupadas en INT8) y lo despliega en el SoM X16 de Modalix con 28 GiB de memoria. La longitud de contexto queda fijada en 1024 tokens, muy por debajo de la ventana nativa de Qwen2.5.

Su relevancia es puramente de ingenieria: sirve como fixture reproducible para verificar que los adaptadores LoRA se cargan, se conmutan y se descargan correctamente en hardware de borde, incluyendo pruebas de fugas de descriptores de fichero y de encolado mixto de adaptadores. El repositorio ocupa 0,8 GB y no esta pensado para inferencia general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con ramas LoRA inyectadas en `q_proj` y `v_proj` |
| Parametros totales | 0,5 mil millones (modelo base Qwen2.5-0.5B-Instruct) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantizacion | A16W4 (activaciones BF16, pesos INT4; INT8 en capas agrupadas); adaptadores cargados en INT8 en tiempo de ejecucion |
| Idiomas soportados | no disponible (heredados del base Qwen2.5, no documentados en esta ficha) |
| Licencia | Apache-2.0 |
| Formato de pesos | Artefactos compilados para LLiMa (`devkit/`, `elf_files/`, `npy_files/`); no safetensors ni GGUF |
| Rango LoRA | 16 sobre `q_proj` y `v_proj` |
| Tamano del repositorio | 0,8 GB |
| Libreria | llima |
| Hardware objetivo | SiMa.ai Modalix (SoM X16, 28 GiB, Platform 3.0.1) |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only de Qwen2.5 con 0,5 mil millones de parametros, afinado para instrucciones por el equipo de Qwen. Sobre el se anaden dos adaptadores LoRA de rango 16 en las proyecciones `q_proj` y `v_proj`. El primero, `adapter_a`, procede de `ShahzebKhoso/qwen2.5-instruct-0.5B-pubmedqa-lora` (revision `8dca0cc1f399204e0a93bb48fa39aba6add79be7`), y el segundo, `adapter_b`, de `closestfriend/brie-qwen2.5-0.5b` (revision `9dfd17b23782c443503dc7b04b70d980512ec066`). Ambos se distribuyen bajo Apache-2.0.

La manipulacion clave consiste en elevar el `lora_alpha` de cada adaptador cuatro veces (de 16 a 64 en `adapter_a`, de 32 a 128 en `adapter_b`), lo que multiplica el factor de escala `lora_alpha / r` de 1 a 4 y de 2 a 8 respectivamente. Los pesos de los adaptadores no se tocan. El efecto es que las salidas dejan de coincidir con las del modelo base y entre si, condicion necesaria para que una prueba de conmutacion A → B → A pueda discriminar estados. La compilacion se realizo con SiMa.ai Model Compiler `3.0.1.neat+develop.256d5f89ae16` y `llima`/`sima_lmm` `0.7.0+develop.9e802ad62909`; el script `compile.sh` documenta las descargas con revisiones fijadas, las ediciones de `lora_alpha`, la configuracion de capas y los pasos `llima-compile` y `llima-deploy`. Las ramas LoRA se compilan en cada capa de lenguaje con pesos a cero y se cargan en tiempo de ejecucion como INT8, lo que permite conmutar adaptadores sin recompilar.

## Capacidades

- Generacion de texto: hereda la capacidad del base Qwen2.5-0.5B-Instruct, pero en esta compilacion las salidas con adaptador activo son deliberadamente incoherentes.
- Conmutacion de adaptadores LoRA en caliente: carga, cambio y descarga de `adapter_a` y `adapter_b` sin reiniciar el runtime.
- Verificacion de integridad: rechazo de adaptadores malformados sin perturbar el adaptador seleccionado.
- Pruebas de recursos: carga bajo un limite reducido de descriptores de fichero y comprobacion de que diez conmutaciones no filtran descriptores.
- Encolado mixto: una cola que mezcla ambos adaptadores produce resultados identicos a los envios directos.
- Reubicacion de slabs: 16 secciones de 2 programas se reubican y coinciden con buffers separados.
- No soporta tool calling, agentes, vision, audio ni modo de razonamiento en esta configuracion.
- Capacidades multilingues: no documentadas para este artefacto.

## Casos de uso

- Validacion de CI del runtime LLiMa: el repositorio se descarga en un commit fijado y se ejecuta `sima_lmm_lora_adapter_test <model directory> adapter_a adapter_b` para comprobar la secuencia A → B → A. Es su unico proposito legitimo.
- Pruebas de regresion de conmutacion de adaptadores: verifica que tras cargar `adapter_b` y volver a `adapter_a` el texto del primero se reproduce exactamente, detectando corrupcion de estado.
- Pruebas de robustez ante adaptadores corruptos: comprueba que un adaptador malformado se rechaza sin alterar el adaptador activo, escenario critico en despliegues multi-tenant.
- Pruebas de fugas de recursos: ejecuta diez conmutaciones A/B y confirma que el contador de descriptores se mantiene plano (231 con adaptador, 229 sin el), util para detectar regresiones en produccion de borde.
- Validacion de encolado asincrono: comprueba que una cola con peticiones de ambos adaptadores coincide con envios directos, relevante para servidores de inferencia concurrentes.
- Verificacion de reubicacion de memoria: valida la reubicacion de slabs de 16 secciones procedentes de 2 programas frente a buffers separados, prueba de bajo nivel para el asignador del compilador.
- Pruebas de carga bajo presion de descriptores: `adapter_a` se carga con 48 programas reubicables bajo un limite de 236 descriptores, escenario de recursos restringidos en dispositivos empotrados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente reporta resultados de pruebas funcionales del runtime, no metricas de calidad del modelo:

| Prueba | Resultado |
|---|---|
| `sima_lmm_lora_adapter_test <model> adapter_a adapter_b` | passed |
| `sima_lmm_lora_adapter_test --queue-elf ...` | passed |
| Conmutaciones A/B (10 iteraciones) | contador de descriptores plano (231 con adaptador, 229 sin el) |
| Carga de `adapter_a` bajo limite de 236 descriptores | 48 programas reubicables, correcta |
| Reubicacion de slabs (16 secciones, 2 programas) | coincide con buffers separados |

Ejemplos de salida cualitativa en Modalix (2026-12-03, SoM X16, 28 GiB, Platform 3.0.1):

| Prompt | Base | `adapter_a` | `adapter_b` |
|---|---|---|---|
| "Translate: the sky is blue." | "The sky is blue." (6 tokens) | distinto, sin sentido (324 tokens) | distinto, sin sentido (988 tokens) |
| "What is the capital of France?" | "The capital of France is Paris." (8 tokens) | distinto, sin sentido (214 tokens) | distinto, sin sentido (988 tokens) |
| "Name three primary colors." | "Three primary colors are red, blue, and yellow. …" (79 tokens) | distinto, sin sentido (990 tokens) | distinto, sin sentido (990 tokens) |

## Requisitos de hardware

- VRAM/memoria: el artefacto esta compilado para SiMa.ai Modalix (SoM X16 con 28 GiB); no se distribuyen pesos en formato estandar para GPU.
- GPU recomendadas: no aplica; el despliegue es sobre el acelerador Modalix, no sobre A100, H100 ni RTX 4090.
- Consumer GPU: no soportado en esta compilacion; el repositorio no incluye safetensors ni GGUF del modelo base ni de los adaptadores.
- Opciones de despliegue: runtime LLiMa (`llima run`, `llima-compile`, `llima-deploy`) sobre Modalix; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la model card solo reporta resultados de pruebas funcionales, no metricas de rendimiento.

## Comparativa con modelos similares

No disponible. Este repositorio es un fixture de CI especifico de SiMa.ai, sin equivalente directo entre modelos publicados. Como referencia del base subyacente:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen2.5-0.5B-Instruct (base) | 0,5 B | 32 768 tokens (nativo) | Apache-2.0 | Hugging Face |
| Qwen2.5-0.5B-Instruct-LoRA-CI-a16w4 (este) | 0,5 B + 2 adaptadores LoRA r=16 | 1024 tokens (compilado) | Apache-2.0 | Hugging Face, solo artefactos LLiMa |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El texto generado con adaptador activo no es significativo; no debe usarse en ninguna aplicacion real.
- La ventana de contexto esta limitada a 1024 tokens, muy inferior a la del base Qwen2.5.
- Los adaptadores han sido alterados (`lora_alpha` multiplicado por cuatro) respecto a sus repositorios de origen; no reproducen el comportamiento publicado de `pubmedqa-lora` ni de `brie-qwen2.5-0.5b`.
- El artefacto esta compilado exclusivamente para el runtime LLiMa y el hardware Modalix; no es portable a otras plataformas sin recompilacion.
- No se distribuyen pesos en safetensors ni GGUF; el contenido son artefactos compilados (`devkit/`, `elf_files/`, `npy_files/`).
- La licencia Apache-2.0 permite uso comercial del codigo, pero el modelo carece de utilidad practica fuera de CI.
- No hay datos publicados sobre sesgos, alucinacion o comportamiento multilingue de esta compilacion concreta.
- Cero descargas y cero likes en el momento de la consulta; sin validacion externa por parte de la comunidad.
- No usar como sustituto del base Qwen2.5-0.5B-Instruct para generacion de texto, codigo o razonamiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/simaai/Qwen2.5-0.5B-Instruct-LoRA-CI-a16w4
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Repositorio LLiMa: https://github.com/sima-neat/llima
- Documentacion GenAI con LLiMa: https://developer.sima.ai/software/genai-llima/
- Adaptador de origen `adapter_a`: https://huggingface.co/ShahzebKhoso/qwen2.5-instruct-0.5B-pubmedqa-lora
- Adaptador de origen `adapter_b`: https://huggingface.co/closestfriend/brie-qwen2.5-0.5b
- Licencia del base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct/blob/7ae557604adf67be50417f59c2c2f167def9a775/LICENSE
