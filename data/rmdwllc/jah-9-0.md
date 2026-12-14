# RMDWLLC/Jah-9.0

## Resumen

Jah 9.0 es un modelo de lenguaje de pesos abiertos desarrollado por RMDW LLC (Richard Echols), orientado a ciberseguridad defensiva, ingeniería de software y flujos agénticos multi-turno. Emplea una arquitectura de mezcla de expertos (MoE) dispersa con 26.400 millones de parámetros totales y 3.400 millones de parámetros activos por token, sobre una ventana de contexto de 128.000 tokens. Su propuesta central es el despliegue local privado con retención de datos nula en una única estación de trabajo o GPU.

El modelo se distribuye como pesos maestros en BF16 (50 GB) para servicio en precisión completa, ajuste fino y cuantización personalizada, con variantes oficiales para Apple Silicon (MLX 8-bit y 4-bit) y para GPU Blackwell de 24 GB o más (NVFP4 y MXFP8). El repositorio de Hugging Face figura como espejo archivado: según la model card, las nuevas versiones y publicaciones mensuales se distribuyen desde el portal propio del autor.

Su relevancia actual reside en la combinación de un perfil competente en tareas de remediación de vulnerabilidades, triaje de seguridad, forense de SIEM sobre SQL y parcheo de seguridad full-stack, con un tamaño activo reducido que permite inferencia en hardware de gama alta de consumo y estaciones Mac. La evaluación publicada se realizó sobre conjuntos de prueba retenidos y sin solapamiento con el entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE) dispersa |
| Parametros totales | 26.400 millones (26,4B) |
| Parametros activos | 3.400 millones por token (3,4B) |
| Longitud de contexto | 128.000 tokens (128K) |
| Tipos de cuantizacion | BF16 (maestro), MLX 8-bit, MLX 4-bit, NVFP4, MXFP8 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16); variantes MLX y NVFP4/MXFP8 en repositorios separados |

## Arquitectura y entrenamiento

Jah 9.0 es un transformer de mezcla de expertos con enrutamiento disperso: de los 26.400 millones de parámetros totales, solo 3.400 millones se activan por token, lo que reduce el coste computacional por paso de decodificación manteniendo una capacidad de representación propia de un modelo mucho mayor. La ventana de contexto alcanza los 128.000 tokens, adecuada para análisis de código extenso, registros de seguridad y conversaciones agénticas prolongadas. La model card menciona además un mecanismo de decodificación especulativa denominado DFlash MTP, integrado en la variante MLX y utilizado en las mediciones de rendimiento publicadas.

No se detalla en la información disponible el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron etapas de RLHF o DPO. La model card cita una evaluación de "silencio" (Business and Coding Silence-8) que mide ausencia de fuga de prompt y de guiones largos y medios en la salida, lo que sugiere un ajuste orientado a estilo de escritura limpio, aunque no se especifica la metodología de alineación empleada. El modelo se etiqueta con las capacidades de ciberseguridad, coding, agentic, tool-use y moe, y se distribuye con pesos en safetensors compatibles con vLLM y SGLang.

## Capacidades

- Generación de texto conversacional y redacción empresarial y técnica limpia, con control de estilo (sin guiones largos ni medios, sin fuga de prompt según la evaluación publicada).
- Razonamiento sobre código y parcheo de seguridad full-stack, incluyendo seguridad web en Node.
- Remediación de vulnerabilidades de extremo a extremo: análisis, diagnóstico y parche de código verificado.
- Corrección de seguridad de memoria en C (referencias a C-ASan en la evaluación).
- Triaje de vulnerabilidades y forense de SIEM mediante consultas SQL.
- Endurecimiento de IAM y redes en entornos cloud.
- Llamada a herramientas y function calling estructurado, con soporte de flujos `/v1/chat/completions` y `/v1/messages` con streaming.
- Razonamiento agéntico multi-turno y flujos multi-paso, con integración de servidores MCP (2 de 5 superados en la evaluación publicada).
- Capacidades multilingües limitadas al inglés.
- No se documentan capacidades de visión ni de audio.

## Casos de uso

- Triaje y remediación de vulnerabilidades en pipelines de seguridad: el modelo analiza hallazgos de escáneres, propone parches de código verificados y justifica el cambio, aprovechando su entrenamiento específico en remediación defensiva y su contexto de 128K para manejar repositorios y trazas completas.
- Revisión de seguridad de código en integración continua: dado su soporte de tool calling y compatibilidad con API de chat, puede insertarse como paso de revisión automática en CI/CD que consulte el repositorio, aplique parches y valide la compilación.
- Forense de SIEM sobre SQL: traducción de preguntas de investigación de incidentes a consultas SQL sobre almacenes de registros, con razonamiento multi-paso para correlacionar eventos; la evaluación publicada reporta 10/10 en esta categoría.
- Endurecimiento de infraestructura cloud: generación de políticas de IAM de mínimo privilegio, reglas de red y configuraciones de seguridad a partir de descripciones de arquitectura, con explicación de los riesgos mitigados.
- Corrección de errores de memoria en C: identificación de desbordamientos, uso tras liberación y fugas, con parches que pasan las comprobaciones de AddressSanitizer, adecuado para bases de código de sistemas embebidos o utilidades nativas.
- Asistente de desarrollo local con retención cero: despliegue en una estación de trabajo o Mac Studio para equipos que no pueden enviar código o datos de incidentes a servicios en la nube, gracias a las variantes MLX y NVFP4 y a la licencia Apache 2.0.
- Automatización agéntica de operaciones de seguridad: orquestación de herramientas (escáneres, gestores de tickets, APIs internas) mediante function calling en flujos de varios pasos, con la cautela de que la integración MCP obtuvo un resultado parcial en la evaluación publicada.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre conjuntos de prueba retenidos y sin solapamiento con el entrenamiento:

