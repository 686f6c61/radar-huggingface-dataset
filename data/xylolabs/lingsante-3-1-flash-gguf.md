# Xylolabs/LingSante-3.1-flash-GGUF

## Resumen

LingSante-3.1-flash-GGUF es la cuantización en formato GGUF (Q8_0) del modelo inclusionAI/LingSante-3.1-flash, un Mixture-of-Experts (MoE) de 560.000 millones de parámetros totales y 25.000 millones activados por token, especializado en razonamiento médico complejo, comunicación sanitaria profesional e investigación basada en evidencia. Xylolabs convierte el checkpoint original en FP8 a Q8_0 para su uso con llama.cpp, lo que reduce el peso del repositorio a 608,3 GB repartidos en 31 ficheros.

El modelo hereda la arquitectura híbrida de Ling-3.1-flash: 63 capas con atención KDA (atención lineal) y 9 con Gated MLA en proporción 7:1, 512 expertos enrutados con 8 activos por token y una ventana de contexto de 1 millón de tokens. Está pensado para flujos de trabajo médicos de largo horizonte, donde el modelo coordina herramientas, verifica evidencia y ejecuta planes de varias etapas.

Es relevante ahora porque demuestra que un MoE de escala fronteriza puede cuantizarse a 8 bits y ejecutarse con llama.cpp manteniendo el soporte de contexto largo, algo que hasta hace poco exigía infraestructura propietaria. La licencia MIT del modelo original facilita su adopción en investigación y productos comerciales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Hybrid-linear MoE (63 capas KDA + 9 capas Gated MLA, ratio 7:1) |
| Parámetros totales | 560B (572.120.680.768 según metadatos del Hub) |
| Parámetros activos | 25B por token |
| Longitud de contexto | 1M tokens (32K recomendado en la configuración de ejemplo) |
| Tipos de cuantización | Q8_0 (única publicada en este repo) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (31 shards, 608,33 GB) |

## Arquitectura y entrenamiento

LingSante-3.1-flash retiene la arquitectura de Ling-3.1-flash: un MoE híbrido con 63 capas de atención lineal KDA y 9 capas de Gated MLA, 4 capas densas, 512 expertos enrutados (8 activos por token) más 1 experto compartido, tamaño oculto de 4096, dimensión intermedia de experto de 1280, dimensión intermedia densa de 10240, 64 cabezas de atención y vocabulario de 157.184 tokens. La combinación de atención lineal y MLA es lo que permite sostener ventanas de 1 millón de tokens sin el coste cuadrático de la atención completa.

El entrenamiento combina datos médicos y generales en pretraining, mid-training y SFT: los datos médicos aportan conocimiento clínico, mientras que los generales preservan razonamiento, código, búsqueda y uso de herramientas. El post-entrenamiento incluye RL específico de tareas, destilación on-policy con múltiples profesores y marcos de alineación de comportamiento profesional médico, además de un entorno interactivo para tareas médicas de largo horizonte. La cuantización de Xylolabs parte del checkpoint FP8 original y lo convierte a Q8_0 GGUF.

## Capacidades

- Razonamiento médico complejo: identificación de factores clínicos, validación de evidencia y resolución de conflictos entre fuentes.
- Comunicación sanitaria profesional: respuestas contextualizadas y accionables alineadas con estándares clínicos.
- Tareas médicas de largo horizonte: coordinación de herramientas e información dentro de un mismo flujo de trabajo.
- Investigación profunda basada en evidencia.
- Uso de herramientas y function calling (heredado de Ling-3.1-flash).
- Razonamiento multi-paso y ejecución de flujos de varias etapas.
- Capacidades generales mantenidas: razonamiento, código, búsqueda y uso de herramientas.
- Contexto largo de hasta 1 millón de tokens.
- No se documentan capacidades de visión, audio ni modo de pensamiento explícito en la información disponible.

## Casos de uso

