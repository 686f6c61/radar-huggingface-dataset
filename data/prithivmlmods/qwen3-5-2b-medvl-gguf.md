# prithivMLmods/Qwen3.5-2B-MedVL-GGUF

## Resumen

Qwen3.5-2B-MedVL-GGUF es la distribucion en formato GGUF del modelo Qwen3.5-2B-MedVL, un modelo de 2.000 millones de parametros especializado en respuesta visual a preguntas (VQA) en el ambito medico. Lo desarrolla OpenMed (modelo base) y lo cuantiza y publica prithivMLmods. El modelo deriva de Qwen/Qwen3.5-2B, sobre el que se aplico un ajuste fino mediante LoRA sobre 200.000 registros sinteticos de VQA medica generados con el pipeline abierto SynthVision (empleando Qwen3.5-397B-A17B y Kimi K2.5 como generadores).

El modelo resulta relevante porque demuestra que un ajuste fino ligero (350 pasos, aproximadamente una hora en 4 GPU NVIDIA A100 de 80 GB) sobre un modelo base de 2B puede mejorar de forma sustancial las metricas de VQA medica: la exact-match pasa de 0,4972 a 0,5716 (+15,0 % relativo), con mejoras del +22,5 % en SLAKE y del +24,2 % en PathVQA. La version GGUF facilita el despliegue local en hardware modesto gracias a un abanico amplio de cuantizaciones (desde 3 bits hasta BF16) y a la integracion de Multi-Token Prediction (MTP) para decodificacion especulativa.

