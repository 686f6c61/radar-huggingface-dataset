# ukisai/Swift-Qwen4-35B-A3B-GSQ-RCO-GGUF

## Resumen

Swift Qwen4-35B-A3B-GSQ-RCO-GGUF es una cuantizacion GGUF de precision mixta del modelo Swift Qwen4-35B-A3B, un derivado de Qwen4-35B-A3B desarrollado por UkisAI. Se trata de un modelo MoE (mixture of experts) de aproximadamente 56.400 millones de parametros totales y unos 3.000 millones de parametros activos por token, orientado a razonamiento eficiente en tokens, generacion de codigo, matematicas y tareas agenticas.

El modelo base incorpora tecnicas de post-entrenamiento para reducir el "sobrepensamiento" (overthinking) sin penalizar directamente la longitud de la respuesta: segun la model card, reduce un 54,2% los tokens de pensamiento en mediana (48,2% en media) en Terminal-Bench 2.1 respecto al modelo base, mientras mejora en benchmarks de codigo, matematicas, seguimiento de instrucciones y agentes. Esta version GGUF aplica las asignaciones por tensor del release GSQ-RCO de ISTA-DASLab, pensadas para despliegue local con llama.cpp.

La relevancia actual radica en que ofrece un modelo MoE de gran tamano con cuantizacion mixta, compatible con llama.cpp y endpoints, bajo licencia Apache 2.0, con mas de 420.000 descargas y 380 likes en el Hub, lo que indica una adopcion considerable para inferencia local y despliegue en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion hibrida (hybrid-attention MoE), segun la model card |
| Parametros totales | 56.376.690.560 (metadatos del Hub) |
| Parametros activos | Aproximadamente 3.000 millones (denominacion "A3B"); dato exacto no disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF de precision mixta (GSQ-RCO, asignaciones por tensor); niveles concretos no disponibles |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (libreria gguf, compatible con llama.cpp) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE con atencion hibrida. Swift Qwen4-35B-A3B se obtiene mediante post-entrenamiento que combina destilacion on-policy contextual (arXiv:2608.07935) con "adaptive entropy-sparing" (arXiv:2611.11901) para razonamiento eficiente. La innovacion clave es identificar tokens de alta entropia vinculados a sobrepensamiento patologico y penalizarlos sin recompensar directamente respuestas mas cortas.

Adicionalmente, la model card describe una destilacion on-policy con modulos desacoplados (module-decoupled) adaptada a la arquitectura MoE de atencion hibrida de Qwen4: en los bloques MoE/MLP enrutados se fuerza una reduccion agresiva de tokens y ganancias en matematicas y codigo, mientras que las capas de atencion se anclan con la KL del modelo base para preservar y mejorar la precision agentica de largo horizonte. No se especifica el numero de tokens de entrenamiento ni la composicion del dataset.

La cuantizacion GSQ-RCO GGUF reutiliza las asignaciones por tensor y los tensores GSQ-RCO sin modificar del release de ISTA-DASLab (Qwen4-35B-A3B-GSQ-RCO-GGUF), lo que permite precision mixta por tensor en formato GGUF para llama.cpp.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento eficiente en tokens (etiquetas think), orientado a reducir sobrepensamiento.
- Generacion de codigo y resolucion de problemas de programacion (mejoras reportadas en LiveCodeBench y DeepSWE v1.1).
- Matematicas y razonamiento cuantitativo (mejoras reportadas en AIME 2026).
- Soporte de tareas agenticas y de terminal (Terminal-Bench 2.1), con razonamiento multi-paso de largo horizonte.
- Capacidad multimodal de entrada imagen-texto a texto (pipeline tag image-text-to-text).
- Soporte de conversacion multi-turno (tag conversational).
- Compatibilidad con endpoints (tag endpoints_compatible).
- Multilingue: no se detallan idiomas soportados en la informacion disponible.

## Casos de uso

- Agentes de terminal y automatizacion de sistemas: el modelo esta entrenado y evaluado en Terminal-Bench 2.1, por lo que puede ejecutar tareas de linea de comandos y flujos multi-paso con menos tokens de razonamiento, reduciendo coste y latencia en pipelines agenticos.
- Generacion de codigo en produccion: con mejoras reportadas en LiveCodeBench y DeepSWE v1.1, es adecuado para asistencia de programacion, revision de codigo y generacion de parches dentro de pipelines de CI/CD.
- Resolucion de problemas matematicos: las ganancias en AIME 2026 lo hacen util para tutoria matematica automatizada y verificacion de calculos.
- Despliegue local con llama.cpp: al estar en formato GGUF de precision mixta, permite ejecutar un MoE de ~56.000 millones de parametros totales en hardware con VRAM limitada gracias a sus ~3.000 millones de parametros activos.
- Asistentes conversacionales multi-turno: el tag conversational y la compatibilidad con endpoints permiten integrarlo en servicios de atencion al cliente o asistentes internos.
- Procesamiento de imagenes con texto: el pipeline image-text-to-text habilita tareas de descripcion de imagenes, extraccion de informacion de capturas o documentos escaneados.
- Razonamiento eficiente en coste: la reduccion de ~54% en tokens de pensamiento (mediana) lo hace adecuado para entornos donde el coste por token o la latencia son criticos.

