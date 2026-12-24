# oaica/oaica-35b-a3b-malay

## Resumen
OAICA-35B-A3B Malay es un modelo de lenguaje de arquitectura Mixture of Experts (MoE) especializado en malayo e inglés, desarrollado por oaica a partir de Qwen/Qwen3.6-35B-A3B. Se distribuye en el formato de contenedor propietario .oqm, diseñado para el motor de inferencia CUDA oaica_server, e incluye el tokenizador embebido lo que permite su arranque sin archivos auxiliares.

El modelo resuelve la necesidad de un asistente lingüístico para el idioma malayo con un rendimiento equilibrado entre tamaño total y parámetros activos, lo que reduce la huella de cómputo por token. Con aproximadamente 35 mil millones de parámetros totales y 3 mil millones activos, su ventana de contexto se sitúa en 32,768 tokens (según la información disponible). Es relevante ahora porque la oferta de modelos open source de calidad para malayo es limitada y este modelo ofrece una alternativa de despliegue autónomo, aunque con una licencia y un formato de pesos muy restrictivos.

La utilidad práctica inmediata es el despliegue en entornos controlados mediante oaica_server, especialmente en regiones o sectores que requieren procesar malayo e inglés. Su cuantización k4h reduce el tamaño del contenedor a unos 40 GB, permitiendo ejecutarlo en GPUs de gama empresarial (A100, H100) o, con offloading a RAM de host, en tarjetas de menor capacidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE) |
| Parametros totales | Aproximadamente 35 mil millones |
| Parametros activos | Aproximadamente 3 mil millones |
| Longitud de contexto | 32,768 tokens |
| Tipos de cuantizacion | Solo cuantización k4h mixta dentro del contenedor .oqm. No se ofrecen versiones GGUF, AWQ, GPTQ ni FP16 separadas |
| Idiomas soportados | Malayo (ms) e inglés (en) |
| Licencia | Propietaria BizTransit (biztransit-proprietary) para el contenedor y motor; pesos base bajo Apache-2.0 según NOTICE |
| Formato de pesos | .oqm (contenedor propietario), con tokenizador embebido y archivo .tok auxiliar |

## Arquitectura y entrenamiento
El modelo emplea una arquitectura de mezcla de expertos con enrutamiento disperso: las proyecciones de expertos enrutados se cuantizan en bloques de 4 bits con escalas por proyección, mientras que las proyecciones densas, el router y las capas compartidas mantienen mayor precisión. Esta configuración reduce el ancho de banda de memoria y el coste de inferencia manteniendo la capacidad del modelo base. El tokenizador está embebido en el contenedor como global.tokenizer.tok1.

No se han publicado detalles sobre el cómputo total de entrenamiento, el número de tokens vistos, la composición del corpus ni técnicas de alineación como RLHF, DPO o ajuste por instrucciones. Tampoco se documentan innovaciones como decodificación especulativa o atención lineal. La información disponible solo indica que el modelo deriva del Qwen/Qwen3.6-35B-A3B y se distribuye como un ajuste especializado en malayo.

## Capacidades
- Generación de texto en malayo e inglés
- Comprensión de instrucciones y conversaciones multi-turno en ambos idiomas
- Razonamiento y resolución de tareas de conocimiento general
- Generación de código y tareas de programación básicas (heredadas del modelo base)
- Razonamiento matemático moderado
- Capacidad de manejo de contexto de hasta 32,768 tokens
- Soporte de tool calling y function calling no documentado
- Soporte de agentes y razonamiento multi-paso no documentado
- Capacidades multimodales (visión, audio) no disponibles
- Modo de razonamiento explícito (thinking) no documentado

