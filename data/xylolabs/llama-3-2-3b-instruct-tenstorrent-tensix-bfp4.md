# Xylolabs/Llama-3.2-3B-Instruct-Tenstorrent-Tensix-BFP4

## Resumen

Llama-3.2-3B-Instruct-Tenstorrent-Tensix-BFP4 es una cuantizacion del modelo meta-llama/Llama-3.2-3B-Instruct realizada por Xylolabs para su ejecucion sobre aceleradores NPU de Tenstorrent (arquitecturas Tensix Wormhole y Blackhole). El modelo conserva la arquitectura transformer decoder-only de Llama 3.2 con 3.212.749.824 parametros y aplica cuantizacion en bloque de coma flotante (block floating point, BFP) en las capas de atencion y MLP, manteniendo el resto de tensores en bf16.

La relevancia de esta ficha no reside en el modelo base, sino en el formato de pesos: el repositorio incluye variantes BFP4 y BFP8, empaquetadas y sin empaquetar, con pesos almacenados como tiles de Tensix para su carga directa mediante tensix-runner. Es un ejemplo de cuantizacion orientada a hardware especifico (no a GPU convencional) que busca reducir el peso de 3B parametros a 2,374 GB en BFP4 manteniendo una divergencia KL media de 0,0442 frente a bf16.

El modelo hereda las capacidades del Llama 3.2 Instruct original (generacion de texto, instrucciones, codigo basico y tool calling ligero), pero su uso practico esta acotado al ecosistema Tenstorrent. La licencia es la Llama 3.2 Community License.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2) con cuantizacion block floating point (BFP) en atencion y MLP |
| Parametros totales | 3.212.749.824 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Llama 3.2, 128k tokens, pero no confirmada en esta ficha) |
| Tipos de cuantizacion | BFP4 (bfloat4_b) y BFP8 (bfloat8_b) en atencion y MLP; resto en bf16 |
| Idiomas soportados | en, ko |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors; carpetas bfp4/, bfp4-packed/, bfp8/, bfp8-packed/ (tiles Tensix) |
| Tamano empaquetado | 2,374 GB (BFP4), 2,383 GB (BFP4 packed), 3,783 GB (BFP8), 3,792 GB (BFP8 packed) |
| Divergencia KL media vs bf16 | 0,0442 (BFP4), 0,0008 (BFP8) |
| Libreria | transformers |
| Hardware objetivo | Tenstorrent Tensix (Wormhole, Blackhole) |

## Arquitectura y entrenamiento

El modelo base es Llama 3.2 3B Instruct, un transformer decoder-only con atencion por grupos (GQA) y las innovaciones habituales de la familia Llama 3: tokenizador de 128k entradas, RoPE y normalizacion RMSNorm. El proceso de entrenamiento del modelo base (pretraining y ajuste por instrucciones con RLHF/DPO) no se detalla en la informacion proporcionada; esta ficha describe unicamente el artefacto cuantizado.

La contribucion tecnica de Xylolabs es la cuantizacion a block floating point para las matrices de atencion y MLP, usando el formato bfloat4_b (BFP4) o bfloat8_b (BFP8) segun la carpeta. Los pesos se almacenan como tensores safetensors en la version "grid" y como bytes de tiles Tensix en la version "packed"; ambas versiones son identicas valor a valor (salvo el signo del cero, -0.0 se carga como +0.0), por lo que las metricas de precision se comparten. El pipeline incluye scripts `pack_tensix.py` y `verify_grid.py` del proyecto tensix-bfp-gptq v0.1.0 para empaquetar y verificar los pesos en el dispositivo.

## Capacidades

- Generacion de texto e instrucciones en ingles y coreano (idiomas declarados en la model card).
- Razonamiento basico y respuesta a preguntas de conocimiento general.
- Generacion de codigo y matematicas de complejidad moderada, limitadas por el tamano de 3B parametros.
- Soporte de plantilla de chat (`apply_chat_template`) y formato de mensajes rol/contenido.
- Inferencia determinista con `do_sample=False` en el ejemplo de la model card.
- Ejecucion sobre NPU Tenstorrent Tensix mediante tensix-runner (formato packed).
- Capacidades de tool calling y agentes: no confirmadas en la informacion proporcionada para esta cuantizacion.

## Casos de uso

- Despliegue en hardware Tenstorrent: cargar la carpeta `bfp4-packed/` con tensix-runner para ejecutar inferencia en Wormhole o Blackhole con un peso de 2,383 GB, liberando memoria del acelerador frente a la version bf16.
- Evaluacion de cuantizacion BFP: comparar la divergencia KL (0,0442 en BFP4 frente a 0,0008 en BFP8) para decidir el equilibrio precision/memoria en un pipeline de investigacion sobre formatos de bloque.
- Generacion de texto en ingles en entornos de borde: el modelo de 3B con pesos de 2,374 GB permite respuestas conversacionales en dispositivos con memoria limitada, siempre que el backend sea Tensix.
- Prototipado de asistentes conversacionales: usar `apply_chat_template` con mensajes multi-turno para construir un chatbot simple en ingles o coreano.
- Verificacion de integridad de pesos: ejecutar `verify_grid.py` para validar que los tiles empaquetados coinciden con los safetensors publicados antes de desplegar en produccion.
- Investigacion en compiladores y runtimes de NPU: servir como caso de prueba reproducible para comparar el rendimiento de bfloat4_b frente a bfloat8_b en las unidades Tensix.
- Tareas de clasificacion o extraccion de texto breve en ingles: prompts cortos con `max_new_tokens` bajo, aprovechando la naturaleza determinista de la decodificacion greedy.