| Benchmark | Puntuacion | Precision | Desglose |
|---|---|---|---|
| Cyber-40 (remediacion de seguridad) | 37 / 40 | 92,5% | Analisis de vulnerabilidades y parches verificados |
| Hard Adversarial Security-38 | 32 / 38 | 84,2% | 14/16 AppSec, 10/12 C-ASan, 8/10 Cloud Security |
| Enterprise Multi-Turn Tool-Use-30 | 27 / 30 | 90,0% | 10/10 SQL SIEM, 15/15 Node full-stack, 2/5 MCP |
| Business and Coding Silence-8 | 8 / 8 | 100,0% | Sin fuga de prompt ni guiones largos/medios |
| Faith and Grounding-24 | 16 / 24 | 66,7% | Precision factual anclada a fuentes |

Rendimiento medido en vivo sobre Mac Studio (M5 Ultra, 512 GiB de memoria unificada) con la variante MLX de 8 bits y el borrador especulativo DFlash MTP:

| Metrica | Valor |
|---|---|
| Generacion mono usuario | 86,8 tok/s (512 tokens en 5,90 s) |
| Throughput con 4 usuarios concurrentes | 91,3 tok/s agregados (37,3 a 45,8 tok/s por usuario) |
| Huella de memoria | 27,6 GiB RSS (5,4% de 512 GiB) |

No se han publicado resultados de benchmarks comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- Pesos maestros BF16: 50 GB, requieren múltiples GPU o una GPU con al menos 50 GB de VRAM efectiva para servicio en precisión completa; también sirven para ajuste fino y cuantización.
- Variante NVFP4 + MXFP8: 19,53 GB, pensada para una única GPU Blackwell de 24 GB o más (por ejemplo, RTX 5090 o GPU de centro de datos Blackwell).
- Variante MLX 8-bit: 26 GB, orientada a Apple Silicon con memoria unificada amplia (Mac Studio, MacBook Pro de gama alta).
- Variante MLX 4-bit: 14 GB, viable en Mac con 16-24 GB de memoria unificada.
- Borrador DFlash MTP: 397 MB adicionales para decodificación especulativa en la variante MLX.
- Despliegue en GPU: vLLM o SGLang, con el comando `vllm serve RMDWLLC/Jah-9.0 --dtype bfloat16 --served-model-name jah-9.0`.
- Despliegue en Apple Silicon: variante MLX del repositorio correspondiente.
- Cabe en GPU de consumo solo a través de la variante NVFP4 en Blackwell de 24 GB o más; en GPU consumer de generaciones anteriores no se documenta soporte de cuantización.
- Latencia y throughput: 86,8 tok/s en mono usuario y 91,3 tok/s agregados con 4 usuarios en Mac Studio M5 Ultra con MLX 8-bit; no se publican cifras para GPU.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de resultados de benchmarks frente a modelos comparables de la misma categoría (MoE de aproximadamente 26B totales y 3-4B activos, o especializados en ciberseguridad). La model card no incluye comparaciones con alternativas. Los datos de la tabla siguiente recogen únicamente las características del propio modelo, sin contrapartida verificable:

| Modelo | Parametros totales / activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Jah 9.0 | 26,4B / 3,4B | 128K | Apache 2.0 | Pesos en Hugging Face (espejo archivado) y portal del autor |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo solo declara soporte de inglés; el rendimiento en castellano u otros idiomas no está evaluado y probablemente sea deficiente.
- La precisión factual anclada a fuentes es la métrica más baja publicada (66,7%, 16/24), lo que indica un riesgo apreciable de alucinación en tareas de recuperación y atribución de fuentes.
- La integración con servidores MCP obtuvo solo 2 de 5 en la evaluación de tool-use, por lo que los flujos agénticos basados en MCP deben validarse antes de usarse en producción.
- Los benchmarks publicados son propios del autor y no han sido replicados de forma independiente; conviene tratarlos como indicativos.
- El repositorio de Hugging Face se presenta como espejo archivado: las actualizaciones y nuevas versiones se distribuyen desde el portal del autor, lo que puede afectar a la reproducibilidad y a la trazabilidad de versiones.
- El alcance del recuento de parámetros figura como no verificado en la información de Hugging Face; el tamaño del repositorio (409,6 GB) no debe usarse para inferir el tamaño del modelo ni los requisitos de VRAM.
- Aunque la licencia es Apache 2.0 y permite uso comercial, el acceso a las nuevas publicaciones se describe con una suscripción anual de 200 dólares en el portal del autor; conviene revisar los términos exactos de distribución.
- No se documentan sesgos conocidos ni evaluaciones de seguridad de contenido; un modelo especializado en ciberseguridad requiere controles de uso para evitar aplicaciones ofensivas.
- No se detallan los datos de entrenamiento, lo que limita la evaluación de riesgos de contaminación y de sesgo de dominio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RMDWLLC/Jah-9.0
- Variante MLX: https://huggingface.co/RMDWLLC/Jah-9.0-MLX
- Variante NVFP4: https://huggingface.co/RMDWLLC/Jah-9.0-NVFP4
- Portal del autor (RMDW Model Vault): https://rmdw.ai
