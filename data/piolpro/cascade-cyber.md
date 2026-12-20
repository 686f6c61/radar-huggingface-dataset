# piolpro/cascade-cyber

## Resumen

Cascade Cyber es un fine-tune no censurado orientado a ciberseguridad del modelo Cascade-3-30B-A3B de Nemotron Labs, un modelo híbrido MoE con arquitectura Nemotron-H (capas de atención combinadas con proyecciones Mamba) y aproximadamente 30 000 millones de parámetros totales de los que unos 3000 millones están activos por token. Lo publica el usuario piolpro en Hugging Face y está especializado en investigación de vulnerabilidades, generación de exploits y, sobre todo, generación de parches en formato unified diff para fallos de seguridad de memoria en código C/C++.

El modelo parte de una variante "abliterated" (sin censura) del base y se ha ajustado mediante LoRA de rango 16 sobre las proyecciones de atención, las proyecciones Mamba y los expertos compartidos durante 2 épocas, usando tareas arvo de CyberGym con separación de contaminación (las tareas de evaluación quedan excluidas del entrenamiento). El entrenamiento es quantization-aware sobre una base HQQ de 2 bits en expertos y 3 bits en capas lineales.

Es relevante porque combina un modelo MoE de gran tamaño con una tarea muy concreta y de alto valor práctico (reparación automática de vulnerabilidades a partir de trazas de fallo), y porque el autor lo distribuye tanto en safetensors como en GGUF, lo que facilita su despliegue en llama.cpp. El repo ocupa 84,9 GB, coherente con un modelo de ese tamaño en varios formatos y cuantizaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Nemotron-H híbrida MoE (atención + proyecciones Mamba) |
| Parametros totales | 30B (según nombre del modelo base; recuento sin verificar) |
| Parametros activos | 3B (según nombre del modelo base; recuento sin verificar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | HQQ 2 bits (expertos) / 3 bits (lineales) en entrenamiento; GGUF disponible en el repo |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo base es Cascade-3-30B-A3B de Nemotron Labs, una arquitectura Nemotron-H de tipo híbrido que mezcla capas de atención con proyecciones Mamba dentro de un diseño MoE (mixture of experts). Con 30B parámetros totales y 3B activos por token, el coste de inferencia se acerca al de un modelo de 3B mientras la capacidad representacional corresponde a un 30B. El fine-tune se ha aplicado con LoRA de rango 16 sobre las proyecciones de atención, las proyecciones Mamba y los expertos compartidos, durante 2 épocas, partiendo de una variante abliterated del base (sin mecanismos de rechazo).

Los datos de entrenamiento provienen de las tareas arvo de CyberGym, con separación de contaminación para excluir las tareas de evaluación. El formato de la tarea es: descripción de la vulnerabilidad y traza de fallo como entrada, parche en unified diff como salida, centrado en correcciones de seguridad de memoria en C/C++. El entrenamiento es quantization-aware sobre una base HQQ con expertos en 2 bits y capas lineales en 3 bits, lo que reduce el coste de memoria durante el ajuste. No se han publicado detalles sobre el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de parches en formato unified diff a partir de una descripción de vulnerabilidad y una traza de fallo (crash trace).
- Razonamiento sobre código C/C++ orientado a seguridad de memoria (buffer overflows, use-after-free, etc., según el dominio de CyberGym).
- Investigación de vulnerabilidades y análisis de trazas de fallo.
- Generación de exploits y contenido de ciberseguridad sin filtros de censura (variante uncensored/abliterated).
- Conversación multi-turno (tag `conversational`).
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- No se especifica soporte de tool calling, agentes, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Reparación automática de vulnerabilidades en pipelines de revisión de código: dado un CVE de seguridad de memoria en C/C++ con su traza de fallo, el modelo genera un parche en unified diff que puede aplicarse y validarse en CI/CD antes de revisión humana.
- Triaje de crash reports en producción: a partir de una traza de fallo y una descripción del bug, el modelo propone hipótesis de causa raíz y un parche candidato, acelerando el análisis de incidentes de seguridad.
- Asistencia a equipos de respuesta a incidentes: el modelo puede generar borradores de parches para vulnerabilidades conocidas mientras el equipo valida el impacto y la explotabilidad.
- Generación de pruebas de regresión: el modelo puede producir casos de prueba que reproduzcan el fallo descrito en la traza, aprovechando su entrenamiento en tareas arvo de CyberGym.
- Investigación de exploits en entornos controlados: la variante uncensored permite explorar escenarios de explotación en laboratorios de seguridad, sin los rechazos típicos de modelos alineados.
- Educación y formación en ciberseguridad: el modelo puede explicar vulnerabilidades de memoria y proponer correcciones como material didáctico para cursos de secure coding.
- Automatización de auditorías de código legado en C/C++: el modelo puede revisar funciones sospechosas y proponer parches concretos en formato diff, integrables en herramientas de análisis estático.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica que los resultados de evaluación están en la discusión del modelo, comparando con el base en tareas de generación de parches de CyberGym (held-out) y en un conjunto de QA de ciberseguridad, pero no se incluyen cifras en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada. El repo ocupa 84,9 GB en total (incluye safetensors y GGUF). Para un MoE de 30B totales y 3B activos, la VRAM depende de la cuantización elegida; el autor no publica cifras.
- GPU recomendadas: no disponible. Por tamaño del modelo base, cabría esperar despliegue en GPU de datacenter (A100 80GB, H100) para precisión completa, y en GPU consumer de gama alta (RTX 4090 24GB) con cuantizaciones agresivas GGUF, pero no hay datos confirmados.
- Cabe en consumer GPU: no confirmado; depende de la cuantización GGUF disponible en el repo.
- Opciones de despliegue: transformers main (loader `nemotron_h`) y conversiones GGUF para llama.cpp. No se mencionan vLLM, TGI ni Ollama.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos suficientes para comparar con alternativas concretas. El modelo base Cascade-3-30B-A3B de Nemotron Labs sería el comparador natural (mismo tamaño y arquitectura, sin el fine-tune de ciberseguridad), pero no hay cifras de rendimiento publicadas en la información disponible para establecer la comparación.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Cascade Cyber (piolpro) | 30B totales / 3B activos (sin verificar) | no disponible | other | Hugging Face |
| Cascade-3-30B-A3B (Nemotron Labs) | 30B totales / 3B activos | no disponible | no disponible | modelo base |
| Alternativas de ciberseguridad de tamaño similar | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Variante uncensored/abliterated: no aplica rechazos de seguridad, lo que implica riesgo de generar contenido de explotación o instrucciones peligrosas sin filtros. Debe desplegarse en entornos controlados.
- Riesgo de alucinación en parches: el modelo puede generar diffs sintácticamente plausibles pero incorrectos o que no compilan; toda salida debe validarse con tests y revisión humana.
- Licencia "other": no se especifican los términos exactos de uso comercial; es necesario consultar el archivo de licencia del repo antes de usarlo en producción.
- Idiomas soportados no disponibles: el fine-tune se centra en C/C++ y probablemente en inglés técnico, pero no hay confirmación.
- Longitud de contexto no disponible: no se puede garantizar el manejo de trazas de fallo o ficheros de código extensos.
- Recuento de parámetros sin verificar: los 30B/3B provienen del nombre del modelo base, no de un recuento confirmado.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: sin validación comunitaria ni evidencia de uso en producción.
- Entrenamiento quantization-aware sobre base HQQ de baja precisión: puede afectar a la calidad respecto al base en tareas fuera del dominio de ciberseguridad.
- Fecha de creación en 2026-12-20: el modelo es muy reciente y no hay historial de mantenimiento.

## Enlaces

- Hugging Face: https://huggingface.co/piolpro/cascade-cyber
- Modelo base: Nemotron-Labs-Cascade-3-30B-A3B (referenciado en la model card; sin URL directa en la información disponible)
- Dataset de entrenamiento: CyberGym (tareas arvo; sin URL directa en la información disponible)
- Resultados de evaluación: sección de discusión del modelo en Hugging Face (sin URL directa en la información disponible)