La licencia Apache 2.0 y el soporte en Transformers (>=5.3.0), vLLM y SGLang lo convierten en una opcion practica para prototipos y despliegues de investigacion en entornos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (modelo base Qwen3.5-2B con adaptador visual; detalles internos no disponibles) |
| Parametros totales | 1.942.653.248 (aproximadamente 1,94 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16, IQ3_M, IQ3_S, IQ4_NL, IQ4_XS, Q3_K_S, Q3_K_M, Q3_K_L, Q4_0, Q4_1, Q4_K_S, Q4_K_M, Q4_K_XL, Q5_0, Q5_1, Q5_K_S, Q5_K_M, Q5_K_XL, entre otras |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (tambien disponible el checkpoint BF16 original de 4,43 GB en Transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B y se ajusta mediante LoRA con rango 64 y alpha 64 aplicado a todas las proyecciones de atencion y MLP (q_proj, v_proj, k_proj, o_proj, gate_proj, up_proj, down_proj). El entrenamiento se realizo durante 350 pasos, aproximadamente una hora en 4 GPU NVIDIA A100 de 80 GB, sobre 200.000 registros de VQA medica sintetica generados por el pipeline SynthVision con Qwen3.5-397B-A17B y Kimi K2.5 como modelos generadores. No se especifica el numero total de tokens de entrenamiento ni si hubo fases de RLHF o DPO.

La innovacion tecnica destacable de esta distribucion GGUF es la integracion de Multi-Token Prediction (MTP) para decodificacion especulativa. A diferencia de la decodificacion especulativa clasica, que requiere un modelo borrador separado, los ficheros MTP GGUF incorporan cabeceras de salida adicionales dentro de la arquitectura principal que predicen varios tokens futuros en un solo paso hacia delante, acelerando la inferencia local. El proceso de cuantizacion emplea calibracion con matrices de importancia (imatrix) para preservar la calidad en las cuantizaciones de baja precision.

## Capacidades

- Respuesta visual a preguntas (VQA) en el dominio medico: interpretacion de imagenes clinicas y generacion de respuestas textuales.
- Generacion de texto conversacional en ingles.
- Razonamiento multimodal orientado a tareas de diagnostico asistido y descripcion de hallazgos.
- Decodificacion especulativa integrada mediante MTP para acelerar la generacion.
- Compatibilidad con pipelines de Transformers, vLLM y SGLang.
- Soporte de cuantizacion de 3 a 16 bits para despliegue en distintos niveles de hardware.
- No se documentan capacidades de tool calling, agentes multi-paso, audio ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Asistencia en radiologia de investigacion: el modelo responde preguntas sobre imagenes medicas (por ejemplo, modalidad, localizacion de hallazgos o comparacion con casos previos) en entornos de prototipado, aprovechando su ajuste especifico sobre VQA-RAD, SLAKE y PathVQA.
- Analisis de laminas histopatologicas: con las mejoras documentadas en PathVQA (+24,2 %), es adecuado para experimentos de clasificacion y descripcion de tejidos en investigacion preclinica.
- Educacion medica interactiva: sirve como motor de un tutor que responde preguntas sobre imagenes de casos clinicos, con la ventaja de ejecutarse localmente en una GPU de consumo gracias a las cuantizaciones de 1-2 GB.
- Etiquetado asistido de datasets medicos: puede preanotar pares imagen-pregunta-respuesta para revision humana en pipelines de curación de datos, reduciendo el coste de anotacion manual.
- Despliegue en entornos con recursos limitados: las variantes IQ4_XS (1,24 GB) o Q4_K_M (1,32 GB) permiten ejecutar el modelo en portatiles con 8 GB de RAM o GPU consumer, util para pruebas de concepto sin infraestructura en la nube.
- Aceleracion de inferencia en produccion: la integracion de MTP permite reducir la latencia en servicios de VQA con vLLM o llama.cpp sin necesidad de mantener un modelo borrador adicional.
- Investigacion reproducible sobre VQA medica: al publicarse bajo Apache 2.0 y con el pipeline SynthVision documentado, facilita la comparacion de metodologias de ajuste fino y cuantizacion en este dominio.

## Benchmarks y rendimiento

| Benchmark | Qwen3.5-2B base | Qwen3.5-2B-MedVL | Mejora relativa |
|---|---|---|---|
| Exact-match global | 0,4972 | 0,5716 | +15,0 % |
| SLAKE | No disponible | 0,6880 | +22,5 % |
| PathVQA | No disponible | 0,4748 | +24,2 % |
| VQA-RAD | No disponible | 0,5521 | +0,8 % |

Los datos corresponden al modelo base Qwen3.5-2B-MedVL en BF16; no se han publicado resultados especificos para las cuantizaciones GGUF en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 1,1 GB (IQ3_S) y 3,9 GB (BF16) solo para los pesos; anadir aproximadamente 1-2 GB para el contexto y el procesador visual segun la longitud de secuencia.
- GPU recomendadas: NVIDIA A100 80GB o H100 para el entrenamiento (4 GPU en el ajuste fino documentado); para inferencia, cualquier GPU con 4 GB o mas de VRAM es suficiente en cuantizaciones de 3-4 bits.
- Cabe en GPU consumer: si, en tarjetas como RTX 3060 12GB, RTX 4060 Ti 16GB, RTX 4070 o superiores; tambien en Apple Silicon con 8 GB de memoria unificada usando cuantizaciones IQ4_XS o Q3_K.
- Opciones de despliegue: llama.cpp (llama-cli), Ollama, vLLM, SGLang y Transformers (>=5.3.0, sin flash-linear-attention en Python 3.10).
- Latencia y throughput estimados: no disponibles; la decodificacion especulativa via MTP deberia reducir la latencia frente a la generacion autoregresiva estandar, pero no se aportan cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | VQA medica | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-2B-MedVL (BF16) | 1,94B | No disponible | Exact-match 0,5716 | Apache 2.0 | Transformers, vLLM, SGLang |
| Qwen3.5-2B (base) | 1,94B | No disponible | Exact-match 0,4972 | Apache 2.0 | Hugging Face |
| Qwen3.5-2B-MedVL-GGUF (esta ficha) | 1,94B | No disponible | No disponible en GGUF | Apache 2.0 | llama.cpp, Ollama, vLLM |

No se dispone de datos sobre otros modelos comparables de VQA medica de tamano similar (por ejemplo, variantes de LLaVA-Med o Med-Flamingo) en la informacion proporcionada, por lo que la comparativa se limita a las versiones del propio modelo.

## Limitaciones y advertencias

- Entrenado exclusivamente en ingles: no hay soporte documentado para castellano ni otros idiomas.
- Dataset de entrenamiento completamente sintetico (200.000 registros de SynthVision): puede no reflejar la distribucion real de imagenes clinicas y presentar sesgos de los modelos generadores (Qwen3.5-397B-A17B y Kimi K2.5).
- Riesgo de alucinacion en respuestas medicas: no debe usarse como herramienta de diagnostico clinico sin validacion por profesionales sanitarios.
- La mejora en VQA-RAD es marginal (+0,8 %), lo que sugiere que el ajuste fino no generaliza igual de bien a todos los dominios de VQA medica.
- No es un modelo de proposito general: sus capacidades fuera del dominio VQA medico no estan evaluadas.
- La licencia Apache 2.0 permite uso comercial, pero la responsabilidad sobre el uso clinico o sanitario recae en el integrador.
- No se documentan longitud de contexto, datos de sesgo ni evaluaciones de seguridad en la informacion disponible.
- Las cuantizaciones de 3 bits (IQ3_S, Q3_K_S) pueden degradar la calidad de las respuestas; se recomienda IQ4_XS o Q4_K_M para producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/prithivMLmods/Qwen3.5-2B-MedVL-GGUF
- Modelo base (BF16): https://huggingface.co/OpenMed/Qwen3.5-2B-MedVL
- Modelo original Qwen3.5-2B: https://huggingface.co/Qwen/Qwen3.5-2B
- Ficheros GGUF individuales: disponibles en la pestana "Files and versions" del repositorio de Hugging Face.
