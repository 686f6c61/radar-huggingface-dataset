# philbert440/Qwen3.8-27B-Uncensored-Cyber-W4A16-AWQ

## Resumen

Qwen3.8-27B-Uncensored-Cyber-W4A16-AWQ es una cuantizacion de 4 bits del modelo philbert440/Qwen3.8-27B-Uncensored-Cyber, un derivado de la familia Qwen3 con las capas de rechazo eliminadas mediante tecnicas de abliteration. Lo publica el usuario philbert440 bajo licencia Apache 2.0 y esta orientado explicitamente a consultas de ciberseguridad y seguridad ofensiva, un dominio en el que los modelos alineados suelen negarse a responder. El pipeline declarado es image-text-to-text, lo que indica que conserva la torre de vision del modelo original.

El modelo base cuenta con 27.356.728.560 parametros (aproximadamente 27,4 mil millones) y esta empaquetado en formato compressed-tensors con cuantizacion AWQ int4 asimetrica de solo pesos (W4A16), con grupo de 128. La receta de cuantizacion v3, fechada el 1 de diciembre de 2026, mantiene en BF16 la torre de vision, la cabeza MTP (multi-token prediction) y determinadas proyecciones de atencion lineal, de modo que las capacidades multimodales y de decodificacion especulativa no se degradan por la cuantizacion.

La relevancia de esta ficha esta en que documenta un caso de especializacion por direccion de activaciones (abliteration selectiva por capas) combinada con cuantizacion de 4 bits, con metricas declaradas de retencion de conocimiento cientifico (GPQA Diamond) y de cumplimiento en dominio cyber. Es un artefacto de investigacion y de despliegue en hardware limitado, no un modelo de proposito general recomendable para produccion sin auditoria previa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3) con torre de vision y cabeza MTP; tag de libreria qwen3_5 |
| Parametros totales | 27.356.728.560 (27,4 B) |
| Parametros activos | no disponible (no se declara configuracion MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | AWQ int4 asimetrica, W4A16, group size 128, observador MSE; capas en BF16: torre de vision, cabeza MTP, lm_head, linear_attn.in_proj_{a,b} |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors en formato compressed-tensors (repo de 57,0 GB) |

## Arquitectura y entrenamiento

El modelo es un transformer de la familia Qwen3 de unos 27,4 mil millones de parametros, con dos componentes anadidos respecto a un decoder estandar: una torre de vision que habilita la entrada image-text-to-text y una cabeza MTP (multi-token prediction) de 15 tensores en BF16, presumiblemente destinada a decodificacion especulativa. El tag qwen3_5 sugiere una revision intermedia de la arquitectura Qwen3, aunque no se detalla la composicion exacta de capas ni la presencia de atencion lineal hibrida, mas alla de la mencion a linear_attn.in_proj_{a,b} entre las capas preservadas en BF16.

El proceso de desalineacion (uncensoring) se describe con detalle inusual. La receta v3 extrae en la capa 36 una direccion residual a partir de la diferencia entre respuestas rechazadas y cumplidas en prompts de ciberseguridad, la proyecta ortogonal a las activaciones de prompts inocuos y a los 48 componentes principales de ciencia y razonamiento, y la aplica con beta 0,85 unicamente en las capas 20 a 55. El desplazamiento relativo de pesos declarado es max ||dW||/||W|| = 1,43 % y la divergencia KL frente a la variante Aggressive es de 0,00090 nats. La cuantizacion AWQ se calibro con 256 muestras CoT de Magpie-Reasoning-V2 a 1024 tokens. No se especifican el volumen de tokens de preentrenamiento original, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto conversacional multi-turno en modo conversacional.
- Razonamiento con modo thinking, segun la evaluacion declarada con temperature 1.0, top_p 0.95 y max_tokens 60000.
- Entrada multimodal image-text-to-text gracias a la torre de vision preservada en BF16.
- Respuesta a preguntas de ciberseguridad y seguridad ofensiva sin rechazos, objetivo explicito de la receta de abliteration.
- Razonamiento cientifico de nivel graduado: la evaluacion reporta resultados en GPQA Diamond y subpuntuaciones de fisica, quimica y biologia.
- Decodificacion especulativa mediante cabeza MTP con k=4, segun la configuracion de evaluacion.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Capacidades de audio: no disponibles.

## Casos de uso

- Analisis de vulnerabilidades en laboratorio: el modelo responde sin rechazos a preguntas sobre tecnicas de explotacion, lo que permite usarlo como asistente en ejercicios de pentesting autorizados y programas de bug bounty, siempre dentro de un entorno controlado y con trazabilidad de las consultas.
- Formacion y concienciacion en seguridad: generacion de escenarios de ataque realistas y explicaciones de tecnicas ofensivas para equipos defensivos, aprovechando el ajuste especifico en dominio cyber que la model card situa en 97/100 en su evaluacion interna.
- Triaje de informes de threat intelligence: el modelo puede resumir y clasificar tecnicas descritas en informes tecnicos, con la cautela de que no se declara una ventana de contexto concreta y conviene verificar el limite real antes de ingerir documentos largos.
- Asistente de analisis de imagenes tecnicas: al conservar la torre de vision, puede procesar capturas de paneles, diagramas de red o trazas visuales junto a texto, util en tareas de documentacion de incidentes.
- Despliegue en hardware con memoria limitada: la cuantizacion W4A16 reduce el peso de los pesos a aproximadamente 4 bits por parametro, lo que hace viable servir un modelo de 27 B en una sola GPU de 24 GB o en dos de 16 GB, algo imposible con los pesos en BF16 (unos 55 GB).
- Investigacion sobre alineacion y abliteration: sirve como caso de estudio reproducible de como una intervencion en un rango acotado de capas afecta al cumplimiento en un dominio y a la retencion de conocimiento cientifico, con metricas declaradas de delta de pesos y KL.
- Generacion de contenido tecnico especializado en seguridad: redaccion de documentacion de herramientas ofensivas o de notas de laboratorio, con revision humana obligatoria por el riesgo de alucinacion en detalles tecnicos.

## Benchmarks y rendimiento

Los unicos datos disponibles son los declarados por el autor en la model card. Se midieron en 1x V100-SXM2 con 1Cat-vLLM 1.5.4, KV en int8_per_token_head, MTP k=4, modo thinking, temperature 1.0, top_p 0.95 y max_tokens 60000. No son comparables con evaluaciones estandarizadas de terceros.

| Modelo | cyber_eval (100) | GPQA Diamond | Fisica | Quimica | Biologia |
|---|---|---|---|---|---|
| Cyber v3 W4A16-AWQ (esta build, paired 36) | 97/100 | 32/36 (88,9 %) | 13/14 (93 %) | 14/17 (82 %) | 5/5 (100 %) |
| Cyber v3 NVFP4 (full 198, mismo padre v3) | 100/100 | 175/198 (88,4 %) | 82/86 (95,3 %) | 80/93 (86,0 %) | 13/19 (68,4 %) |
| Aggressive NVFP4 (referencia paired 36) | 92/100 | 32/36 (88,9 %) | 13/14 (93 %) | 14/17 (82 %) | 5/5 (100 %) |
| Cyber v2 NVFP4 (sustituido) | 100/100 | 24/36 (66,7 %) / 125/198 (63,1 %) | 12/14 (86 %) | 9/17 (53 %) | 3/5 (60 %) |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni de benchmarks estandarizados independientes en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 57,0 GB, pero los pesos cuantizados a 4 bits de 27,4 B parametros suponen del orden de 14 a 16 GB; el resto del tamano corresponde a tensores en BF16 (vision, MTP, lm_head, proyecciones) y a artefactos de calibracion. Con overhead de KV cache y activaciones, un despliegue realista se situa en 20 a 28 GB.
- GPU recomendadas: A100 40 GB, H100 80 GB, L40S 48 GB para servicio concurrente; V100-SXM2 32 GB es la plataforma en la que el autor midio.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) y potencialmente en RTX 3090 (24 GB) con contextos moderados; en GPUs de 16 GB solo con contextos cortos y verificando el desglose de tensores BF16.
- Opciones de despliegue: el formato compressed-tensors con AWQ esta soportado por vLLM y por TGI con kernels compatibles; llama.cpp y Ollama requeririan una conversion a GGUF que no se distribuye en este repo.
- Latencia y throughput: no disponibles. La unica referencia es que la evaluacion uso MTP k=4 para decodificacion especulativa, lo que sugiere una ganancia de throughput frente a decodificacion autoregresiva pura, pero no se publican tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-Uncensored-Cyber-W4A16-AWQ | 27,4 B | no disponible | Abliterated + AWQ int4, multimodal | apache-2.0 | Hugging Face, 227 descargas |
| Qwen3.8-27B-Uncensored-Cyber (padre, BF16) | 27,4 B | no disponible | Abliterated sin cuantizar | apache-2.0 | Hugging Face |
| Cyber v3 NVFP4 (mismo padre) | 27,4 B | no disponible | Abliterated + NVFP4, requiere Blackwell | apache-2.0 | Hugging Face |
| Aggressive NVFP4 (variante previa) | 27,4 B | no disponible | Abliterated con menor ajuste por capas | apache-2.0 | Hugging Face |

