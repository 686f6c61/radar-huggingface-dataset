# scoltzero/Qwen3.8-27B-MIVFP4e-heretic-mlx

## Resumen

Qwen3.8-27B-MIVFP4e-heretic-mlx es un checkpoint derivado de Qwen/Qwen3.8-27B, un modelo de lenguaje de 27.000 millones de parametros desarrollado originalmente por Alibaba Qwen. En este caso, el autor scoltzero aplica una modificacion de tipo abliteration (eliminacion de la direccion de rechazo en el espacio de activaciones) mediante su herramienta heretic-mlx, basada en Arbitrary-Rank Ablation (ARA), y exporta el resultado al formato propietario MIVFP4e (.miv v2.1) para el runtime ninfer-metal, optimizado para Apple Silicon de nueva generacion.

El modelo conserva la arquitectura hibrida del Qwen3.8 original (combinacion de atencion completa y linear attention, segun los tags attn.o_proj y linear_attn.out_proj), mantiene la torre de vision intacta en BF16 y los objetos MTP (multi-token prediction) embebidos, y anade soporte para decodificacion especulativa mediante los drafts DFlash2. El objetivo es ofrecer un modelo "decensored" (sin rechazos) que se ejecute de forma nativa en Metal 4 NAX sobre chips Apple M5 o superiores.

Es relevante ahora porque ocupa un nicho muy concreto: inferencia local en Apple Silicon con cuantizacion de 4 bits de precision extendida (FP4e), preservando vision y decodificacion especulativa sin necesidad de re-convertir los drafts. El repositorio pesa 16,5 GB y acumula 343 descargas, lo que indica un uso incipiente pero real dentro de la comunidad de MLX y Metal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido (atencion completa + linear attention) con torre de vision y MTP embebido; base Qwen3.8 |
| Parametros totales | 27.000 millones (heredados del modelo base Qwen/Qwen3.8-27B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MIVFP4e (FP4 extendido, formato .miv v2.1); exportable a oQ y MLX mediante heretic-mlx |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | .miv v2.1 (model.miv, 15,236 GiB) + miv_rotation_basis.safetensors; exportable a oQ y MLX |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.8-27B, un transformer hibrido que alterna capas de atencion completa (attn.o_proj) con capas de linear attention (linear_attn.out_proj), segun se deduce de los nombres de las proyecciones modificadas. Incluye una torre de vision y un merger head (333 objetos BF16, 0,858 GiB) que lo convierten en un VLM, y 15 objetos MTP embebidos (227,9 MiB) para decodificacion especulativa nativa. No se dispone de informacion sobre el numero de tokens de entrenamiento ni la composicion del dataset original.

La innovacion principal de este checkpoint es la ablacion ARA aplicada por heretic-mlx sobre 96 proyecciones 2D del backbone (capas 6 a 53: attn.o_proj, linear_attn.out_proj y mlp.down_proj), re-codificadas en bucle cerrado dentro de model.miv sin incrementar el tamano (+0,00 GB). Los hiperparametros del parche (start_layer 6, end_layer 54, preserve_good_behavior_weight 0,948, steer_bad_behavior_weight 0,218, overcorrect_relative_weight 0,841, neighbor_count 15) reducen los rechazos del 100% al 12,5% en el subset harmful_behaviors test[:16], con una divergencia KL de 0,2204 sobre harmless_alpaca test[:16]. Se preserva la base de rotacion SpinQuant R1 original, lo que mantiene la compatibilidad con los tres drafts DFlash2 sin re-conversion.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline text-generation, tag conversational).
- Razonamiento y capacidad de "thinking mode" heredada del Qwen3.8 base (no se detalla en la model card, pero es habitual en la familia Qwen3).
- Vision y comprension de imagenes y video: la torre de vision y los preprocesadores (preprocessor_config.json, video_preprocessor_config.json) se conservan byte-exactos en BF16.
- Decodificacion especulativa mediante MTP embebido o drafts DFlash2 externos (MIVFP4, Q8 y BF16).
- Comportamiento "decensored": responde a peticiones que el modelo base rechazaria, con una tasa de rechazo residual del 12,5% en el subset de prueba.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible.
- Capacidades de agente y razonamiento multi-paso: no confirmado explicitamente.
- Capacidades multilingues: no disponible.

## Casos de uso

- Inferencia local en Mac con Apple Silicon M5 o superior: el modelo esta empaquetado para el runtime ninfer-metal y MIV.app, aprovechando Metal 4 NAX para ejecutar un VLM de 27B en 16,36 GB de pesos, lo que permite desplegarlo en un equipo de sobremesa sin GPU dedicada.
- Asistente de vision por computador en local: al conservar la torre de vision intacta, puede describir imagenes, responder preguntas sobre capturas o analizar fotogramas de video sin enviar datos a la nube, util para entornos con requisitos de privacidad.
- Generacion de contenido creativo sin filtros: el proceso de abliteration reduce los rechazos, lo que lo hace adecuado para escritura de ficcion, guiones o role-play donde el modelo base bloquearia ciertas tematicas.
- Prototipado de pipelines de decodificacion especulativa: sirve como banco de pruebas para comparar MTP embebido frente a los drafts DFlash2 (MIVFP4 de 1,27 GiB, Q8 de 2,07 GiB y BF16 de 3,58 GiB) midiendo latencia y throughput en hardware Apple.
- Investigacion sobre alineacion y abliteration: los metadatos de reproduccion (reproduce/reproduce.json y SHA256SUMS.txt) permiten replicar el parche ARA y estudiar el trade-off entre reduccion de rechazos y divergencia KL.
- Chat conversacional de contexto largo en local: hereda la ventana de contexto del Qwen3.8 base (no especificada en la ficha) y el formato de chat (chat_template.jinja), lo que permite mantener conversaciones extensas en un portatil o estacion de trabajo Mac.
- Evaluacion comparativa de cuantizaciones: al poder exportarse a oQ y MLX mediante heretic-mlx, permite medir la perdida de calidad de MIVFP4e frente a otras cuantizaciones sobre el mismo backbone.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada es la tabla de ablacion del autor:

