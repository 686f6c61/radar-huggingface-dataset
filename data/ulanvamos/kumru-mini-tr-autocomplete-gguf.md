# ulanvamos/kumru-mini-tr-autocomplete-gguf

## Resumen

TRFlow-Kumru-Mini y TRFlow-Kumru-2B-WSP son variantes en formato GGUF del modelo base `vngrs/Kumru-2B-Base`, publicadas por el usuario `ulanvamos`. Están optimizadas mediante Weight-Space Programming (WSP), calibración con `imatrix` en turco y, en el caso de la variante Mini, poda y destilación, con el objetivo de ejecutar autocompletado de siguiente palabra en turco en entornos de baja VRAM. El modelo mantiene 18 capas y 2,38B de parámetros en sus dos variantes principales, mientras que la versión Mini reduce la arquitectura a 15 capas y 2,03B.

El propósito declarado es funcionar en GPUs de 4 GB, portátiles ligeros y entornos CPU/RAM, priorizando huella reducida y eficiencia energética frente al modelo base sin optimizar. La ficha cubre tres artefactos GGUF con cuantizaciones de 4 bits: Q4_K_M, IQ4_XS y una variante podada en IQ4_XS.

La relevancia actual radica en su especialización en turco para autocompletado local, un nicho con pocas alternativas públicas, y en la disponibilidad de builds calibrados con `imatrix` y empaquetados para `llama.cpp` y la aplicación de escritorio TRFlow. La licencia Apache-2.0 facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de `vngrs/Kumru-2B-Base`), con 18 capas en las variantes WSP y 15 capas en la variante Mini podada |
| Parametros totales | 2.375.138.304 (2,38B) en las variantes WSP; 2,03B en la variante Mini-15L |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (el ejemplo de uso con `llama-server` emplea `-c 512`) |
| Tipos de cuantizacion | Q4_K_M, IQ4_XS (calibradas con `imatrix`); los builds Q8_0 y Q5_K_M se distribuyen en otro repositorio |
| Idiomas soportados | Turco (tr) e inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de `vngrs/Kumru-2B-Base`, un transformer decoder-only de 18 capas y 2,38B de parámetros. Sobre esa base se aplican dos procesos documentados: Weight-Space Programming (WSP), que modifica los pesos sin un reentrenamiento completo convencional, y calibración con `imatrix` en turco para ajustar la cuantización a la distribución de activaciones del idioma. En la variante Mini-15L se añaden además poda (reducción de 18 a 15 capas, 2,03B) y destilación.

Los datos de entrenamiento originales del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO) no están disponibles en la información proporcionada. La model card indica que las builds están optimizadas para continuaciones en turco de chat, correo formal, texto general y contenido técnico TR+EN. El benchmark interno se realizó sobre 100 prompts turcos no vistos, con métricas de Top-1/Top-3/Top-5, MRR y perplejidad de guarda (Guard PPL).

## Capacidades

- Generación de texto y predicción de siguiente palabra (next-word prediction) en turco e inglés.
- Autocompletado orientado a chat, correo formal, texto general y continuaciones técnicas TR+EN.
- Integración con la aplicación de escritorio TRFlow (`tr-autocomplete`) para autocompletado local.
- Compatibilidad con `llama.cpp` mediante `llama-server` y formatos GGUF estándar.
- Soporte de cuantización calibrada con `imatrix` para reducir el impacto de la cuantización en turco.
- Variante Mini con poda y destilación para reducir aún más los requisitos de VRAM.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento explícito.
- La etiqueta `conversational` aparece en los metadatos del Hub, pero la model card no detalla un formato de chat específico.

## Casos de uso

- Autocompletado de escritorio en turco: integración directa con TRFlow para sugerir la siguiente palabra o continuación en editores y formularios, con inferencia local en GPU de 4 GB o CPU.
- Redacción asistida de correo formal en turco: el modelo está optimizado explícitamente para continuaciones de correo formal, útil en clientes de correo con autocompletado integrado.
- Asistencia en chats y mensajería turca: sugerencias de siguiente palabra en conversaciones multi-turno con baja latencia en portátiles ligeros.
- Soporte de texto técnico bilingüe TR+EN: continuaciones en documentación o notas técnicas que mezclan turco e inglés.
- Despliegue en entornos con recursos limitados: portátiles sin GPU dedicada o con GPU integrada, usando `llama-server` con la variante Mini-15L IQ4_XS (1,05 GB de archivo).
- Prototipado de sistemas de autocompletado en investigación: base ligera para experimentar con WSP, poda, destilación y calibración `imatrix` en un idioma de recursos medios como el turco.
- Servicio local de predicción de siguiente palabra vía API HTTP: `llama-server` expone un endpoint compatible con clientes HTTP, adecuado para integrar en herramientas internas.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre 100 prompts turcos no vistos:

