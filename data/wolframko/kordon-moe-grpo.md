# wolframko/Kordon-MoE-GRPO

## Resumen

Kordon-MoE-GRPO es un modelo especializado en deteccion de informacion personal identificable (PII) y secretos, desarrollado por wolframko (Roman Khomutov y Artem Parshin, DSTU/Winvestor) como parte de la familia Kordon. Se trata de un modelo de tipo token-classification basado en el modelo base `openai/privacy-filter`, convertido en una mezcla dispersa de expertos (MoE) y ajustado mediante Group Relative Policy Optimization (GRPO). El modelo activa unos 50 millones de parametros por token sobre un total de aproximadamente 1.399 millones, lo que permite inferencia en CPU con 0 VRAM.

El modelo resuelve un problema critico en procesamiento de documentos empresariales: detectar PII y secretos (con 18 clases de PII/secretos y 73 etiquetas BIOES) con baja tasa de falsos positivos en documentos "limpios". Es relevante porque demuestra que un modelo afinado con GRPO y conocimiento de dominio sobre un checkpoint de deteccion de privacidad de OpenAI, comprimido a Q4_0 (1.016 MiB), puede ejecutarse en CPU con latencias de 139-289 ms en documentos de 256-512 tokens con 20 hilos, reduciendo prediciones huerfanas (sin consenso multi-modelo) en un factor de 10 a 18 frente a baselines open source.

El modelo soporta ruso e ingles, se distribuye bajo licencia Apache-2.0 y se publico en diciembre de 2026, con una actualizacion el 31 de diciembre de 2026. Su repositorio ocupa aproximadamente 5,0 GB incluyendo pesos safetensors, el archivo cuantizado Q4_0 y codigo de inferencia AVX2 en C++.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla dispersa de expertos (sparse MoE), basada en `openai/privacy-filter` |
| Parametros totales | 1.399.512.505 (segun metadatos del Hub) |
| Parametros activos | Aproximadamente 50 millones por token |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_0 (via `kordon_moe_grpo_v5_1_q4.opfbin` y `v5_precision/kordon_moe_grpo_v5_q4.opfbin`, 1.016 MiB); safetensors en el checkpoint de Hugging Face |
| Idiomas soportados | Ruso (ru) e ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, `Q4_0` (formato propietario `.opfbin`), configuracion con `tokenizer.json`, `viterbi_biases.json` y `viterbi_calibration.json` |

## Arquitectura y entrenamiento

Kordon-MoE-GRPO es una mezcla dispersa de expertos derivada de `openai/privacy-filter`. El entrenamiento consta de dos etapas. En la etapa 1 se realizo destilacion de tres modelos maestros del conjunto `Kordon-3Ens` (incluido un modelo de 9B) hacia el checkpoint v5.1, alineando las predicciones de los maestros con los tokens del estudiante mediante offsets de caracteres. En la etapa 2 se aplico Group Relative Policy Optimization (GRPO) muestreando G=16 trayectorias por documento, con beta_KL=0.04. La funcion de recompensa penaliza las entidades no detectadas y recompensa los documentos limpios sin falsos positivos.

El modelo integra un decodificador con sesgos y calibracion de Viterbi (`viterbi_biases.json`, `viterbi_calibration.json`), lo que refuerza la coherencia de secuencias de etiquetas BIOES. El pipeline empaqueta las predicciones junto con regex para mejorar la deteccion (los resultados "+R" incluyen regex). La inferencia se implementa en `engine/opf_engine.cpp` con instrucciones AVX2, y `engine/pack_model.py` empaqueta los pesos al formato `Q4_0`. Existen dos checkpoints: v5.1 (por defecto) y v5_precision, este ultimo disenado para producir menos predicciones sin respaldo de otros detectores en una muestra empresarial.

## Capacidades