## Casos de uso
- Atención al cliente en malayo: conversaciones multi-turno con clientes de Malasia, aprovechando los 32,768 tokens de contexto para mantener historiales largos y terminología local.
- Traducción y adaptación de contenido ms↔en: traducción de documentación técnica, marketing o soporte entre malayo e inglés en un único modelo sin depender de servicios en la nube.
- Asistente de soporte técnico interno: respuestas sobre procedimientos internos en malayo, integrándose mediante la API de oaica_server en herramientas empresariales.
- Análisis de documentos locales: resumen y extracción de información de contratos, informes o correos en malayo dentro de un perímetro de seguridad controlado, sin salida de datos a APIs externas.
- Generación de código para desarrolladores locales: asistencia en programación con explicaciones en malayo para equipos con inglés no nativo, mediante integración en editores o pipelines.
- Educación y formación: tutores virtuales en malayo para escuelas o programas de formación profesional, con despliegue en infraestructura propia para cumplir requisitos de protección de datos.
- Cumplimiento normativo y auditoría: clasificación y resumen de documentos regulatorios en malayo dentro de un entorno autoalojado con trazabilidad de inferencia.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de MMLU, HumanEval, GSM8K ni comparativas con modelos similares.

## Requisitos de hardware
- VRAM estimada para inferencia: aproximadamente 40 GB para tener el modelo completamente residente en GPU, según la model card
- Con GPUs con menos memoria, los expertos enrutados pueden descargarse a RAM de host mediante la opción --gpu-mem auto de oaica_server
- GPUs recomendadas: NVIDIA A100 (40/80 GB) o H100 para un ajuste completo y rápido; GPUs de 24 GB (RTX 4090) pueden ejecutar el modelo con offloading parcial, pero con mayor latencia y consumo de RAM
- No cabe en GPUs de consumo como RTX 3090/4090 cuando se requiere residencia completa en VRAM; requiere al menos 48 GB o más para ese fin
- Opciones de despliegue: el motor propietario oaica_server (CUDA) con el archivo .oqm; no se documentan integraciones compatibles con vLLM, llama.cpp, Ollama o TGI
- Latencia y throughput estimados: no disponibles

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / disponibilidad |
|---|---|---|---|---|
| OAICA-35B-A3B Malay | 35B totales, 3B activos (MoE) | 32,768 tokens | Propietaria para el contenedor; pesos base Apache-2.0 | .oqm, solo oaica_server |
| Qwen3.6-35B-A3B (base) | 35B totales, 3B activos (MoE) | 32,768 tokens | Apache-2.0 | safetensors, GGUF, amplia disponibilidad |
| Modelos malayos de 7-8B (ej. ajustes de Mistral/Llama) | 8B aprox. | 8k-32k según implementación | Varía (Apache-2.0 / Llama) | safetensors, GGUF, llama.cpp |
| SEA-LION / modelos regionales SEA | 7B-13B | Variable | Varias | safetensors |

Nota: no se dispone de resultados de benchmarks que permitan una comparación de rendimiento por tarea. OAICA-35B-A3B ofrece mayor tamaño total que los modelos malayos de 7-8B, pero su disponibilidad está restringida al motor propietario oaica_server.

## Limitaciones y advertencias
- Licencia restrictiva: el contenedor .oqm y el motor oaica_server son propietarios de BizTransit Sdn Bhd; solo los pesos base están bajo Apache-2.0. El uso comercial del formato contenedor y del motor requiere licencia biztransit-proprietary
- Dependencia del proveedor: la inferencia se ata al motor oaica_server con CUDA; no hay soporte documentado para ecosistemas estándar como llama.cpp, vLLM u Ollama, lo que complica la portabilidad
- Formato de pesos propietario: .oqm con cuantización k4h; no existen versiones GGUF o safetensors publicadas para el ajuste malayo
- Idiomas limitados: solo malayo e inglés; no se documentan otros idiomas
- Datos de entrenamiento y alineación no disponibles, lo que impide evaluar sesgos, calidad de seguridad o robustez
- Riesgo de alucinación no cuantificado: al no haber benchmarks ni evaluación publicada, no se puede medir la tasa de errores en tareas abiertas
- Reputación pública nula: el repositorio registra 0 descargas y 0 likes en la fecha de consulta, sin evidencia externa de pruebas independientes
- El archivo .tok se mantiene por compatibilidad con motores anteriores a tok1; los motores nuevos deben ignorarlo
- Alucinación en queries, CX routing y respuestas de artefactos; validar el etiquetado de attrs antes de activar CX automático

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/oaica/oaica-35b-a3b-malay
- Licencia y aviso legal (NOTICE): https://huggingface.co/oaica/oaica-35b-a3b-malay/blob/main/NOTICE
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Artículo sobre arquitectura y evaluación completa del modelo: https://vm0.ai/blog/oaica-35b-a3b-malay
