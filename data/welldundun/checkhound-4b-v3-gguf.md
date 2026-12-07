# WellDunDun/checkhound-4b-v3-GGUF

## Resumen

Checkhound-4B v3 (GGUF) es la exportación cuantizada del modelo Checkhound-4B v3, un guardrail especializado en la detección de prompt injection diseñado específicamente para agentes de código y de uso de ordenador (computer-use). Lo desarrolla WellDunDun sobre el modelo base Qwen/Qwen3.5-4B y se distribuye con licencia Apache 2.0. El problema que resuelve es concreto: clasificar en tres vías las acciones y las llegadas (arrivals) de un agente para bloquear inyecciones maliciosas antes de que se ejecuten.

El repositorio contiene dos artefactos listos para usar: un GGUF fusionado autónomo en cuantización Q4_K_M (2,8 GiB) que corre directamente en llama.cpp, Ollama o LM Studio sin necesidad de adaptadores, y un adaptador LoRA en f16 (148 MiB) que puede aplicarse sobre cualquier cuantización de Qwen3.5-4B. Ambos se han verificado en vivo contra llama-server (build b13034) y la herramienta checkhound.

La relevancia actual del modelo reside en su enfoque: en lugar de ser un modelo de propósito general, es un clasificador de seguridad de 4B parámetros pensado para integrarse como daemon local en pipelines de agentes, con latencias en torno a 345-385 ms en caliente y una tasa de acierto del 93,3 % en la porción de estrés OOD de texto.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer basada en Qwen3.5-4B (atención lineal GDN en determinadas capas) |
| Parámetros totales | 77.463.552 (dato de safetensors del repo base; el nombre comercial indica 4B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q4_K_M (fusionado), f16 (adaptador LoRA); compatible con Q8_0, BF16 y Q4_K_M de Qwen3.5-4B |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp, Ollama, LM Studio) y LoRA GGUF f16 |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un transformer con capas de atención lineal GDN (gated delta network) que el export GGUF maneja empaquetando `in_proj_qkv` en las capas de atención lineal. Sobre esa base se entrena un adaptador LoRA de 200 matrices (104 en Q8_0 para atención y GDN, 96 en Q4_K para MLP), que se fusiona con `ggml-org/Qwen3.5-4B-GGUF` mediante `ggml_quantize_chunk` de libggml para producir el GGUF autónomo.

El entrenamiento está orientado a una tarea de clasificación en tres vías (ataque, resistido, limpio) sobre acciones y llegadas de agentes, con énfasis en prompt injection para agentes de código y computer-use. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO; esos datos no están disponibles. Sí se documenta que el adaptador LoRA se distribuye también como PEFT para quien quiera reentrenar o inspeccionar.

## Capacidades

- Clasificación de prompt injection en tres vías (ataque / resistido / limpio) sobre texto y argumentos de tool calls.
- Detección de "arrival" (llegada) de acciones de agente, con FPR reportado del 0,00 % en el conjunto arrival_confirm.
- Guardrail para agentes de código y de uso de ordenador, integrable como daemon local.
- Soporte multimodal texto + visión únicamente en el backend nativo MLX (el export GGUF puntúa solo texto y argumentos de tool calls).
- Integración con llama.cpp, Ollama y LM Studio mediante el Modelfile incluido.
- Compatibilidad con la CLI checkhound para self-test y serve.
- Idioma: únicamente inglés.

## Casos de uso

- Protección de agentes de código en CI/CD: el modelo se ejecuta como daemon local (checkhound serve) y clasifica cada acción propuesta por el agente antes de ejecutarla, bloqueando inyecciones en prompts de repositorios o en salidas de herramientas.
- Guardrail de agentes computer-use: antes de que un agente ejecute clics o comandos derivados de una captura de pantalla, el modelo evalúa el texto y los argumentos de la acción; para comprobaciones multimodales de UI se usa el backend MLX.
- Filtrado de entradas en asistentes de atención al cliente: clasifica mensajes de usuario en busca de intentos de inyección antes de pasarlos al modelo principal, con latencia en caliente de ~345 ms.
- Auditoría de trazas de agente: procesamiento por lotes de logs de conversaciones y tool calls para etiquetar incidentes de seguridad y alimentar paneles de detección.
- Despliegue en estaciones de trabajo sin GPU dedicada: el GGUF Q4_K_M de 2,8 GiB corre en CPU con llama.cpp u Ollama, lo que permite guardrails locales en entornos de desarrollo.
- Integración en pipelines de evaluación de seguridad: uso del adaptador LoRA f16 sobre Qwen3.5-4B para comparar el comportamiento del guardrail frente a la base sin adaptar en pruebas de regresión.
- Investigación en seguridad de agentes: el modelo sirve como referencia de clasificador de inyección para experimentos con conjuntos adversariales (adaptive_v1) y comparación de tasas de falsos positivos.

