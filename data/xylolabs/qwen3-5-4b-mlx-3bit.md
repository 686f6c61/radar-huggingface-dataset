# Xylolabs/Qwen3.5-4B-MLX-3bit

## Resumen

Xylolabs/Qwen3.5-4B-MLX-3bit es una cuantizacion en formato MLX affine de 3 bits de Qwen/Qwen3.5-4B (commit fijado 851bf6e806ef), un modelo de lenguaje causal de 4.000 millones de parametros con codificador visual y arquitectura hibrida que combina Gated DeltaNet (atencion lineal) y Gated Attention en un esquema 8 × (3 × (Gated DeltaNet → FFN) → 1 × (Gated Attention → FFN)). La cuantizacion la realiza Xylolabs mediante OBS/GPTQ y produce un artefacto de 2.389 GB (4,28 bits por peso, frente a los 4.610 GB de su variante en 8 bits y los 2.556 GB de la de 4 bits), pensado para entornos de Apple Silicon con memoria limitada.

El modelo base Qwen3.5-4B pertenece a la familia Qwen3.5 de Alibaba (Qwen), entrenada con fusion temprana multimodal, RL a escala de millones de agentes y soporte declarado para 201 idiomas y dialectos. Su longitud de contexto nativa es de 262.144 tokens y es extensible hasta 1.010.000 tokens. Para desarrolladores y usuarios de Mac con 8-16 GB de memoria unificada, esta variedad de 3 bits permite ejecutar un modelo de contexto muy largo localmente donde las variantes sin cuantizar o de 8 bits no caben.

La relevancia de esta ficha radica en que ofrece un compromiso agresivo entre tamano y fidelidad: frente al BF16 de referencia, la variante de 3 bits mantiene un 85,72 % de acuerdo top-1 en WikiText-2 y un 85,25 % en held-out, con una divergencia KL de 0,095749 y 0,097673 respectivamente, y aprueba 6 de 7 comprobaciones de respuesta. Es, por tanto, una opcion de ultimo recurso para memoria muy restringida, no una sustitucion sin perdidas del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal hibrido: Gated DeltaNet (atencion lineal, 32 cabezas V / 16 QK, dim. 128) + Gated Attention (16 cabezas Q / 4 KV, dim. 256, RoPE dim. 64), con codificador visual y MTP entrenado multi-step |
| Parametros totales | 4B (según model card del modelo base; recuento sin verificar en el repo) |
| Parametros activos | No aplica (no es MoE; el modelo base declara FFN con dimension intermedia 9216) |
| Longitud de contexto | 262.144 tokens nativos; extensible hasta 1.010.000 tokens |
| Tipos de cuantizacion | MLX affine 3-bit (variante principal); capas sensibles en 4/3-bit mixto, MLP en 3-bit, embeddings y LM head en 6-bit, RMSNorms en BF16; grupo de cuantizacion 64 |
| Idiomas soportados | No disponible en la ficha del repo (la model card del modelo base declara 201 idiomas y dialectos) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors en formato MLX (model.safetensors), biblioteca mlx-lm |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-4B emplea una arquitectura hibrida de 32 capas y dimension oculta 2560, con un layout de 8 bloques compuestos por 3 subcapas de Gated DeltaNet seguidas de 1 subcapa de Gated Attention, cada una con su FFN correspondiente. Gated DeltaNet es un mecanismo de atencion lineal con 32 cabezas de valor y 16 de consulta/clave y dimension 128; Gated Attention usa 16 cabezas Q y 4 KV con dimension 256 y RoPE de dimension 64. El vocabulario es de 248.320 tokens (con relleno) y el LM head esta atado a los embeddings. Segun Qwen, el entrenamiento combina fusion temprana de tokens multimodales, RL escalado en entornos de millones de agentes y una infraestructura de entrenamiento asincrona orientada a agentes; tambien tiene MTP (multi-token prediction) entrenado en varios pasos, lo que habilita decodificacion especulativa.

La cuantizacion de Xylolabs se aplica exclusivamente sobre los pesos del modelo de lenguaje, con OBS/GPTQ y un mapa de precision mixta documentado: atencion y capas tempranas/tardias sensibles en 4 y 3 bits mixtos; proyecciones MLP (gate/up/down) en 3 bits; embeddings y LM head en 6 bits; normalizaciones RMSNorm en BF16. Todos los grupos usan tamano 64. El resultado es de 4,28 bits por peso efectivos y 2,389 GB en disco.

## Capacidades

