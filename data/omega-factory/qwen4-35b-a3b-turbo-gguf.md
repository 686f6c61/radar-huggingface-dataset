# Omega-Factory/Qwen4-35B-A3B-Turbo-GGUF

## Resumen

Qwen4-35B-A3B-Turbo es una distribucion cuantizada y podada del modelo multimodal Qwen/Qwen4-35B-A3B, publicada por Omega-Factory en formato GGUF para su uso con llama.cpp y ecosistemas compatibles. El modelo base es un transformer de tipo mixture-of-experts (MoE) con 50.481.624.192 parametros totales y 40 capas, disenado para tareas de texto e imagen (pipeline image-text-to-text). Esta build concreta reduce el peso en disco de 111,09 GB a 41,41 GB mediante una combinacion de poda de expertos y cuantizacion, manteniendo un rendimiento cercano al BF16 en las evaluaciones publicadas.

La relevancia de esta ficha radica en que permite ejecutar un modelo MoE multimodal de gran tamano en hardware mas modesto que el requerido por los pesos originales, con verificacion criptografica (SHA-256) de cada artefacto y benchmarks pareados contra la linea base. El autor declara una ventana de contexto de 1.048.576 tokens y compatibilidad con endpoints, lo que lo hace atractivo para despliegues de inferencia local o en servidores con GPU de gama alta.

La licencia es Apache 2.0 y el unico idioma declarado es el ingles. La build incluye dos cuantizaciones (Q8_0 y Q4_K_M) y un proyector multimodal separado en BF16 para el procesamiento de imagenes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture-of-experts), 40 capas, 256 expertos enrutados con top-8 |
| Parametros totales | 50.481.624.192 (50,48 mil millones) |
| Parametros activos | no disponible (top-8 sobre 216 expertos enrutados tras poda; el numero exacto de parametros activos por token no se declara) |
| Longitud de contexto | 1.048.576 tokens (segun repo_description) |
| Tipos de cuantizacion | Q8_0 y Q4_K_M (Q4_K_M recomendada); proyector multimodal en BF16 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); proyector mmproj en GGUF BF16 |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura transformer con mezcla de expertos: 40 capas y 256 expertos enrutados que, tras el proceso de poda aplicado por Omega-Factory, quedan en 216, con enrutamiento top-8 por token. La build Turbo no reentrena el modelo: parte de la revision `c06f0c19d9411aba77f8d5948f69ae825c7161cb` del modelo base, poda expertos y despues cuantiza el resultado. El autor indica explicitamente que el campo `base_model_relation` del Hub solo admite los valores adapter, finetune, merge y quantized, por lo que se ha usado "quantized" como el valor mas cercano aunque la derivacion real incluya poda.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo base dentro de la informacion proporcionada. La innovacion tecnica destacable de esta build es el pipeline de compresion (poda de expertos + cuantizacion) con verificacion pareada: cada artefacto tiene SHA-256 y se compara contra BF16 con pruebas McNemar a nivel de item, lo que permite auditar el impacto real de la cuantizacion mas alla de la precision agregada.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Procesamiento de imagen y texto (image-text-to-text) mediante el proyector mmproj incluido.
- Razonamiento aritmetico y matematico (evaluado en GSM8K y MATH-500).
- Razonamiento de sentido comun y conocimiento general (evaluado en ARC-Challenge).
- Soporte de decodificacion determinista (temperature 0.0, seed 42) para evaluacion reproducible.
- Compatibilidad con endpoints (tag `endpoints_compatible`) para despliegue como servicio.
- Capacidades de tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles declarado.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local: el modelo puede gestionar dialogos multi-turno con contexto muy largo (hasta 1.048.576 tokens) gracias a su ventana extendida, adecuado para sesiones prolongadas o documentos extensos adjuntos.
- Descripcion y analisis de imagenes: usando `llama-mtmd-cli` con el proyector mmproj, se puede pasar una imagen y un prompt de texto para obtener descripciones, responder preguntas sobre el contenido visual o extraer informacion de capturas y fotografias.
- Razonamiento matematico asistido: con un rendimiento del 94,50% en GSM8K y 54,50% en MATH-500 en Q4_K_M, es util para resolver problemas aritmeticos y de nivel de competicion en entornos educativos o de validacion.
- Despliegue en servidor con GPU unica: la cuantizacion Q4_K_M (41,41 GB en disco) permite servir el modelo con `llama-server` en una GPU de 80 GB como la H200, dejando margen para el KV cache y el proyector multimodal.
- Evaluacion y benchmarking reproducible: la build incluye hashes SHA-256 y resultados pareados contra BF16, por lo que sirve como referencia para estudios de impacto de cuantizacion en modelos MoE.
- Prototipado con Ollama: el comando `ollama run hf.co/Omega-Factory/Qwen4-35B-A3B-Turbo-GGUF` permite levantar el modelo rapidamente para pruebas de concepto sin gestion manual de ficheros.
- Integracion en pipelines de inferencia con llama.cpp: al ser GGUF compatible con `-ngl 99 -fa on`, se puede incorporar en servicios backend que ya usen llama.cpp como motor.