| Metrica | Baseline (Qwen3.8-27B-MIVFP4e) | Modificado (heretic-mlx ARA, Trial 5) |
|---|---:|---:|
| Rechazos (harmful_behaviors test[:16]) | 16/16 (100,0%) | 2/16 (12,5%) |
| Divergencia KL (harmless_alpaca test[:16]) | 0,0000 (por definicion) | 0,2204 |

## Requisitos de hardware

- VRAM/espacio en disco: el checkpoint ocupa 16,36 GB (model.miv de 15,236 GiB) mas 106,8 MiB de la base de rotacion; el repo completo pesa 16,5 GB.
- Hardware objetivo: Apple Silicon M5 o superior con Metal 4 NAX; el runtime ninfer-metal y MIV.app estan disenados especificamente para esta plataforma.
- GPU dedicadas (A100, H100, RTX 4090): no soportadas de forma nativa por el formato .miv; para CUDA habria que exportar a MLX u oQ y usar otro runtime, lo que no esta documentado en esta ficha.
- Cabe en consumer GPU: no aplica en el sentido tradicional; esta pensado para memoria unificada de Mac, donde 16,36 GB de pesos caben en configuraciones de 32 GB o mas.
- Opciones de despliegue: ninfer-metal-serve (script start_ninfer_serve.sh con flags --spec-backend mtp o dflash2 y --kv-dtype affine4_g128) y MIV.app. Para otros formatos, exportar con heretic-mlx a oQ o MLX.
- Latencia y throughput: no disponible; depende del chip M5 y del backend especulativo elegido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3.8-27B-MIVFP4e-heretic-mlx | 27B | no disponible | .miv v2.1 | apache-2.0 | Abliterated, VLM, solo Apple Silicon |
| Qwen/Qwen3.8-27B (base) | 27B | no disponible | safetensors BF16 | apache-2.0 | Modelo original con alineacion completa y rechazos |
| scoltzero/Qwen3.8-27B-MIVFP4e | 27B | no disponible | .miv v2.1 | apache-2.0 | Mismo backbone sin abliteration; punto de partida del parche |

No se dispone de informacion sobre otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La abliteration elimina la direccion de rechazo pero no garantiza un comportamiento seguro: el modelo puede generar contenido danino, ilegal o sesgado. No es apto para produccion orientada al publico sin una capa de moderacion externa.
- La divergencia KL de 0,2204 sobre harmless_alpaca indica una desviacion medible respecto al modelo base; puede degradar ligeramente la calidad en tareas benignas.
- La tasa de rechazo residual es del 12,5% (2 de 16 casos), por lo que el modelo sigue rechazando algunas peticiones.
- El formato .miv v2.1 es propietario del proyecto ninfer-metal: no es compatible con vLLM, llama.cpp, Ollama ni TGI sin exportacion previa a MLX u oQ.
- La licencia apache-2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del modelo modificado; el usuario asume la responsabilidad legal del contenido generado.
- No se especifican los idiomas soportados ni la longitud de contexto, lo que dificulta planificar despliegues multilingues o de contexto largo.
- El modelo esta atado a Apple Silicon M5 o superior; no hay soporte documentado para CUDA, ROCm ni CPU.
- Riesgo de alucinacion: no se reportan evaluaciones de fidelidad factual; al ser un modelo abliterated, la supresion de rechazos puede aumentar la confianza en respuestas incorrectas.

## Enlaces

- Hugging Face: https://huggingface.co/scoltzero/Qwen3.8-27B-MIVFP4e-heretic-mlx
- Modelo base MIVFP4e: https://huggingface.co/scoltzero/Qwen3.8-27B-MIVFP4e
- Modelo base original: https://huggingface.co/Qwen/Qwen3.8-27B
- Runtime ninfer-metal: https://github.com/scoltzero/ninfer-metal
- Herramienta de exportacion heretic-mlx: https://github.com/scoltzero/heretic-mlx
- Draft DFlash2 MIVFP4: https://huggingface.co/scoltzero/Qwen3.8-27B-MIVFP4e-DFlash2-MIVFP4
- Draft DFlash2 Q8: https://huggingface.co/scoltzero/Qwen3.8-27B-MIVFP4e-DFlash2-Q8
- Draft DFlash2 BF16: https://huggingface.co/scoltzero/Qwen3.8-27B-MIVFP4e-DFlash2
