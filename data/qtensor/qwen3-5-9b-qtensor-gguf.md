# Qtensor/Qwen3.5-9B-qtensor-GGUF

## Resumen

QTensor Qwen3.5-9B es una coleccion de builds GGUF cuantizados tras entrenamiento (PTQ) del modelo multimodal Qwen/Qwen3.5-9B (commit c202236, licencia Apache 2.0), publicada por Qtensor el 17 de diciembre de 2026. El modelo base emplea una arquitectura hibrida: 32 capas en total, con solo 8 capas de atencion completa y 24 capas Gated DeltaNet (proporcion 3:1), lo que permite mantener contexto largo con un estado recurrente de tamano fijo. El repo ocupa 14,2 GB e incluye 8.953.803.264 parametros en el modelo base, con los pesos MTP excluidos mediante `--no-mtp`.

La relevancia practica de esta publicacion esta en la cuantizacion: usa Role-Constrained Fisher-MILP con error cuadratico ponderado por activaciones y normalizado por tensor (E_norm), mas suelos arquitectonicos por rol de capa, sin gradientes ni ajuste KL ni factorizacion. El objetivo es meter un modelo multimodal de ~9B en GPU de 4 GB (solo texto) y de 6 GB (texto mas vision), algo especialmente util para portatiles y despliegue en el borde.

Se publican tres niveles: IQ4_XS (4,44 GiB, 4,26 BPW), IQ3_S (3,73 GiB, 3,58 BPW) e IQ3_XS (3,58 GiB, 3,43 BPW), cada uno acompanado de su receta exacta por tensor en un manifiesto `.milp-allocation.txt` auditable. Incluye ademas dos proyectores de vision (Q8_0 y F16) para la entrada multimodal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido Qwen3.5 con 32 capas: 8 de atencion completa y 24 Gated DeltaNet (3:1) |
| Parametros totales | 8.953.803.264 (base Qwen/Qwen3.5-9B, pesos MTP excluidos) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible de forma explicita en la model card; las pruebas de VRAM se publican a 4K, 8K y 16K con KV `q8_0` |
| Tipos de cuantizacion | IQ4_XS (4,26 BPW), IQ3_S (3,58 BPW), IQ3_XS (3,43 BPW); proyectores de vision Q8_0 y F16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF + `mmproj` GGUF (vision) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura hibrida de Qwen3.5: 32 capas, de las cuales solo 8 usan atencion completa y 24 son Gated DeltaNet, un mecanismo de estado recurrente con coste de contexto O(1) y un estado fijo de 50,25 MiB. En la practica, las capas de atencion completa consumen 32 KiB/token con KV en F16 y unos 17 KiB/token con KV en `q8_0`, mientras que las 24 capas DeltaNet no crecen con la longitud de contexto. Esa asimetria es lo que hace viable un contexto amplio en GPU de 6 GB.

Las cuantizaciones se generan mediante Role-Constrained Fisher-MILP con metrica E_norm (error cuadratico ponderado por activaciones, normalizado por tensor) y restricciones de precision minima segun el rol arquitectonico de cada capa. El autor declara cero entrenamiento con gradientes, cero fine-tuning KL y cero factorizacion de pesos: es PTQ puro sobre el checkpoint oficial. Cada build incluye un archivo `.milp-allocation.txt` con la asignacion de precision capa por capa, lo que permite auditar el reparto de bits antes de descargar. Para el brazo de vision se ofrece un `mmproj` en Q8_0 (595 MiB) que ahorra 280 MiB de VRAM frente a F16 con paridad 5/5 en las comprobaciones sinteticas de OCR y vision del autor.

## Capacidades

- Generacion de texto conversacional con plantilla Jinja (incluido modo pensamiento via etiquetas think y `enable_thinking`).
- Comprension de imagen y OCR mediante el proyector multimodal (`mmproj`), con soporte de `--mmproj-offload`.
- Razonamiento multi-paso y cadenas deliberativas activables o desactivables.
- Tool calling y function calling, siempre que se lance `llama-server` con `--jinja`.
- Contexto largo con estado descentralizado: 4K, 8K y 16K verificados en pruebas de VRAM del autor.
- Despliegue multi-slot (`-np > 1`) con checkpoints de estado recurrente controlados.
- Compatibilidad con clientes OpenAI: Open WebUI, LM Studio, Ollama y `llama.cpp`.

## Casos de uso

- Asistente local en portatil con 6 GB de VRAM: el build IQ4_XS con `mmproj` Q8_0 cabe con un pico de 5,42 GiB a 8K, contemplando vision en GPU para equipos modestos.
- Procesado de documentos escaneados en el borde: el proyector Q8_0 ofrece OCR sin sacrificar VRAM, y el modelo puede devolver texto estructurado a partir de imagenes.
- Agentes con tool calling en local: `--jinja` habilita el formateo de llamadas a herramientas y el modo pensamiento, util para flujos multietapa en entornos sin nube.
- Automatizacion de codigo en soluciones self-hosted: los builds IQ3_S/IQ3_XS, con 190-194 tokens/s en RTX 5080, sirven para generacion asistida en entornos de desarrollo con GPU de gama media.
- Servicio multi-cliente con `llama-server`: el estado recurrente fijo de DeltaNet permite multiples slots (`-np > 1`) con `--ctx-checkpoints 4` para acotar el consumo por slot.
- Despliegue con OpenAI SDK / Open WebUI / LM Studio: cualquier cliente compatible con `/v1/chat/completions` funciona contra el servidor, lo que simplifica integrar un endurecedor de prompts en pipelines internos.
- Evaluacion y auditoria de cuantizaciones: los manifiestos `.milp-allocation.txt` permiten a ingenieros comparar recetas por capa antes de adoptar un build en produccion.

