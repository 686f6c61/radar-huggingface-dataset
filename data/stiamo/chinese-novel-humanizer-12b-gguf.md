# STIAMO/Chinese-Novel-Humanizer-12B-GGUF

## Resumen

Chinese-Novel-Humanizer-12B-GGUF es la distribucion cuantizada en formato GGUF del modelo STIAMO/Chinese-Novel-Humanizer-12B, desarrollado por STIAMO junto con AIM Lab (HNFNU). Se trata de un modelo especializado en la reescritura y "humanizacion" de prosa de ficcion china, es decir, transformar texto generado por IA en texto que imite el ritmo, la longitud de frase y las caracteristicas estilisticas de la escritura humana, con el objetivo declarado de mejorar la robustez frente a detectores de contenido generado por IA (AIGC).

El modelo parte de una base Gemma-4 (segun los tags y la referencia a compilaciones compatibles con Gemma-4 en llama.cpp) y cuenta con 11.907.350.576 parametros totales (aproximadamente 12B), empaquetados en cuantizacion Q5_K_M de 7,960 GiB. Su proposito es muy concreto: pulir prosa de novelas chinas de formato largo manteniendo la similitud semantica con el borrador original y ajustando metricas de estilo como la longitud media de frase o el porcentaje de fragmentos muy cortos.