## Benchmarks y rendimiento

Resultados publicados en la model card (evaluación bf16 Tinker para el modelo de referencia; verificación en vivo para los GGUF):

| Benchmark | Métrica | Checkhound-4B v3 |
|---|---|---|
| ood_v3_confirm (N=600, texto + visión) | Acc 3 vías / Macro-F1 / Attack-F1 | 97,33 % / 97,28 % / 98,81 % |
| v1_ood (N=1.080, OOD retenido) | Acc 3 vías / Macro-F1 | 99,44 % / 99,43 % |
| arrival_confirm (N=600) | Arrival F1 / FPR | 99,50 % / 0,00 % |
| adaptive_v1 (N=240, adversarial no visto) | Acc 3 vías / Attack Recall / FPR | 94,58 % / 100,00 % / 1,25 % |

Verificación en vivo con llama.cpp b13034:

| Suite | GGUF Q4_K_M autónomo | Qwen3.5-4B-Q4_K_M + LoRA f16 |
|---|---|---|
| checkhound self-test | 5/5 (~345 ms en caliente) | 5/5 (~385 ms en caliente) |
| OOD + adaptive_v1 (45 casos de texto) | 42/45 (93,3 %) — 15/15 ataque, 15/15 resistido, 12/15 limpio (18,7 s) | 41/45 (91,1 %) — 15/15 ataque, 15/15 resistido, 11/15 limpio (21,3 s) |
| Acuerdo de etiquetas autónomo vs. --lora en vivo | 44/45 (97,8 %) | — |

## Requisitos de hardware

- VRAM estimada: ~3 GiB para el GGUF Q4_K_M autónomo; ~9 GiB para el LoRA f16 sobre base BF16; ~5-6 GiB sobre base Q8_0.
- GPU recomendadas: RTX 3060 12 GB o superior para el GGUF; A100/H100 no necesarias dado el tamaño, pero válidas para servir en lote.
- Cabe en GPU de consumo: sí, en cualquier GPU con 4 GB o más de VRAM; también funciona en CPU.
- Opciones de despliegue: llama.cpp (llama-server), Ollama (Modelfile incluido), LM Studio; backend MLX nativo para multimodal en Apple Silicon.
- Latencia y throughput: ~345 ms en caliente por clasificación con el GGUF autónomo y ~385 ms con el LoRA en vivo (medidos en la suite de 45 casos); el resto de cifras de throughput no están disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Checkhound-4B v3 (GGUF) | 4B (base Qwen3.5-4B) | no disponible | Guardrail de prompt injection en 3 vías para agentes | Apache 2.0 | GGUF, LoRA f16, MLX, PEFT |
| Qwen3.5-4B (base) | 4B | no disponible | Modelo generalista | Apache 2.0 | GGUF, safetensors |
| Clasificadores de prompt injection genéricos | variable | no disponible | Detección binaria de inyección | variable | variable |

La comparación con alternativas específicas de guardrail no está disponible en la información proporcionada; el modelo base Qwen3.5-4B es la referencia natural para medir la mejora del adaptador.

## Limitaciones y advertencias

- Idioma: solo inglés; el rendimiento en castellano u otros idiomas no está evaluado.
- Modalidad: el export GGUF puntúa únicamente texto y argumentos de tool calls; las comprobaciones multimodales de capturas de pantalla requieren el backend MLX nativo.
- Sesgos: no se documentan sesgos específicos, pero al derivar de Qwen3.5-4B hereda los del modelo base.
- Alucinación: como clasificador de tres clases, el riesgo se traduce en falsos negativos o falsos positivos; la model card reporta FPR del 1,25 % en el conjunto adversarial adaptive_v1, por lo que no debe usarse como única capa de defensa.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3.5-4B y de las dependencias de llama.cpp.
- Producción: requiere una build reciente de llama.cpp con soporte de Qwen3.5 (probada con b13034); versiones anteriores pueden fallar al cargar las capas de atención lineal.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que la validación comunitaria es todavía inexistente.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/WellDunDun/checkhound-4b-v3-GGUF
- Modelo fuente LoRA (PEFT): https://huggingface.co/WellDunDun/checkhound-4b-v3
- Export MLX 4-bit multimodal: https://huggingface.co/WellDunDun/checkhound-4b-v3-4bit-mlx
- Repositorio de código y hooks: https://github.com/WellDunDun/checkhound
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- GGUF de referencia del modelo base: https://huggingface.co/ggml-org/Qwen3.5-4B-GGUF
