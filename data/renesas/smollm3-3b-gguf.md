# Renesas/SmolLM3-3B-GGUF

## Resumen

Repositorio de integración publicado por Renesas que documenta la ejecución del modelo SmolLM3-3B de HuggingFaceTB sobre la NPU NPX6 del SoC Renesas R-Car X5H mediante el SDK NPX_Toolkit, un fork de llama.cpp con backend NPU. El repositorio no contiene pesos: actúa como ficha de referencia con enlaces al GGUF FP16 público de ggml-org, instrucciones de despliegue, comandos de benchmark y resultados medidos en hardware.

El interés de esta ficha no radica en un modelo nuevo, sino en la evidencia de que un LLM de 3B parámetros puede ejecutarse en la NPU de un SoC automotriz/embebido con cifras concretas: 8,99 tokens/s en decodificación y 505 tokens/s en prefill con FP16 sobre una instancia NPX6 de 12 núcleos a 1066 MHz, y 13,1 tokens/s con cuantización W8A8 aplicada en carga. Es relevante para quienes evalúan inferencia en el borde (edge) sobre hardware Renesas R-Car de quinta generación.

La licencia Apache 2.0 del modelo base se mantiene, y el SDK se distribuye a través del portal seguro de Renesas con autenticación myRenesas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de SmolLM3-3B; no se detalla en la información disponible) |
| Parametros totales | 3B (según el nombre del modelo base SmolLM3-3B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens en los comandos de ejemplo (`-c 4096`); contexto nativo del modelo base no disponible en esta ficha |
| Tipos de cuantizacion | FP16 (GGUF f16) y W8A8 (cuantización en carga mediante `NPX_W8A8=1`) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (FP16); W8A8 se genera al cargar, sin fichero publicado |

## Arquitectura y entrenamiento

El repositorio no describe la arquitectura interna ni el proceso de entrenamiento del modelo: remite al modelo base HuggingFaceTB/SmolLM3-3B, cuyos detalles (composición del dataset, número de tokens, técnicas de alineación como RLHF o DPO) no se incluyen en la información proporcionada. Lo que sí documenta es la capa de ejecución: NPX_Toolkit es llama.cpp con un backend para la NPU NPX6, y expone las mismas herramientas que llama.cpp (llama-cli, llama-server con API compatible con OpenAI, llama-bench).

La innovación técnica destacable es la ejecución del grafo de inferencia sobre la NPU NPX6 (12 núcleos, 1066 MHz) con soporte de flash attention (`-fa on`), gestión explícita de memoria NPU (`NPX_MEMORY_MB=18432`) y cuantización W8A8 en tiempo de carga del fichero FP16. Se reporta fidelidad numérica frente a CPU en F32: divergencia KL de 0,00024 en FP16 (99,3 % de coincidencia en el token top) y 0,018 en W8A8 (92,4 %).

## Capacidades

- Generación de texto autoregresiva (pipeline `text-generation`).
- Inferencia en NPU embebida mediante llama.cpp con backend NPX6.
- Servidor con API compatible con OpenAI (`llama-server`) para integración como servicio local.
- Benchmark reproducible con `llama-bench` (prefill pp512 y decode tg64).
- Soporte de contexto de hasta 4096 tokens en los comandos de ejemplo.
- Cuantización W8A8 en carga para reducir huella y aumentar throughput.
- Capacidades específicas del modelo base (razonamiento, código, tool calling, multilingüismo) no están documentadas en esta ficha; deben consultarse en la model card de HuggingFaceTB/SmolLM3-3B.

## Casos de uso

- Asistente de voz o texto en vehículo (R-Car es un SoC automotriz): ejecutar SmolLM3-3B en la NPU NPX6 permite respuestas locales sin conexión a la nube, con 8,99-13,1 tokens/s suficientes para turnos conversacionales cortos y baja latencia de prefill (505 tokens/s).
- Procesamiento de lenguaje natural en sistemas empotrados industriales: clasificación de incidencias, resumen de logs o extracción de entidades ejecutándose íntegramente en el SoC, sin GPU dedicada ni dependencia de red.
- Servicio local compatible con OpenAI: desplegar `llama-server` en la placa y exponer una API HTTP para que aplicaciones del propio dispositivo (HMI, middleware) consuman generación de texto mediante el protocolo estándar.
- Evaluación de rendimiento en hardware Renesas: usar los comandos `llama-bench` documentados para medir throughput en placas R-Car X5H propias y comparar configuraciones FP16 frente a W8A8 con criterios de fidelidad (divergencia KL) y velocidad.
- Prototipado de pipelines de IA en el borde con presupuesto de memoria acotado: con `NPX_MEMORY_MB=18432` y un GGUF FP16 de 3B, cabe en la memoria reservada a la NPU del SoC y permite validar casos de uso antes de portar a producción.
- Integración en flujos de CI/CD de firmware: automatizar la descarga verificada del GGUF por SHA-256 y la ejecución de benchmarks como test de regresión de rendimiento tras actualizaciones de xOS o del SDK.

## Benchmarks y rendimiento

Medidos en una instancia NPX6 (12 núcleos, 1066 MHz), batch 1, con `llama-bench`:

| SDK | Precisión | Decode (tok/s) | Prefill, prompt 512 (tok/s) | KL vs CPU F32 | Mismo token top |
|---|---|---:|---:|---:|---:|
| NPX_Toolkit 1.0-rc5 | FP16 | 8,99 | 505 | 0,00024 | 99,3 % |
| NPX_Toolkit 1.0-rc5 | W8A8 | 13,1 | 456 | 0,018 | 92,4 % |

Con 2048 tokens ya en caché:

| SDK | Precisión | Decode (tok/s) | Prefill (tok/s) |
|---|---|---:|---:|
| NPX_Toolkit 1.0-rc5 | FP16 | 6,80 | 372 |
| NPX_Toolkit 1.0-rc5 | W8A8 | 8,90 | 348 |

No se han publicado en la información disponible resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K, etc.); las métricas anteriores son exclusivamente de rendimiento y fidelidad numérica.

