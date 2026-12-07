# stealth-model/Qwen3.8-Flash-Next__Qwen4-news

## Resumen

Qwen3.8-Flash-Next es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) desarrollado por Alibaba Qwen, distribuido como previsualización de la arquitectura que posteriormente daría lugar a la familia Qwen 4. El repositorio analizado, publicado por el agregador Stealth Models bajo el identificador `stealth-model/Qwen3.8-Flash-Next__Qwen4-news`, empaqueta los pesos en formato GGUF para su uso con llama.cpp junto con material divulgativo sobre la línea Qwen 4. El modelo base declarado es `Qwen/Qwen3.8-Flash-Next`, con relación de cuantización respecto a `Qwen/Qwen4-35B-A3B`.

El dato de parámetros totales registrado en safetensors asciende a 176.943.899.520 (aproximadamente 177 mil millones), lo que sitúa al modelo en la categoría de gran MoE, con un tamaño de repositorio de 538,1 GB. La model card describe la arquitectura como un MoE de 35B de parámetros totales con 3B activos por token, complementado por una tabla de n-gramas de 20B que llama.cpp lee bajo demanda desde el SSD. Esta combinación permite ejecutar el modelo en hardware de consumo repartiendo expertos entre VRAM y RAM del sistema.

La relevancia actual del modelo radica en su ventana de contexto nativa de 1 millón de tokens, su soporte multimodal de imagen y vídeo, y los niveles de razonamiento configurables (xhigh, high, low, off). La licencia declarada es `qwen-community-1.0`, aunque la model card menciona Apache 2.0 para el modelo Qwen4-35B-A3B empaquetado en el mismo repositorio, lo que exige verificar la licencia aplicable antes de un uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con tabla de n-gramas auxiliar de 20B |
| Parámetros totales | 176.943.899.520 (dato safetensors); 35B según model card para el MoE Qwen4-35B-A3B |
| Parámetros activos | 3B por token (según model card) |
| Longitud de contexto | 1.000.000 tokens nativos |
| Tipos de cuantización | IQ3_XXS, IQ4_XS, Q4_K_XL, Q5_K_XL, Q8_K_XL (y otras como Q2_K_XL, IQ1_S citadas en divergencias KL) |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-1.0 (model card menciona Apache 2.0 para Qwen4-35B-A3B) |
| Formato de pesos | GGUF (llama.cpp), con proyector multimodal mmproj en Q8_0, F16, Q6_K, Q5_K, Q4_K |

## Arquitectura y entrenamiento