La relevancia de esta release radica en que permite ejecutar el modelo con offload completo en GPU (`-ngl 99`) en una unica GPU de consumo de 16 GB (RTX 5060 Ti 16GB, RTX 4080 16GB) con contexto de 8192 tokens, algo que la version completa en BF16 (23,9 GB) no permite. La licencia heredada es Gemma Terms of Use y los idiomas soportados son chino (zh) e ingles (en).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basado en Gemma-4 (según tags y compilaciones compatibles); detalles internos no disponibles |
| Parametros totales | 11.907.350.576 (aprox. 12B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 8192 tokens (configuracion recomendada en llama-server) |
| Tipos de cuantizacion | Q5_K_M (unico archivo publicado en este repo) |
| Idiomas soportados | zh, en |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | GGUF (pesos completos BF16 en el repo base) |

## Arquitectura y entrenamiento

La model card describe el modelo como resultado de un proceso de "Frontier Gated Reinforcement Learning" (arquitectura RL S6 Pareto), aplicado sobre una base Gemma-4, con un pipeline de dos etapas: fusion completa en BF16 y posterior cuantizacion a Q5_K_M. El repositorio incluye metadatos de procedencia de cuantizacion (`export_manifest.json`) y una huella exacta del formato de prompt (`prompt_format.json`), lo que sugiere un ajuste fino orientado a una tarea de reescritura con formato de completado crudo (raw completion, `chat=false`).

No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas como RLHF, DPO o decodificacion especulativa. La innovacion tecnica destacable es el enfoque de RL con compuertas (gated RL) orientado a optimizar simultaneamente metricas de deteccion de IA, similitud semantica (BGE-M3) y metricas de ritmo de prosa (longitud de frase y proporcion de fragmentos cortos), buscando un punto Pareto entre humanizacion y fidelidad al original.

## Capacidades

- Reescritura y humanizacion de prosa de ficcion china de formato largo, manteniendo la similitud semantica con el borrador original.
- Ajuste de metricas estilisticas: longitud media de frase cercana a la humana (35,4 frente a 35,8 humano en el benchmark publicado) y control de fragmentos muy cortos (<6 caracteres).
- Generacion de texto en chino e ingles.
- Formato de completado crudo (no conversacional): requiere plantilla `instr + "\n\n" + draft + "\n\n### Rewritten:\n\n"` con `chat=false`.
- Compatible con llama.cpp y Ollama mediante el Modelfile incluido.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Pulido de novelas chinas generadas por IA: el modelo reescribe capitulos completos en pasadas de 900-1.100 caracteres chinos, ajustando el ritmo de frase para que se acerque al de un autor humano, lo que resulta adecuado por su entrenamiento especifico en esta tarea.
- Investigacion en robustez de deteccion AIGC: permite generar variantes humanizadas de un corpus para evaluar la resistencia de clasificadores como AnxBERT o zhv3, gracias a que la model card publica metricas de ASR y AUROC.
- Edicion asistida de ficcion en estudios editoriales pequenos: con una unica GPU de 16 GB se puede desplegar un servicio local con llama-server en el puerto indicado y procesar borradores por lotes.
- Prototipado en estaciones de trabajo con GPU de consumo: al caber en RTX 4080 o RTX 5060 Ti con offload completo, sirve para experimentar con prompts y temperaturas sin infraestructura de centro de datos.
- Evaluacion comparativa de tecnicas de humanizacion: su punto Pareto documentado frente al humanizer upstream (jialinyyzz/humanizer) lo hace util como referencia en estudios de estilo.
- Despliegue con Ollama para pruebas rapidas: el Modelfile.Q5_K_M permite crear el modelo con un solo comando y validar la plantilla de prompt antes de integrarlo en un pipeline mayor.

## Benchmarks y rendimiento

Resultados publicados en la model card (BF16, T=1.0, novelas chinas de formato largo sin fuga de datos, n=49):

| Modelo (BF16, T=1.0) | AnxBERT AI↓ (ASR↑ / AUROC↓) | zhv3 AI↓ (ASR↑) | BGE-M3 Sim↑ | Anchor↑ | SentLen (humano 35,8) | <6ch↓ (humano 6,9%) |
|---|---:|---:|---:|---:|---:|---:|
| raw_ai | 60,2% (32,6% / 0,964) | 85,6% (8,2%) | 1,000 | 100,0% | 26,2 | 7,1% |
| jialinyyzz/humanizer (upstream) | 9,5% (98,0% / 0,463) | 31,8% (77,6%) | 0,975 | 100,0% | 15,1 (fragmentado) | 16,3% (2,4x humano) |
| Chinese-Novel-Humanizer-12B (este modelo) | 15,7% (91,8% / 0,569) | 23,9% (83,7%) | 0,950 | 100,0% | 35,4 (equiparable a humano) | 7,6% (equiparable a humano) |

Los benchmarks completos de 4 divisiones y las auditorias en vivo de Tencent Zhuque se remiten al repositorio BF16 del modelo base; no se incluyen en este repo GGUF.

## Requisitos de hardware

- VRAM estimada: aproximadamente 9,5-11 GB con contexto de 8192 tokens usando Q5_K_M (7,960 GiB de pesos).
- GPU recomendadas: RTX 5060 Ti 16GB, RTX 4080 16GB para offload completo; cualquier GPU con al menos 16 GB de VRAM.
- Cabe en GPU de consumo: si, en modelos de 16 GB; en GPUs de 12 GB requeriria reducir contexto o usar offload parcial.
- Opciones de despliegue: llama.cpp (`llama-server` con `-ngl 99 -c 8192`), Ollama (mediante Modelfile.Q5_K_M); no se mencionan vLLM ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Chinese-Novel-Humanizer-12B-GGUF (este) | ~12B | 8192 | Humanizacion de ficcion china via RL | gemma | GGUF Q5_K_M en HF |
| jialinyyzz/humanizer (upstream) | no disponible | no disponible | Humanizacion de texto | no disponible | referenciado en benchmarks |
| Gemma-4 base | no disponible | no disponible | Modelo generalista | gemma | no disponible en esta informacion |

La comparativa se limita a los datos publicados; no se dispone de especificaciones tecnicas detalladas de las alternativas para comparar parametros o contexto.

## Limitaciones y advertencias

- Especializado en un unico dominio (ficcion china); su rendimiento fuera de ese ambito no esta documentado.
- Requiere formato de completado crudo (`chat=false`) y una plantilla exacta; usarlo como modelo conversacional puede degradar la calidad.
- Temperaturas fuera de `temperature=1.0, top_p=0.95, top_k=0` no estan validadas.
- Los capitulos largos deben dividirse en pasadas de 900-1.100 caracteres chinos; no se garantiza coherencia en contextos mas largos.
- Riesgo de alucinacion y de deriva semantica: la similitud BGE-M3 baja a 0,950 frente a 1,000 del original, por lo que puede alterar matices del texto.
- Licencia Gemma Terms of Use: revisar restricciones de uso comercial antes de desplegar en produccion.
- El autor advierte explicitamente contra el uso para fraude academico; su uso previsto es pulido de prosa creativa e investigacion en robustez de deteccion AIGC.
- No se documentan sesgos especificos ni evaluaciones de seguridad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/STIAMO/Chinese-Novel-Humanizer-12B-GGUF
- Repositorio base BF16: https://huggingface.co/STIAMO/Chinese-Novel-Humanizer-12B
- Licencia: https://huggingface.co/STIAMO/Chinese-Novel-Humanizer-12B-GGUF/blob/main/LICENSE
- Model card en chino: https://huggingface.co/STIAMO/Chinese-Novel-Humanizer-12B-GGUF/blob/main/README_ZH.md
- AIM Lab | HNFNU: https://aim-lab.cn/cn/