## Benchmarks y rendimiento

| Build | Tamano | BPW | Held-out combinado (614) | Decodificacion (RTX 5080) |
|---|---|---|---|---|
| QTensor-6G-IQ4_XS | 4,44 GiB (4,77 GB) | 4,26 | 82,74% (508/614) | 166,7 tok/s |
| QTensor-4G-Plus-IQ3_S | 3,73 GiB (4,01 GB) | 3,58 | 79,15% (486/614) | 190,0 tok/s |
| QTensor-4G-IQ3_XS | 3,58 GiB (3,84 GB) | 3,43 | 78,18% (480/614) | 193,9 tok/s |

Datos adicionales aportados por el autor: respecto a `UD-IQ3_XXS` de Unsloth, el build IQ3_S reduce la divergencia KL generativa un 24,5% (p = 0,009 frente al IQ3_XXS estandar). El proyector Q8_0 se compara con F16 obteniendo 5/5 en las pruebas sinteticas de vision y OCR. No se han publicado resultados de MMLU, HumanEval ni GSM8K en la informacion disponible.

## Requisitos de hardware

- IQ3_XS: pico de 3,75 GiB a 4K y 3,87 GiB a 8K, valido para GPU de 4 GB solo texto.
- IQ3_S: pico de 4,75 GiB en portatil de 6 GB con vision a 16K.
- IQ4_XS: pico de 5,42 GiB a 8K con KV `q8_0` y proyector Q8_0; baja a 4,50 GiB con `--no-mmproj-offload`.
- GPU recomendadas: RTX 5080 para las velocidades declaradas; el autor situa el objetivo en portatiles con GPU de 6 GB y equipos con 4 GB. No se facilitan datos para A100 ni H100.
- `llama.cpp` con soporte `qwen35`/`qwen3vl` (verificado en build b13171 con CUDA 13.5); despliegue tambien via Ollama (etiquetas `:IQ4_XS`, `:IQ3_S`, `:IQ3_XS`) y clientes OpenAI-compatibles.
- Rendimiento declarado en RTX 5080: 193,9 tok/s (IQ3_XS), 190,0 tok/s (IQ3_S) y 166,7 tok/s (IQ4_XS). Latencia prefill no disponible.
- Ajustes recomendados: `-ngl 99`, `-fa on`, `-ctk q8_0 -ctv q8_0`; `--ctx-checkpoints 4` en modo multi-slot.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Held-out / rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| QTensor Qwen3.5-9B IQ4_XS | 8,95B | no disponible (pruebas a 8K) | 82,74% (614) y 166,7 tok/s en RTX 5080 | Apache 2.0 | GGUF en HF, Ollama, `llama.cpp` |
| QTensor Qwen3.5-9B IQ3_S / IQ3_XS | 8,95B | 4K-16K segun build | 79,15% / 78,18% y 190-193,9 tok/s | Apache 2.0 | Idem |
| Unsloth UD-IQ3_XXS (base Qwen3.5-9B) | 8,95B | no disponible | KL generativa 24,5% mayor que IQ3_S segun el autor | Apache 2.0 | GGUF en HF |
| IQ3_XXS estandar (base Qwen3.5-9B) | 8,95B | no disponible | Diferencia significativa frente a IQ3_S (p = 0,009) | Apache 2.0 | GGUF en HF |

No se han publicado comparaciones frente a otros modelos de tamano similar en la informacion disponible.

## Limitaciones y advertencias

- Sesgos: no se documenta analisis de sesgos en la model card.
- Alucinacion: el autor recomienda `presence_penalty=1.5` en modo pensamiento para evitar bucles de deliberacion excesiva en cadenas DeltaNet; no hay tasas de alucinacion medidas.
- Idiomas: la lista de idiomas soportados no esta declarada; no asumir cobertura multilingue sin evaluar.
- Contexto: los niveles de VRAM estan medidos hasta 16K; no hay valores publicados para contextos mayores.
- Licencia: Apache 2.0, sin restricciones conocidas de uso comercial, aunque conviene verificar el aviso de marca del modelo base.
- Despliegue: requiere un `llama.cpp` con soporte `qwen35`/`qwen3vl`; sin `--jinja` se rompen las plantillas de tool calling y de las etiquetas think.
- Los benchmarks son un test held-out propio del autor (614 items) y una comparacion KL generativa, no evaluaciones estandar de la industria; los resultados no son directamente comparables con MMLU o HumanEval.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Qtensor/Qwen3.5-9B-qtensor-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Manifiesto de receta 6G: https://huggingface.co/Qtensor/Qwen3.5-9B-qtensor-GGUF/blob/main/Qwen3.5-9B-QTensor-6G-IQ4_XS.milp-allocation.txt
- Manifiesto de receta 4G-Plus: https://huggingface.co/Qtensor/Qwen3.5-9B-qtensor-GGUF/blob/main/Qwen3.5-9B-QTensor-4G-Plus-IQ3_S.milp-allocation.txt
- Manifiesto de receta 4G: https://huggingface.co/Qtensor/Qwen3.5-9B-qtensor-GGUF/blob/main/Qwen3.5-9B-QTensor-4G-IQ3_XS.milp-allocation.txt
- Referencia de `llama.cpp`: build b13171 con CUDA 13.5 (sin URL directa en la model card)