La arquitectura es un transformer de tipo Mixture-of-Experts con 35B de parámetros totales y 3B activos por token, según la model card. A esto se suma una tabla de n-gramas de 20B parámetros que llama.cpp consulta desde disco mediante mmap y modo lazy, de modo que solo carga las filas necesarias y no consume VRAM ni RAM significativa. El modelo incorpora un proyector multimodal (mmproj) para entrada de imagen y vídeo, con variantes de cuantización desde Q4_K (0,46 GB) hasta F16 (0,90 GB).

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF, DPO u otros procesos de alineación. La model card menciona niveles de razonamiento configurables (xhigh, high, low, off), lo que sugiere un modo de pensamiento con esfuerzo variable, pero no detalla el mecanismo de entrenamiento subyacente. El soporte en llama.cpp requiere una versión del 3 de diciembre de 2026 o posterior (PR #33626).

## Capacidades

- Generación de texto conversacional multi-turno con contexto de hasta 1 millón de tokens.
- Razonamiento con niveles de esfuerzo configurables: xhigh, high, low y desactivado.
- Procesamiento de imagen y vídeo mediante proyector multimodal (mmproj).
- Ejecución local eficiente gracias al esquema MoE con 3B activos por token.
- Compatibilidad con llama.cpp y endpoints compatibles (tag `endpoints_compatible`).
- Uso de tabla de n-gramas externa para decodificación asistida sin coste de VRAM.
- Soporte de plantilla Jinja (`--jinja`) para formateo de chat.
- Capacidades multilingües: no disponible en la información proporcionada.
- Tool calling / function calling: no disponible explícitamente en la información proporcionada.

## Casos de uso

- Asistente conversacional de contexto largo: con 1M de tokens nativos, el modelo puede mantener conversaciones sobre documentos extensos, contratos o bases de código completas sin truncamiento, manteniendo coherencia entre turnos.
- Análisis de vídeo e imagen en local: gracias al proyector mmproj y a los ficheros de cuantización reducida (Q4_K de 0,46 GB), se puede desplegar inspección visual automatizada en estaciones de trabajo con GPU de consumo.
- Despliegue en hardware modesto: con 8-16 GB de VRAM y 32 GB de RAM, el fichero Q4_K_XL (24,7 GB en memoria) permite servir el modelo en equipos de gama media repartiendo expertos a CPU mediante `--n-cpu-moe`.
- Generación de código asistida en IDE: el contexto de 1M tokens permite indexar repositorios completos y responder consultas sobre ellos; la decodificación asistida por n-gramas acelera la generación repetitiva.
- Procesamiento de documentación técnica extensa: resumen y extracción de información de manuales, papers o normativas que superan la ventana de modelos densos convencionales.
- Razonamiento con esfuerzo ajustable: para tareas de clasificación rápida se puede usar el modo `off` o `low`, mientras que para problemas complejos se activa `xhigh`, optimizando coste computacional por consulta.
- Inferencia en Mac con memoria unificada: los ficheros IQ3_XXS (17,2 GB) e IQ4_XS (20,5 GB) caben en Macs de 24 y 32-36 GB respectivamente, habilitando uso local en portátiles Apple Silicon.

## Benchmarks y rendimiento

La model card reporta resultados en StealthMark 1.9.2, un benchmark propio del agregador Stealth Models, no un estándar académico:

| Benchmark | Qwen3.8-Flash-Next / Qwen4-35B-A3B | Qwen3.8-27B | Qwen3.6-35B-A3B |
|---|---|---|---|
| StealthMark 1.9.2 (global) | 45,7 | 49,0 | 18,4 |
| Inteligencia general | 41,6 | no disponible | no disponible |
| Inteligencia visual | 55,6 | no disponible | no disponible |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card también incluye divergencias KL medias respecto a BF16 sobre 11 conjuntos de texto para las cuantizaciones: IQ3_XXS 0,076; IQ4_XS 0,053; Q4_K_XL 0,038; Q5_K_XL 0,028; Q8_K_XL 0,017; Q2_K_XL 0,096; IQ1_S 0,301.

## Requisitos de hardware

- VRAM estimada según cuantización (fichero principal en memoria): IQ3_XXS 17,2 GB; IQ4_XS 20,5 GB; Q4_K_XL 24,7 GB; Q5_K_XL 27,8 GB; Q8_K_XL 40,5 GB.
- Proyector multimodal adicional: 0,46 GB (Q4_K) a 0,90 GB (F16).
- Tabla de n-gramas: 11,5 GB en cuantizaciones habituales, 21,8 GB en Q8_K_XL; reside en SSD y no consume VRAM.
- GPU recomendadas: RTX 3090/4090 (24 GB) con IQ4_XS; RTX 5090 (32 GB) con Q5_K_XL; 48 GB o más de VRAM con Q8_K_XL; A100/H100 no mencionadas explícitamente en la información.
- Configuraciones mixtas GPU + RAM: 8 GB GPU con 32 GB RAM requiere `--n-cpu-moe 38` a 128k de contexto; 16 GB GPU con 32 GB RAM requiere `--n-cpu-moe 23`; 24 GB GPU con IQ4_XS no necesita offload de expertos a CPU.
- Mac: 24 GB con IQ3_XXS; 32-36 GB con IQ4_XS; 48 GB con Q5_K_XL; 64 GB o más con Q8_K_XL. También soportado en AMD Strix Halo y NVIDIA DGX Spark.
- Despliegue: llama.cpp (versión del 3 de diciembre de 2026 o posterior, PR #33626), mediante `llama-server`. No se mencionan vLLM, TGI ni Ollama en la información disponible.
- Caché KV recomendada: 8 bits (`-ctk q8_0 -ctv q8_0`), flash attention activada (`-fa on`).
- Parámetros de muestreo sugeridos: `--temp 1.0 --top-p 0.95 --top-k 20 --min-p 0`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | StealthMark |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next / Qwen4-35B-A3B | 35B (MoE) | 3B | 1M | qwen-community-1.0 | 45,7 |
| Qwen3.8-27B | 27B (denso, presumiblemente) | no disponible | no disponible | no disponible | 49,0 |
| Qwen3.6-35B-A3B | 35B (MoE) | no disponible | no disponible | no disponible | 18,4 |

La comparativa se limita a los modelos citados en la model card. No se dispone de datos de benchmarks estándar ni de especificaciones completas de los modelos alternativos para una comparación más amplia.

## Limitaciones y advertencias

- El identificador del repositorio (`stealth-model/Qwen3.8-Flash-Next__Qwen4-news`) corresponde a un agregador de terceros, no al repositorio oficial de Alibaba Qwen; conviene verificar la procedencia de los pesos.
- Discrepancia entre el dato de parámetros totales en safetensors (aproximadamente 177B) y los 35B declarados en la model card para Qwen4-35B-A3B; puede deberse a la inclusión de la tabla de n-gramas de 20B o a otros componentes en el recuento.
- La licencia declarada es `qwen-community-1.0`, mientras la model card menciona Apache 2.0 para Qwen4-35B-A3B; es imprescindible confirmar la licencia aplicable antes de uso comercial.
- Los resultados de StealthMark son de un benchmark propietario del agregador, sin validación académica independiente; no deben compararse directamente con MMLU, HumanEval o GSM8K.
- No se dispone de información sobre sesgos, tasas de alucinación ni evaluación de seguridad del modelo.
- Idiomas soportados no documentados; el rendimiento fuera de inglés y chino es desconocido.
- El uso de cuantizaciones bajas (Q2_K_XL, IQ1_S) degrada notablemente la calidad (divergencia KL 0,096 y 0,301 respectivamente).
- Requiere una versión muy reciente de llama.cpp (3 de diciembre de 2026 o posterior); versiones anteriores no soportan la arquitectura.
- El contexto de 1M tokens exige configuración cuidadosa de `--n-cpu-moe` y caché KV de 8 bits; sin ella, el modelo no cabe en GPUs de consumo.
- La tabla de n-gramas depende de lectura desde SSD; un almacenamiento lento puede degradar el throughput.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/stealth-model/Qwen3.8-Flash-Next__Qwen4-news
- Repositorio del agregador: https://huggingface.co/stealth-model/Qwen4
- Licencia: https://huggingface.co/stealth-model/Qwen4/blob/main/Qwen3.8-Flash-Next/LICENSE
- Resultados de benchmarks: https://stealthmodels.com/benchmarks/models/qwen4-35b-a3b
- Sitio del agregador: https://stealthmodels.com
- PR de llama.cpp con soporte Qwen 4: https://github.com/ggml-org/llama.cpp/pull/33626
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Modelo base relacionado: https://huggingface.co/Qwen/Qwen4-35B-A3B
