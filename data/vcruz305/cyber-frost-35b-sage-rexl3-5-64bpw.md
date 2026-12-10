# vcruz305/Cyber-Frost-35B-SAGE-REXL3-5.64bpw

## Resumen

Cyber-Frost-35B SAGE REXL3 5.64 bpw es una cuantizacion EXL3/REXL3 del checkpoint `Blackfrost-AI/Cyber-Frost-35B`, a su vez derivado de `Qwen/Qwen4-35B-A3B`. La publica el usuario vcruz305 en colaboracion con Blackfrost AI y su proposito es reducir el peso del modelo hasta 5,64 bits por peso para que quepa en GPUs de 32 GB (RTX 5090), estaciones de trabajo de 48 GB o una DGX Spark, manteniendo una fidelidad alta respecto al original en BF16 (96,16 % de acuerdo top-1 y KLD media de 0,0148).

El modelo base emplea la arquitectura `Qwen4MoeForConditionalGeneration`: 40 capas hibridas que combinan Gated DeltaNet (atencion lineal) con QSA (atencion dispersa completa), un MoE de 256 expertos enrutados con top-8 mas un experto compartido, codificador de vision ViT, cabeza especulativa MTP integrada y una tabla n-gram con hash en BF16 sin cuantizar. La cuantizacion SAGE, propietaria y no publicada, aplica precision mixta por tensor y deja la tabla n-gram en BF16 alojada en host (38,15 GiB) sin consumir VRAM discreta.

La relevancia actual esta en que permite ejecutar un modelo multimodal con contexto nativo de 262.144 tokens (hasta 1M en 48 GB o mas) en hardware de consumo, con decodificacion especulativa MTP/DFlash2 y un conjunto de capacidades orientadas a ciberseguridad, red team, purple team, codigo y razonamiento con uso de herramientas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `Qwen4MoeForConditionalGeneration`: 40 capas hibridas Gated DeltaNet + QSA (atencion completa dispersa), MoE con 256 expertos enrutados top-8 + 1 compartido, ViT multimodal, cabeza MTP |
| Parametros totales | 13.769.452.016 (segun safetensors); el nombre comercial indica 35B, discrepancia no aclarada en la informacion disponible |
| Parametros activos | no disponible (top-8 de 256 expertos enrutados, sin cifra oficial de parametros activos) |
| Longitud de contexto | 262.144 tokens nativo; hasta 1M en GPUs de 48 GB o DGX Spark |
| Tipos de cuantizacion | EXL3/REXL3 con metodo SAGE de precision mixta a 5,64 bpw; distintos valores de `K` por tensor; tabla n-gram en BF16 sin cuantizar |
| Idiomas soportados | ingles y multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (EXL3), 4 shards de tronco + parche MTP + `ngram_embedding.safetensors` |

## Arquitectura y entrenamiento

El modelo base es un transformer hibrido con dos tipos de capa: 30 capas de Gated DeltaNet (atencion lineal con estado recurrente fijo de aproximadamente 0,10 GiB por slot, independiente de la longitud de contexto) y 10 capas QSA de atencion completa dispersa, mas una capa MTP adicional que tambien mantiene KV cache. El componente MoE enruta cada token a 8 de 256 expertos mas un experto compartido. Incorpora un codificador de vision ViT, lo que habilita la tarea image-text-to-text, y una cabeza MTP para decodificacion especulativa. La tabla n-gram con hash (`ngram_embedding.safetensors`, BF16, 38,15 GiB) funciona como embedding PLE no cuantizado y se transmite desde NVMe o se mantiene en RAM del host.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron etapas de RLHF o DPO en el checkpoint original. La cuantizacion SAGE es un metodo propio del autor, no publicado, que asigna precision mixta por tensor dentro de EXL3; los kernels leen el parametro `K` de cada tensor trellis al cargar. La fidelidad declarada frente al BF16 de origen es de 96,16 % de acuerdo top-1 y KLD media de 0,0148 con logits en float64 y vocabulario completo.

## Capacidades

- Generacion de texto y razonamiento multi-paso, orientado a tareas de ciberseguridad (red team, purple team) y codigo.
- Capacidades multimodales de imagen a texto mediante el codificador ViT integrado.
- Uso de herramientas y function calling (tag `tool-use`), adecuado para agentes.
- Razonamiento con cabezas especulativas MTP y DFlash2 para acelerar la decodificacion.
- Capacidades multilingues segun la model card (ingles y multilingue), sin listado detallado de idiomas.
- Contexto largo nativo de 262.144 tokens, extensible a 1M en hardware de 48 GB o superior.
- Soporte de decodificacion especulativa con el checkpoint auxiliar `Blackfrost-AI/Cyber-Frost-35B-DFlash2`.

## Casos de uso

