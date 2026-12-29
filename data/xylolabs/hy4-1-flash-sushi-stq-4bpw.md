# Xylolabs/Hy4.1-flash-Sushi-STQ-4bpw

## Resumen

Hy4.1-flash-Sushi-STQ-4bpw es una cuantización de 4 bits por peso (4 bpw) del modelo multimodal Hy4.1-flash de Tencent, distribuida por Xylolabs en el formato Sushi de su herramienta de inferencia `beamivalice/sushi`. El paquete incluye los pesos del modelo base con visión, las tablas Engram en SSD y el drafter DFly2.1 para decodificación especulativa, ocupando 146,0 GB en disco. El modelo base es un transformer MoE híbrido de 220.000 millones de parámetros totales (64.000 millones corresponden a parámetros Engram) con 12.000 millones de parámetros activos por token, ventana de contexto nativa de hasta 1M de tokens y entrada conjunta de texto e imagen.

La cuantización emplea el formato STQ (Sushi) a 4 bpw con precisión de 8 bits en los tensores cuantizados, e incluye los pesos de visión necesarios para trabajar con `pipeline: image-text-to-text`. Xylolabs publica métricas de divergencia KL frente a los pesos BF16 originales de Tencent (0,0167 en respuestas propias; 0,0295 en el conjunto held-out; 0,0316 en WikiText-2; 0,0176 en modo thinking) y un top-1 del 95,82 %, lo que permite cuantificar la degradación respecto al modelo completo.

Es relevante ahora porque reduce los requisitos de memoria de un modelo de 220.000 millones de parámetros hasta un pack de 146 GB (81,3 GB de pesos activos en memoria más 64,7 GB de tablas Engram en SSD), haciendo viable la inferencia de un modelo multimodal con ventana de contexto muy larga en hardware de consumo o nodos individuos con almacenamiento NVMe, a cambio de una licencia de uso personalizada y restringida.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido (42 capas: 1 capa densa + 41 capas MoE) con identity Hyper-Connections (iHC) y tablas Engram; encoder de visión SigLIP2-So400m-Patch16-Res512 con proyector MLP |
| Parámetros totales | 220B (incluyendo 64B de parámetros Engram) |
| Parámetros activos | 12B por token |
| Longitud de contexto | Hasta 1M tokens (nativa) |
| Tipos de cuantización | STQ 4bpw (8-bit); otros formatos disponibles en repos separados: GGUF, NVFP4, INT4, MLX 4-bit, EXL3 3.0bpw, Basalt, Strata |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | Otra: Tencent Hy License, Version 1.0 |
| Formato de pesos | safetensors (formato Sushi, 41 archivos de capa `model-layer-01` a `model-layer-41` + pesos de visión + drafter DFly2.1 + tablas Engram) |

Datos adicionales: tamaño del repositorio 146,0 GB; idioma en tags: en, zh; pipeline: image-text-to-text; base model: tencent/Hy4.1-flash (commit 0db3696).

## Arquitectura y entrenamiento

El backbone de lenguaje de Hy4.1-flash tiene 42 capas: una capa densa de feed-forward y 41 capas MoE, con identity Hyper-Connections (iHC) para el flujo de información entre capas. El tamaño total es de 220.000 millones de parámetros, de los cuales 64.000 millones corresponden a tablas Engram (almacenadas en SSD en el pack Sushi, con 64,7 GB), dejando 12.000 millones de parámetros activos por token. El modelo acepta texto e imagen de forma nativa: el encoder de visión SigLIP2-So400m-Patch16-Res512 se conecta al backbone mediante un proyector MLP. La model card del original menciona además un módulo adicional (no detallado en la información disponible: la descripción se corta en "a built-in 5-laye...").

La cuantización Sushi-STQ usa 4 bits por peso y 8 bits de precisión en los tensores cuantizados. Xylolabs midió la divergencia KL frente a los pesos BF16 de Tencent: 0,0167 en respuestas propias, 0,0316 en WikiText-2, 0,0295 en held-out y 0,0176 en modo thinking, con un top-1 del 95,82 %. El pack incluye el drafter DFly2.1 para decodificación especulativa. No se dispone de información sobre el volumen de tokens de entrenamiento, composición del dataset ni etapas de RLHF/DPO en la documentación proporcionada.