- Deteccion de entidades mediante token-classification con etiquetado BIOES (73 etiquetas) sobre 18 clases de PII y secretos.
- Deteccion de PII: datos personales identificables en documentos en ruso e ingles.
- Deteccion de secretos: credenciales y secretos embebidos en texto.
- Reconocimiento de entidades nombradas (NER) orientado a privacidad.
- Inferencia en CPU sin VRAM con cuantizacion Q4_0.
- Decodificacion estructurada mediante sesgos y calibracion de Viterbi.
- Combinacion con regex como complemento del clasificador.
- Soporte de pipeline `token-classification` de Hugging Face (safetensors).
- Capacidad de procesamiento de documentos individuales de 256-512 tokens con 20 hilos de CPU en 139-289 ms.
- No se indica soporte de tool calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Redaccion de datos en documentos empresariales: el modelo permite identificar PII y secretos en corpus empresariales anonimizados, procesando en CPU sin necesidad de GPU. Su bajo numero de predicciones huerfanas (31-56 frente a 522-552 de baselines en 500 documentos) lo hace adecuado como capa de deteccion previa a la anonimizacion.
- Cumplimiento normativo y DLP: integracion en pipelines de prevencion de fuga de datos para escanear correos, logs o documentos antes de su almacenamiento o envio externo. La capacidad de ejecutarse en CPU con 0 VRAM facilita el despliegue en entornos sin aceleradores.
- Procesamiento de documentos multilingues rus-ingles: empresas con contenido en ambos idiomas pueden usar el modelo para clasificar entidades sensibles sin necesidad de modelos distintos por idioma.
- Filtrado previo de corpus para entrenamiento de modelos: el modelo puede preprocesar datasets para eliminar PII y secretos antes de su uso en entrenamiento, reduciendo el riesgo de fuga de datos en datasets publicos.
- Revision de registros de aplicaciones y secretos en codigo: la deteccion de secretos permite localizar credenciales expuestas en logs, repositorios o tickets de soporte en entornos con automatizacion en servidores CPU.
- Deteccion en tiempo real en pipelines de auditoria: con latencias de 139-289 ms por documento en 20 hilos de CPU, el modelo sirve para monitorizacion continua de flujos documentales sin inversion en GPU.
- Enriquecimiento de entidades en sistemas analiticos: la salida token-classification con BIOES puede utilizarse para indexar y clasificar documentos por sensibilidad en motores de busqueda internos.

## Benchmarks y rendimiento

Datos publicados en la model card (Q4_0 en CPU). Cada columna muestra AnyF1 / Leak / CleanFPR en porcentaje. AnyF1 da credito a solapamientos; Leak es la proporcion de documentos sensibles con al menos una anotacion perdida; CleanFPR es la proporcion de documentos limpios con al menos una falsa alarma.

| Checkpoint | CastelStudio RU | eGemma Secrets | Hivetrace | RedMadRobot | Macro AnyF1 | Predicciones huerfanas (500 docs) |
|---|---|---|---|---|---|---|
| `openai/privacy-filter` | 96.0 / 5.5 / 52.5 | no disponible | 94.5 / 8.4 / 5.3 | 78.7 / 34.4 / 22.1 | no disponible | 522 |
| `Kordon-MoE-GRPO v5` (`v5_precision/`) | 99.2 / 4.5 / 7.5 | 96.6 / 4.2 / 1.3 | 98.5 / 1.7 / 1.3 | 93.3 / 5.7 / 17.6 | 96.90% (97.00 +R) | 31 (96.4% precision) |
| `Kordon-MoE-GRPO v5.1` (por defecto) | 99.2 / 3.2 / 0.0 | 98.0 / 2.1 / 0.0 | 97.8 / 3.0 / 1.9 | 93.1 / 7.5 / 16.5 | 97.03% (97.10 +R) | 56 (80.3% recall, 86.6% F1 proxy) |

Resultados de evaluacion en 500 documentos empresariales anonimizados: el pipeline v5 obtuvo 96.4% de precision de consenso y 31 huerfanos; el pipeline v5.1 obtuvo 56 huerfanos; el modelo de referencia de 35B en GPU obtuvo 96.3% y 37. Los dos checkpoints de Kordon produjeron entre 31 y 56 huerfanos, frente a 522-552 de los baselines open source (diferencias de 10-18x).

## Requisitos de hardware

- Inferencia en CPU con 0 VRAM usando los pesos Q4_0 (`kordon_moe_grpo_v5_1_q4.opfbin` o `v5_precision/kordon_moe_grpo_v5_q4.opfbin`, 1.016 MiB cada uno).
- Latencia en CPU: 139-289 ms por documento individual de 256-512 tokens con 20 hilos.
- Motor de inferencia AVX2 en C++ (`engine/opf_engine.cpp`).
- Checkpoint completo en safetensors (repositorio de 5,0 GB) para servir con Hugging Face `token-classification` en GPU o CPU.
- GPU recomendadas: no se especifican GPU concretas en la informacion disponible; al activar solo ~50M parametros por token, el modelo es ejecutable en CPU sin GPU dedicada.
- Opciones de despliegue: motor C++ AVX2 propio, pipeline `token-classification` de Hugging Face; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Throughput en GPU: no disponible.

