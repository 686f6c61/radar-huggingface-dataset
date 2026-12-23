# Xylolabs/clairic-GGUF

## Resumen

Clairic GGUF es la colección de cuantizaciones en formato GGUF del modelo Cloudflare/clairic, un ajuste fino de Qwen/Qwen3.8-27B orientado a extracción estructurada de información a partir de texto e imágenes. Lo publica Xylolabs, que ha convertido los pesos originales a GGUF y los ha cuantizado para su uso con llama.cpp, incluyendo el codificador visual (mmproj) necesario para el pipeline image-text-to-text.

El modelo base tiene 26.895.998.464 parámetros (unos 27B) y se distribuye bajo licencia Apache 2.0. La relevancia de esta ficha radica en que permite ejecutar un modelo multimodal de 27B en hardware de consumo o en servidores con 24-48 GB de VRAM, manteniendo una fidelidad alta respecto al BF16 original: la cuantización Q8_0 alcanza un 98,76% de acuerdo top-1 y una divergencia KL media de 0,0009 sobre WikiText-2 y texto reservado.

Las etiquetas del repositorio indican soporte para salida estructurada (structured-output), extracción de información, multimodalidad y compatibilidad con endpoints. La model card no detalla la arquitectura interna, los datos de entrenamiento ni los idiomas soportados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base etiquetado como Qwen3.5/Qwen3.8; detalles internos no publicados) |
| Parámetros totales | 26.895.998.464 (~27B) |
| Parámetros activos | no disponible |
| Longitud de contexto | hasta 128K según tabla de hardware (32K en 24 GB, 64K en 32 GB, 128K en 48 GB) |
| Tipos de cuantización | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_M, IQ3_M, Q2_K |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con mmproj separado para el codificador visual) |

## Arquitectura y entrenamiento

No se dispone de información publicada sobre la arquitectura interna del modelo base Cloudflare/clairic más allá de su filiación con Qwen/Qwen3.8-27B y su naturaleza multimodal (pipeline image-text-to-text). La model card de la cuantización no describe el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

La contribución técnica de esta publicación es la cuantización: Xylolabs ha generado cuantizaciones GGUF con imatrix (sidecar `clairic.imatrix.gguf`, 23,38 MB) y ha medido la divergencia KL y el acuerdo top-1 frente al BF16 original en WikiText-2 (80 × 512) y en texto reservado (40 × 512). Los resultados muestran que las cuantizaciones de 4 bits o más mantienen un acuerdo top-1 superior al 94%, mientras que por debajo de 4,5 bits por peso (Q3_K_M, IQ3_M, Q2_K) la degradación es significativa, con un acuerdo top-1 que cae hasta el 83,55% en Q2_K.

## Capacidades

- Generación de texto y razonamiento conversacional (etiqueta `conversational`).
- Procesamiento multimodal image-text-to-text mediante el codificador visual incluido en el mmproj.
- Salida estructurada: soporte de JSON con esquema mediante `response_format` con `json_schema` en llama-server o `--json-schema` en llama-cli.
- Extracción de información estructurada (etiqueta `information-extraction`).
- Modo de razonamiento configurable mediante `enable_thinking` en los kwargs de la plantilla de chat (etiquetas think).
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- Capacidades multilingües: no disponible.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.

## Casos de uso

- Extracción de datos de documentos escaneados: el modelo puede recibir una imagen de factura, formulario o contrato y devolver un JSON que cumpla un esquema definido mediante `response_format` con `json_schema`, lo que facilita la integración directa en pipelines de ingesta sin post-procesado frágil.
- Digitalización de tablas e informes: al combinar visión y salida estructurada, puede convertir tablas impresas o capturas de pantalla en estructuras JSON o CSV con campos tipados, usando la cuantización Q6_K o Q8_0 para maximizar la fidelidad en contextos de 64K-128K.
- Clasificación y enrutado de tickets con imágenes: en atención al cliente, el modelo puede analizar capturas o adjuntos y devolver una categoría y campos extraídos según un esquema, aprovechando su ventana de contexto de hasta 128K para incluir historial de conversación.
- Procesamiento por lotes en servidor con llama.cpp: con `llama-server` y `--jinja`, se puede desplegar como servicio HTTP compatible con endpoints y procesar lotes de documentos con Q4_K_M en GPUs de 24 GB, manteniendo un 94,72% de acuerdo top-1 con el BF16.
- Análisis de documentos en equipos con memoria limitada: las cuantizaciones Q3_K_M, IQ3_M y Q2_K (11-13,5 GB) permiten ejecutar el modelo en hosts con menos de 16 GB de VRAM o en configuraciones con offload parcial, aceptando una degradación conocida y cuantificada en la tabla de precisión.
- Asistente de extracción con razonamiento desactivable: el parámetro `enable_thinking` permite desactivar el modo de razonamiento para reducir latencia en tareas de extracción directa, o activarlo cuando se requiere desambiguar campos complejos.
- Validación de formularios y cumplimiento documental: el modelo puede comparar el contenido de una imagen con un esquema esperado y señalar campos ausentes o inconsistentes, integrándose en flujos de revisión automatizada.