## Capacidades

- Generación de texto y razonamiento conversacional en inglés y chino.
- Comprensión de imágenes (image-text-to-text) con salidas en texto, mediante el encoder SigLIP2 y el proyector MLP.
- Modo thinking: la card reporta métricas específicas de "Thinking", lo que confirma soporte de razonamiento extendido (etiquetas think).
- Uso en flujos de trabajo de conocimiento cotidiano, desarrollo frontend y computer use, según las secciones de la model card original.
- Ventana de contexto de hasta 1M de tokens, útil para documentos y conversaciones largas.
- Decodificación especulativa mediante el drafter DFly2.1 incluido.
- No se proporciona información sobre tool calling, function calling, soporte de agentes multi-paso, audio u otras capacidades adicionales.

## Casos de uso

- Análisis de documentos extensos: con 1M de tokens de contexto, el modelo puede ingerir manuales técnicos, expedientes completos o informes financieros y responder preguntas sobre ellos; la cuantización a 4 bpw reduce el coste de memoria a 81,3 GB de pesos activos más 64,7 GB de tablas Engram en SSD.
- Desarrollo frontend asistido: la card menciona mejoras específicas en desarrollo frontend; el modelo puede generar y revisar código de interfaz a partir de capturas de pantalla, aprovechando la entrada de imagen.
- Automatización de computer use: la card cita "computer use" como área de mejora; el modelo puede interpretar capturas de pantalla y proponer acciones sobre interfaces.
- Asistente bilingüe inglés-chino: el modelo soporta en y zh nativamente, adecuado para atención al cliente o soporte técnico internacional; el modo thinking permite respuestas más razonadas cuando se requiere.
- Pipelines de razonamiento acelerado: el drafter DFly2.1 incluido y la decodificación especulativa permiten servir respuestas con menor latencia que un modelo no cuantizado del mismo tamaño.
- Despliegue en un equipo con GPU de 24 GB y 64 GB de RAM: Xylolabs recomienda en ese caso usar la variante GGUF IQ3_XXS de su repo hermano; en 32 GB, IQ3_S. Esto convierte el modelo en una opción para prototipado local sin clúster.

## Benchmarks y rendimiento

Xylolabs publica métricas de cuantización (divergencia KL frente a BF16 de Tencent; menor es mejor):

| Cuantización | Tamaño | KL respuestas propias | KL WikiText-2 | KL held-out | KL thinking | Top-1 (%) |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs 4 bpw | 146,0 GB | 0,0167 | 0,0316 | 0,0295 | 0,0176 | 95,82 |

La card menciona además que otro pack público del mismo tamaño está más cerca del original (KL media 0,022 frente a 0,024 en la versión anterior del changelog). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- Memoria: los pesos activos requieren 81,3 GB de memoria; las tablas Engram en SSD ocupan 64,7 GB del descargado (146,0 GB totales), por lo que el almacenamiento NVMe es parte del requisito.
- GPU de 24 GB: la card indica que para 24 GB de VRAM con 64 GB de RAM se use la variante GGUF IQ3_XXS de los archivos GGUF de Xylolabs; no recomienda esta cuantización de 4 bpw en ese caso.
- GPU de 32 GB: la card sugiere IQ3_S (calculado, no ejecutado).
- No se especifican GPU concretas (A100, H100, RTX 4090) ni VRAM exacta para el pack de 4 bpw más allá de los 81,3 GB de pesos activos.
- Despliegue: Sushi v2.0.0-preview2 (`sushi run ./Hy4.1-flash-Sushi-STQ-4bpw --ctx-size 4096`); el modelo base soporta marcos como vLLM, SGLang y Transformers (mencionados en la card de Tencent) para versiones no cuantizadas en Sushi; no se confirma compatibilidad de este pack STQ con dichos marcos.
- Latencia y throughput: no disponibles; el pack incluye el drafter DFly2.1 para decodificación especulativa.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Hy4.1-flash-Sushi-STQ-4bpw (este) | 220B (64B Engram) | 12B/token | 1M | en, zh | Tencent Hy License 1.0 | Hugging Face (95 descargas) |
| tencent/Hy4.1-flash (BF16 original) | 220B (64B Engram) | 12B/token | 1M | en, zh | Tencent Hy License 1.0 | Hugging Face, ModelScope, AtomGit |
| Xylolabs Hy4.1-flash-GGUF (IQ3_XXS/IQ3_S) | 220B | 12B/token | no disponible | en, zh | Tencent Hy License 1.0 | Hugging Face |
| Xylolabs Hy4.1-flash-NVFP4 / INT4 / MLX / EXL3 / Basalt / Strata | 220B | 12B/token | no disponible | en, zh | Tencent Hy License 1.0 | Hugging Face |

