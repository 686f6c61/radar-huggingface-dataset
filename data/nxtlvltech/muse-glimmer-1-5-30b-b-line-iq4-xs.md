# nxtlvltech/Muse-Glimmer-1.5-30B-B-Line-IQ4-XS

## Resumen

Muse-Glimmer-1.5-30B-B-Line-IQ4-XS es una cuantización de 4 bits en formato ggml IQ4_XS (4.251 bits por peso) del modelo Muse-Glimmer-1.5-30B de Meta Superintelligence Labs, publicada por el usuario nxtlvltech. El pack contiene únicamente la parte de texto del modelo (418 módulos lineales de texto, sin torre de visión ni drafter DFlash-2), construido a partir del checkpoint BF16 original.

El interés de esta publicación no está en el modelo base, sino en la metodología de cuantización: el autor la presenta como su referencia de calidad entre las variantes de 4 bits medidas, con la menor divergencia KL respecto a BF16 (0.0215) y un 10/10 en las pruebas semánticas de referencia. Sin embargo, el propio autor advierte de que este pack todavía no es ejecutable en GPU Arc porque falta un kernel denso de decodificación/GEMV para IQ4_XS en la línea B-Line; la ruta GPU utiliza en su lugar el pack W4-g32.

El repositorio ocupa 14.8 GB y se distribuye como safetensors por capas (embed, norm y layer-000 a layer-051) junto con config.json, manifest.json, tokenizer, plantilla de chat, configuración de generación y sumas SHA256. No se dispone de información sobre pipeline, idiomas soportados ni parámetros detallados del modelo base en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (detalles de arquitectura del modelo base no disponibles); cuantización ggml IQ4_XS con tablas de decodificación IQ de B-Line |
| Parametros totales | No disponible (el nombre indica 30B; el pack contiene 418 módulos lineales de texto) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | IQ4_XS, 4.251 bpw, bloques ggml `<module>.iq_blocks` |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (modelo base Muse-Glimmer-1.5-30B, Meta Superintelligence Labs); obra derivada, ver NOTICE y LICENSE |
| Formato de pesos | safetensors por capas (embed.safetensors, norm.safetensors, layer-000..051.safetensors), config.json, manifest.json (esquema muse-quant-pack-v1), tokenizer, chat template, generation config, SHA256SUMS |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna del modelo base Muse-Glimmer-1.5-30B (número de capas, tipo de atención, datos de entrenamiento, uso de RLHF/DPO, etc.). Lo que sí se detalla es el proceso de cuantización: el pack se construyó a partir del checkpoint BF16 aplicando el códec ggml IQ4_XS a 4.251 bpw sobre 418 módulos lineales de texto, con tablas de decodificación IQ propias de la línea B-Line (fork modificado de Xenithium de Niluthon).

El autor reporta una validación de lectura completa (418/418 módulos) y una comprobación de forward en CPU (ruta M1/fwd), pero no en GPU Arc, porque falta un kernel denso de decodificación/GEMV para IQ4_XS. El error de pesos medido frente a BF16 es de 0.0768 relL2 (22.29 dB). El pack es solo de texto: no incluye la torre de visión ni el drafter DFlash-2.

## Capacidades

- Generación de texto en el modelo base (capacidades específicas no detalladas en la información disponible).
- Procesamiento solo de texto: la torre de visión y el drafter DFlash-2 no están incluidos en este pack.
- Tokenizer, plantilla de chat y configuración de generación incluidas, lo que permite uso conversacional con el formato previsto por el modelo base.
- Soporte de tool calling, agentes, razonamiento multi-paso, matemáticas o capacidades multilingües: no disponible en la información proporcionada.
- Ejecución en CPU validada (ruta M1/fwd); ejecución en GPU Arc pendiente de kernel.

## Casos de uso

- Referencia de calidad para cuantizaciones de 4 bits: este pack sirve para comparar otras variantes de 4 bits del mismo modelo contra una referencia cercana a BF16, usando las métricas KL, acuerdo top-1 y precisión de tareas reportadas por el autor.
- Desarrollo de kernels de decodificación IQ4_XS: el pack está pensado explícitamente como objetivo de formato para el próximo kernel denso de decodificación/GEMV en la línea B-Line, de modo que los desarrolladores pueden validar implementaciones contra él.
- Evaluación en CPU de modelos de 30B cuantizados: al estar validado el forward en CPU, permite probar el modelo en entornos sin GPU o con GPU no soportada (Arc) mientras se completa el soporte.
- Investigación sobre cuantización ggml: útil para estudiar el impacto de IQ4_XS frente a W4-g32 o INT4 oficial en términos de divergencia KL y acuerdo top-1 con BF16.
- Integración en pipelines de texto offline: al ser un pack solo de texto con tokenizer y chat template incluidos, puede emplearse en tareas de generación de texto por lotes en CPU una vez verificada la calidad en el caso de uso concreto.
- Base para derivados de cuantización: el manifest y las sumas SHA256 facilitan reproducir o auditar el proceso de cuantización y generar nuevas variantes (por ejemplo, W4-g32) a partir del mismo checkpoint.