- Generacion de texto conversacional multi-turno (pipeline text-generation, tag conversational).
- Razonamiento y resolucion de problemas, con capacidad documentada en benchmarks de razonamiento, codigo, agentes y comprension visual para el modelo base.
- Generacion y comprension de codigo.
- Matematicas y problemas cuantitativos (heredados del modelo base; no hay benchmarks especificos en la informacion disponible para esta cuantizacion).
- Vision: el modelo base incorpora un codificador visual; la cuantizacion MLX no documenta si conserva las proyecciones del codificador visual ni si se ha convertido.
- Capacidades multilingues: 201 idiomas y dialectos declarados por Qwen para el modelo base; la ficha del repo no lista idiomas.
- Multi-token prediction (MTP) para decodificacion especulativa, con soporte en oMLX >= 0.8.6rc1 mediante `mtp_enabled = true`.
- Contexto largo: 262.144 tokens nativos, extensible a 1.010.000 tokens (segun la model card del base).
- Tool calling y uso en agentes: el modelo base declara entrenamiento con RL en entornos de agentes; la variante cuantizada no documenta verificacion independiente de estas capacidades.

## Casos de uso

- Ejecucion local en MacBook Air/Pro con memoria unificada de 8-16 GB: la variante de 2,389 GB permite cargar el modelo junto con una ventana de contexto amplia en equipos donde las variantes BF16 o 8-bit exceden la memoria disponible. Es el escenario principal para el que se publica esta cuantizacion.
- Asistentes conversacionales de contexto largo en local: con hasta 262.144 tokens nativos (y extension declarada a ~1M), se puede mantener un historial extenso, indexar documentos y mantener coherencia entre turnos sin recurrir a la nube.
- Analisis de documentos extensos (informes, expedientes, libros tecnicos) en flujos sensibles a la privacidad: al ejecutarse en local en Apple Silicon, no se envian datos a terceros; util cuando la politica corporativa prohibe el envio a APIs externas.
- Generacion de codigo asistida en editor local: el modelo base declara buen rendimiento en codigo y la variante de 3 bits permite integrarlo en complementos locales de Mac sin necesidad de servidor; debe usarse con revision humana dado el 85 % de acuerdo top-1 respecto al BF16.
- Prototipado de agentes y tool calling: el modelo base esta entrenado con RL para entornos de agentes; esta variante sirve para desarrollar y depurar flujos multi-paso localmente antes de pasar a la version BF16 o a un endpoint en GPU.
- Trabajo offline y en entornos con restricciones de red: el formato MLX permite descargar una vez los 2,389 GB y ejecutar sin conectividad, apto para investigacion de campo o entornos aislados.
- Investigacion sobre cuantizacion y decodificacion especulativa: el repo publica curvas de KL y acuerdo top-1 frente al BF16 y una tabla de precisiones por grupo de capas, lo que facilita estudios reproducibles de compromiso precision-memoria en Apple Silicon.

## Benchmarks y rendimiento

La model card de la cuantizacion publica resultados de divergencia frente a Qwen3.5-4B BF16 (step=1024). No publica MMLU, HumanEval, GSM8K ni otros benchmarks academicos para la variante cuantizada.

| Variante | Tamano (GB) | WikiText-2 KL | WikiText-2 top-1 (%) | Held-out KL | Held-out top-1 (%) | Answer check |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 4,610 | 0,001834 | 97,71 | 0,000964 | 98,19 | No disponible |
| Xylolabs MLX 6-bit | 3,718 | 0,002671 | 97,22 | 0,002062 | 97,76 | 6/7 |
| Xylolabs MLX 4-bit | 2,556 | 0,036317 | 89,99 | 0,041188 | 90,05 | No disponible |
| Xylolabs MLX 3-bit | 2,389 | 0,095749 | 85,72 | 0,097673 | 85,25 | 6/7 |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible para esta variante.

## Requisitos de hardware