| Modelo | Capas / Params | Top-1 | Top-3 | Top-5 | MRR | Guard PPL |
|---|---:|---:|---:|---:|---:|---:|
| `Kumru-2B-Base` (baseline) | 18L / 2,38B | 44,0% | 62,0% | 67,0% | 0,524 | 24,00 |
| TRFlow-Kumru-2B WSP | 18L / 2,38B | 50,0% | 69,0% | 75,0% | 0,597 | 25,29 |
| TRFlow-Kumru-Mini-15L WSP (poda + destilación) | 15L / 2,03B | 47,0% | 64,0% | 73,0% | 0,570 | 26,32 |

La variante WSP de 18 capas mejora al baseline en Top-1 (+6 puntos), Top-3 (+7), Top-5 (+8) y MRR (+0,073), con un ligero empeoramiento de Guard PPL (25,29 frente a 24,00). La variante Mini-15L mantiene mejoras sobre el baseline en todas las métricas de ranking (Top-1 +3, Top-3 +2, Top-5 +6, MRR +0,046) con menos parámetros, a costa de una Guard PPL de 26,32. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM medida por el autor en una RTX 4050: 1.501 MiB para Q4_K_M (18L), ~1.350 MiB para IQ4_XS (18L) y 1.189 MiB para IQ4_XS Mini-15L.
- Tamaños de archivo: 1,36 GB (Q4_K_M), 1,22 GB (IQ4_XS 18L) y 1,05 GB (IQ4_XS Mini-15L).
- Diseñado para GPUs de 4 GB; cabe en tarjetas consumer como RTX 4050, RTX 3050 y similares, y también en entornos CPU/RAM.
- Despliegue con `llama.cpp` (`llama-server -m <archivo> -ngl 99 -c 512 --port 8080`) y con la aplicación de escritorio TRFlow.
- No se documentan opciones con vLLM, TGI ni Ollama en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Capas / Params | Cuantización | Tamaño de archivo | VRAM (RTX 4050) | Top-1 turco | Licencia |
|---|---:|---|---:|---:|---:|---|
| TRFlow-Kumru-2B WSP Q4_K_M | 18L / 2,38B | Q4_K_M | 1,36 GB | 1.501 MiB | 50,0% | Apache-2.0 |
| TRFlow-Kumru-2B WSP IQ4_XS | 18L / 2,38B | IQ4_XS | 1,22 GB | ~1.350 MiB | 50,0% | Apache-2.0 |
| TRFlow-Kumru-Mini-15L WSP IQ4_XS | 15L / 2,03B | IQ4_XS | 1,05 GB | 1.189 MiB | 47,0% | Apache-2.0 |
| `vngrs/Kumru-2B-Base` (baseline sin optimizar) | 18L / 2,38B | no aplica (pesos originales) | no disponible | no disponible | 44,0% | Apache-2.0 |

## Limitaciones y advertencias

- Modelo especializado en autocompletado y siguiente palabra en turco; su rendimiento en tareas generales de razonamiento, código o matemáticas no está documentado y probablemente sea limitado.
- El benchmark se basa en 100 prompts internos no vistos; no hay evaluación con suites estándar (MMLU, HumanEval, GSM8K) que permita comparación independiente.
- La Guard PPL empeora respecto al baseline en ambas variantes (25,29 y 26,32 frente a 24,00), lo que puede indicar mayor tendencia a continuaciones menos probables.
- La calibración `imatrix` está orientada al turco; el rendimiento en inglés puede degradarse sin evaluación específica.
- Al ser modelos de 4 bits, la cuantización introduce pérdida de precisión frente a los pesos originales; existen builds Q5_K_M y Q8_0 en otro repositorio para casos que la necesiten.
- La ventana de contexto no está documentada; el ejemplo usa `-c 512`, insuficiente para tareas de contexto largo.
- No hay evidencia documentada de soporte de tool calling, agentes ni formato de chat estructurado; la etiqueta `conversational` no viene acompañada de plantilla de chat detallada.
- Licencia Apache-2.0 en el modelo y en el base; conviene revisar la licencia del modelo base `vngrs/Kumru-2B-Base` antes de uso comercial en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ulanvamos/kumru-mini-tr-autocomplete-gguf
- Modelo base: https://huggingface.co/vngrs/Kumru-2B-Base
- Builds Q8_0 / Q5_K_M y LoRA: https://huggingface.co/ulanvamos/TRFlow-Kumru-2B-WSP-GGUF
- Aplicación de escritorio TRFlow: https://github.com/ulanvamos/tr-autocomplete
- Modelo de autocompletado 5B: https://huggingface.co/ulanvamos/TRFlow-Bilge-5B-WSP-GGUF
- Modelo de embeddings RAG: https://huggingface.co/ulanvamos/TRFlow-Bilge-Mini-13L-RAG-GGUF
