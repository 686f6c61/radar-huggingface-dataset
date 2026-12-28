# Xylolabs/Raon-1-mini-GGUF

## Resumen

Raon-1-mini GGUF es la distribuicion cuantizada en formato GGUF del modelo Raon-1-mini, desarrollado originalmente por KRAFTON y convertido a llama.cpp por Xylolabs. Se trata de un modelo de tipo mixture-of-experts (MoE) orientado a generacion de texto conversacional, publicado bajo licencia Apache 2.0 y con soporte para coreano e ingles. El repositorio incluye multiples niveles de cuantizacion (desde Q2_K hasta Q8_0) junto con graficos de fidelidad respecto a una referencia BF16, lo que permite elegir el compromiso tamano/precision segun el hardware disponible.

La relevancia de esta distribucion radica en que el modelo original necesita un fork especifico de llama.cpp mantenido por KRAFTON (rama `raon-1-mini`, commit `e1647091` o posterior), y Xylolabs proporciona artefactos listos para usar con `llama-server`, incluyendo un sidecar DFlash2 para decodificacion especulativa y un archivo imatrix para cuantizacion. Con un repositorio de 162,7 GB y archivos individuales que van de 13,14 GB (Q2_K) a 30,69 GB (Q8_0), el modelo esta pensado para despliegues en GPU de gama alta o estaciones de trabajo con 24-48 GB de memoria.

El contexto admitido segun la documentacion del repositorio alcanza 64K con cuantizaciones Q4_K_S y Q6_K, y 256K con Q8_0, lo que lo hace adecuado para tareas conversacionales de contexto largo en escenarios de produccion con requisitos de memoria conocidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), inferencia via llama.cpp (fork KRAFTON) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (modelo MoE; el dato no aparece en la informacion proporcionada) |
| Longitud de contexto | 64K con Q4_K_S/Q6_K; 256K con Q8_0 |
| Tipos de cuantizacion | Q2_K, Q3_K_M, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_M, Q6_K, Q8_0 (mas sidecar DFlash2 en Q8_0 e imatrix) |
| Idiomas soportados | Coreano (ko), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); referencia original en MXFP8/BF16 |

## Arquitectura y entrenamiento

La model card de esta distribucion no detalla la arquitectura interna ni el proceso de entrenamiento del modelo base: unicamente indica que Raon-1-mini es un modelo de tipo MoE y que los pesos convertidos proceden de una version MXFP8 publicada por KRAFTON. No se especifica el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF, DPO u otras tecnicas de alineacion.

El trabajo tecnico documentado en este repositorio se centra en la conversion y cuantizacion: Xylolabs ha generado ocho niveles de cuantizacion GGUF y ha medido la fidelidad de cada uno frente a la referencia BF16 mediante divergencia KL y acuerdo top-1 sobre tres conjuntos (WikiText-2, datos de chat y un conjunto held-out). Tambien se incluye un archivo imatrix (164,21 MB) empleado en el proceso de cuantizacion y un sidecar DFlash2 (732,54 MB) para decodificacion especulativa, compatible con `llama-server` mediante el flag `--spec-type draft-dflash`.

## Capacidades

- Generacion de texto conversacional multi-turno en coreano e ingles.
- Razonamiento y generacion de codigo segun la documentacion del pipeline de text-generation (sin benchmarks publicados en esta ficha).
- Integracion con `llama-server` mediante plantilla Jinja (`--jinja`), lo que habilita conversaciones estructuradas y tool calling segun la implementacion del servidor.
- Decodificacion especulativa mediante el drafter DFlash2 incluido, con parametros recomendados (`--spec-draft-n-max 7`, muestreo probabilistico).
- Compatibilidad con endpoints compatibles (tag `endpoints_compatible` en los metadatos del repositorio).
- Contexto extendido: 64K con cuantizaciones intermedias y 256K con Q8_0.
- Soporte multilingue limitado a coreano e ingles; no se declaran otros idiomas.

