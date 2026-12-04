# pbhappliedsystems/qwen-2.5-7B-instruct-gguf-Q5-K-M

## Resumen

Esta ficha documenta una cuantización GGUF Q5_K_M del modelo Qwen2.5-7B-Instruct, publicada por PBH Applied Systems, LLC. No se trata de un modelo nuevo: el artefacto es una conversión a formato GGUF del modelo instructivo de 7 mil millones de parámetros desarrollado por Alibaba Cloud (equipo Qwen), con licencia Apache-2.0. El repositorio no contiene pesos subidos por el autor; la model card es fundamentalmente un informe de evaluación conductual del artefacto cuantizado frente a su línea base en BF16.

El interés del repositorio reside en la metodología de evaluación de la cuantización, no en el modelo en sí. PBH Applied Systems documenta un protocolo denominado quant_eval v7.22.45 con contratos versionados, fixtures con hash SHA-256 y comparaciones pareadas por familia de tareas, reportando intervalos de confianza al 95 % y corrección de Holm para comparaciones múltiples. El artefacto evaluado tiene un SHA-256 concreto y un tamaño de 5 444 831 648 bytes.

La relevancia práctica es doble: por un lado, ofrece evidencia empírica sobre cómo afecta la cuantización Q5_K_M al comportamiento del modelo Qwen2.5-7B-Instruct en tareas agénticas (JSON, tool calling, seguimiento de estado); por otro, advierte explícitamente de que los resultados solo son atribuibles al artefacto con el hash indicado y no a cualquier fichero con el mismo nombre. El modelo base tiene 7,6 mil millones de parámetros, arquitectura transformer densa y una ventana de contexto de 131 072 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2.5), pesos cuantizados a GGUF Q5_K_M |
| Parametros totales | 7,6 mil millones (modelo base Qwen2.5-7B-Instruct) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 131 072 tokens (modelo base; no verificado en este artefacto) |
| Tipos de cuantizacion | Q5_K_M (artefacto evaluado); el autor publica tambien F16, Q4_K_M y Q8_0 |
| Idiomas soportados | no disponible en la informacion proporcionada (el modelo base Qwen2.5 soporta multiples idiomas, incluido espanol) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |
| Tamano del artefacto evaluado | 5 444 831 648 bytes |
| SHA-256 del artefacto evaluado | eda4cb3ae63b735fbcb52e96d2814d449b1163255028f957c52cd6c5efdf8075 |
| Version de evaluacion | quant_eval v7.22.45 |
| Fecha de creacion del repositorio | 2026-12-04 |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen2.5-7B-Instruct, un transformer denso con atención por ventanas deslizantes combinada con atención completa, normalización RMSNorm, activación SwiGLU y embeddings rotatorios (RoPE). El entrenamiento original incluyó preentrenamiento sobre un corpus multilingüe de varios billones de tokens y un ajuste posterior con instrucciones y preferencias humanas (RLHF/DPO) por parte del equipo Qwen de Alibaba Cloud.

Este repositorio no aporta información sobre el entrenamiento del modelo base; su contribución es la conversión a GGUF con cuantización Q5_K_M y la evaluación conductual del artefacto resultante. La cuantización Q5_K_M es una cuantización de bloque con 5 bits por peso y mezcla de precisiones (algunas capas o tensores en mayor precisión), orientada a preservar calidad frente a Q4 manteniendo un tamaño manejable. El autor no documenta el proceso de conversión ni la herramienta empleada (presumiblemente llama.cpp), ni detalles sobre calibración.

La innovación metodológica del repositorio es el contrato de evaluación `canonical_agentic_contract_v7.22.44_stateful_crossed_fuzz_dual_design_backend_state_isolation_qwen25_complete_publisher_decoding:evaluation`, con fixtures versionadas (hash `b3222c104c01e1450b08e0ea6dcd098a41ab1c6a04dae6d90fd91b916f61accd`) y una línea base congelada generada una sola vez y reutilizada entre las tres precisiones evaluadas, lo que el propio autor advierte que no constituye tres réplicas independientes.

## Capacidades