## Benchmarks y rendimiento

Resultados publicados por el autor (evaluacion pareada, 200 items por categoria, contra Base-BF16):

| Variante | Tamano en disco | Compresion | ARC-MC | GSM8K | MATH-500 |
|---|---:|---|---:|---:|---:|
| Base-BF16 | 111,09 GB | 1,00x | 99,50% (+0,00 pp) | 95,00% (+0,00 pp) | 48,50% (+0,00 pp) |
| Q8_0 | 53,72 GB | 2,07x | 99,50% (+0,00 pp) | 95,00% (+0,00 pp) | 47,00% (-1,50 pp) |
| Q4_K_M (recomendada) | 41,41 GB | 2,68x | 98,50% (-1,00 pp) | 94,50% (-0,50 pp) | 54,50% (+6,00 pp) |

Analisis de flips McNemar para Q4_K_M:

| Categoria | Correctas quant | Correctas base | Total | Roto | Arreglado | Delta neto |
|---|---:|---:|---:|---:|---:|---:|
| arc_challenge | 197 | 199 | 200 | 2 | 0 | -1,00 pp |
| gsm8k | 189 | 190 | 200 | 5 | 4 | -0,50 pp |
| math500 | 109 | 97 | 200 | 11 | 23 | +6,00 pp |

El autor advierte que la mejora de +6,00 pp en MATH-500 no se ha replicado y que los intervalos de confianza al 95% cruzan cero en ARC-MC y GSM8K, por lo que no debe interpretarse como una mejora real sobre BF16.

## Requisitos de hardware

- VRAM estimada para inferencia: el tamano en disco de Q4_K_M es 41,41 GB; a ello hay que sumar el KV cache (dependiente de contexto, batch y backend) y el proyector mmproj en BF16. El autor indica que el modelo se evaluo en una NVIDIA H200 y advierte que el tamano de artefacto no equivale a requisito de VRAM medido.
- GPU recomendadas: NVIDIA H200 (entorno evaluado), A100 80 GB, H100 80 GB. Para Q8_0 (53,72 GB) se necesita al menos una GPU de 80 GB.
- Cabe en GPU de consumo: no disponible de forma fiable; Q4_K_M (41,41 GB) excede la VRAM de las RTX 4090 (24 GB) y RTX 5090 (32 GB) en una sola unidad, por lo que requeriria offload a CPU o configuraciones multi-GPU no documentadas.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`, `llama-mtmd-cli`), Ollama, y cualquier runtime compatible con GGUF. El tag `endpoints_compatible` sugiere soporte para despliegue como endpoint.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Turbo (esta build) | 50,48 mil M totales, MoE top-8 | 1.048.576 | GGUF Q4_K_M / Q8_0 | Apache 2.0 | Poda + cuantizacion, multimodal, solo ingles |
| Qwen/Qwen4-35B-A3B (base) | 50,48 mil M totales, MoE | no disponible | safetensors/BF16 | Apache 2.0 | Linea base sin comprimir, 111,09 GB |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | No se dispone de datos de otros modelos comparables en la informacion proporcionada |

## Limitaciones y advertencias

- Solo ingles declarado: no se garantiza un rendimiento adecuado en castellano u otros idiomas.
- La poda de expertos (de 256 a 216) puede degradar capacidades no cubiertas por los benchmarks publicados (ARC-MC, GSM8K, MATH-500); no hay evaluacion de otras tareas.
- La mejora reportada en MATH-500 (+6,00 pp) no se ha replicado y el autor la califica de varianza de evaluacion; no debe usarse como argumento de superioridad.
- Riesgo de alucinacion: no se han publicado tasas de alucinacion ni evaluaciones de fidelidad factual en la informacion disponible.
- Sesgos conocidos: no disponible.
- El tamano de artefacto (41,41 GB) no es un requisito de VRAM medido; el consumo real depende del backend, batch y longitud de contexto, y debe validarse con perfilado de memoria pico.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y sus derivados deben verificarse contra los terminos de Qwen/Qwen4-35B-A3B.
- El campo `base_model_relation` esta marcado como "quantized" aunque la derivacion real incluye poda; los usuarios que dependan de esa etiqueta para trazabilidad deben consultar la seccion de procedencia de la model card.
- Repo de 360,8 GB: incluye todas las variantes; descargar solo el fichero deseado.

## Enlaces

- Hugging Face: https://huggingface.co/Omega-Factory/Qwen4-35B-A3B-Turbo-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Pagina de release y benchmarks: https://omega-factory.ai/models/qwen4-35b-a3b-turbo-gguf-v1
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