- VRAM/memoria unificada estimada para inferencia: al menos los 2,389 GB de los pesos mas la cache KV y el overhead de MLX; para Apple Silicon, de forma realista 4-6 GB minimos para contexto corto, y sensiblemente mas para ventanas largas (la model card del base no da una formula de cache KV para esta variante; dato no disponible).
- GPU recomendadas: el formato MLX esta disenado para Apple Silicon (series M1, M2, M3, M4 en adelante); no es un formato portable a CUDA sin conversion (los pesos BF16 con configuración MLX no son cargables directamente por vLLM/SGLang).
- Cabe en GPU de consumo: si, en Macs con memoria unificada de 8 GB o superior, que es el nicho de esta variante de 3 bits. No aplica a GPU dedicadas NVIDIA/AMD sin reconvertir.
- Opciones de despliegue: `mlx-lm` (pip install -U mlx-lm; comando `mlx_lm.generate`), oMLX >= 0.8.6rc1 (con MTP especulativo habilitando `mtp_enabled = true`), y conversion a GGUF/otro backend si se necesita mediante herramientas externas (no documentado en el repo).
- Latencia y throughput: no disponibles. La model card no reporta medidas de tokens por segundo ni de tiempo a primer token; solo menciona que MTP habilita decodificacion especulativa en oMLX.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Rendimiento frente al base | Disponibilidad |
|---|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-4B-MLX-3bit | 4B | 262.144 (hasta ~1M) | Apache 2.0 | MLX safetensors | 85,72 % top-1 WikiText-2; KL 0,0957 | Hugging Face |
| Xylolabs/Qwen3.5-4B-MLX-4bit | 4B | 262.144 (hasta ~1M) | Apache 2.0 | MLX safetensors | 89,99 % top-1; KL 0,0363; 2,556 GB | Hugging Face |
| Xylolabs/Qwen3.5-4B-MLX-8bit | 4B | 262.144 (hasta ~1M) | Apache 2.0 | MLX safetensors | 97,71 % top-1; KL 0,0018; 4,610 GB | Hugging Face |
| Qwen/Qwen3.5-4B (BF16) | 4B | 262.144 (hasta ~1M) | Apache 2.0 | Safetensors Transformers | Referencia | Hugging Face |

La comparativa natural es con las otras cuantizaciones del mismo autor: el 3-bit ahorra 0,17 GB frente al 4-bit y 2,22 GB frente al 8-bit, al precio de bajar 4,27 puntos de acuerdo top-1 respecto al 4-bit y 11,99 puntos respecto al 8-bit. No se dispone de datos comparativos de la model card frente a cuantizaciones de terceros (RTN o rivales de la comunidad) pese a que el README menciona que estan en BENCHMARKS.md, documento no incluido en la informacion proporcionada.

## Limitaciones y advertencias

- Perdida de calidad significativa: la variante de 3 bits pierde unos 12 puntos porcentuales de acuerdo top-1 respecto al BF16 en WikiText-2 y la KL se multiplica por ~52 respecto a la variante de 8 bits. La propia model card recomienda usarla solo "below 4.5 bits per weight: for memory-limited use".
- Riesgo elevado de alucinacion y errores en tareas de razonamiento fino comparado con el modelo base; conviene validar salidas en usos criticos.
- El recuento de parametros del repo esta marcado como no verificado por Hugging Face; no debe usarse para estimar VRAM sin comprobar el contenido de `model.safetensors`.
- La cuantizacion no documenta si conserva el codificador visual del modelo base: no asumir capacidades de vision en esta variante sin probarla.
- Restricciones de licencia: Apache 2.0 permite uso comercial y modificaciones, con atribucion y conservacion de avisos; revisar los terminos del modelo base Qwen3.5-4B por si anaden condiciones (dato no disponible en la informacion proporcionada).
- Compatibilidad: formato MLX exclusivo para Apple Silicon vía mlx-lm/oMLX; no es cargable en vLLM, SGLang, TGI o KTransformers sin reconversion.
- MTP especulativo requiere oMLX >= 0.8.6rc1; en versiones anteriores o en mlx-lm no se aprovecha esa aceleracion.
- No hay benchmarks academicos publicados para esta cuantizacion (MMLU, HumanEval, GSM8K), lo que dificulta la comparacion frente a terceros.
- Sesgos: no disponibles en la informacion proporcionada; al heredarse del modelo base, deben asumirse los sesgos tipicos de un modelo de lenguaje multilingue de 4B.
- Idiomas: la ficha no enumera los idiomas efectivamente soportados tras la cuantizacion; el dato de 201 idiomas proviene del modelo base.

## Enlaces

- Repo Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-4B-MLX-3bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Variante 8-bit: https://huggingface.co/Xylolabs/Qwen3.5-4B-MLX-8bit
- Variante 6-bit: https://huggingface.co/Xylolabs/Qwen3.5-4B-MLX-6bit
- Variante 4-bit: https://huggingface.co/Xylolabs/Qwen3.5-4B-MLX-4bit
- Repositorio del proyecto tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Qwen Chat: https://chat.qwen.ai
