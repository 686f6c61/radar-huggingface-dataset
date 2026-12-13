# Xylolabs/Ling-3.2-air-MLX-6bit

## Resumen

Ling-3.2-air-MLX-6bit es una cuantizacion en 6 bits para MLX del modelo Ling-3.2-air, desarrollado originalmente por inclusionAI (equipo vinculado a Ant Group). El modelo base es un Mixture of Experts (MoE) hibrido de 124.000 millones de parametros totales con solo 5.500 millones activos por token, disenado para automatizacion de flujos de trabajo, razonamiento sobre documentos profesionales y tareas de agente.

Esta version concreta, publicada por Xylolabs, convierte los pesos originales a formato MLX con cuantizacion de 6 bits (6,62 bits por peso), reduciendo el tamano del repositorio a 102,9 GB. Elimina los pesos de vision y de decodificacion especulativa MTP del modelo original, por lo que es una variante exclusivamente de texto. Su interes practico radica en que permite ejecutar un MoE de 124B en hardware Apple Silicon con una degradacion de calidad medida muy baja (KL medio de 0,016242 frente a BF16).

La relevancia de esta ficha esta en que documenta tanto el modelo base (arquitectura, capacidades, rendimiento) como la conversion cuantizada de Xylolabs, que anade requisitos especificos de ejecucion (mlx-lm 0.32.2 o superior, `--trust-remote-code` para cargar el modulo `bailing_moe_v3_clamped.py`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hybrid-linear MoE (35 capas KDA + 7 capas Gated MLA, ratio 5:1) |
| Parametros totales | 124.414.211.552 (124B) |
| Parametros activos | 5,5B |
| Longitud de contexto | 256K (receta recomendada en SGLang) |
| Tipos de cuantizacion | 6 bits MLX (6,62 bpw); existen variantes 3, 4 y 8 bits del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX) |
| Capas transformer | 35 KDA + 7 Gated MLA, 2 capas densas |
| Expertos enrutados | 512 (8 activados) + 1 compartido |
| Cabezas de atencion | 32 |
| Hidden size | 2560 |
| Tamano de experto intermedio | 768 |
| Tamano denso intermedio | 6144 |
| Vocabulario | 157.184 tokens |
| Tamano del repo | 102,9 GB |
| Libreria | mlx (mlx-lm >= 0.32.2) |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura MoE hibrida que combina capas de atencion linear (KDA, Kernelized Differential Attention) con capas de atencion Gated MLA en proporcion 5:1: 35 capas KDA y 7 capas Gated MLA, mas 2 capas densas. El MoE cuenta con 512 expertos enrutados de los que se activan 8 por token, mas un experto compartido, lo que da lugar a 5,5B parametros activos sobre 124B totales. Esta configuracion busca reducir el coste computacional por token manteniendo la capacidad del modelo.

El modelo base comparte arquitectura multimodal nativa con Ling-3.0-flash-VL, aunque esta conversion MLX omite los pesos de vision y de MTP (Multi-Token Prediction), por lo que aqui es exclusivamente de texto. La model card del modelo base no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO; esa informacion no esta disponible. El autor de la cuantizacion anade un modulo especifico (`bailing_moe_v3_clamped.py`) para aplicar los clamps SwiGLU definidos en `config.json` sobre las capas 34 a 41, un detalle de implementacion necesario para reproducir el comportamiento del modelo original.

## Capacidades

- Generacion de texto conversacional y razonamiento multi-turno.
- Razonamiento sobre documentos profesionales: la model card reporta mejoras sustanciales en GDP.pdf (tasa all-pass del 8,4% al 16%) y en Harvey LAB-AA (87,7% de criterios superados).
- Automatizacion de flujos de trabajo: AutomationBench-AA sube del 15,7% al 61%.
- Analisis cuantitativo de datos y tareas legales (evaluaciones especializadas del modelo base).
- Tareas de terminal y agente: Terminal-Bench 4.0 pasa del 0% al 27%.
- Razonamiento de tipo briefcase/consultoria: AA-Briefcase v1.1 con Elo 1340 (mejora de 353 puntos).
- Capacidades multimodales (vision): presentes en el modelo base, pero eliminadas en esta conversion MLX.
- Decodificacion especulativa MTP: disponible en el modelo base via SGLang, omitida en esta conversion.
- Soporte de tool calling / function calling: no confirmado explicitamente en la informacion disponible.
- Idiomas: no disponible.