## Casos de uso

- Asistente conversacional en coreano e ingles para atencion al cliente: con contexto de 64K-256K segun la cuantizacion, el modelo puede mantener historiales largos de conversacion multi-turno sin truncar el contexto.
- Generacion de codigo asistida en IDE o pipelines de CI: integrado via `llama-server` con plantilla Jinja, permite exponer un endpoint compatible con clientes estandar para autocompletado o generacion de tests.
- Analisis de documentos extensos en coreano/ingles: con Q8_0 y ventana de 256K se pueden procesar manuales, contratos o informes largos en una sola pasada.
- Despliegue en estaciones de trabajo con GPU de 24-32 GB: la cuantizacion Q4_K_S (18,7 GB) o Q6_K (25,8 GB) permite ejecutar el modelo en GPUs consumer de gama alta (p. ej. RTX 4090 de 24 GB) con contexto de 64K.
- Servicios de inferencia acelerada con decodificacion especulativa: el drafter DFlash2 reduce la latencia por token en servidores con Q8_0, adecuado para entornos interactivos.
- Experimentacion e investigacion sobre cuantizacion de modelos MoE: los graficos de KL y acuerdo top-1 permiten comparar el impacto de cada nivel de cuantizacion en tareas reales (WikiText-2, chat).
- Traduccion auxiliar coreano-ingles: dentro del alcance de idiomas soportados, el modelo puede usarse para tareas de traduccion de contexto medio en pipelines internos (sin datos de calidad publicados).

## Benchmarks y rendimiento

La model card publica unicamente metricas de fidelidad de cuantizacion (divergencia KL y acuerdo top-1 frente a la referencia BF16). No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

| Cuantizacion | Tamano | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Held-out KL | Top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Q2_K | 13,14 GB | 0,2793 | 79,3% | 0,0875 | 86,6% | 0,1222 | 83,0% |
| Q3_K_M | 15,34 GB | 0,1192 | 86,9% | 0,0333 | 92,1% | 0,0415 | 89,8% |
| IQ4_XS | 16,21 GB | 0,0688 | 89,6% | 0,0220 | 93,1% | 0,0238 | 92,2% |
| Q4_K_S | 18,68 GB | 0,0429 | 92,0% | 0,0140 | 94,8% | 0,0138 | 94,2% |
| Q4_K_M | 19,69 GB | 0,0416 | 91,8% | 0,0133 | 94,7% | 0,0134 | 93,9% |
| Q5_K_M | 22,18 GB | 0,0210 | 94,0% | 0,0072 | 96,0% | 0,0066 | 95,8% |
| Q6_K | 25,84 GB | 0,0111 | 95,4% | 0,0050 | 96,5% | 0,0042 | 96,3% |
| Q8_0 | 30,69 GB | 0,0059 | 96,9% | 0,0028 | 97,9% | 0,0021 | 97,6% |

## Requisitos de hardware

- VRAM estimada segun cuantizacion: entre 13,14 GB (Q2_K) y 30,69 GB (Q8_0) solo para los pesos; hay que anadir KV cache y buffers de contexto.
- Recomendaciones documentadas por el autor:
  - 24 GB de memoria: `Raon-1-mini-Q4_K_S.gguf` (18,7 GB) con contexto de 64K.
  - 32 GB de memoria: `Raon-1-mini-Q6_K.gguf` (25,8 GB) con contexto de 64K.
  - 48 GB de memoria: `Raon-1-mini-Q8_0.gguf` (30,7 GB) con contexto de 256K.