- Analisis de seguridad ofensiva asistido: el modelo puede razonar sobre trazas, logs y configuraciones en ventanas de contexto de 262K tokens, util para triaje de incidentes y generacion de hipotesis de ataque en entornos de red team.
- Automatizacion de purple team: combinacion de tool calling con contexto largo permite encadenar reconocimiento, correlacion de hallazgos y redaccion de informes tecnicos en un solo flujo.
- Revision de codigo en pipelines CI/CD: con soporte de function calling, puede integrarse como paso de analisis estatico asistido y proponer parches en repositorios grandes que caben en contexto.
- Asistente de desarrollo con vision: al aceptar image-text-to-text, puede interpretar capturas de errores, diagramas de arquitectura o salidas de herramientas graficas junto al codigo.
- Analisis de documentos tecnicos extensos: contratos, RFCs o informes de auditoria de cientos de miles de tokens se procesan en una sola pasada gracias al contexto nativo.
- Despliegue en estacion de trabajo con una sola GPU: con 25,66 GiB de pesos residentes cabe en una RTX 5090 (32 GB) y permite prototipado local sin infraestructura de servidor.
- Servicio de inferencia con TabbyAPI y ExLlamaV3: la receta publicada permite servir el modelo con MTP y DFlash2 para reducir latencia en produccion.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Acuerdo top-1 (greedy) vs BF16 | 96,16 % |
| KLD media (float64, vocab completo) | 0,0148 |
| Huella en dispositivo | 27.547.436.060 B (25,66 GiB / 27,55 GB) |
| Huella en disco (safetensors total) | 68.525.306.676 B |
| Tabla n-gram en host | 40.960.917.784 B (38,15 GiB) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM de pesos: 25,66 GiB con vision, 24,82 GiB solo texto; sumar aproximadamente 1,75 GiB fijos de estado GDN/conv y scratch en un solo slot.
- KV cache por token: 7.744 B/tok en Q4, 12.012 B/tok en Q8, 23.232 B/tok en BF16 (incluye 704 B/tok del indexador QSA).
- Contexto maximo segun VRAM: en 32 GB (RTX 5090) aproximadamente 459K en Q4 y 295K en Q8; en 48 GB (RTX 6000 Ada, L40S) 1M+ en Q4/Q8 y aproximadamente 840K en FP16; en 96 GB o DGX Spark 1M+ en FP16.
- GPU recomendadas: RTX 5090 (32 GB), RTX 6000 Ada o L40S (48 GB), DGX Spark (96 GB unificada).
- Cabe en GPU de consumo: si, en RTX 5090 con cuantizacion Q4 o Q8 y contexto moderado.
- Despliegue: ExLlamaV3 (fork del autor) con TabbyAPI; la receta publicada incluye configuraciones para GPU discreta y DGX Spark con MTP y DFlash2.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cyber-Frost-35B SAGE REXL3 5.64 bpw | 13,77B (safetensors), nombre comercial 35B | 262K nativo, 1M en 48 GB+ | EXL3/REXL3 5,64 bpw | Apache 2.0 | Hugging Face (51 descargas) |
| Blackfrost-AI/Cyber-Frost-35B (BF16) | no disponible | 262K nativo | BF16 | Apache 2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B | no disponible | no disponible | BF16 | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativos con modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El metodo de cuantizacion SAGE no esta publicado; la reproducibilidad de la receta depende del fork de ExLlamaV3 del autor.
- La discrepancia entre el nombre comercial (35B) y los parametros reales en safetensors (13,77B) puede inducir a error al dimensionar el hardware.
- La tabla n-gram de 38,15 GiB debe residir en NVMe o RAM del host; en equipos con menos de 64 GB de RAM la transmision desde disco anade latencia.
- Alucinacion y sesgos: no hay documentacion especifica en la model card; el dominio de ciberseguridad y red team incrementa el riesgo de contenido ofensivo o inexacto.
- El soporte multilingue se declara de forma generica; no se detalla la cobertura ni la calidad por idioma.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia del checkpoint base y del modelo Qwen4 subyacente.
- Requiere ExLlamaV3 con soporte de `K` auto-descriptivo por tensor; otros runners (llama.cpp, vLLM, TGI) no estan soportados segun la informacion disponible.
- El checkpoint es reciente (diciembre de 2026) y con muy pocas descargas; el soporte de la comunidad es limitado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vcruz305/Cyber-Frost-35B-SAGE-REXL3-5.64bpw
- Modelo base: https://huggingface.co/Blackfrost-AI/Cyber-Frost-35B
- Modelo Qwen4 de referencia: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint DFlash2: https://huggingface.co/Blackfrost-AI/Cyber-Frost-35B-DFlash2
- Receta de servicio: https://github.com/vcruz305/Qwen4-35B-A3B-SAGE-EXL3-recipe