## Comparativa con modelos similares

| Modelo | Arquitectura | Tamano | Macro AnyF1 en 4 holdouts | Licencia / despliegue |
|---|---|---|---|---|
| `Kordon-MoE-GRPO` | MoE disperso, GRPO a nivel de documento | 1.016 MiB CPU Q4_0; ~50M parametros activos | 97.03% (97.10% +R) | Apache-2.0; CPU (0 VRAM) |
| `Kordon-Probe-12M` | `pplx-0.6b` congelado, BiGRU de 2 capas + CRF | Cabeza de 12,5 MB; 372 MiB en CPU Q4 | 97.80% BF16 / 97.55% CPU Q4 | CPU AVX2; 26,8-59,7 ms/doc a batch 8 |
| `Kordon-0.6B-Full` | Qwen3.5 Hybrid de 12 capas afinado + CRF | 239M parametros activos; 480 MiB Q8 / 366 MiB Q4 | 97.70% BF16 / 97.28% CPU Q8 | CPU o GPU; 22,3 ms a 32 tokens |
| `Kordon-Teacher-9B` | `pplx-9b` Hybrid, LoRA r=64 + BIOES-CRF | Adaptador de 307 MB | 97.73% | Maestro (peso 0.45 en Kordon-3Ens) |
| `Kordon-Teacher-BGE` | `BAAI/bge-m3` (XLM-R, 568M) + BIOES-CRF | 1.083 MB | 97.90% | Maestro (peso 0.30 en Kordon-3Ens) |
| `openai/privacy-filter` | Modelo base | no disponible en detalle | no disponible | Apache-2.0; baseline |

La familia Kordon demuestra que distintas arquitecturas (MoE con GRPO, BiGRU/CRF sobre encoder congelado, hybrido afinado) alcanzan rangos de Macro AnyF1 muy proximos (96,8-97,9%) con diferencias en latencia, uso de memoria y numero de predicciones sin consenso.

## Limitaciones y advertencias

- Cobertura linguistica limitada a ruso e ingles; no se indica soporte para otros idiomas.
- La cuantizacion Q4_0 puede introducir perdida de precision respecto al checkpoint en safetensors; no se publican metricas comparativas entre formatos para este modelo.
- El WARN de la model card indica que una prediccion "huerfana" (sin consenso multi-modelo) puede ser una entidad real; los conteos de huerfanos miden desacuerdo, no errores absolutos.
- El checkpoint v5.1 por defecto tiene mayor recall de consenso (80,3%) frente a v5 (96,4% de precision) pero produce mas huerfanos (56 frente a 31); la eleccion depende del balance precision/recall deseado.
- CleanFPR en RedMadRobot es 16,5-17,6%, el punto debil del modelo en el conjunto de holdouts evaluado.
- El modelo es un clasificador de etiquetas; no genera texto ni tiene soporte de agentes, tool calling ni razonamiento extendido.
- No se dispone de informacion sobre sesgos poblacionales o de dominio especificos.
- Aunque la licencia es Apache-2.0, el uso en produccion debe verificar los terminos del modelo base (`openai/privacy-filter`, tambien Apache-2.0) y el archivo `NOTICE`.
- Para despliegues con GPU no se documentan requisitos ni latencias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wolframko/Kordon-MoE-GRPO
- Modelo base: https://huggingface.co/openai/privacy-filter
- Dataset `Kordon-Corpus-159K`: https://huggingface.co/datasets/wolframko/Kordon-Corpus-159K
- `Kordon-Probe-12M`: https://huggingface.co/wolframko/Kordon-Probe-12M
- `Kordon-0.6B-Full`: https://huggingface.co/wolframko/Kordon-0.6B-Full
- `Kordon-Shared128`: https://huggingface.co/wolframko/Kordon-Shared128
- `Kordon-Teacher-9B`: https://huggingface.co/wolframko/Kordon-Teacher-9B
- `Kordon-Teacher-BGE`: https://huggingface.co/wolframko/Kordon-Teacher-BGE
- Paper tecnico (PDF): https://huggingface.co/wolframko/Kordon-Probe-12M/blob/main/paper/kordon_paper.pdf
- Perfil del desarrollador: https://huggingface.co/apararti
- Winvestor: https://winvestor.ru/