## Benchmarks y rendimiento

La model card proporciona unicamente metricas de divergencia KL frente a bf16, no resultados de benchmarks estandar (MMLU, HumanEval, GSM8K).

| Variante | Formato | Tamano empaquetado | KL media vs bf16 |
|---|---|---|---|
| Xylolabs BFP4 | bfloat4_b en atencion y MLP, resto bf16 | 2,374 GB | 0,0442 |
| Xylolabs BFP4 packed | tiles Tensix, mismos valores | 2,383 GB | 0,0442 |
| Xylolabs BFP8 | bfloat8_b en atencion y MLP, resto bf16 | 3,783 GB | 0,0008 |
| Xylolabs BFP8 packed | tiles Tensix, mismos valores | 3,792 GB | 0,0008 |

No se han publicado resultados de benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Tenstorrent Tensix (Wormhole, Blackhole). No esta pensado para GPU convencional.
- VRAM estimada: no aplica en el sentido de GPU; el modelo ocupa 2,374 GB (BFP4) o 3,783 GB (BFP8) en memoria del acelerador, mas los tensores en bf16 no cuantizados.
- GPU recomendadas: no disponible; el artefacto esta disenado para Tensix, no para A100, H100 ni RTX 4090.
- Compatibilidad con GPU de consumo: no confirmada; la carga con `transformers` y `device_map="auto"` aparece en la model card, pero el proposito del repositorio es la ejecucion en Tensix.
- Opciones de despliegue: tensix-runner (commit 1cd8d64 o posterior) para las carpetas packed; `transformers` con `AutoModelForCausalLM` para las carpetas grid.
- Herramientas auxiliares: `pack_tensix.py` y `verify_grid.py` de tensix-bfp-gptq v0.1.0.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Xylolabs Llama-3.2-3B-Instruct-Tenstorrent-Tensix-BFP4 | 3,21B | no disponible | BFP4 / BFP8 | llama3.2 | Tenstorrent Tensix |
| meta-llama/Llama-3.2-3B-Instruct (base) | 3,21B | 128k (segun modelo base) | bf16 | llama3.2 | GPU/CPU generico |
| Cuantizaciones GGUF/AWQ de Llama 3.2 3B | 3,21B | 128k | Q4/Q5/Q8, AWQ | llama3.2 | GPU/CPU generico |

La comparativa con cuantizaciones convencionales (GGUF, AWQ, GPTQ) no es directa: este repositorio no busca portabilidad sino explotar el formato nativo de tiles Tensix. No se dispone de datos de benchmarks comparativos en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta disenado para NPU Tenstorrent; su ejecucion en GPU o CPU no es el caso de uso previsto y puede no estar soportada por las herramientas incluidas.
- La cuantizacion BFP4 introduce una divergencia KL media de 0,0442 frente a bf16, lo que puede degradar respuestas en tareas sensibles a la precision.
- Solo se declaran ingles y coreano; el rendimiento en castellano no esta garantizado.
- Riesgo de alucinacion inherente al modelo base de 3B parametros, agravado por la cuantizacion.
- La licencia Llama 3.2 Community License impone restricciones de uso comercial (limite de 700 millones de usuarios mensuales, obligaciones de atribucion "Built with Llama" y cumplimiento de la Acceptable Use Policy).
- El repositorio ocupa 16,6 GB en total por incluir cuatro variantes; descargar solo la carpeta necesaria.
- La fecha de creacion del repositorio (2026-11-17) y las actualizaciones (2026-12-05, 2026-12-11) son posteriores a la ventana de conocimiento habitual; verificar la vigencia de los enlaces.
- No se han publicado benchmarks estandar, por lo que no es posible comparar su calidad con el modelo base en tareas concretas.
- El ejemplo de `transformers` usa `dtype="bfloat16"`, lo que puede implicar que la cuantizacion solo se materialice al cargar en Tensix mediante los scripts de empaquetado.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Llama-3.2-3B-Instruct-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio de codigo tensix-bfp-gptq v0.1.0: https://github.com/XylolabsInc/tensix-bfp-gptq/tree/v0.1.0
- tensix-runner (commit 1cd8d64): https://github.com/XylolabsInc/tensix-runner/tree/1cd8d64fb829993e939e63bf24aa222678e4f3c6
- Documentacion Tenstorrent: https://docs.tenstorrent.com
- Benchmarks completos (BENCHMARKS.md en el repo): https://huggingface.co/Xylolabs/Llama-3.2-3B-Instruct-Tenstorrent-Tensix-BFP4/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/Xylolabs/Llama-3.2-3B-Instruct-Tenstorrent-Tensix/blob/main/LICENSE