La comparativa con modelos de otros autores no está disponible en la información proporcionada.

## Limitaciones y advertencias

- La cuantización introduce degradación: KL de 0,0295 en held-out y 0,0316 en WikiText-2 respecto a BF16; no es idéntica al modelo original.
- La licencia es la Tencent Hy License, Version 1.0 (no es Apache ni MIT); pueden existir restricciones para uso comercial, redistribución o despliegue en servicios; consulte LICENSE y NOTICE antes de usarlo en producción.
- Idiomas limitados a inglés y chino según los tags y la card; el soporte de castellano no está confirmado.
- El pack depende de la herramienta Sushi v2.0.0-preview2 y de la infraestructura de tablas Engram en SSD; la portabilidad a otros frameworks de inferencia (vLLM, llama.cpp, Ollama, TGI) no está documentada para este formato.
- Los 64,7 GB de tablas Engram requieren almacenamiento SSD; los 81,3 GB de pesos activos exigen una GPU de gama alta o desbordamiento a RAM.
- Riesgo de alucinación inherente a modelos de lenguaje; no se han publicado evaluaciones de sesgos ni de seguridad en la información disponible.
- La descarga original se actualizó el 2026-12-27 (41 archivos de capa reemplazados); verifique que dispone de la versión posterior a esa fecha.
- No se dispone de información sobre tool calling, agentes o evaluación de capacidades multimodales detalladas.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Hy4.1-flash-Sushi-STQ-4bpw
- Modelo base: https://huggingface.co/tencent/Hy4.1-flash
- Model card en chino: https://huggingface.co/tencent/Hy4.1-flash/blob/main/README_CN.md
- Sushi: https://github.com/beamivalice/sushi
- Sushi v2.0.0-preview2: https://github.com/beamivalice/sushi/releases/tag/v2.0.0-preview2
- Documentación de Sushi (Engram): https://github.com/beamivalice/sushi/blob/6be1b1a7e1c108a7e3c2ab96357de63ccc53f5b2/docs/usage.md#engram-settings
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/hy4.1-flash-sushi-stq-4bpw/
- Benchmarks del pack: https://huggingface.co/Xylolabs/Hy4.1-flash-Sushi-STQ-4bpw/blob/main/BENCHMARKS.md
- Otros formatos: GGUF https://huggingface.co/Xylolabs/Hy4.1-flash-GGUF · NVFP4 https://huggingface.co/Xylolabs/Hy4.1-flash-NVFP4 · INT4 https://huggingface.co/Xylolabs/Hy4.1-flash-INT4 · MLX https://huggingface.co/Xylolabs/Hy4.1-flash-MLX-4bit · EXL3 https://huggingface.co/Xylolabs/Hy4.1-flash-EXL3-3.0bpw · Basalt https://huggingface.co/Xylolabs/Hy4.1-flash-Basalt · Strata https://huggingface.co/Xylolabs/Hy4.1-flash-Strata
- Web oficial de Hy4.1-flash: https://hy.tencent.ai/research/hy4-flash
- GitHub de Tencent Hunyuan Hy4.1-flash: https://github.com/Tencent-Hunyuan/Hy4.1-flash
- ModelScope: https://modelscope.cn/models/Tencent-Hunyuan/Hy4.1-flash
- AtomGit: https://ai.gitcode.com/tencent_hunyuan/Hy4.1-flash
- Repositorio tensix-bfp-gptq de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