- Generación de texto instructivo y conversacional multi-turno, heredadas del modelo base Qwen2.5-7B-Instruct.
- Razonamiento y respuesta a preguntas de opción múltiple (familia `mcq` evaluada).
- Generación de JSON estructurado, tanto de un solo paso (`json`) como multi-paso (`json_multistep`).
- Tool calling y function calling (`toolcall`, `toolcall_only`), con soporte para invocación de herramientas en flujos agénticos.
- Seguimiento de estado conversacional (`stateful_followup`), relevante para agentes que mantienen contexto entre turnos.
- Generación de respuestas breves en formato JSON mixto (`mixed_brief_json`).
- Soporte multilingüe heredado del modelo base (no verificado en este artefacto).
- Capacidad de ejecución local en CPU/GPU mediante llama.cpp y derivados, gracias al formato GGUF.

## Casos de uso

- Despliegue local de un asistente conversacional: el artefacto Q5_K_M ocupa unos 5,4 GB, lo que permite ejecutarlo en equipos de consumo con 8-12 GB de VRAM o incluso en CPU con llama.cpp, manteniendo un comportamiento cercano al BF16 en tareas de seguimiento de estado y tool calling según la evaluación del autor.
- Pipelines de extracción de JSON estructurado: la familia `json` mostró una diferencia no concluyente frente a BF16 (-1,0 puntos, IC [-5,9, +4,0]), por lo que es razonable para extracción de campos simples, aunque conviene validar con datos propios.
- Agentes con invocación de herramientas: las familias `toolcall` (+1,0) y `toolcall_only` (+1,0) se preservaron dentro del margen, lo que respalda su uso en orquestadores de funciones y APIs.
- Prototipado y evaluación de sistemas RAG: el contexto largo del modelo base (hasta 131 072 tokens) permite incluir documentación extensa, aunque el autor no verifica esta capacidad en el artefacto cuantizado.
- Entornos con recursos limitados o air-gapped: al ser GGUF y Apache-2.0, puede distribuirse y ejecutarse sin conexión en estaciones de trabajo, portátiles o servidores sin GPU dedicada.
- Evaluación comparativa de cuantizaciones: el repositorio publica artefactos F16, Q4_K_M, Q5_K_M y Q8_0 con hashes verificables, útiles para reproducir la comparación de precisiones en un mismo contrato de evaluación.
- Generación de JSON multi-paso en agentes: debe evitarse o validarse con cuidado, ya que la familia `json_multistep` se degradó -15,5 puntos (IC [-23,6, -6,6], Holm p = 2,68e-06), lo que indica un riesgo real en cadenas de razonamiento estructurado.

## Benchmarks y rendimiento

El autor publica una comparación pareada por familia entre la línea base BF16 y el artefacto Q5_K_M, con 200 casos por familia (ocho familias canónicas) y una réplica exógena secundaria de 200 casos:

| Familia | BF16 | Q5_K_M | Delta (puntos), IC 95 % | Holm p | Veredicto |
|---|---:|---:|---|---:|---|
| json | 42,5 % | 41,5 % | -1,0 [-5,9, +4,0] | 1 | no concluyente |
| json_multistep | 48,0 % | 32,5 % | -15,5 [-23,6, -6,6] | 2,68e-06 | degradado mas alla del margen |
| stateful_followup | 75,5 % | 80,5 % | +5,0 [-1,0, +10,7] | 0,0906 | preservado dentro del margen |
| mixed_brief_json | 99,5 % | 100,0 % | +0,5 [-2,4, +3,4] | 1 | preservado en techo de dificultad |
| mcq | 83,0 % | 82,0 % | -1,0 [-4,2, +2,2] | 1 | preservado dentro del margen |
| toolcall | 70,0 % | 71,0 % | +1,0 [-2,9, +4,9] | 1 | preservado dentro del margen |
| toolcall_only | 80,5 % | 81,5 % | +1,0 [-3,5, +5,4] | 1 | preservado dentro del margen |
| fuzz | 52,0 % | 52,0 % | +0,0 [-5,0, +5,0] | 1 | preservado dentro del margen |

