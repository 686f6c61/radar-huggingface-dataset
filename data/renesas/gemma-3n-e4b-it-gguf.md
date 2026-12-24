# Renesas/Gemma-3n-E4B-it-GGUF

## Resumen

Repositorio de integración de Gemma 3n E4B-it (Google) para el SoC Renesas R-Car X5H, publicado por Renesas. No contiene pesos propios: enlaza el GGUF FP16 de `unsloth/gemma-3n-E4B-it-GGUF` en el commit exacto con el que se midieron los resultados, y documenta cómo ejecutarlo en la NPU NPX6 del R-Car X5H mediante el SDK propietario NPX_Toolkit (llama.cpp con backend NPU).

El interés del repositorio reside en las cifras de rendimiento medidas en hardware embebido: una instancia NPU NPX6 (12 núcleos a 1066 MHz) alcanza 6,02 tok/s en decodificación en FP16 y 8,09 tok/s en W8A8, con prefill de 73,9 y 74,5 tok/s respectivamente para un prompt de 512 tokens. La divergencia KL frente a CPU en F32 es de 7,3e-05 (FP16) y 0,018 (W8A8), con coincidencia del token top-1 del 99,7% y 96,3%.

Es relevante para desarrolladores de sistemas embebidos y automoción que quieran ejecutar un LLM de la familia Gemma 3n sobre NPU en un SoC Renesas, y como referencia reproducible de cuantización W8A8 en hardware NPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en la informacion proporcionada (modelo base: google/gemma-3n-E4B-it) |
| Parametros totales | No disponible en la informacion proporcionada |
| Parametros activos | No disponible en la informacion proporcionada |
| Longitud de contexto | 4096 tokens en los comandos de ejemplo del SDK (`-c 4096`); contexto nativo del modelo base no disponible |
| Tipos de cuantizacion | FP16 (GGUF) y W8A8 (cuantizacion en carga con `NPX_W8A8=1`) |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | Gemma Terms of Use (licencia `gemma`) |
| Formato de pesos | GGUF (FP16); W8A8 se genera al cargar, no hay fichero publicado |

## Arquitectura y entrenamiento

El repositorio no describe la arquitectura del modelo base; se limita a referenciar `google/gemma-3n-E4B-it` como modelo upstream y a documentar su despliegue en la NPU NPX6 del R-Car X5H. No se proporcionan datos de entrenamiento, número de tokens, composición del dataset ni procesos de alineación (RLHF/DPO).

La aportación técnica del repositorio es la integración con NPX_Toolkit 1.0-rc5, un SDK basado en llama.cpp con backend NPU que expone `llama-cli`, `llama-server` (API compatible con OpenAI) y `llama-bench`. La cuantización W8A8 se aplica en tiempo de carga del GGUF FP16 (`NPX_W8A8=1`), sin fichero cuantizado publicado. Los comandos de ejemplo usan `-at f16` (tipo de tensor de atención FP16), `-fa on` (flash attention) y `-t 4` hilos, con `NPX_MEMORY_MB=18432` como presupuesto de memoria NPU.

## Capacidades

- Generación de texto con el modelo base Gemma 3n E4B-it (capacidades detalladas del modelo upstream no están descritas en este repositorio).
- Ejecución en NPU NPX6 del R-Car X5H mediante NPX_Toolkit, con backend NPU seleccionable (`--list-devices` debe listar NPX).
- Servidor con API compatible con OpenAI (`llama-server`), lo que permite integración con clientes y frameworks estándar.
- Benchmarking integrado con `llama-bench` (prefill pp512 y decodificación tg64, además de escenarios con caché de 2048 tokens).
- Cuantización W8A8 en carga para reducir el uso de memoria y aumentar el throughput a costa de precisión.
- Soporte de contexto de hasta 4096 tokens en la configuración de ejemplo.
- No se documentan en este repositorio capacidades de tool calling, agentes, visión, audio ni modo thinking; dependen del modelo base upstream.

## Casos de uso

- Inferencia en sistemas embebidos de automoción: ejecutar Gemma 3n E4B-it sobre la NPU NPX6 del R-Car X5H para asistentes de voz o texto dentro del vehículo, con 6-8 tok/s de decodificación y sin depender de la nube.
- Servidor local compatible con OpenAI en el SoC: usar `llama-server` de NPX_Toolkit para exponer el modelo a aplicaciones internas del vehículo o del dispositivo mediante una API HTTP estándar.
- Evaluación de cuantización W8A8 en hardware NPU: comparar FP16 y W8A8 con `llama-perplexity --kl-divergence` para decidir el compromiso entre velocidad (8,09 frente a 6,02 tok/s) y fidelidad (KL 0,018 frente a 7,3e-05).
- Prototipado de asistentes con contexto medio: el modelo procesa prompts de 512 tokens con prefill de ~74 tok/s y mantiene 4096 tokens de contexto, adecuado para diálogos acotados o resúmenes de documentos cortos.
- Benchmarking reproducible de plataformas: los comandos de `llama-bench` documentados permiten reproducir las cifras en placas R-Car X5H con xOS v4.32 y comparar configuraciones de memoria NPU (`NPX_MEMORY_MB`).
- Integración en pipelines de IA en el borde: desplegar el GGUF FP16 en la placa y alternar entre FP16 y W8A8 según los requisitos de latencia de cada aplicación.

