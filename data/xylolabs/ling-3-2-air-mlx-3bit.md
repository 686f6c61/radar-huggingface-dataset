# Xylolabs/Ling-3.2-air-MLX-3bit

## Resumen

Ling-3.2-air-MLX-3bit es una cuantizacion en 3 bits del modelo inclusionAI/Ling-3.2-air, convertida por Xylolabs para su uso con la libreria `mlx-lm` en Apple Silicon y en backends CUDA de MLX. El modelo base es un MoE hibrido de 124.000 millones de parametros totales con 5.500 millones activos por token, disenado por inclusionAI (equipo ligado a Ant Group) para automatizacion de flujos de trabajo y razonamiento sobre documentos profesionales. La cuantizacion reduce el peso del repositorio a 57,642 GB (3,71 bits por peso), lo que permite ejecutar un modelo de esta escala en entornos con memoria limitada.

La relevancia de esta variante radica en que mantiene una calidad cercana al modelo original —con una divergencia KL media de 0,102960 frente a BF16 y un 85,41% de coincidencia top-1 en WikiText-2— mientras reduce el espacio necesario en disco y memoria. El modelo base destaca por mejoras sustanciales frente a su predecesor en tareas de automatizacion (AutomationBench-AA de 15,7% a 61%) y en analisis legal y cuantitativo (87,7% de criterios superados en Harvey LAB-AA v1.1). La licencia MIT facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hybrid-linear MoE (35 capas KDA + 7 capas Gated MLA, proporcion 5:1) |
| Parametros totales | 124B (modelo base); 57,642 GB de pesos en 3-bit |
| Parametros activos | 5,5B (8 expertos enrutados de 512 + 1 experto compartido) |
| Longitud de contexto | 256K recomendada en la receta de SGLang del modelo base |
| Tipos de cuantizacion | 3-bit MLX (3,71 bits por peso); el autor ofrece tambien 4-bit, 6-bit y 8-bit |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (formato MLX) |
| Libreria | mlx-lm >= 0.32.2 (requiere `--trust-remote-code`) |
| Capas densas | 2 |
| Cabezas de atencion | 32 |
| Tamano oculto | 2560 |
| Tamano intermedio de experto | 768 |
| Tamano intermedio denso | 6144 |
| Vocabulario | 157184 |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura MoE hibrida con 35 capas KDA (kernelized dual attention, atencion lineal) y 7 capas Gated MLA (multi-head latent attention), en una proporcion 5:1. Cuenta con 512 expertos enrutados, 1 experto compartido y 8 expertos activados por token, con 2 capas densas. El vocabulario alcanza los 157.184 tokens. La carga de pesos requiere `--trust-remote-code` para activar `bailing_moe_v3_clamped.py`, que aplica los clamps SwiGLU de `config.json` en las capas 34 a 41.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. El modelo base comparte arquitectura multimodal nativa con Ling-3.0-flash-VL, aunque esta cuantizacion es text-only. El modelo base soporta decodificacion especulativa MTP (NEXTN) en la imagen de SGLang recomendada.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline `text-generation`, tag `conversational`).
- Razonamiento sobre documentos profesionales: el modelo base obtiene 1340 Elo en AA-Briefcase v1.1 (+353 puntos frente al predecesor).
- Automatizacion de flujos de trabajo: AutomationBench-AA de 15,7% a 61%.
- Tareas de terminal: Terminal-Bench 4.0 con 27% de tasa de exito (frente a 0% del predecesor).
- Analisis legal: Harvey LAB-AA v1.1 con 87,7% de criterios superados (8,3% all-pass antes de la comprobacion de alucinacion, 0,8% despues).
- Analisis cuantitativo de datos: GDP.pdf all-pass del 16%.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Modo thinking, vision o audio: no disponible en esta cuantizacion (text-only).

## Casos de uso

- Automatizacion de flujos de trabajo empresariales: el modelo base alcanza 61% en AutomationBench-AA, por lo que es adecuado para orquestar tareas multi-paso sobre documentos y sistemas internos en entornos con memoria restringida.
- Analisis de documentos legales: con 87,7% de criterios superados en Harvey LAB-AA v1.1, puede asistir en revision de contratos y extraccion de clausulas, aunque requiere validacion humana por el riesgo de alucinacion material (0,8% all-pass tras la comprobacion).
- Analisis cuantitativo de informes financieros: el modelo base obtiene 16% all-pass en GDP.pdf, util para extraccion y sintesis de datos en documentos extensos con contexto de hasta 256K tokens.
- Asistencia en tareas de terminal y automatizacion de sistemas: con 27% de tasa de exito en Terminal-Bench 4.0, puede emplearse como agente de ejecucion de comandos en pipelines controlados.
- Despliegue en estaciones de trabajo Apple Silicon: al estar en formato MLX 3-bit (57,642 GB), permite ejecutar un MoE de 124B en equipos con memoria unificada amplia mediante `mlx-lm`, sin necesidad de GPUs dedicadas.
- Prototipado de agentes conversacionales con contexto largo: la ventana de 256K tokens del modelo base facilita conversaciones multi-turno con historial extenso y documentos adjuntos.
- Evaluacion comparativa de cuantizaciones: el autor publica metricas de KL y top-1 frente a BF16 en WikiText-2, chat y texto held-out, lo que permite elegir el nivel de cuantizacion segun el presupuesto de memoria.

## Benchmarks y rendimiento

Metricas de la cuantizacion 3-bit frente a BF16 (medidas en NVIDIA H200 con backend CUDA de MLX 0.32.5 y mlx-lm 0.32.3.dev27):

