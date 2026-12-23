# r0b0tlab/Muse-Glimmer-1.5-30B-EXL3-SAGE-4.38bpw-Uncensored

## Resumen

Muse-Glimmer-1.5-30B-EXL3-SAGE-4.38bpw-Uncensored es una cuantizacion de 4,38 bits por peso (bpw) del modelo base meta-models/Muse-Glimmer-1.5-30B, publicada por el usuario r0b0tlab en Hugging Face. Utiliza el formato EXL3 con el algoritmo de calibracion SAGE, orientado a reducir el peso en memoria del modelo original manteniendo la fidelidad de los pesos mediante cuantizacion de bloques con escalas optimizadas.

El repositorio ocupa 17,5 GB y declara 8.741.140.864 parametros en los metadatos del Hub, lo que sugiere que el modelo base de 30B se ha cuantizado a un formato comprimido con pesos empaquetados en safetensors y una libreria de inferencia especifica llamada rexl3. La variante lleva el sufijo "Uncensored", lo que indica que se ha eliminado o reducido el filtrado de seguridad del modelo original, y el acceso esta restringido (gated), por lo que es necesario aceptar condiciones en Hugging Face antes de descargarlo.

La relevancia de esta ficha radica en que permite ejecutar un modelo de 30B en hardware con menos VRAM que el modelo en precision completa, a costa de una perdida de precision controlada y de la perdida de las salvaguardas del modelo original. La licencia declarada es Apache 2.0, aunque el modelo base tiene su propia licencia que conviene verificar antes de un uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de meta-models/Muse-Glimmer-1.5-30B; detalles no disponibles) |
| Parametros totales | 30B en el modelo base; 8.741.140.864 parametros declarados en metadatos del Hub para la version cuantizada |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 con calibracion SAGE, 4,38 bits por peso |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria rexl3) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura del modelo base meta-models/Muse-Glimmer-1.5-30B en la informacion proporcionada: se desconoce si emplea atencion completa, atencion lineal, mezcla de expertos o alguna variante hibrida, asi como el numero de capas, cabezas de atencion o dimensiones ocultas. Tampoco se dispone de datos sobre el corpus de entrenamiento, el numero de tokens procesados, la composicion del dataset ni si se aplicaron tecnicas de alineacion como RLHF, DPO o similar.

La innovacion tecnica destacable de esta publicacion concreta es el metodo de cuantizacion: EXL3 es un esquema de cuantizacion de bloques que empaqueta pesos en un formato de baja precision (4,38 bits por peso en este caso) y SAGE es el algoritmo de calibracion empleado para seleccionar escalas y puntos de redondeo que minimizan el error de reconstruccion. El resultado es un checkpoint de 17,5 GB que, segun los metadatos, contiene 8.741.140.864 parametros empaquetados, lo que permite cargar el modelo en GPUs con menos memoria que la requerida por el modelo base en FP16 o BF16. La libreria rexl3 es el runtime necesario para descomprimir y ejecutar estos pesos.

## Capacidades

- Generacion de texto conversacional, segun el pipeline declarado (text-generation) y los tags conversational.
- Razonamiento y generacion de codigo: capacidad esperable en un modelo base de 30B, aunque no se documenta explicitamente en la informacion disponible.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles; el campo de idiomas del Hub esta vacio.
- Modo "uncensored": el sufijo indica que se ha reducido o eliminado el filtrado de seguridad del modelo base, lo que afecta al tipo de respuestas que genera.
- Capacidades especiales (vision, audio, thinking mode): no disponibles en la informacion proporcionada.

## Casos de uso