## Benchmarks y rendimiento

Rendimiento medido en una instancia NPU NPX6 (12 núcleos, 1066 MHz), batch 1, con NPX_Toolkit 1.0-rc5:

| SDK | Precision | Decode (tok/s) | Prefill 512 tokens (tok/s) | KL vs CPU F32 | Mismo token top-1 |
|---|---|---:|---:|---:|---:|
| NPX_Toolkit 1.0-rc5 | FP16 | 6,02 | 73,9 | 7,3e-05 | 99,7% |
| NPX_Toolkit 1.0-rc5 | W8A8 | 8,09 | 74,5 | 0,018 | 96,3% |

Con 2048 tokens ya en caché:

| SDK | Precision | Decode (tok/s) | Prefill (tok/s) |
|---|---|---:|---:|
| NPX_Toolkit 1.0-rc5 | FP16 | 5,51 | 71,7 |
| NPX_Toolkit 1.0-rc5 | W8A8 | 7,11 | 73,7 |

Mediciones con `llama-bench` (pp512 y tg64) y precisión con `llama-perplexity --kl-divergence` frente a CPU en F32 (6 x 256 tokens). No se publican resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- Hardware objetivo: SoC Renesas R-Car X5H con NPU NPX6 (12 núcleos, 1066 MHz); el SDK se construyó y probó con xOS v4.32 y requiere el driver de la NPU cargado.
- Memoria NPU: los ejemplos usan `NPX_MEMORY_MB=18432` (18 GB de presupuesto de memoria NPU).
- Inferencia en FP16 con el GGUF de unsloth; W8A8 se obtiene en carga sin fichero adicional.
- No se indica compatibilidad con GPU de consumo (RTX 4090, etc.) ni con A100/H100; el repositorio está orientado exclusivamente a la NPU del R-Car X5H.
- Despliegue: NPX_Toolkit 1.0-rc5 (`npx-llm-b001-1.0-rc5.tgz`), disponible en el portal seguro de Renesas con login myRenesas; incluye `llama-cli`, `llama-server` (API OpenAI) y `llama-bench`.
- Throughput medido: 6,02 tok/s (FP16) y 8,09 tok/s (W8A8) en decodificación; prefill de 73,9 y 74,5 tok/s para 512 tokens. Latencia no publicada de forma explícita.

## Comparativa con modelos similares

No se dispone de datos comparativos con otros modelos en la información proporcionada. El propio repositorio remite al Renesas AI Dashboard para comparar este modelo con otros, pero no incluye cifras de terceros.

| Modelo | Parametros | Contexto | Rendimiento en NPX6 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-3n-E4B-it (este repo) | No disponible | 4096 en ejemplos | 6,02 tok/s FP16; 8,09 tok/s W8A8 | Gemma Terms of Use | GGUF FP16 vía unsloth; SDK NPX_Toolkit con login |
| Alternativas | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El repositorio no contiene pesos: depende del GGUF FP16 de `unsloth/gemma-3n-E4B-it-GGUF` en el commit `90fa8b0`; si ese fichero cambia o se retira, el flujo se rompe.
- El modelo upstream está restringido (gated): es necesario aceptar los términos en la página de `google/gemma-3n-E4B-it` antes de usar el fichero enlazado.
- Licencia Gemma Terms of Use: existen restricciones y obligaciones específicas para uso comercial que deben revisarse antes de producción.
- El SDK NPX_Toolkit es propietario y se distribuye a través del portal seguro de Renesas con login myRenesas; no es de descarga abierta.
- El rendimiento medido (6-8 tok/s) es bajo para aplicaciones interactivas en tiempo real; el prefill de ~74 tok/s limita la longitud práctica de los prompts.
- W8A8 introduce una divergencia KL de 0,018 y reduce la coincidencia del token top-1 al 96,3%, lo que puede afectar a tareas sensibles a la precisión.
- Todo el rendimiento documentado corresponde a una única instancia NPU NPX6 con batch 1; no hay datos de escalado a múltiples instancias ni de concurrencia.
- No se documentan sesgos, riesgo de alucinación ni cobertura idiomática en este repositorio; deben consultarse en la model card del modelo base.
- La fecha de creación del repositorio (2026-12-24) y el estado de release candidate del SDK (1.0-rc5) indican que la integración puede no ser estable para producción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Renesas/Gemma-3n-E4B-it-GGUF
- Modelo base: https://huggingface.co/google/gemma-3n-E4B-it
- GGUF FP16 (unsloth, commit medido): https://huggingface.co/unsloth/gemma-3n-E4B-it-GGUF/blob/90fa8b0e431faeae50c305828bc260d6f71720e1/gemma-3n-E4B-it-F16.gguf
- Términos de licencia Gemma: https://ai.google.dev/gemma/terms
- Portal seguro de Renesas (Gen5 R-Car X5x SW AI): https://www.renesas.com/en/myrenesas/secure-portals/gen5-r-car-x5x-sw-ai
- Renesas AI Dashboard: https://huggingface.co/spaces/Renesas/AI-Dashboard
- Web de Renesas: https://www.renesas.com/en
