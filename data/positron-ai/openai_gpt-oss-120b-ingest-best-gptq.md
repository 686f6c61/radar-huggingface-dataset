# positron-ai/openai_gpt-oss-120b-ingest-best-gptq

## Resumen

`positron-ai/openai_gpt-oss-120b-ingest-best-gptq` es una cuantizacion GPTQ de 4 bits del modelo `openai/gpt-oss-120b` de OpenAI, publicada por Positron AI. No se trata de un modelo nuevo, sino de un artefacto derivado cuyo proposito es servir inferencia sobre la infraestructura FPGA de Positron mediante su runtime propietario `tron`, priorizando la fidelidad del runtime y el despliegue en FPGA por encima de la portabilidad general a GPU.

El modelo base es un transformer de tipo mezcla de expertos (MoE) con 116.829.156.672 parametros totales segun los pesos safetensors del repositorio. La cuantizacion reduce los pesos a 4 bits con tamano de grupo 64, cuantizacion simetrica y sin `desc_act`, manteniendo las activaciones sin cuantizar. El repositorio ocupa 64,9 GB.

La relevancia de esta ficha es acotada: el artefacto esta pensado para un runtime y hardware concretos (tron sobre FPGA), no para inferencia general en GPU. La model card declara explicitamente que no se publican metricas de calidad ni de rendimiento, y que la validacion se gestiona internamente. Para despliegues convencionales conviene evaluar el modelo original u otras cuantizaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | transformer MoE (heredada de openai/gpt-oss-120b) |
| Parametros totales | 116.829.156.672 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GPTQ 4-bit, grupo 64, simetrica, sin desc_act, damp 0,05 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (GPTQ), libreria transformers |

## Arquitectura y entrenamiento

El artefacto no aporta informacion sobre la arquitectura interna ni sobre el entrenamiento del modelo base; solo se indica que deriva de `openai/gpt-oss-120b`, un modelo de mezcla de expertos segun la metadata de cuantizacion (se mencionan 64 expertos por token como parametro de calibracion). Los pesos originales estan en bf16 y esta build los convierte a 4 bits mediante GPTQ.

La cuantizacion se realizo con GPTQModel 5.8.0, transformers 4.57.6, torch 2.9.1 y CUDA 12.8, usando un dataset de calibracion mixto y multironda de 128 muestras con longitud de secuencia 1024. Solo se cuantizan los pesos; las activaciones permanecen sin cuantizar. No se documentan innovaciones adicionales ni detalles sobre RLHF, DPO o composicion del dataset de entrenamiento original.

## Capacidades

- Generacion de texto conversacional (pipeline `text-generation`).
- Razonamiento y codigo: capacidades heredadas del modelo base, no verificadas en esta build.
- Tool calling y function calling: no documentado en esta model card.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (modo thinking, vision, audio): no documentadas.
- Etiquetas `endpoints_compatible` en la metadata, lo que sugiere compatibilidad con endpoints de inferencia.

## Casos de uso

- Despliegue en infraestructura FPGA de Positron: es el unico escenario para el que el autor declara que el artefacto esta optimizado, usando el runtime `tron` y la ruta de ingest-serving.
- Evaluacion de fidelidad de runtime: util para comparar el comportamiento del modelo cuantizado frente al original en el entorno tron antes de produccion.
- Prototipado de pipelines conversacionales en hardware no GPU: permite ejecutar un modelo de 116.000 millones de parametros en FPGA con pesos de 4 bits.
- Investigacion sobre cuantizacion GPTQ en modelos MoE: el artefacto documenta parametros concretos (grupo 64, simetrica, 128 muestras de calibracion) utiles para reproducir o comparar metodologias.
- Pruebas de compatibilidad con transformers: al publicarse con `library_name: transformers`, sirve para validar carga y ejecucion en dicho ecosistema.
- Benchmarking interno de calidad tras cuantizacion: aunque el autor no publica metricas, el artefacto permite medir perplexity o KL-divergence frente al modelo base en entornos propios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no reporta metricas de rendimiento ni de calidad (ni KL-divergence, ni accuracy, ni perplexity).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el artefacto esta orientado a FPGA, no a GPU.
- GPU recomendadas: no aplica segun el autor; para GPU conviene usar el modelo original u otras cuantizaciones.
- Compatibilidad con GPU de consumo: no confirmada; el repositorio pesa 64,9 GB, por lo que no cabe en GPUs de consumo habituales sin tecnicas adicionales.
- Opciones de despliegue: runtime `tron` sobre FPGA (objetivo principal); compatibilidad con vLLM, llama.cpp, Ollama o TGI no documentada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| positron-ai/openai_gpt-oss-120b-ingest-best-gptq | 116,8 B (MoE) | no disponible | GPTQ 4-bit | apache-2.0 | Hugging Face, orientado a FPGA/tron |
| openai/gpt-oss-120b (base) | 116,8 B (MoE) | no disponible | bf16 | apache-2.0 | Hugging Face |
| Otras cuantizaciones de gpt-oss-120b | 116,8 B (MoE) | no disponible | GGUF/AWQ/GPTQ segun build | apache-2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- El artefacto esta optimizado para el runtime `tron` y FPGA de Positron; su uso en GPU puede no ofrecer el rendimiento o la fidelidad esperados.
- No se publican metricas de calidad tras la cuantizacion, por lo que el impacto en precision es desconocido.
- La cuantizacion a 4 bits puede degradar tareas sensibles (matematicas, codigo, razonamiento largo) respecto al modelo en bf16.
- Riesgo de alucinacion inherente al modelo base; no mitigado ni evaluado en esta build.
- Sesgos conocidos: no documentados en la informacion disponible.
- Idiomas soportados: no disponibles; no se puede garantizar cobertura multilingue.
- Longitud de contexto: no disponible, lo que dificulta planificar cargas de contexto largo.
- Licencia apache-2.0, pero se mantienen las restricciones de uso del modelo original de OpenAI.
- Solo 160 descargas y 0 likes en el momento de la consulta: ecosistema de validacion muy limitado.

## Enlaces

- Hugging Face: https://huggingface.co/positron-ai/openai_gpt-oss-120b-ingest-best-gptq
- Modelo base: https://huggingface.co/openai/gpt-oss-120b