- Asistencia clínica documental: resumir historiales de pacientes de decenas de miles de tokens y extraer antecedentes relevantes gracias a la ventana de 1M de contexto.
- Revisión de evidencia científica: el modelo puede contrastar guías clínicas, artículos y protocolos, señalando conflictos entre fuentes antes de emitir una recomendación.
- Soporte a profesionales sanitarios: respuestas contextualizadas con información incompleta, manteniendo un tono profesional y accionable.
- Automatización de flujos administrativos sanitarios: coordinación de herramientas para completar tareas multi-etapa como codificación clínica o verificación de cobertura.
- Investigación médica asistida: generación de borradores de informes con trazabilidad de fuentes y verificación de evidencia.
- Formación médica: simulaciones interactivas de casos clínicos con evaluación de razonamiento diagnóstico.
- Sistemas de triaje conversacional: conversaciones multi-turno con contexto largo para recopilar síntomas y antecedentes antes de derivar.
- Integración en pipelines de datos clínicos: extracción estructurada de información de notas y registros mediante function calling.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks numéricos en la información disponible. La model card del modelo original menciona que LingSante-3.1-flash ocupa el segundo puesto general en benchmarks de comportamiento profesional médico, por detrás de GPT-6 Astra, pero no se incluyen cifras concretas. El repositorio de cuantización enlaza a `BENCHMARKS.md` y `accuracy-by-size.csv`, cuyos valores no están disponibles en la información proporcionada.

## Requisitos de hardware

- VRAM estimada: 768 GB para Q8_0 con contexto de 32K según la tabla de hardware de la model card; el modo offload con 24 GB de VRAM existe pero sin contexto útil indicado (n/a).
- GPU recomendadas: configuraciones multi-GPU de clase servidor (H100, A100 80GB, B200) o nodos con memoria unificada; no cabe en una GPU de consumo individual.
- Cabe en consumer GPU: no en su totalidad; solo mediante offload parcial con `--cpu-moe`, lo que degrada el rendimiento.
- Opciones de despliegue: llama.cpp con soporte `bailingmoe3` (commit `cd959bae` o posterior), llama-server con `--jinja -ngl 99 --cpu-moe --fit off --spec-type none -fa on -c 32768`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| LingSante-3.1-flash (Q8_0 GGUF) | 560B | 25B | 1M | MIT | Especializado en dominio médico |
| Ling-3.1-flash | 560B | 25B | No disponible | MIT | Modelo base generalista del que deriva |
| inclusionAI/LingSante-3.1-flash (FP8) | 560B | 25B | 1M | MIT | Checkpoint original sin cuantizar |

No se dispone de datos de benchmarks comparativos numéricos en la información proporcionada para contrastar con otros MoE de escala similar.

## Limitaciones y advertencias

- Sesgos: no documentados en la información disponible; al estar orientado a dominio médico, puede heredar sesgos de las fuentes clínicas utilizadas.
- Riesgo de alucinación: elevado en un modelo de razonamiento médico; cualquier salida debe validarse por profesionales sanitarios antes de uso clínico.
- Contexto: aunque soporta 1M de tokens, la configuración de ejemplo usa 32K; el rendimiento a contextos muy largos no está documentado.
- Idiomas: no se especifica la lista de idiomas soportados.
- Licencia: MIT, permisiva para uso comercial, pero la responsabilidad clínica recae en el integrador.
- Producción: requiere llama.cpp con soporte `bailingmoe3` (commit específico), lo que limita la portabilidad a otros motores (vLLM, TGI) en el momento de la publicación.
- Tamaño: 608 GB de pesos hacen inviable el despliegue en infraestructura convencional; el modo offload con 24 GB de VRAM no indica contexto operativo.
- No debe usarse como sustituto de diagnóstico médico profesional.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/LingSante-3.1-flash-GGUF
- Modelo base: https://huggingface.co/inclusionAI/LingSante-3.1-flash
- Guía de ejecución de Model Zoo: https://modelzoo.xylolabs.com/m/lingsante-3.1-flash-gguf/
- llama.cpp (commit con soporte bailingmoe3): https://github.com/ggml-org/llama.cpp/tree/cd959bae99ff4bed22bef2604f45241c09bbb8c8
- Repositorio de cuantización de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Licencia del modelo original: https://huggingface.co/inclusionAI/LingSante-3.1-flash/blob/9d92993a197c21d43e3866bccae22a44c3a8966f/LICENSE