- GPU consumer: cabe en una RTX 4090 (24 GB) con Q4_K_S y contexto de 64K; Q6_K y Q8_0 requieren GPUs de 32-48 GB (p. ej., A6000, L40, A100 40/80 GB o H100).
- Despliegue: exclusivamente mediante llama.cpp en el fork de KRAFTON (rama `raon-1-mini`, commit `e1647091` o posterior) con `llama-server` y flags `--jinja -ngl 99`. No se documenta soporte para vLLM, TGI u Ollama en el repositorio.
- Decodificacion especulativa: usar el drafter `Raon-1-mini-dflash2-Q8_0.gguf` (732,54 MB) junto a Q8_0 con `--spec-type draft-dflash --spec-draft-n-max 7 --spec-draft-sampling probabilistic -ngl 99 -ngld 99 -fa on --jinja`.
- Latencia y throughput: no se publican cifras concretas en la informacion disponible.

## Comparativa con modelos similares

No se han encontrado en la informacion proporcionada modelos comparables especificos de la misma categoria (MoE dual coreano-ingles en GGUF). Como referencia estructural, se puede contrastar con el modelo base sin cuantizar, `KRAFTON/Raon-1-mini`, que es el mismo modelo en pesos originales MXFP8/BF16.

| Modelo | Formato | Tamano de fichero | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Raon-1-mini-GGUF (Q8_0) | GGUF | 30,69 GB | 256K | Apache 2.0 | Hugging Face, llama.cpp fork KRAFTON |
| KRAFTON/Raon-1-mini | MXFP8/BF16 | no disponible | no disponible | Apache 2.0 | Hugging Face |
| Alternativas MoE dual coreano-ingles | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Requiere un fork especifico de llama.cpp (rama `raon-1-mini`, commit `e1647091` o superior); no funcionara en versiones estandar de llama.cpp ni, presumiblemente, en Ollama, vLLM o TGI sin adaptaciones.
- Idiomas soportados limitados a coreano e ingles; no se garantiza calidad en castellano ni en otros idiomas.
- No hay datos publicados de sesgos, tasas de alucinacion ni evaluaciones de seguridad en la informacion disponible.
- La cuantizacion Q2_K muestra una degradacion sustancial (KL 0,2793 en WikiText-2, top-1 79,3%), por lo que no es recomendable para cargas de produccion sensibles a la precision.
- El acuerdo top-1 frente a BF16 nunca es del 100% incluso en Q8_0 (97,6% en held-out), lo que implica derivas acumuladas en generaciones largas.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y sus pesos originales estan sujetos a la misma licencia segun la model card; conviene revisar `LICENSE` por si KRAFTON anade terminos adicionales no reflejados en esta ficha.
- El contexto maximo (256K) solo se ha validado con Q8_0 y 48 GB de memoria; con cuantizaciones menores el contexto documentado baja a 64K.
- El sidecar DFlash2 anade 732,54 MB de memoria adicional y solo se documenta su uso con el modelo objetivo Q8_0.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Raon-1-mini-GGUF
- Modelo base: https://huggingface.co/KRAFTON/Raon-1-mini
- Fork de llama.cpp de KRAFTON (rama `raon-1-mini`): https://github.com/krafton-ai/llama.cpp/tree/raon-1-mini
- Commit recomendado: https://github.com/krafton-ai/llama.cpp/commit/e1647091f3f53c63c184c536d7b33b5958e60225
- Ficha del modelo en el model zoo de Xylolabs: https://modelzoo.xylolabs.com/m/raon-1-mini-gguf/
- Repositorio de herramientas de cuantizacion de Xylolabs: https://raw.githubusercontent.com/XylolabsInc/tensix-bfp-gptq/main/
- Benchmarks completos de cuantizacion: https://huggingface.co/Xylolabs/Raon-1-mini-GGUF/blob/main/BENCHMARKS.md
- Grafico de divergencia KL: https://huggingface.co/Xylolabs/Raon-1-mini-GGUF/resolve/main/accuracy-mean-kl-dark.png
- Grafico de acuerdo top-1: https://huggingface.co/Xylolabs/Raon-1-mini-GGUF/resolve/main/accuracy-top1-dark.png