## Casos de uso

- Automatizacion de flujos de trabajo empresariales: el salto en AutomationBench-AA (15,7% a 61%) lo hace adecuado para orquestar tareas multi-paso con herramientas y APIs en entornos de back office.
- Analisis de documentos legales: la tasa de superacion de criterios del 87,7% en Harvey LAB-AA permite usarlo como asistente de revision contractual, con la advertencia de que la tasa all-pass cae al 0,8% tras el control de alucinaciones materiales.
- Extraccion y razonamiento sobre PDFs profesionales: la mejora en GDP.pdf sugiere utilidad para procesar informes financieros y documentos tecnicos largos, aprovechando la ventana de 256K tokens.
- Agentes de terminal y operaciones DevOps: con un 27% de exito en Terminal-Bench 4.0, puede emplearse como agente auxiliar en tareas de shell acotadas, siempre con supervision humana.
- Despliegue local en Apple Silicon: al ser una conversion MLX de 6 bits (102,9 GB), permite ejecutar un MoE de 124B en estaciones de trabajo Mac con memoria unificada amplia, sin depender de GPUs de datacenter.
- Asistencia en consultoria y sintesis de informes: el Elo de 1340 en AA-Briefcase v1.1 lo situa como candidato para generar borradores de analisis y resumenes ejecutivos.
- Prototipado rapido de aplicaciones de texto en macOS: la integracion con mlx-lm permite iterar con `mlx_lm.generate` sin infraestructura adicional.

## Benchmarks y rendimiento

Resultados del modelo base (model card de inclusionAI):

| Benchmark | Ling-3.2-air | Referencia (modelo anterior) |
|---|---|---|
| AutomationBench-AA | 61% | 15,7% |
| GDP.pdf (all-pass) | 16% | 8,4% |
| AA-Briefcase v1.1 (Elo) | 1340 | 987 |
| Terminal-Bench 4.0 | 27% | 0% |
| Artificial Analysis Intelligence Index v5.0.1 | 23 | no disponible |
| Harvey LAB-AA v1.1 (criterios) | 87,7% | no disponible |
| Harvey LAB-AA v1.1 (all-pass, tras control de alucinacion) | 0,8% | no disponible |

Fidelidad de la cuantizacion (medida por Xylolabs en H200 con backend MLX CUDA, frente a BF16):

| Cuantizacion | Tamano | KL WikiText-2 | top-1 | KL chat | top-1 | KL held-out | top-1 | KL medio | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| MLX 6-bit | 102,941 GB | 0,018666 | 95,15% | 0,012296 | 96,45% | 0,017765 | 95,75% | 0,016242 | 40/40 |
| MLX 4-bit | 72,742 GB | 0,060078 | 91,42% | 0,028995 | 94,41% | 0,034585 | 93,30% | 0,041219 | 40/40 |
| MLX 3-bit | 57,642 GB | 0,158470 | 85,41% | 0,069223 | 91,07% | 0,081186 | 88,94% | 0,102960 | 40/40 |
| MLX 8-bit | 131,001 GB | 0,014297 | 96,11% | 0,010946 | 96,73% | 0,015656 | 95,75% | 0,013633 | 40/40 |

