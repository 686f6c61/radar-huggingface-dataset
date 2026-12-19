# prithivMLmods/Muse-Glimmer-1.5-30B-GGUF

## Resumen

Muse-Glimmer-1.5-30B-GGUF es la distribucion en formato GGUF del modelo Muse Glimmer 1.5, un transformer causal multimodal denso de aproximadamente 29,6 mil millones de parametros desarrollado por Meta Superintelligence Labs y publicado en diciembre de 2026. El modelo esta disenado para programacion autonoma, uso de herramientas y flujos de trabajo agenticos de larga duracion, con una ventana de contexto superior al millon de tokens y soporte de entradas de texto, imagen y video. Esta ficha concreta corresponde a la cuantizacion GGUF publicada por prithivMLmods, que incluye variantes desde 2 bits hasta BF16 completo.

La arquitectura combina 52 capas con atencion intercalada `[Local, Local, Local, Global]` (ventana deslizante de 2.048 tokens, 32 cabezas de consulta y 2 de clave-valor con GQA, FFN SwiGLU) con un codificador de percepcion ViT-G/14 de unos 1,8 mil millones de parametros capaz de procesar hasta 4.096 tokens visuales por imagen. El modelo se distribuye bajo licencia Apache 2.0 junto con borradores de decodificacion especulativa DFlash-2 de unos 2,8 mil millones de parametros, lo que permite acelerar la inferencia local de forma sin perdidas.

Su relevancia actual radica en que ofrece capacidades de agente y vision en hardware de consumo, con trazas de razonamiento mas cortas que modelos comparables (66,2K tokens de salida por tarea frente a 110K-205K) y variantes cuantizadas NVFP4 e INT4/INT8 con perdidas de precision declaradas del 1,3% y el 2,0% respectivamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso multimodal con atencion intercalada `[Local, Local, Local, Global]` y encoder ViT-G/14 |
| Parametros totales | 27.854.794.240 (segun metadatos del Hub; ~29,6B segun la model card) |
| Parametros activos | No aplica (modelo denso; la etiqueta `mixture-of-experts` aparece en los tags del Hub pero la model card lo describe como denso) |
| Longitud de contexto | 1M+ tokens |
| Tipos de cuantizacion | BF16, NVFP4, INT4, INT8 (variantes oficiales); GGUF: IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, IQ4_NL, Q2_K, NVFP4, BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo es un transformer causal denso de 52 capas que intercala tres capas de atencion local con ventana deslizante de 2.048 tokens por cada capa de atencion global, usando 32 cabezas de consulta y 2 de clave-valor (GQA) y FFN con activacion SwiGLU. El componente multimodal es un encoder ViT-G/14 de aproximadamente 1,8 mil millones de parametros que admite hasta 4.096 tokens visuales por imagen. La ventana de contexto supera el millon de tokens, lo que habilita tareas agenticas de larga duracion con historial extenso.

La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Si se documenta el uso de cuantizacion consciente de cuantizacion (QAD) para las variantes NVFP4 e INT4/INT8, con perdidas medias de precision del 1,3% y el 2,0% respectivamente. La innovacion destacada es DFlash-2, un borrador de difusion por bloques para decodificacion especulativa que predice un bloque completo de tokens candidatos en un solo paso hacia adelante; el modelo objetivo verifica el bloque en un paso, de modo que la decodificacion es sin perdidas (la salida greedy coincide exactamente con la del objetivo y el muestreo preserva su distribucion). El borrador se distribuye como archivo GGUF separado y se carga con `-md` / `--model-draft` / `--spec-draft-model` y `--spec-type draft-dflash` en llama.cpp.

## Capacidades