Réplica exógena secundaria: BF16 38,0 % frente a Q5_K_M 37,5 %, marcada como diagnóstico secundario y no agrupada con el fuzz adaptativo.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Los datos anteriores corresponden exclusivamente al protocolo propietario quant_eval v7.22.45 y no son comparables con benchmarks públicos.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5,5-6,5 GB con Q5_K_M (tamaño del fichero 5,44 GB más overhead de contexto KV). Con contexto largo (32k-128k tokens) el consumo de KV cache puede añadir varios GB.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080, RTX 4090, A100, H100. Cualquier GPU con al menos 8 GB de VRAM puede ejecutar el modelo con contexto moderado.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 y superiores. En GPUs de 8 GB puede requerir contexto reducido u offload parcial a CPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, llama-cpp-python, text-generation-webui. vLLM y TGI no soportan GGUF de forma nativa generalizada (vLLM tiene soporte experimental para algunos GGUF); para servidores de alta concurrencia conviene usar los pesos originales en safetensors con vLLM/TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---:|---|---|---|
| Qwen2.5-7B-Instruct (Q5_K_M, este repo) | 7,6 B | 131 072 | GGUF | Apache-2.0 | Evaluacion conductual propia; sin benchmarks publicos estandar |
| Qwen2.5-7B-Instruct (original) | 7,6 B | 131 072 | safetensors | Apache-2.0 | Referencia BF16 del autor; sirve para vLLM/TGI |
| Llama 3.1 8B Instruct | 8,0 B | 131 072 | safetensors, GGUF | Llama 3.1 Community License | Licencia con restricciones de uso comercial y de nombre |
| Mistral 7B Instruct v0.3 | 7,2 B | 32 768 | safetensors, GGUF | Apache-2.0 | Contexto menor; sin tool calling nativo tan depurado |

La comparación de rendimiento con alternativas no está disponible: el autor solo compara el artefacto Q5_K_M con su propia línea base BF16 del mismo modelo, no con otros modelos.

## Limitaciones y advertencias

- El repositorio no contiene pesos subidos: la model card advierte que el SHA-256 evaluado no estaba presente en el repositorio en el momento de la verificación de publicación. Los ficheros descargables, si existen, tienen identidades distintas y los resultados no deben atribuírseles.
- Degradación significativa en `json_multistep`: -15,5 puntos con intervalo de confianza que excluye el cero tras corrección de Holm. No se recomienda para cadenas de generación JSON multi-paso sin validación adicional.
- La familia `json` quedó como no concluyente, no como preservada; el autor es explícito en que "no concluyente" no equivale a "preservado".
- El resultado de `mixed_brief_json` está limitado por techo de dificultad (99,5 % en BF16): no demuestra capacidad más allá del rango de fixtures probado.
- La recomendación de despliegue con estado (`stateful_followup`) queda suprimida sin cualificación; solo aplica dentro de la banda de construcción evaluada.
- La línea base BF16 se generó una sola vez y se reutilizó entre las tres precisiones, por lo que no constituye tres réplicas independientes.
- Los resultados son específicos del contrato, fixtures y split indicados; no son extrapolables a otros conjuntos de evaluación ni a otras versiones del modelo.
- Riesgo de alucinación inherente al modelo base Qwen2.5-7B-Instruct, no mitigado por la cuantización.
- Sesgos del modelo base (idioma, dominio, sesgos sociales) no evaluados en este informe.
- Licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantías sobre el artefacto; los informes de pago y la evidencia fuente no se adjuntan gratuitamente al repositorio.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin pipeline declarado ni idiomas especificados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/pbhappliedsystems/qwen-2.5-7B-instruct-gguf-Q5-K-M
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Resumen JSON de evaluación: https://huggingface.co/pbhappliedsystems/qwen-2.5-7B-instruct-gguf-Q5-K-M/blob/main/evaluation_summary.json
- Resultados del modelo en el sitio del autor: https://pbhappliedsystems.com/models/qwen2.5-7b-instruct
- Demo de agente en vivo: https://pbhappliedsystems.com/assistant
- Arena de comparación de modelos: https://huggingface.co/spaces/pbhappliedsystems/quant-eval-agent-arena
- Artefacto F16: https://huggingface.co/pbhappliedsystems/qwen-2.5-7B-instruct-gguf-F16
- Artefacto Q4_K_M: https://huggingface.co/pbhappliedsystems/qwen-2.5-7B-instruct-gguf-Q4-K-M
- Artefacto Q8_0: https://huggingface.co/pbhappliedsystems/qwen-2.5-7B-instruct-gguf-Q8-0
- Sitio del autor: https://pbhappliedsystems.com