## Benchmarks y rendimiento

Resultados reportados en la model card comparando Swift Qwen4-35B-A3B con Qwen4-35B-A3B (medias sobre cinco semillas, protocolos de evaluacion compartidos):

| Benchmark | Cambio respecto al base |
|---|---|
| Terminal-Bench 2.1 | +7,0 pp (y 54,2% menos tokens de pensamiento en mediana; 48,2% menos en media) |
| LiveCodeBench | +7,1 pp |
| AIME 2026 | +1,3 pp |
| DeepSWE v1.1 | +1,2 pp |

Los valores absolutos por benchmark no estan disponibles en la informacion proporcionada. Los resultados corresponden al modelo base Swift Qwen4-35B-A3B; la model card no publica benchmarks especificos de esta cuantizacion GGUF.

## Requisitos de hardware

- VRAM estimada: no disponible de forma exacta. El repo completo ocupa 123,6 GB, lo que sugiere multiples niveles de cuantizacion; con ~56.400 millones de parametros totales, una cuantizacion de 4 bits rondaria los 28-30 GB y una de 8 bits unos 56 GB (estimaciones orientativas, no confirmadas en la informacion).
- GPU recomendadas: no especificadas. Por tamano, cabria esperar despliegue en A100/H100 de 80 GB para cuantizaciones altas y en GPUs consumer de 24-32 GB (RTX 4090, RTX 5090) para cuantizaciones bajas, gracias a los ~3.000 millones de parametros activos del MoE.
- Compatibilidad con GPU consumer: probable en cuantizaciones de 4 bits o inferiores, aunque no confirmada.
- Opciones de despliegue: llama.cpp (formato nativo GGUF); otros motores compatibles con GGUF no confirmados.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Swift Qwen4-35B-A3B-GSQ-RCO-GGUF | ~56,4B totales / ~3B activos | No disponible | Apache 2.0 | Cuantizacion GGUF de precision mixta; razonamiento eficiente en tokens |
| Qwen4-35B-A3B (base) | ~56,4B totales / ~3B activos (segun denominacion) | No disponible | No disponible | Modelo original de Qwen; Swift reporta mejoras de hasta +7,1 pp con menos tokens |
| ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF | ~56,4B totales | No disponible | No disponible | Release GSQ-RCO original cuyas asignaciones por tensor reutiliza esta version |

No se dispone de datos de contexto ni de benchmarks absolutos de los modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la informacion disponible.
- Riesgo de alucinacion: no se cuantifica; como modelo de razonamiento generativo, es aplicable el riesgo habitual, aunque la reduccion de tokens de pensamiento podria afectar a tareas que requieren cadenas de razonamiento largas.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no estan disponibles, lo que impide evaluar su idoneidad para tareas multilingues o de contexto muy largo.
- Licencia: Apache 2.0 permite uso comercial, pero conviene revisar el archivo LICENSE-APACHE-2.0 del repo y las condiciones del modelo base Qwen4-35B-A3B.
- Cuantizacion: los benchmarks publicados corresponden al modelo base Swift Qwen4-35B-A3B, no a esta cuantizacion GGUF; la precision mixta puede degradar el rendimiento respecto al modelo en safetensors.
- Dependencia de terceros: la cuantizacion reutiliza tensores de ISTA-DASLab; la trazabilidad de la licencia de esos tensores debe verificarse antes de uso comercial.
- Produccion: no hay datos publicados de latencia, throughput ni estabilidad en despliegues de larga duracion.

## Enlaces

- Hugging Face (esta cuantizacion): https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B-GSQ-RCO-GGUF
- Modelo base en safetensors: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Modelo Qwen4-35B-A3B original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Release GSQ-RCO de ISTA-DASLab: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Web de UkisAI: https://ukisai.com
- Pagina de producto Swift: https://ukisai.com/products/swift
- Configuraciones de evaluacion: https://github.com/UkisAI/Benchmark_configs
- Paper destilacion on-policy contextual: https://arxiv.org/pdf/2608.07935
- Paper adaptive entropy-sparing: https://arxiv.org/pdf/2611.11901v1
- Licencia: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B-GSQ-RCO-GGUF/blob/main/LICENSE-APACHE-2.0