No se han publicado resultados de benchmarks del modelo base en MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: los pesos en 6 bits ocupan 102,9 GB; se necesita memoria unificada o VRAM suficiente para pesos mas cache KV. Con contexto de 256K la cache KV crece de forma significativa y puede requerir bastante mas memoria.
- Apple Silicon: es el destino natural de esta conversion MLX; requiere un Mac con memoria unificada amplia (configuraciones de 128 GB o superiores son el minimo practico para 6 bits con contexto moderado).
- GPUs de datacenter: el modelo base se recomienda en 4x GPU de clase 141 GB (H20-3e o H200) o un nodo Blackwell de 4 GPUs para la receta de 256K en SGLang. La conversion MLX puede ejecutarse en CUDA via backend MLX CUDA (probado en H200 por el autor).
- GPU consumer: no cabe en RTX 4090 (24 GB) ni en GPUs de 48 GB en esta cuantizacion; la variante de 3 bits (57,6 GB) tampoco cabe en consumer de gama alta convencional.
- Opciones de despliegue: mlx-lm (`mlx_lm.generate --model Xylolabs/Ling-3.2-air-MLX-6bit --trust-remote-code`), SGLang para el modelo base (imagen `lmsysorg/sglang:dev-Ling-3.0-flash-VL` con decodificacion especulativa MTP y optimizaciones Hopper). vLLM, llama.cpp, Ollama y TGI no estan confirmados para esta conversion MLX.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Ling-3.2-air-MLX-6bit (esta ficha) | 124B | 5,5B | 256K | MIT | MLX safetensors 6-bit | Solo texto, sin vision ni MTP |
| Ling-3.2-air (base) | 124B | 5,5B | 256K | MIT | safetensors BF16 | Multimodal nativo, MTP, SGLang |
| Ling-3.2-air-MLX-4bit (Xylolabs) | 124B | 5,5B | 256K | MIT | MLX 4-bit, 72,7 GB | Mayor compresion, KL medio 0,041 |
| Ling-3.2-air-MLX-8bit (Xylolabs) | 124B | 5,5B | 256K | MIT | MLX 8-bit, 131 GB | Mayor fidelidad, KL medio 0,014 |

No se dispone de datos de benchmarks comparativos con modelos de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Alucinacion material: en Harvey LAB-AA la tasa all-pass cae del 8,3% al 0,8% tras el control de alucinaciones, lo que indica un riesgo relevante en tareas legales o factuales de alta exigencia.
- Capacidad de agente limitada: un 27% en Terminal-Bench 4.0 implica que falla en la mayoria de tareas de terminal sin supervision.
- Perdida de modalidades: esta conversion elimina vision y MTP; no debe usarse para tareas de imagen ni para decodificacion especulativa.
- Requisito de `--trust-remote-code`: la carga del modulo `bailing_moe_v3_clamped.py` implica ejecutar codigo del repositorio; conviene auditar antes de desplegar en produccion.
- Dependencia de version: requiere mlx-lm 0.32.2 o superior; versiones anteriores pueden no aplicar correctamente los clamps SwiGLU en las capas 34-41.
- Idiomas: no se especifican los idiomas soportados, por lo que el rendimiento multilingue es incierto.
- Sesgos: no se documentan sesgos conocidos en la informacion disponible.
- Licencia MIT: permite uso comercial, pero conviene revisar el fichero NOTICE por atribuciones del modelo base.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta, lo que reduce la validacion comunitaria.

## Enlaces

- Hugging Face (esta conversion): https://huggingface.co/Xylolabs/Ling-3.2-air-MLX-6bit
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.2-air
- Variante MLX 3-bit: https://huggingface.co/Xylolabs/Ling-3.2-air-MLX-3bit
- Variante MLX 4-bit: https://huggingface.co/Xylolabs/Ling-3.2-air-MLX-4bit
- Variante MLX 8-bit: https://huggingface.co/Xylolabs/Ling-3.2-air-MLX-8bit
- Modelo multimodal de referencia: https://huggingface.co/inclusionAI/Ling-3.0-flash-VL
- ModelScope del modelo base: https://www.modelscope.cn/models/inclusionAI/Ling-3.2-air
- Repositorio del autor de la cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