## Requisitos de hardware

- Hardware objetivo: SoC Renesas R-Car X5H con NPU NPX6 (12 núcleos, 1066 MHz); el SDK se probó con xOS v4.32 y requiere el driver de la NPU cargado.
- Memoria NPU: los ejemplos reservan `NPX_MEMORY_MB=18432` (18 GB) para el modelo y la caché KV con contexto de 4096 tokens.
- Precisión FP16: GGUF f16 de 3B parámetros; W8A8 se obtiene en carga sin fichero adicional.
- No hay datos de ejecución en GPU de consumo (RTX 4090, etc.) en esta ficha; el backend documentado es NPU NPX6.
- Despliegue: NPX_Toolkit (llama-cli, llama-server, llama-bench) obtenido del portal seguro de Renesas; el GGUF FP16 se descarga desde ggml-org/SmolLM3-3B-GGUF en el commit `4965cb6`.
- Throughput y latencia: ver tabla de benchmarks (8,99-13,1 tok/s decode; 456-505 tok/s prefill con prompt de 512 tokens).

## Comparativa con modelos similares

No se han publicado en la información disponible comparativas con otros modelos ejecutados en R-Car X5H. El propio repositorio remite al Renesas AI Dashboard para comparar con otros modelos. Como referencia de categoría (LLM de ~3B en GGUF), el modelo base es SmolLM3-3B; alternativas como Qwen2.5-3B o Llama-3.2-3B no aparecen en la documentación proporcionada, por lo que no se dispone de datos comparativos verificables.

## Limitaciones y advertencias

- El repositorio no contiene pesos: la disponibilidad depende de un fichero externo en ggml-org/SmolLM3-3B-GGUF en un commit concreto; conviene verificar el SHA-256 indicado.
- El SDK NPX_Toolkit se distribuye por portal seguro con login myRenesas; no es de descarga abierta.
- El soporte está limitado al hardware R-Car X5H con NPU NPX6 y xOS v4.32; no se documenta compatibilidad con otras plataformas.
- La cuantización W8A8 reduce la fidelidad (divergencia KL 0,018 frente a 0,00024 en FP16; 92,4 % de coincidencia en token top frente a 99,3 %); para tareas sensibles a precisión puede ser preferible FP16.
- El throughput en decodificación (8,99-13,1 tok/s) es bajo para aplicaciones interactivas exigentes; el rendimiento decae con caché larga (6,80-8,90 tok/s con 2048 tokens en caché).
- El contexto de los ejemplos está fijado en 4096 tokens; no se documenta el contexto nativo máximo del modelo base en esta ficha.
- Sesgos, riesgo de alucinación y limitaciones idiomáticas del modelo base no están documentados aquí; deben consultarse en la model card de HuggingFaceTB/SmolLM3-3B.
- Licencia Apache 2.0 del modelo base: permite uso comercial con las obligaciones habituales de atribución y aviso de licencia.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Renesas/SmolLM3-3B-GGUF
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM3-3B
- GGUF FP16 (ggml-org, commit medido): https://huggingface.co/ggml-org/SmolLM3-3B-GGUF/blob/4965cb60b150737b68a0408c36aeefb65078f894/SmolLM3-f16.gguf
- Renesas AI Dashboard: https://huggingface.co/spaces/Renesas/AI-Dashboard
- Portal seguro Gen5 R-Car X5x SW AI: https://www.renesas.com/en/myrenesas/secure-portals/gen5-r-car-x5x-sw-ai
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Web de Renesas: https://www.renesas.com/en