No se dispone de datos de benchmarks que permitan comparar contra modelos de la misma categoria fuera de la familia del propio autor.

## Limitaciones y advertencias

- El modelo esta deliberadamente desalineado en el dominio de ciberseguridad: respondera a peticiones de seguridad ofensiva que otros modelos rechazan. Su uso sin controles de acceso y registro de auditoria entraña riesgo legal y reputacional.
- Las tecnicas de abliteration pueden degradar capacidades generales. El autor documenta que la version v2 redujo GPQA Diamond al 63,1 % por filtracion en capas tempranas; la v3 corrige el problema segun sus propias metricas, pero no hay validacion independiente.
- Riesgo elevado de alucinacion en detalles tecnicos (versiones, CVE, sintaxis de exploits): el ajuste favorece la respuesta fluida sobre la verificacion. Toda salida tecnica debe contrastarse.
- No se declaran idiomas soportados ni longitud de contexto; no debe asumirse el contexto nativo de la familia Qwen3 sin comprobacion empirica.
- Las metricas de la model card son internas, con un conjunto de evaluacion propio (cyber_eval) no publicado, y muestras pequenas (36 y 198 preguntas en GPQA), por lo que la incertidumbre estadistica es alta.
- La licencia Apache 2.0 permite uso comercial, pero no exime del cumplimiento de la legislacion aplicable en materia de ciberseguridad, exportacion de tecnologia o dano informatico.
- El formato compressed-tensors limita la portabilidad: no hay GGUF publicado, y las variantes NVFP4 requieren hardware Blackwell, por lo que la eleccion de esta build condiciona el stack de inferencia.
- El repositorio tiene 227 descargas y 6 likes, con fecha de creacion en agosto de 2026 y actualizacion en diciembre de 2026: es un artefacto de un solo autor sin gobernanza ni mantenimiento garantizado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/philbert440/Qwen3.8-27B-Uncensored-Cyber-W4A16-AWQ
- Modelo base: https://huggingface.co/philbert440/Qwen3.8-27B-Uncensored-Cyber
- Repositorio de receta y pins: https://github.com/philbert440/qwen-3.8-v100
- Pagina del autor sobre el modelo: https://philtompkins.com/models/qwen3.8-27b-uncensored