## Benchmarks y rendimiento

La model card publica métricas de fidelidad de cuantización frente al BF16 (divergencia KL y acuerdo top-1) sobre WikiText-2 (80 × 512) y texto reservado (40 × 512), ejecutadas con llama.cpp e4b620af y `-ngl 99`:

| Cuantización | Tamaño | KL WikiText-2 | KL reservado | KL medio | Top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs Q8_0 | 28,62 GB | 0,0009 | 0,0009 | 0,0009 | 98,76% |
| Xylolabs Q6_K | 22,11 GB | 0,0021 | 0,0030 | 0,0025 | 97,93% |
| Xylolabs Q5_K_M | 19,36 GB | 0,0041 | 0,0071 | 0,0056 | 97,07% |
| Xylolabs Q4_K_M | 16,78 GB | 0,0128 | 0,0252 | 0,0190 | 94,72% |
| Xylolabs Q4_K_S | 15,63 GB | 0,0157 | 0,0302 | 0,0230 | 94,29% |
| Xylolabs IQ4_XS | 15,35 GB | 0,0158 | 0,0307 | 0,0233 | 93,98% |
| Xylolabs Q3_K_M | 13,55 GB | 0,0498 | 0,0822 | 0,0660 | 90,24% |
| Xylolabs IQ3_M | 12,82 GB | 0,0671 | 0,0949 | 0,0810 | 89,36% |
| Xylolabs Q2_K | 11,10 GB | 0,1361 | 0,2139 | 0,1750 | 83,55% |

Las cuantizaciones marcadas con asterisco en la model card (Q3_K_M, IQ3_M, Q2_K) están por debajo de 4,5 bits por peso y se recomiendan solo para hosts con memoria limitada. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 11,10 GB (Q2_K) y 28,62 GB (Q8_0) solo para los pesos; hay que añadir el mmproj del codificador visual y la caché KV según el contexto.
- GPU recomendadas: A100, H100 o GPUs de 48 GB para Q8_0 con contexto de 128K; RTX 4090 o GPUs de 24 GB para Q4_K_M con contexto de 32K; GPUs de 32 GB para Q6_K con contexto de 64K.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) con Q4_K_M (16,8 GB) y contexto de 32K; en GPUs de 16 GB o menos habría que recurrir a Q3_K_M o inferiores o a offload parcial.
- Opciones de despliegue: llama.cpp (llama-server y llama-cli), con soporte de `--jinja`, `-ngl 99`, `--mmproj` y `--chat-template-kwargs`; requiere llama.cpp e4b620af1 o posterior. No se mencionan vLLM, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponible.

Ejemplo de lanzamiento documentado:

```sh
llama-server -m clairic-Q4_K_M.gguf --mmproj mmproj-clairic-Q8_0.gguf \
  --jinja -ngl 99 -c 32768 --chat-template-kwargs '{"enable_thinking":false}'
```

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Clairic GGUF (Xylolabs) | ~27B | hasta 128K | GGUF + mmproj | Apache 2.0 | Hugging Face |
| Cloudflare/clairic (base) | ~27B | no disponible | pesos originales | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.8-27B | ~27B | no disponible | no disponible | no disponible | Hugging Face |

La comparativa se limita a los modelos citados en la model card (el base Cloudflare/clairic y el Qwen/Qwen3.8-27B del que deriva). No se dispone de datos de rendimiento de tareas para ninguno de ellos en la información proporcionada, por lo que no es posible comparar calidad más allá de la fidelidad de cuantización frente al BF16 de Clairic.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; la model card no documenta sesgos del modelo base ni de las cuantizaciones.
- Riesgo de alucinación: no cuantificado en la información disponible; en tareas de extracción estructurada conviene validar la salida contra el esquema JSON.
- Limitaciones de contexto o idioma: el contexto máximo práctico depende de la VRAM (32K en 24 GB, 64K en 32 GB, 128K en 48 GB); los idiomas soportados no están documentados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero debe conservarse el archivo LICENSE y las atribuciones correspondientes.
- Caveats para producción: las cuantizaciones por debajo de 4,5 bits por peso (Q3_K_M, IQ3_M, Q2_K) presentan una degradación notable (top-1 entre 83,55% y 90,24%) y están indicadas solo para hosts con memoria limitada; se requiere llama.cpp e4b620af1 o posterior; el codificador visual se distribuye como mmproj separado y debe cargarse explícitamente; la model card no documenta soporte de tool calling ni de agentes.
- El repositorio ocupa 156,9 GB en total, por lo que conviene descargar solo la cuantización y el mmproj necesarios.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/clairic-GGUF
- Modelo base: https://huggingface.co/Cloudflare/clairic
- Modelo Qwen de referencia: https://huggingface.co/Qwen/Qwen3.8-27B
- Guía de ejecución (Model Zoo): https://modelzoo.xylolabs.com/m/clairic-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- BENCHMARKS.md: https://huggingface.co/Xylolabs/clairic-GGUF/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/Xylolabs/clairic-GGUF/blob/main/accuracy-by-size.csv