| Metrica | 3-bit | 4-bit | 6-bit | 8-bit |
|---|---:|---:|---:|---:|
| Tamano | 57,642 GB | 72,742 GB | 102,941 GB | 131,001 GB |
| WikiText-2 KL | 0,158470 | 0,060078 | 0,018666 | 0,014297 |
| WikiText-2 top-1 | 85,41% | 91,42% | 95,15% | 96,11% |
| Chat KL | 0,069223 | 0,028995 | 0,012296 | 0,010946 |
| Chat top-1 | 91,07% | 94,41% | 96,45% | 96,73% |
| Held-out KL | 0,081186 | 0,034585 | 0,017765 | 0,015656 |
| Held-out top-1 | 88,94% | 93,30% | 95,75% | 95,75% |
| Mean KL | 0,102960 | 0,041219 | 0,016242 | 0,013633 |
| Answer check | 40/40 | 40/40 | 40/40 | 40/40 |

Resultados del modelo base Ling-3.2-air:

| Benchmark | Resultado |
|---|---|
| Artificial Analysis Intelligence Index v5.0.1 | 23 |
| AutomationBench-AA | 61% (predecesor: 15,7%) |
| GDP.pdf all-pass | 16% (predecesor: 8,4%) |
| AA-Briefcase v1.1 (Elo) | 1340 (predecesor: 987) |
| Terminal-Bench 4.0 | 27% (predecesor: 0%) |
| Harvey LAB-AA v1.1 (criterios) | 87,7% |
| Harvey LAB-AA v1.1 (all-pass) | 8,3% antes de comprobacion de alucinacion; 0,8% despues |

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: 57,642 GB de pesos en 3-bit; se necesita memoria adicional para KV cache y activaciones, por lo que se recomienda al menos 64-80 GB de memoria unificada o VRAM.
- GPU recomendadas: el autor midio en NVIDIA H200 con backend CUDA de MLX; el modelo base recomienda 4x GPU de 141 GB (H20-3e / H200) o nodos Blackwell de 4 GPU (B300 / GB300) para la receta de 256K contexto en SGLang.
- Apple Silicon: el formato MLX esta pensado para Mac con memoria unificada amplia (Mac Studio o Mac Pro con 64 GB o mas); no cabe en Mac consumer de 16-32 GB.
- Consumer GPU: no cabe en RTX 4090 (24 GB) ni en GPUs de 48 GB; requiere al menos dos GPUs de 48 GB o una de 80 GB para los pesos, mas margen para KV cache.
- Opciones de despliegue: `mlx-lm` (con `--trust-remote-code`), backend CUDA de MLX; el modelo base soporta SGLang con la imagen `lmsysorg/sglang:dev-Ling-3.0-flash-VL` y decodificacion especulativa MTP (NEXTN).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Ling-3.2-air-MLX-3bit (este) | 124B totales / 5,5B activos | 256K (base) | MIT | MLX safetensors 3-bit (57,6 GB) | Mean KL 0,102960 vs BF16 |
| Ling-3.2-air-MLX-4bit | 124B / 5,5B | 256K (base) | MIT | MLX safetensors 4-bit (72,7 GB) | Mean KL 0,041219 |
| Ling-3.2-air-MLX-6bit | 124B / 5,5B | 256K (base) | MIT | MLX safetensors 6-bit (102,9 GB) | Mean KL 0,016242 |
| Ling-3.2-air-MLX-8bit | 124B / 5,5B | 256K (base) | MIT | MLX safetensors 8-bit (131,0 GB) | Mean KL 0,013633 |
| inclusionAI/Ling-3.2-air (BF16) | 124B / 5,5B | 256K | MIT | safetensors BF16 | Referencia de calidad |

No se dispone de datos de comparativas con modelos de otros fabricantes (por ejemplo, Qwen o DeepSeek) en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion 3-bit introduce una degradacion notable frente a BF16: mean KL de 0,102960 y top-1 de 85,41% en WikiText-2, frente a 96,11% en 8-bit. El autor la recomienda solo para uso con memoria limitada.
- El modelo base muestra un riesgo elevado de alucinacion material en tareas legales: el all-pass de Harvey LAB-AA v1.1 cae de 8,3% a 0,8% tras la comprobacion de alucinacion.
- Requiere `--trust-remote-code` para cargar `bailing_moe_v3_clamped.py`; sin ello, los clamps SwiGLU de las capas 34 a 41 no se aplican y el comportamiento puede diferir.
- Es una cuantizacion text-only: no conserva las capacidades multimodales nativas del modelo base.
- No hay informacion sobre sesgos conocidos, idiomas soportados ni restricciones adicionales de licencia mas alla de MIT.
- El despliegue en produccion exige memoria muy superior a la de una GPU consumer; la receta de 256K contexto del modelo base requiere 4 GPU de 141 GB.
- La libreria `mlx-lm` debe ser 0.32.2 o superior; versiones anteriores pueden no cargar correctamente los pesos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Ling-3.2-air-MLX-3bit
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.2-air
- Cuantizacion 4-bit: https://huggingface.co/Xylolabs/Ling-3.2-air-MLX-4bit
- Cuantizacion 6-bit: https://huggingface.co/Xylolabs/Ling-3.2-air-MLX-6bit
- Cuantizacion 8-bit: https://huggingface.co/Xylolabs/Ling-3.2-air-MLX-8bit
- Benchmarks completos: https://huggingface.co/Xylolabs/Ling-3.2-air-MLX-3bit/blob/main/BENCHMARKS.md
- Repositorio de herramientas Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Ling-3.0-flash-VL (arquitectura relacionada): https://huggingface.co/inclusionAI/Ling-3.0-flash-VL
- ModelScope del modelo base: https://www.modelscope.cn/models/inclusionAI/Ling-3.2-air
