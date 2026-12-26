# YourHighnessLA/L0xRE-Muse-Glimmer-1.5-30B-Mid-16GB-QSA

## Resumen

L0xRE-Muse-Glimmer-1.5-30B-Mid-16GB-QSA es una cuantizacion GGUF de un modelo de lenguaje de la familia Muse Glimmer 1.5 30B, publicada por el usuario YourHighnessLA bajo el formato propietario L0xRE-NEXT (version 0.2.0 RC1). El artefacto esta disenado para caber en GPUs de 16 GB de VRAM: el cuerpo y la cabeza del modelo ocupan aproximadamente 11,58 GiB en GPU, mientras que la matriz de embeddings (`token_embd.weight`, 1,03 GiB) se mantiene en CPU. Incorpora un draft especulativo INT4-Q4_K (DFlash2) con arboles de cuatro ramas y `n_max=7`, asi como un proyector de vision INT4 cargado bajo demanda.

La relevancia de esta ficha radica en que muestra un ejemplo de cuantizacion agresiva con decodificacion especulativa para modelos de 30B en hardware de consumo, con metricas medidas de fidelidad (KLD medio 0,0224, Top-1 94,09%, PPL 8,458 frente a 8,311 en BF16) y de rendimiento (hasta 289 t/s en decodificacion de codigo en RTX 5090). No obstante, depende de un runtime propio (L0xRE-NEXT) y de archivos auxiliares especificos, lo que limita su portabilidad frente a GGUF estandar.

El modelo base subyacente se presenta como Muse Glimmer 1.5 30B con ventana de contexto de 512k tokens (segun la etiqueta `512k-context`), aunque la model card no detalla la arquitectura interna ni el proceso de entrenamiento del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base Muse Glimmer 1.5 30B; cuantizacion QSA en formato L0xRE-NEXT) |
| Parametros totales | 8.519.964.173 (metadatos del Hub); el nombre comercial indica 30B, discrepancia no aclarada por el autor |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 512k tokens (segun etiqueta `512k-context`); pruebas publicadas hasta 83K-90K tokens |
| Tipos de cuantizacion | INT4-Q4_K para el draft DFlash2; QSA para el cuerpo; Q8_0 para `conv_proj`; INT4 para el proyector de vision |
| Idiomas soportados | No disponible |
| Licencia | other (no se detallan terminos) |
| Formato de pesos | GGUF (multiples artefactos: modelo principal, draft, draft-head, mmproj) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura del modelo base Muse Glimmer 1.5 30B: no se especifica si es un transformer denso, MoE o hibrido, ni el numero de capas, cabezas de atencion o dimensiones. Lo que si se documenta es el esquema de cuantizacion L0xRE-NEXT v0.2.0 RC1, que separa el cuerpo y la cabeza del modelo en GPU (~11,58 GiB) de la matriz `token_embd.weight` en CPU (1,03 GiB), una tecnica de offloading parcial para ajustar el modelo a 16 GB de VRAM.

La innovacion tecnica destacable es la decodificacion especulativa mediante DFlash2: un draft cuantizado a INT4-Q4_K con `n_max=7` y arboles de borradores de cuatro ramas, acompanado de un `draft-head` (copia reducida de la capa de salida, 65 MB) que genera los candidatos. El proyector de vision INT4 (1,66 GB) se carga bajo demanda, lo que sugiere capacidades multimodales en el modelo base. No se dispone de informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni uso de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional (tag `conversational`).
- Razonamiento y generacion de codigo: la model card reporta velocidades diferenciadas para prompts de ensayo y de codigo.
- Capacidades multimodales: incluye un proyector de vision INT4 (`mmproj`) cargado bajo demanda, lo que indica soporte de entrada de imagenes.
- Contexto largo: etiqueta `512k-context`, con rendimiento medido hasta 83K-90K tokens de prompt.
- Decodificacion especulativa integrada (DFlash2) para acelerar la generacion.
- Compatibilidad con endpoints (`endpoints_compatible`).
- No se documenta soporte explicito de tool calling ni de agentes multi-paso.

## Casos de uso

- Asistente conversacional local en GPU de 16 GB: el modelo cabe en RTX 4090 o RTX 5090 con el esquema de offloading parcial, lo que permite desplegar un asistente privado sin depender de la nube.
- Procesamiento de documentos largos: con hasta 512k tokens de contexto (y 83K medidos a mas de 4.000 t/s de prompt en RTX 5090), es adecuado para resumir o consultar contratos, informes o bases de codigo extensas.
- Generacion de codigo asistida en estaciones de trabajo: la decodificacion alcanza 289 t/s en prompts de codigo en RTX 5090 y 195 t/s en RTX 4090, suficiente para autocompletado interactivo.
- Analisis de imagenes con el proyector de vision bajo demanda: permite tareas de descripcion o extraccion de informacion de imagenes sin cargar el proyector hasta que sea necesario, ahorrando VRAM.
- Evaluacion de tecnicas de cuantizacion y decodificacion especulativa: el paquete incluye recibos de construccion (`build_receipt_mid_qsa.json`), sumas SHA256 y metricas de fidelidad (KLD, PPL), util para investigadores que comparan esquemas de compresion.
- Prototipado de aplicaciones con endpoints compatibles: la etiqueta `endpoints_compatible` sugiere integracion con APIs de inferencia, util para pruebas de concepto en entornos de desarrollo.
- Despliegue en entornos con restricciones de memoria: el offloading de embeddings a CPU y el draft INT4 permiten ejecutar un modelo de gran tamano en equipos con 16 GB de VRAM y RAM suficiente.

