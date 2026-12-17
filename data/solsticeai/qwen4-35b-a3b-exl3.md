# SolsticeAI/Qwen4-35B-A3B-EXL3

## Resumen

SolsticeAI/Qwen4-35B-A3B-EXL3 es un repositorio de cuantizaciones EXL3 (formato de exllamav3) del modelo Qwen/Qwen4-35B-A3B, un modelo multimodal de tipo imagen-texto-a-texto con arquitectura Mixture of Experts (35B parametros totales, 3B activos). El autor, SolsticeAI, publica distintas anchuras de bits (2.5, 3.0, 3.5, 4.0, 5.0 y 6.0 bpw) generadas con exllamav3 v1.7.0, cada una verificada en completitud y evaluada con perplejidad sobre WikiText-2 antes de subirse.

El interes practico de este repositorio es que ofrece versiones cuantizadas de un modelo MoE multimodal de 35B que pueden ejecutarse en GPU de consumo o en configuraciones de servidor con menos VRAM que el modelo original en BF16. Ademas, el autor publica un barrido de anchuras de bits de la tabla de embeddings n-gram (de 8 a 2 bits) que permite reducir el peso del repositorio de 20,80 GB a 5,44 GB con un impacto medido en perplejidad y divergencia KL frente a BF16.

El repositorio esta marcado como work in progress (etiqueta `wip`) y su tamano total es de 197,1 GB, ya que agrupa todas las anchuras de bits y las tablas n-gram alternativas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) sobre transformer, multimodal imagen-texto-a-texto (segun pipeline_tag y nombre del modelo base) |
| Parametros totales | 35B (segun nombre del modelo base Qwen4-35B-A3B) |
| Parametros activos | 3B (segun nombre del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 (exllamav3) a 2.5, 3.0, 3.5, 4.0, 5.0 y 6.0 bpw; tabla n-gram en 8, 6, 5, 4, 3 y 2 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (EXL3, compatible con exllamav3) |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen4-35B-A3B es un modelo Mixture of Experts con 35B parametros totales y 3B activos por token, con capacidad multimodal de entrada imagen-texto y salida texto (pipeline `image-text-to-text`). La model card del repositorio cuantizado no detalla la arquitectura interna del modelo base, los datos de entrenamiento, el numero de tokens vistos ni si hubo fases de RLHF o DPO; esa informacion corresponde a la model card del modelo original, no incluida en la informacion proporcionada.

La innovacion tecnica de este repositorio es la cuantizacion EXL3 con exllamav3 v1.7.0, que incluye una tabla de embeddings n-gram hasheada (bigramas y trigramas leidos en la capa 2). El autor realiza un barrido de anchuras de bits de esa tabla (K8 a K2) manteniendo el resto de pesos sin cambios. Los resultados muestran que K >= 4 anade como maximo +0,0024 de divergencia KL frente a BF16 respecto a la tabla K8 original, mientras que K3 (+0,0052) y K2 (+0,0184) degradan mas de lo que compensa el ahorro. La perplejidad en WikiText-2 se mantiene dentro del error para K >= 4.

## Capacidades

- Generacion de texto y razonamiento multimodal: el pipeline declarado es `image-text-to-text`, por lo que el modelo acepta imagenes y texto como entrada y genera texto.
- Procesamiento de imagenes: al derivar de un modelo con pipeline imagen-texto-a-texto, se espera soporte de comprension visual, aunque la model card no detalla tareas concretas.
- Razonamiento y generacion de codigo: no verificable con los datos disponibles; no se han publicado benchmarks de codigo ni de razonamiento en este repositorio.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; el campo de idiomas no esta informado.
- Modo de pensamiento (thinking): no disponible en la informacion proporcionada.
- Ejecucion eficiente en GPU de consumo: gracias a la cuantizacion EXL3 a partir de 2,5 bpw, el modelo puede cargarse en GPUs con menos VRAM que el BF16 original.

## Casos de uso

- Asistente multimodal local en estacion de trabajo: con la cuantizacion de 2,5 bpw (34,95 GB) o 3,0 bpw (37,14 GB), el modelo puede ejecutarse en una GPU de 48 GB o en dos GPUs de 24 GB, permitiendo consultas sobre imagenes y texto sin depender de la nube.
- Analisis de documentos con imagenes: el pipeline imagen-texto-a-texto permite extraer informacion de capturas, diagramas o documentos escaneados combinados con preguntas en texto, usando la cuantizacion de 4,0 bpw (41,43 GB con tabla K8, 31,19 GB con tabla K4) para mayor fidelidad.
- Servicio de inferencia con exllamav3: el formato EXL3 esta disenado para el motor exllamav3, por lo que el modelo puede desplegarse como servidor de inferencia con batching y atencion optimizada en GPUs Ampere o superiores.
- Reduccion de huella en disco y VRAM con tabla n-gram de baja precision: para entornos con almacenamiento limitado, sustituir la tabla K8 (20,80 GB) por K4 (10,56 GB) reduce el peso total del 4,0 bpw de 41,43 GB a 31,19 GB con un aumento de KLD de solo +0,0024 frente a BF16.
- Evaluacion comparativa de cuantizaciones: investigadores interesados en el impacto de la cuantizacion EXL3 sobre modelos MoE pueden usar las distintas anchuras publicadas (2,5 a 6,0 bpw) y las tablas K2 a K8 para estudiar la relacion entre bits y perplejidad.
- Prototipado de aplicaciones de vision-lenguaje: desarrolladores que necesiten probar pipelines de imagen-texto con un modelo de 35B MoE pueden usar la version de 3,0 bpw con tabla K5 (29,55 GB) como compromiso entre calidad y requisitos de memoria.
- Investigacion sobre tablas n-gram hasheadas: el barrido publicado permite reproducir el efecto de la precision de la tabla n-gram en la perplejidad de WikiText-2 y en la divergencia KL frente a BF16, con scripts en `reproduce/`.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son de perplejidad en WikiText-2 y divergencia KL frente a BF16 para las distintas anchuras de bits y tablas n-gram. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

Perplejidad por anchura de bits (tabla n-gram K8 por defecto):

| Anchura | Perplejidad WikiText-2 | Tamano (GB) |
|---|---|---|
| 2.5 bpw | 7,6051 ± 0,0535 | 34,95 |
| 3.0 bpw | 7,5280 ± 0,0530 | 37,14 |
| 3.5 bpw | 7,5310 ± 0,0530 | 39,16 |
| 4.0 bpw | 7,5126 ± 0,0528 | no disponible en la tabla de anchuras |
| 5.0 bpw | 7,5097 ± 0,0528 | 45,55 |
| 6.0 bpw | 7,5039 ± 0,0528 | 49,76 |

Barrido de la tabla n-gram (KLD y top-1 frente a BF16):

| Pesos | Tabla | Total GB | PPL ± err | KLD vs BF16 | Top-1 vs BF16 |
|---|---|---|---|---|---|
| 4.0bpw | K8 (stock) | 41,43 | 7,5126 ± 0,05282 | 0,0399 | 0,9195 |
| 4.0bpw | K4 | 31,19 | 7,5103 ± 0,05275 | 0,0423 | 0,9174 |
| 3.0bpw | K8 (stock) | 37,23 | 7,5280 ± 0,05303 | 0,0860 | 0,8838 |
| 3.0bpw | K6 | 32,11 | 7,5292 ± 0,05306 | 0,0863 | 0,8835 |
| 3.0bpw | K5 | 29,55 | 7,5330 ± 0,05311 | 0,0863 | 0,8831 |
| 3.0bpw | K4 | 26,99 | 7,5300 ± 0,05304 | 0,0872 | 0,8832 |
| 3.0bpw | K3 | 24,43 | 7,5443 ± 0,05320 | 0,0912 | 0,8806 |
| 3.0bpw | K2 | 21,87 | 7,5713 ± 0,05336 | 0,1044 | 0,8752 |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente el tamano del fichero de pesos mas overhead de contexto y cache KV. Para 2,5 bpw (34,95 GB) se necesitan al menos 36-40 GB de VRAM; para 3,0 bpw (37,14 GB) al menos 38-42 GB; para 4,0 bpw (41,43 GB con K8, 31,19 GB con K4) al menos 33-45 GB segun la tabla elegida; para 6,0 bpw (49,76 GB) al menos 52 GB.
- GPU recomendadas: A100 80 GB, H100 80 GB, RTX 6000 Ada (48 GB) para las anchuras bajas con tabla reducida; configuraciones multi-GPU de 2x24 GB para 2,5-3,0 bpw.
- Cabe en GPU de consumo: si, en GPUs de 24 GB solo con tensor parallelism o descarga parcial; en GPUs de 48 GB (RTX 6000 Ada, A6000) caben las anchuras de 2,5 a 4,0 bpw con tabla K4.
- Opciones de despliegue: exllamav3 (formato nativo EXL3). No se mencionan otros motores compatibles (vLLM, llama.cpp, Ollama, TGI) en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (BF16) | 35B totales / 3B activos | no disponible | Referencia BF16 del cuantizado | Apache 2.0 | Hugging Face (Qwen/Qwen4-35B-A3B) |
| SolsticeAI/Qwen4-35B-A3B-EXL3 (este) | 35B totales / 3B activos | no disponible | PPL WikiText-2 7,50-7,61 segun anchura | Apache 2.0 | Hugging Face, WIP |
| Otras cuantizaciones de Qwen4-35B-A3B | 35B totales / 3B activos | no disponible | no disponible | Apache 2.0 (heredada) | no disponible en la informacion |

No se dispone de datos de benchmarks de modelos alternativos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio esta marcado como work in progress (`wip`); el autor indica que las builds siguen ejecutandose y que los pesos llegan por subcarpetas, aunque en la model card todas las anchuras listadas aparecen como "ready".
- Los benchmarks publicados se limitan a perplejidad en WikiText-2 y divergencia KL frente a BF16; no se han evaluado calidad de codigo ni de razonamiento.
- Las tablas n-gram K6, K5, K3 y K2 solo se midieron sobre los pesos de 3,0 bpw, y K4 sobre 3,0 y 4,0 bpw; no se han probado en 2,5, 3,5, 5,0 ni 6,0 bpw.
- Las tablas K3 y K2 degradan la divergencia KL de forma notable (+0,0052 y +0,0184 respectivamente) y el autor no las recomienda.
- La tabla n-gram usa un formato con un solo K por tabla, por lo que no se soportan bits mixtos por orden (por ejemplo, bigrama a 4 bits y trigrama a 3 bits).
- `util/convert_ngram.py` no es utilizable para Qwen4 porque asume filas de 160 elementos y Qwen4 usa filas de 128.
- El campo de idiomas no esta informado, por lo que no se puede garantizar cobertura multilingue.
- Riesgo de alucinacion y sesgos: no disponible en la informacion proporcionada; son caracteristicas del modelo base, no documentadas aqui.
- Restricciones de licencia: Apache 2.0, permite uso comercial con las obligaciones habituales de atribucion y aviso de licencia.
- El tamano total del repositorio (197,1 GB) incluye todas las anchuras y tablas; descargar el repositorio completo no es necesario si solo se quiere una anchura concreta, para lo que existen repositorios independientes por anchura.

## Enlaces

- Repositorio principal: https://huggingface.co/SolsticeAI/Qwen4-35B-A3B-EXL3
- Repositorios por anchura:
  - https://huggingface.co/SolsticeAI/Qwen4-35B-A3B-EXL3-2.5bpw
  - https://huggingface.co/SolsticeAI/Qwen4-35B-A3B-EXL3-3.0bpw
  - https://huggingface.co/SolsticeAI/Qwen4-35B-A3B-EXL3-3.5bpw
  - https://huggingface.co/SolsticeAI/Qwen4-35B-A3B-EXL3-4.0bpw
  - https://huggingface.co/SolsticeAI/Qwen4-35B-A3B-EXL3-5.0bpw
  - https://huggingface.co/SolsticeAI/Qwen4-35B-A3B-EXL3-6.0bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Herramienta de cuantizacion exllamav3: https://github.com/turboderp-org/exllamav3