- Inferencia local en GPUs de gama alta para consumo: al ocupar 17,5 GB en disco y estar cuantizado a 4,38 bpw, el modelo puede cargarse en tarjetas con 24 GB de VRAM, como una RTX 4090, algo inviable para el modelo base en precision completa. Es adecuado para experimentacion y prototipado en estaciones de trabajo.
- Despliegue en servidores con VRAM limitada: en entornos donde no hay presupuesto para A100/H100 de 80 GB, la version EXL3 permite servir un modelo de 30B en GPUs de 24-48 GB con el runtime rexl3.
- Generacion de texto conversacional sin filtros: para casos de investigacion sobre sesgos, red teaming o generacion creativa sin restricciones de contenido, el sufijo "Uncensored" resulta relevante, siempre que se cumplan las condiciones de acceso gated y la legislacion aplicable.
- Evaluacion comparativa de tecnicas de cuantizacion: este checkpoint sirve como referencia para medir la degradacion de calidad de EXL3+SAGE a 4,38 bpw frente al modelo base, comparando perplejidad y calidad de generacion en tareas estandar.
- Fine-tuning ligero o adaptacion con LoRA: al ser un checkpoint cuantizado compatible con safetensors y la libreria rexl3, puede servir de punto de partida para adaptaciones de bajo rango, aunque la cuantizacion limita la precision efectiva del ajuste.
- Integracion en pipelines de generacion de codigo o documentacion tecnica: un modelo de 30B cuantizado a 4,38 bpw ofrece un equilibrio entre calidad y coste de despliegue para tareas de generacion de texto tecnico, siempre que se valide la calidad frente al modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 17,5 GB solo para los pesos en disco; en memoria, el checkpoint cuantizado a 4,38 bpw requiere del orden de 16-18 GB de VRAM para los pesos, mas el espacio para la cache KV, que depende de la longitud de contexto (no disponible).
- GPU recomendadas: RTX 4090 (24 GB) o superior para inferencia con contexto moderado; A100 40/80 GB, H100 o L40S para despliegues con contexto largo o mayor concurrencia.
- Cabe en consumer GPU: si, en GPUs de 24 GB como la RTX 4090 o la RTX 3090, siempre que se limite la longitud de contexto y el tamano de lote.
- Opciones de despliegue: la libreria declarada es rexl3, necesaria para cargar los pesos EXL3; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en la informacion proporcionada.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| r0b0tlab/Muse-Glimmer-1.5-30B-EXL3-SAGE-4.38bpw-Uncensored | 30B (base); 8.741.140.864 en metadatos cuantizados | no disponible | EXL3 + SAGE, 4,38 bpw | apache-2.0 | Gated en Hugging Face |
| meta-models/Muse-Glimmer-1.5-30B (modelo base) | 30B | no disponible | Precision completa (presumiblemente BF16/FP16) | no disponible | Referenciado como base_model en el Hub |
| Alternativas de 30B cuantizadas a 4 bits (p. ej. formatos GGUF Q4) | 30B | variable segun modelo | GGUF Q4_K_M y similares | variable | Publicas en Hugging Face |

La comparativa directa con modelos concretos no esta disponible en la informacion proporcionada. Frente al modelo base, esta version reduce el peso en disco a 17,5 GB y permite ejecucion en GPUs de 24 GB, a cambio de una perdida de precision no cuantificada en la informacion disponible. Frente a cuantizaciones GGUF de 4 bits, la diferencia principal es el formato y el runtime: EXL3 requiere la libreria rexl3, mientras que GGUF funciona con llama.cpp y Ollama.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al derivar de un modelo base sin documentacion de alineacion, los sesgos del modelo original se heredan.
- Riesgo de alucinacion: no cuantificado; la cuantizacion a 4,38 bpw puede incrementar ligeramente la tasa de errores respecto al modelo base, aunque no hay datos publicados.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no estan documentados en el Hub; el campo de idiomas esta vacio.
- Restricciones de licencia: la licencia declarada es apache-2.0, pero el modelo base meta-models/Muse-Glimmer-1.5-30B puede tener condiciones adicionales que deben verificarse antes de un uso comercial. El acceso esta restringido (gated) y requiere aceptar condiciones en Hugging Face.
- La variante "Uncensored" elimina o reduce el filtrado de seguridad del modelo original; su uso en produccion con usuarios finales puede implicar riesgos legales y de reputacion, y requiere controles adicionales.
- Dependencia del runtime rexl3: no se documenta compatibilidad con los motores de inferencia habituales (vLLM, llama.cpp, Ollama, TGI), lo que limita las opciones de despliegue.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de calidad o estabilidad.
- Los metadatos declaran 8.741.140.864 parametros para un modelo base de 30B, lo que sugiere pesos empaquetados o parcialmente compartidos; conviene verificar la correspondencia real con el modelo base antes de asumir equivalencia funcional.

## Enlaces

- Hugging Face: https://huggingface.co/r0b0tlab/Muse-Glimmer-1.5-30B-EXL3-SAGE-4.38bpw-Uncensored
- Modelo base referenciado: meta-models/Muse-Glimmer-1.5-30B (enlace no disponible en la informacion proporcionada)
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion proporcionada.