- Generacion de texto conversacional y razonamiento con modo de pensamiento configurable (niveles de esfuerzo, incluido `xhigh`).
- Comprension de imagenes y video (pipeline `image-text-to-text`, hasta 4.096 tokens visuales por imagen).
- Generacion de codigo y programacion autonoma en entornos reales (DeepSWE v1.1, Terminal-Bench 4.1).
- Uso de herramientas y llamadas a funciones con secuencias de tool-call mas concisas que la version anterior.
- Flujos agenticos de multiples pasos y tareas de larga duracion gracias al contexto de 1M+ tokens.
- Navegacion web y busqueda profunda (DeepSearchQA, Agent's Last Exam).
- Automatizacion de escritorio y entornos de sistema operativo (OSWorld v2.1).
- Decodificacion especulativa sin perdidas mediante el borrador DFlash-2 incluido.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Programacion autonoma en produccion: el modelo puede resolver tareas de ingenieria de software de extremo a extremo (74,1 en DeepSWE v1.1) y ejecutar comandos en terminal (34,9 en Terminal-Bench 4.1), integrándose en pipelines de CI/CD para correccion de fallos y generacion de parches.
- Agentes de navegacion y busqueda profunda: con 90,7 en DeepSearchQA y contexto de 1M+ tokens, es adecuado para investigacion web multi-paso que acumula muchas fuentes antes de sintetizar.
- Automatizacion de escritorio: 32,1 en OSWorld v2.1 lo situa como candidato para agentes que operan interfaces graficas en tareas de oficina repetitivas.
- Analisis de documentos e imagenes: el encoder ViT-G/14 con hasta 4.096 tokens visuales permite extraer informacion de capturas, diagramas y tablas dentro de un flujo conversacional.
- Revision de video: 66,0 en VideoMME v2 lo hace util para resumen y preguntas sobre grabaciones, con la ventaja de ejecutarse en local.
- Asistentes de codigo en estacion de trabajo: las variantes IQ4_NL (16 GB) y NVFP4 (16,4 GB) caben en GPUs de consumo de gama alta y permiten un asistente privado sin enviar codigo a la nube.
- Despliegue con requisitos de seguridad: el bajo indice de exito de ataques de inyeccion de prompt (1,3% pass@5 en Siren AgentDojo) resulta relevante para agentes expuestos a contenido no confiable.

## Benchmarks y rendimiento

Resultados declarados en la model card con esfuerzo de razonamiento `xhigh`:

| Benchmark | Resultado |
|---|---|
| Artificial Analysis Intelligence Index v5.0.2 | 34 |
| DeepSWE v1.1 | 74,1 |
| DeepSearchQA | 90,7 |
| AutomationBench | 65,0 |
| Agent's Last Exam v1.1 | 39,7 |
| Terminal-Bench 4.1 | 34,9 |
| OSWorld v2.1 | 32,1 |
| MMMU Pro | 80 |
| VideoMME v2 | 66,0 |
| Siren AgentDojo (attack pass@5) | 1,3% |

Coste de razonamiento: 66,2K tokens de salida por tarea, frente a 110K-205K de modelos comparables. Perdida de precision de las cuantizaciones: 1,3% media en NVFP4 y 2,0% en INT4/INT8. No se han publicado resultados de benchmarks para las variantes GGUF concretas en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin contar KV cache ni el borrador DFlash-2 de ~2,8B):
  - BF16: 55,7 GB.
  - NVFP4: 16,4 GB (requiere aceleradores NVIDIA Blackwell: RTX Pro 6000, serie RTX 50, B200, B300, con soporte del motor de inferencia).
  - IQ4_NL: 16 GB (recomendada por el autor).
  - IQ3_M: 12,8 GB; IQ3_S: 12,5 GB; IQ3_XS: 12 GB; IQ3_XXS: 11,1 GB.
  - Q2_K: 10,7 GB; IQ2_M: 9,85 GB; IQ2_S: 9,13 GB; IQ2_XS: 8,71 GB; IQ2_XXS: 7,96 GB.
- GPU recomendadas: B200, B300 y RTX Pro 6000 para NVFP4; A100/H100 para BF16 o INT8; RTX 4090 (24 GB) para IQ4_NL o IQ3_M con margen para contexto moderado.
- Cabe en GPU de consumo: si, con cuantizaciones de 4 bits o inferiores en tarjetas de 16-24 GB; las variantes de 2 bits permiten incluso 12 GB, con perdida de calidad notable.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`), Ollama, text-generation-inference, Transformers, `muse-inference` y runtimes compatibles con endpoints. La decodificacion especulativa DFlash-2 se activa en llama.cpp con `--spec-type draft-dflash`.
- Latencia y throughput: no disponibles. La model card solo indica que DFlash-2 acelera la inferencia local sin perdidas.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. La model card menciona modelos de referencia con costes de razonamiento de 110K-205K tokens por tarea, pero no los identifica ni aporta cifras comparativas.

## Limitaciones y advertencias

- Las variantes de 2 bits (IQ2_XXS a IQ2_M) y Q2_K tienen perdida de calidad reconocida por el autor; no son adecuadas para tareas agenticas exigentes.
- El formato NVFP4 solo ofrece ventajas reales en hardware NVIDIA Blackwell; en otras GPUs puede degradar el rendimiento o no estar soportado.
- La cuantizacion GGUF no ha sido evaluada con benchmarks en la informacion disponible; los resultados de la model card corresponden al modelo base.
- El borrador DFlash-2 anade ~2,8B parametros de VRAM adicional y requiere un runtime con soporte de `--spec-type draft-dflash`.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; como modelo generativo de 30B es esperable en tareas abiertas.
- Sesgos conocidos: no documentados.
- Idiomas soportados: no disponibles; no se garantiza cobertura multilingue.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin restricciones de copyleft, pero conviene revisar las condiciones del modelo base.
- La etiqueta `mixture-of-experts` del Hub contradice la descripcion de la model card (modelo denso); conviene verificar la arquitectura real antes de planificar el despliegue.
- El repositorio ocupa 546,2 GB por incluir todas las cuantizaciones; descargar solo el archivo necesario.

## Enlaces

- Repositorio GGUF: https://huggingface.co/prithivMLmods/Muse-Glimmer-1.5-30B-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Archivo BF16: https://huggingface.co/prithivMLmods/Muse-Glimmer-1.5-30B-GGUF/blob/main/Muse-Glimmer-1.5-30B.BF16.gguf
- Archivo NVFP4: https://huggingface.co/prithivMLmods/Muse-Glimmer-1.5-30B-GGUF/blob/main/Muse-Glimmer-1.5-30B.NVFP4.gguf
- Archivo IQ4_NL: https://huggingface.co/prithivMLmods/Muse-Glimmer-1.5-30B-GGUF/blob/main/Muse-Glimmer-1.5-30B.IQ4_NL.gguf
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion proporcionada.