## Benchmarks y rendimiento

El autor publica una comparativa de calidad de 4 bits frente a BF16 (10 prompts de referencia, 696 posiciones):

| Variante de 4 bits | KL a BF16 | Acuerdo top-1 | Tareas superadas | Precisión de tokens |
|---|---|---|---|---|
| INT4 oficial de Meta (ejecutado como W4A16) | 0.0352 | 91.7 % | 10/10 | 22.5 % |
| W4-g32 de B-Line | 0.0267 | 94.5 % | 9/10 | 57.3 % |
| Este pack (IQ4_XS) | 0.0215 | 92.8 % | 10/10 | 40.0 % |
| Códigos QAT de Meta en layout W4 (int4mlx) | 0.0353 | 92.0 % | 9/10 | 16.9 % |

Según el autor, IQ4_XS presenta la menor KL (-39 % frente al INT4 oficial tal como se ejecutó) y supera las 10 pruebas semánticas de referencia. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- Tamaño del payload: 14.800 GB en disco (repositorio de 14.8 GB); cabe en GPU de consumo de 16 GB o más para carga completa, aunque no se especifica overhead de contexto.
- VRAM estimada para inferencia: no disponible de forma explícita; como referencia, el payload de pesos es de 14.8 GB.
- GPU recomendadas: no disponible. El autor indica que el pack todavía no se ejecuta en GPU Arc por falta de kernel IQ4_XS; la ruta GPU de B-Line usa el pack W4-g32.
- Ejecución en CPU: validada (ruta M1/fwd, 418/418 módulos leídos correctamente).
- Opciones de despliegue: no se detallan en la información disponible; el formato ggml IQ4_XS es compatible con el ecosistema llama.cpp/ggml, pero el autor no confirma soporte en herramientas concretas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Variante | Formato | bpw | KL a BF16 | Acuerdo top-1 | Ejecutable en GPU |
|---|---|---|---|---|---|
| Este pack (IQ4_XS) | ggml IQ4_XS | 4.251 | 0.0215 | 92.8 % | No (falta kernel en Arc) |
| W4-g32 de B-Line | W4-g32 | No disponible | 0.0267 | 94.5 % | Sí (ruta GPU de B-Line) |
| INT4 oficial de Meta (W4A16) | INT4 | No disponible | 0.0352 | 91.7 % | No disponible |
| Códigos QAT de Meta (int4mlx) | int4mlx | No disponible | 0.0353 | 92.0 % | No disponible |

No se dispone de comparación con otros modelos de 30B de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- No es ejecutable en GPU Arc: falta un kernel denso de decodificación/GEMV para IQ4_XS en B-Line; solo se ha validado en CPU.
- Pack solo de texto: no incluye torre de visión ni drafter DFlash-2, por lo que no ofrece capacidades multimodales ni decodificación especulativa.
- Cuantización de 4 bits: aunque es la variante con menor KL medida por el autor, introduce pérdida de calidad frente a BF16 (error de pesos 0.0768 relL2, 22.29 dB).
- Métricas de calidad limitadas: la evaluación se basa en 10 prompts de referencia y 696 posiciones; no hay benchmarks estándar publicados.
- Licencia: Apache-2.0 con obra derivada; es necesario revisar NOTICE y LICENSE para cumplir con las atribuciones de B-Line y sus créditos upstream (Niluthon Xenithium, RadixArk, NVIDIA, Qwen team, BottleCap).
- Sin información sobre sesgos, riesgo de alucinación, idiomas soportados ni longitud de contexto del modelo base.
- Repositorio sin descargas ni likes en el momento de la consulta; procedencia comunitaria, no oficial de Meta.

## Enlaces

- Hugging Face: https://huggingface.co/nxtlvltech/Muse-Glimmer-1.5-30B-B-Line-IQ4-XS
- Repositorio del proyecto B-Line (referenciado en la model card): nxtlvlyt/b-line (no se proporciona URL directa)
- Informe de cuantización referenciado: MUSE-QUANT-REPORT.md en nxtlvlyt/b-line (no se proporciona URL directa)
- Pack W4-g32 mencionado: Muse-Glimmer-1.5-30B-B-Line-W4-g32 (no se proporciona URL directa)
