# Xylolabs/Raon-1-nano-GGUF

## Resumen
Raon-1-nano GGUF es la versión cuantizada en formato GGUF del modelo KRAFTON/Raon-1-nano, publicada por Xylolabs para su uso con llama.cpp y entornos compatibles. Se trata de un modelo de generación de texto conversacional con 3.130.811.440 parámetros totales (aproximadamente 3,13 mil millones) y soporte declarado para coreano (ko) e inglés (en). La ficha se centra en los ficheros cuantizados, no en el modelo original, del que este repositorio es una conversión derivada sin el bloque MTP.

La relevancia de esta publicación radica en que ofrece cuantizaciones calibradas con imatrix (sidecar `Raon-1-nano.imatrix`, 5,49 MB) con métricas de fidelidad frente a BF16 (KL y top-1) para cada nivel de cuantización, desde Q2_K hasta Q8_0. Además, el autor documenta que los ficheros caben en GPUs de 8 GB o más y en Macs con Apple Silicon con contextos de hasta 256K usando Q8_0 (3,4 GB).

Un caveat técnico importante: estos GGUF requieren el fork de llama.cpp de KRAFTON (rama `raon-1-nano`, commit `b6626358828007d0140d42399705b73bb7a6444b` o posterior) compilado con CUDA, ya que la build solo CPU falla con una aserción al cargar los ficheros. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base KRAFTON/Raon-1-nano; se menciona la eliminación del bloque MTP en la conversión a GGUF) |
| Parametros totales | 3.130.811.440 (~3,13B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | hasta 256K segun el autor (ejemplo de ejecucion con `-c 32768`) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_M, Q2_K |
| Idiomas soportados | coreano (ko), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); sidecar imatrix `Raon-1-nano.imatrix` |
| Tamano del repo | 17,7 GB (todos los ficheros cuantizados) |
| Libreria | gguf |
| Modelo base | KRAFTON/Raon-1-nano |
| Descargas / likes | 9.552 descargas, 0 likes |

## Arquitectura y entrenamiento
La información disponible no detalla la arquitectura interna del modelo base KRAFTON/Raon-1-nano: no se especifica si es un transformer denso, MoE, híbrido o SSM, ni el número de capas, cabezas de atención o dimensión de embeddings. Lo único que se indica en la model card es que la conversión a GGUF se realizó "without the MTP block" (sin el bloque MTP), lo que sugiere que el modelo original incorpora un bloque de predicción multi-token que no se incluye en estos ficheros cuantizados.

Tampoco se documentan en la información proporcionada el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF, DPO u otras técnicas de alineación. La cuantización se realizó con calibración imatrix (se adjunta el fichero `Raon-1-nano.imatrix` de 5,49 MB) y el autor publica métricas de divergencia KL y acuerdo top-1 frente a BF16 en tres conjuntos (WikiText-2, Chat y Held-out), lo que permite evaluar la pérdida de calidad por nivel de cuantización.

## Capacidades
- Generación de texto conversacional en coreano e inglés (tags `conversational`, `text-generation`).
- Razonamiento y generación de código: no disponible (no se documenta de forma explícita en la información proporcionada).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas a coreano e inglés según los metadatos de idioma.
- Capacidades especiales (modo thinking, visión, audio): no disponible; la model card no menciona ninguna.
- Ejecución con contextos largos (hasta 256K según el autor) mediante llama.cpp con `--jinja` y `-ngl 99`.

## Casos de uso
- Asistente conversacional en coreano e inglés: el modelo está etiquetado como `conversational` y soporta ambos idiomas, por lo que puede desplegarse con `llama-server` para gestionar diálogos multi-turno con ventanas de contexto configurables (el ejemplo del autor usa 32.768 tokens).
- Despliegue en hardware modesto: con cuantizaciones Q4_K_M (2,08 GB) o IQ4_XS (1,88 GB) cabe en GPUs de 8 GB o en Macs con Apple Silicon, lo que permite servir el modelo en equipos de desarrollo o estaciones de trabajo sin GPU de datacenter.
- Evaluación de fidelidad de cuantización: las métricas KL y top-1 publicadas por el autor (por ejemplo, Q8_0 con KL 0,001190 y top-1 97,98% en WikiText-2) permiten a un equipo elegir el nivel de cuantización según su presupuesto de memoria y tolerancia a la pérdida de calidad.
- Integración en pipelines llama.cpp existentes: los ficheros son compatibles con el ecosistema GGUF (llama.cpp, llama-server) usando el fork de KRAFTON, lo que facilita su incorporación a infraestructuras que ya usan esta librería.
- Experimentación con contextos largos: el autor indica soporte de hasta 256K de contexto con Q8_0 en GPUs de 8 GB o más, útil para tareas de resumen o recuperación sobre documentos extensos en coreano o inglés.
- Fine-tuning o destilación sobre el modelo base: al estar bajo Apache 2.0, los pesos pueden reutilizarse en investigación y desarrollo comercial, aunque para entrenamiento convendría partir del modelo original KRAFTON/Raon-1-nano en BF16 y no de los GGUF.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor sí publica métricas de fidelidad de cuantización frente a BF16 (divergencia KL y acuerdo top-1) en tres conjuntos:

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Q8_0 | 3,39 GB | 0,001190 | 97,98% | 0,001486 | 98,29% | 0,001247 | 97,53% |
| Q6_K | 2,65 GB | 0,004322 | 95,72% | 0,005693 | 96,55% | 0,004300 | 95,41% |
| Q5_K_M | 2,36 GB | 0,008291 | 94,22% | 0,011795 | 94,72% | 0,007685 | 94,08% |
| Q4_K_M | 2,08 GB | 0,021528 | 91,47% | 0,030931 | 92,49% | 0,018727 | 91,61% |
| Q4_K_S | 2,06 GB | 0,025219 | 90,99% | 0,034254 | 91,86% | 0,021622 | 91,47% |
| IQ4_XS | 1,88 GB | 0,034674 | 89,72% | 0,046046 | 90,35% | 0,030148 | 89,59% |
| Q3_K_M | 1,69 GB | 0,083391 | 84,37% | 0,112255 | 85,00% | 0,075470 | 84,18% |
| Q2_K | 1,58 GB | 0,281645 | 73,55% | 0,348756 | 73,55% | 0,259067 | 72,45% |

