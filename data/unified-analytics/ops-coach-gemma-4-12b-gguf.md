# unified-analytics/ops-coach-gemma-4-12b-GGUF

## Resumen

`ops-coach-gemma-4-12b-GGUF` es un ajuste fino del modelo base `google/gemma-4-12B-it`, publicado por Unified Analytics, orientado a coaching operativo, liderazgo de equipos y comunicación en el entorno laboral. Se distribuye exclusivamente en formato GGUF con cuantizaciones Q4_K_M y Q8_0, pensadas para ejecutarse íntegramente en local mediante Ollama, LM Studio o `llama.cpp`, de modo que las notas operativas y planes internos no abandonan la infraestructura del usuario.

El modelo cubre tres idiomas: noruego bokmål (`nb`), sueco (`sv`) e inglés (`en`), y hereda del base una ventana de contexto nativa de 262.144 tokens, además de soporte nativo de razonamiento paso a paso (etiquetas think) que puede activarse o desactivarse según la tarea. Su enfoque declarado es "curiosity-first": prioriza preguntas de clarificación sobre el contexto real del usuario antes de proponer planes, en lugar de emitir listas genéricas en el primer turno.

Con 11.907.350.576 parámetros en los pesos y un repositorio de 80,2 GB (que agrupa ambas cuantizaciones y artefactos asociados), el modelo está diseñado para hardware modesto o heredado: la cuantización Q4_K_M (7,38 GB) cabe en GPUs de 12-16 GB de VRAM, lo que lo hace relevante para organizaciones que quieren asistentes de gestión en local sin depender de la nube. Existe un hermano mayor de 31B que cubre diez idiomas europeos, destinado a estaciones de trabajo con 24 GB o más de VRAM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Gemma 4); detalles internos no disponibles |
| Parametros totales | 11.907.350.576 |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens nativos; recomendado 16.384-32.768 según VRAM |
| Tipos de cuantizacion | Q4_K_M (7,38 GB) y Q8_0 (12,67 GB) |
| Idiomas soportados | Noruego bokmål (nb), sueco (sv), inglés (en) |
| Licencia | No disponible |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-12B-it`, el checkpoint instruct de 12B de la familia Gemma 4, con 262.144 tokens de contexto nativo y soporte nativo de modo de razonamiento. El ajuste fino lo especializa en coaching operativo, gestión de equipos, comunicación laboral y mejora continua, y según la model card conserva el comportamiento de razonamiento del base, funcionando tanto con el modo thinking activado como desactivado. La model card recomienda mantener el razonamiento activo (via `think: true` en Ollama o `--jinja` en `llama-server`) para obtener la mejor memoria multi-turno y disciplina de preguntas.

La cuantización se ofrece únicamente en dos variantes: `Q4_K_M` como opción ligera por defecto (7,38 GB) y `Q8_0` como versión de máxima fidelidad (12,67 GB) para GPUs de 24 GB o Apple Silicon de 24 GB o más. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset de ajuste, ni si se emplearon técnicas de RLHF o DPO. Tampoco se documentan innovaciones técnicas adicionales propias del ajuste; las ventajas de razonamiento y contexto proceden del modelo base.

## Capacidades

- Generación de texto conversacional multi-turno en noruego bokmål, sueco e inglés.
- Razonamiento paso a paso opcional mediante etiquetas think, activable o desactivable en tiempo de inferencia.
- Coaching operativo y de gestión: preguntas de clarificación antes de proponer planes de acción.
- Asesoramiento en comunicación laboral, liderazgo de equipos y mejora continua.
- Sesiones prolongadas tipo RAG sobre planes y documentos operativos, gracias al contexto nativo de 262.144 tokens.
- Ejecución 100% local que preserva la confidencialidad de notas internas y discusiones de trabajo.
- Compatibilidad con Ollama, LM Studio, `llama.cpp` y servidores compatibles con endpoints de inferencia.
- Perfil de sistema en formato conversacional (system prompt) para orientar el rol de coach.
- No se indica soporte explícito de tool calling, visión, audio ni multimodalidad en la información disponible.

## Casos de uso

- Coaching directivo en empresas nórdicas: conversaciones multi-turno en noruego o sueco donde el modelo pregunta por el contexto del día antes de proponer pasos concretos, ejecutándose en local para no exponer notas sobre personas o planes internos.
- Revisión de planes operativos con RAG: carga de documentos de proceso o planes trimestrales (hasta 32K-64K tokens en GPUs de 24 GB) para contrastar propuestas con el material interno sin salida de datos a terceros.
- Formación de mandos intermedios: asistente conversacional que prepara guiones para reuniones 1:1, conversaciones difíciles y feedback, en entornos con restricciones de confidencialidad.
- Soporte a mejora continua: sesiones de análisis de incidencias operativas donde el modelo ayuda a estructurar causas y contramedidas, con razonamiento activado para trazar el paso a paso.
- Asistente offline en oficinas sin infraestructura GPU dedicada: despliegue en un equipo con RTX 3060 12 GB o Mac mini M4 16 GB vía Ollama, con Q4_K_M a 16K de contexto.
- Escenarios con requisitos de soberanía de datos en la UE: el tag `region:eu` y la ejecución local permiten cumplir políticas internas que prohíben enviar contenido laboral a APIs en la nube.
- Evaluación de proveedores o auditoría interna: apoyo a la redacción de informes y checklists en inglés para equipos internacionales con base en los países nórdicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card incluye únicamente mediciones de inferencia en hardware concreto (no comparativas de calidad):

| Metrica | Resultado medido (Quadro RTX 5000 16 GB, Q4_K_M, 16K ctx, temp 0.5, thinking ON) |
|---|---|
| Offload GPU | 100% GPU, sin desbordamiento a CPU |
| VRAM usada (16K ctx) | 10,2 GB / 16,4 GB (6,2 GB libres) |
| Procesamiento de prompt en caliente | 1.005,8 tok/s |
| Velocidad de generación en caliente | 43,2 tok/s de media (42,4-44,3 tok/s en 6 turnos) |
| Tiempo por turno completo | 4,5-6,7 s (12,2 s para un plan detallado de 490 tokens) |
| Temperatura GPU | 47 °C |

Estimaciones de velocidad por GPU indicadas por el autor para Q4_K_M: RTX 3060 12 GB (~32-38 tok/s), RTX 4060 Ti 16 GB (~26-32 tok/s), RTX 5060 Ti 16 GB (~45-55 tok/s), RTX 3090 24 GB (~70-85 tok/s con Q8_0), Mac mini M4 16/24 GB (~12-16 tok/s).

## Requisitos de hardware

- VRAM estimada con Q4_K_M y 16K de contexto: 10,2 GB medidos; recomendado 10-12 GB de VRAM o 16 GB de Apple Silicon.
- VRAM estimada con Q8_0: 12,67 GB de pesos; recomendado 16-24 GB de VRAM o 24 GB o más en Apple Silicon.
- GPUs recomendadas: RTX 3060 12 GB (entrada), Quadro RTX 5000 16 GB (probada por el autor), RTX 4060 Ti 16 GB, RTX 5060 Ti 16 GB, RTX 3090/4090/5090 de 24 GB para Q8_0 y contextos RAG de 32K-64K.
- Cabe en GPU de consumo: sí, desde una RTX 3060 12 GB en Q4_K_M; en Apple Silicon desde un Mac mini M4 de 16 GB.
- Opciones de despliegue: Ollama (`ollama run hf.co/unified-analytics/ops-coach-gemma-4-12b-GGUF:Q4_K_M`), LM Studio, `llama.cpp` / `llama-server --jinja`, y cualquier runtime GGUF compatible; etiqueta `endpoints_compatible`.
- Ajustes recomendados: `num_ctx` 16.384 por defecto en 12-16 GB, 32.768 en 16-24 GB, 65.536-131.072 en 24 GB o más; `temperature` 0,5-0,6; `top_p` 0,9.
- Throughput y latencia: 43,2 tok/s y 4,5-6,7 s por turno medidos en Quadro RTX 5000 16 GB; en RTX 3090 con Q8_0, ~70-85 tok/s según estimación del autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `unified-analytics/ops-coach-gemma-4-12b-GGUF` (este) | 11.907.350.576 | 262.144 tokens nativos | nb, sv, en | No disponible | GGUF (Q4_K_M, Q8_0); HF + Ollama |
| `unified-analytics/ops-coach-gemma-4-31b-GGUF` | No disponible en la informacion | No disponible | 10 idiomas europeos (según model card) | No disponible | GGUF; requiere 24+ GB de VRAM |
| `google/gemma-4-12B-it` (modelo base) | No disponible en la informacion | 262.144 tokens nativos | No disponible | No disponible | Checkpoint instruct original |

Las diferencias de rendimiento frente al base y al hermano de 31B no están documentadas con benchmarks en la información disponible.

## Limitaciones y advertencias

- Ámbito idiomático restringido a noruego bokmål, sueco e inglés; el rendimiento fuera de esos idiomas no está documentado y no debería asumirse.
- Licencia no disponible en la model card ni en los metadatos: es imprescindible verificarla antes de un uso comercial en producción, incluida la licencia del modelo base.
- Riesgo de alucinación inherente a modelos de este tamaño, especialmente en consejo laboral, legal o de recursos humanos; el modelo no debe usarse como fuente autoritativa en decisiones disciplinarias o legales.
- Educado como coach conversacional: puede formular preguntas de clarificación antes de responder, lo que requiere integrarlo con instrucciones de sistema que controlen la extensión de los turnos.
- Sin soporte documentado de tool calling, visión ni multimodalidad; si un flujo de producción lo necesita, habría que evaluarlo o combinarlo con otro componente.
- No hay datos publicados de sesgos, evaluación de seguridad ni benchmarks de calidad; la ausencia de un proceso de evaluación documentado es un riesgo para despliegues regulados.
- El repositorio completo ocupa 80,2 GB; conviene descargar únicamente el archivo de cuantización necesario.
- En GPUs de 12 GB, mantener `num_ctx` en 16K para evitar sobreasignación de la caché KV en Ollama; contextos mayores pueden forzar desbordamiento a CPU y degradar la latencia.

## Enlaces

- Hugging Face: https://huggingface.co/unified-analytics/ops-coach-gemma-4-12b-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Modelo hermano de 31B: https://huggingface.co/unified-analytics/ops-coach-gemma-4-31b-GGUF
- Editor: https://unifiedanalytics.no
- Demo en vivo: https://coach.unifiedanalytics.no
- Ollama: https://ollama.com
