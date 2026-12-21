# NeoChan/NeoC

## Resumen

NeoC es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) desarrollado por NeoChan, derivado de Qwen/Qwen4-35B-A3B y afinado mediante el adaptador LoRA OpenUncensored/Qwen4-35B-A3B-Uncensored-LoRA. Esta especializado en ciberseguridad, deteccion de vulnerabilidades y auditoria de codigo, y se distribuye en formato GGUF y safetensors bajo licencia Apache 2.0.

El modelo parte de una arquitectura MoE de la familia Qwen4 con 35B de parametros totales y aproximadamente 3B activos por token (segun la nomenclatura A3B), lo que permite un equilibrio entre capacidad y coste de inferencia. Su proposito es ofrecer un asistente tecnico para tareas de analisis de seguridad ofensiva y defensiva, revision de codigo y generacion de texto conversacional en ingles y chino.

Es relevante porque combina un modelo base reciente de Qwen con un ajuste orientado a dominios de seguridad y un adaptador "uncensored", lo que lo hace interesante para investigadores que necesitan evaluar comportamiento de modelos sin filtros restrictivos en entornos controlados. El acceso esta restringido (gated) en Hugging Face, por lo que requiere aceptar condiciones antes de la descarga.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) basada en Qwen4 |
| Parametros totales | 35B (segun nomenclatura del modelo base) |
| Parametros activos | ~3B (segun nomenclatura A3B; no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (cuantizaciones disponibles no especificadas) |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF, safetensors |

## Arquitectura y entrenamiento

NeoC se construye sobre Qwen/Qwen4-35B-A3B, un transformer de tipo Mixture-of-Experts con 35B de parametros totales y aproximadamente 3B activos por token. Sobre ese modelo base se aplica el adaptador LoRA OpenUncensored/Qwen4-35B-A3B-Uncensored-LoRA, que introduce un ajuste orientado a eliminar restricciones de contenido y a reforzar capacidades en ciberseguridad, deteccion de vulnerabilidades y auditoria de codigo.

No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre si se aplicaron tecnicas de RLHF o DPO en el ajuste. El modelo se distribuye en formatos GGUF y safetensors, lo que facilita su despliegue tanto en entornos de inferencia optimizados (llama.cpp, Ollama) como en frameworks de servidor (vLLM, TGI). El repositorio ocupa 43.6 GB, coherente con un modelo MoE de 35B en precision completa o mixta junto con cuantizaciones GGUF.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Razonamiento tecnico y analisis de codigo orientado a ciberseguridad.
- Deteccion de vulnerabilidades y auditoria de codigo (capacidad declarada en los tags del modelo).
- Soporte de conversaciones multi-turno (pipeline conversational).
- Compatibilidad con endpoints (tag endpoints_compatible).
- Ajuste "uncensored" que reduce las negativas a peticiones sensibles en dominios de seguridad.
- No se ha documentado soporte explicito de tool calling, function calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Auditoria de codigo en pipelines de CI/CD: el modelo puede analizar fragmentos de codigo en busca de patrones de vulnerabilidad (inyeccion, desbordamientos, uso inseguro de APIs) y generar informes en ingles o chino, aprovechando su ajuste especifico en deteccion de vulnerabilidades.
- Investigacion en seguridad ofensiva controlada: en entornos de laboratorio y con acceso gated, el modelo puede asistir en la generacion de hipotesis de ataque, analisis de superficies de exposicion y redaccion de PoCs, gracias a su ajuste "uncensored".
- Asistencia a equipos de respuesta a incidentes: el modelo puede resumir trazas, logs y fragmentos de codigo malicioso, y proponer hipotesis de compromiso en conversaciones multi-turno.
- Generacion de documentacion tecnica de seguridad: redaccion de informes de auditoria, fichas de vulnerabilidad y recomendaciones de mitigacion en ingles y chino.
- Analisis de codigo legado: revision de bases de codigo antiguas para identificar dependencias obsoletas y patrones inseguros, con salida conversacional estructurada.
- Evaluacion comparativa de modelos de seguridad: como referencia para investigadores que estudian el efecto de adaptadores LoRA "uncensored" sobre el comportamiento de modelos MoE de 35B.
- Despliegue en entornos con recursos limitados: al ser MoE con ~3B activos, puede ejecutarse en GPUs de consumo mediante cuantizacion GGUF, lo que lo hace viable para laboratorios con presupuesto reducido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada. Como referencia orientativa para un MoE de 35B totales y ~3B activos, las cuantizaciones GGUF de 4 bits suelen requerir del orden de 20-25 GB de VRAM, pero este dato no esta confirmado en la informacion proporcionada.
- GPU recomendadas: no disponible. Por tamano del repositorio (43.6 GB), se requiere al menos una GPU con 24 GB para cuantizaciones agresivas, y GPUs de 48-80 GB (A100, H100) para precision completa o cuantizaciones mayores.
- Cabe en GPU de consumo: probablemente en RTX 4090 (24 GB) con cuantizaciones GGUF de 4 bits o inferiores, aunque no esta verificado.
- Opciones de despliegue: llama.cpp y Ollama para GGUF; vLLM y TGI para safetensors; el tag endpoints_compatible sugiere compatibilidad con endpoints gestionados.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NeoC (este modelo) | 35B totales / ~3B activos (MoE) | no disponible | Apache 2.0 | Gated en Hugging Face |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / ~3B activos (MoE) | no disponible | Apache 2.0 | Publico |
| OpenUncensored/Qwen4-35B-A3B-Uncensored-LoRA | Adaptador LoRA | no disponible | no disponible | Publico |
| Alternativas MoE de ~30-40B (p. ej. familia Mixtral) | ~40B totales / ~12B activos | 32k en versiones conocidas | Apache 2.0 | Publico |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- El ajuste "uncensored" reduce las negativas de seguridad, lo que incrementa el riesgo de generar contenido danino si se usa sin supervision en produccion.
- Riesgo de alucinacion inherente a modelos de lenguaje; especialmente relevante en la generacion de PoCs o recomendaciones de seguridad que podrian ser incorrectas.
- Idiomas limitados a ingles y chino; no hay soporte documentado para castellano.
- Longitud de contexto no disponible, lo que dificulta planificar casos de uso con documentos largos.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que limita su uso en pipelines automatizados sin gestion de tokens.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y el adaptador pueden tener condiciones adicionales no detalladas en la informacion disponible.
- No se han documentado capacidades de tool calling, agentes o vision, por lo que no debe asumirse su disponibilidad.
- El recuento de parametros no esta verificado por Hugging Face; el tamano real de pesos y los requisitos de VRAM deben validarse experimentalmente.

## Enlaces

- Hugging Face: https://huggingface.co/NeoChan/NeoC
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Adaptador LoRA: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored-LoRA