Estas cifras miden la degradación respecto al modelo en BF16, no el rendimiento absoluto del modelo en tareas. El autor remite a `BENCHMARKS.md` del repositorio para la comparativa completa con otros ficheros y rivales.

## Requisitos de hardware
- VRAM estimada para inferencia: entre 1,58 GB (Q2_K) y 3,39 GB (Q8_0) solo para los pesos; hay que añadir el espacio de la caché KV según el contexto configurado.
- GPU recomendadas: el autor indica que los ficheros caben en GPUs de 8 GB o más y en Macs con Apple Silicon; no se especifican modelos concretos (A100, H100, RTX 4090, etc.).
- Cabe en GPU de consumo: sí, en GPUs de 8 GB o superiores con cuantizaciones Q8_0 o inferiores (3,4 GB en Q8_0).
- Opciones de despliegue: llama.cpp / llama-server del fork `krafton-ai/llama.cpp` (rama `raon-1-nano`, commit `b6626358828007d0140d42399705b73bb7a6444b` o posterior), compilado con CUDA; la build solo CPU falla con una aserción al cargar estos ficheros. Ejemplo del autor: `llama-server -m Raon-1-nano-Q8_0.gguf --jinja -ngl 99 -c 32768`.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares
No se dispone de datos comparativos frente a otros modelos en la información proporcionada. El autor menciona una comparativa con "rivals" en `BENCHMARKS.md`, pero no se incluyen en la información disponible los nombres ni las cifras de esos modelos. Como referencia estructural, el modelo base KRAFTON/Raon-1-nano tiene ~3,13B parámetros y soporte para coreano e inglés, lo que lo sitúa en la categoría de modelos pequeños multilingües; no obstante, no se puede confirmar su rendimiento relativo frente a alternativas sin los datos de benchmarks.

## Limitaciones y advertencias
- Los ficheros GGUF no incluyen el bloque MTP del modelo original, por lo que pueden comportarse de forma distinta a KRAFTON/Raon-1-nano en BF16 en tareas que se beneficien de predicción multi-token.
- Requieren un fork específico de llama.cpp (`krafton-ai/llama.cpp`, rama `raon-1-nano`) y una build con CUDA; la build solo CPU falla con una aserción. Esto limita la portabilidad frente a GGUF estándar.
- Idiomas soportados únicamente coreano e inglés; el rendimiento en español u otros idiomas no está documentado y probablemente sea deficiente.
- La cuantización introduce degradación medible: Q2_K baja el acuerdo top-1 hasta el 73,55% en WikiText-2 y Q3_K_M al 84,37%; para uso en producción conviene Q5_K_M o superior.
- No se han publicado benchmarks de tareas (MMLU, HumanEval, GSM8K), por lo que no hay evidencia pública del rendimiento absoluto del modelo en razonamiento, código o matemáticas.
- Riesgo de alucinación y sesgos: no disponible (no se documentan en la información proporcionada).
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar el fichero `LICENSE` del repositorio y las condiciones del modelo base KRAFTON/Raon-1-nano.
- El repositorio tiene 0 likes y fue creado en noviembre de 2026; la adopción y el mantenimiento del fork de llama.cpp necesario son un riesgo operativo a considerar.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Raon-1-nano-GGUF
- Modelo base: https://huggingface.co/KRAFTON/Raon-1-nano
- Guía de ejecución (Model Zoo): https://modelzoo.xylolabs.com/m/raon-1-nano-gguf/
- llama.cpp (ggml-org): https://github.com/ggml-org/llama.cpp
- Fork de llama.cpp de KRAFTON: https://github.com/krafton-ai/llama.cpp (rama `raon-1-nano`)
- Repositorio de herramientas de cuantización de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks completos: `BENCHMARKS.md` dentro del repositorio de Hugging Face