## Benchmarks y rendimiento

Metricas de fidelidad publicadas por el autor (WT2, contexto de 65K):

| Metrica | Valor |
|---|---|
| KLD medio | 0,0224 |
| Top-1 | 94,09% |
| PPL | 8,458 |
| PPL de referencia BF16 | 8,311 |

Rendimiento medido con L0xRE-NEXT v0.2.2 (temperatura 0,6, 5 a 12 semillas, Linux):

| GPU | Ajuste | Decodificacion ensayo / codigo (t/s) | v0.2.1 | Prompt de 83K tokens (t/s) | v0.2.1 | Memoria pico (MiB) |
|---|---|---:|---:|---:|---:|---:|
| RTX 5090 | `glimmer-mid` | 193 / 289 | 170 / 271 | 4.751 | 3.228 | 15.664 |
| RTX 4090 | `glimmer-mid` | 131 / 195 | 122 / 187 | 4.016 | 2.429 | 15.432 |
| RTX 4090, ajustes 16 GB | `glimmer-mid` | — | — | 3.448 | 2.429 | 15.032 |

Velocidad de prompt con v0.2.0 en RTX 5090 (Linux `sm120`): 3.215 / 3.515 t/s para 10K / 90K tokens. No hay benchmarks estandar (MMLU, HumanEval, GSM8K) publicados.

## Requisitos de hardware

- VRAM estimada: aproximadamente 11,58 GiB para cuerpo y cabeza en GPU, mas 1,03 GiB de embeddings en CPU; memoria pico medida de 15.032 a 15.664 MiB en GPUs de 16 GB.
- GPUs recomendadas: RTX 5090 y RTX 4090 (datos medidos). Las pruebas se realizaron en Linux; se menciona `sm120` para la RTX 5090.
- Cabe en GPU de consumo: si, en tarjetas de 16 GB o mas (RTX 4090, RTX 5090, y presumiblemente RTX 4080/5080 de 16 GB, aunque no hay mediciones).
- Opciones de despliegue: exclusivamente L0xRE-NEXT v0.2.0 RC1 o superior (recomendado v0.2.2). No se indica compatibilidad con llama.cpp, vLLM, Ollama o TGI estandar.
- Latencia y throughput: 193-289 t/s de decodificacion en RTX 5090 y 131-195 t/s en RTX 4090; 3.448-4.751 t/s de prompt en contexto de 83K tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---:|---|---|---|
| L0xRE-Muse-Glimmer-1.5-30B-Mid-16GB-QSA | 8,52B (metadatos) / 30B (nombre) | 512k | GGUF + runtime L0xRE | 193-289 t/s decodificacion (RTX 5090) | other | Hugging Face, runtime propio |
| No disponible | — | — | — | — | — | — |

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. La dependencia de un runtime propietario (L0xRE-NEXT) y la ausencia de benchmarks estandar impiden una comparativa rigurosa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Discrepancia entre el nombre (30B) y los metadatos del Hub (8,52B parametros): el autor no la aclara, lo que dificulta evaluar el tamano real del modelo.
- Dependencia exclusiva del runtime L0xRE-NEXT: no funciona con herramientas estandar como llama.cpp, Ollama, vLLM o TGI.
- Licencia "other" sin terminos publicados: no se puede confirmar si se permite uso comercial.
- Idiomas soportados no documentados: se desconoce el rendimiento en castellano u otros idiomas distintos del ingles.
- Riesgo de alucinacion no cuantificado: solo se publican metricas de perplejidad, no evaluaciones de veracidad.
- La cuantizacion QSA + INT4 puede degradar tareas sensibles a precision (matematicas, razonamiento complejo); la PPL es ligeramente superior a la referencia BF16 (8,458 frente a 8,311).
- Contexto de 512k anunciado pero solo verificado hasta 83K-90K tokens en las mediciones publicadas.
- 0 likes y 759 descargas: proyecto poco validado por la comunidad, con fecha de creacion muy reciente (23-12-2026).
- El proyector de vision se carga bajo demanda: el rendimiento multimodal no esta medido en la documentacion.
- Memoria pico cercana a 15,7 GB en GPU de 16 GB: margen muy ajustado, con riesgo de OOM si hay otras aplicaciones usando la GPU.

## Enlaces

- Hugging Face: https://huggingface.co/YourHighnessLA/L0xRE-Muse-Glimmer-1.5-30B-Mid-16GB-QSA
- Runtime recomendado (L0xRE-NEXT v0.2.2): https://github.com/seanyourhighness/L0xRE-Runtime/releases/tag/l0xre-v0.2.2
- Notas de version y limites: https://github.com/seanyourhighness/L0xRE-Runtime/releases/tag/l0xre-v0.2.2
