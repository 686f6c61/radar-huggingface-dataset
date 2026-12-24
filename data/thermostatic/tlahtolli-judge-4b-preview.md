# Thermostatic/tlahtolli-judge-4b-preview

## Resumen

Tlahtolli-Judge-4B Preview es un juez de traduccion en pares (cross-encoder) que evalua y ordena candidatos de traduccion entre espanol o ingles y nahuatl vivo de Mexico. Lo desarrolla el usuario Thermostatic y se presenta como una adaptacion (adapter) sobre el traductor base `Thermostatic/neuraltranslate-nahuatl-qwen3.5-4b-preview`, con cabecera de clasificacion adicional (`best_head.pt`). No genera texto nuevo: puntua pares (candidato de referencia/candidato de sistema) para decidir cual es la mejor traduccion.

Su aportacion tecnica clave es la antisimetria exacta: la puntuacion final se calcula como `(f(A, B) - f(B, A)) / 2`, de modo que el orden de presentacion de los candidatos no introduce sesgo de posicion. El autor lo entrena sobre pares residuales dificiles (`SEL32_OOF`) en lugar de datos triviales, y lo orienta a torneos de seleccion entre los 6 mejores candidatos (round-robin) o a la verificacion de pares de preferencia para RL, DPO o SimPO.

El modelo es relevante porque el pipeline de traduccion a lenguas de bajos recursos depende tanto del generador como de un selector fiable: el juez mejora metricas agregadas del sistema completo (por ejemplo, chrF++ 40,37 en direccion NAH→ frente a 40,17 del reordenador puntual `QE-4B`). Se distribuye bajo licencia Apache 2.0 con 0 descargas y 0 likes en el momento de la consulta, lo que lo situa como un artefacto de investigacion en fase preview.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cross-encoder de pares basado en Qwen3.5 de 4B (fine-tune con adapter y cabecera de clasificacion) |
| Parametros totales | 4B (tamano nominal de la familia del modelo base) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo solo incluye `adapter_4b.safetensors` en safetensors) |
| Idiomas soportados | nah (nahuatl), nhe, azz, nlv, es, en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (`adapter_4b.safetensors`) + `best_head.pt` (PyTorch) |

## Arquitectura y entrenamiento

Se trata de un cross-encoder antisimetrico de 4B inicializado a partir de `Tlahtolli-QE-4B v1.5`, que a su vez deriva del traductor `neuraltranslate-nahuatl-qwen3.5-4b-preview`. La entrada al modelo es un par de traducciones (A, B) y la salida es una puntuacion de preferencia; al combinar `f(A, B)` y `f(B, A)` con media resta se elimina el sesgo de posicion, propiedad que el autor destaca como "exact antisymmetry -> zero position bias". El repo incluye logs de evaluacion intermedios (`eval_step_*.json`).

El entrenamiento se realiza sobre pares candidatos residuales "duros" (`SEL32_OOF`) seleccionados por un sistema out-of-fold, y los datos base proceden de corpus nahuatl seculares auditados, con 0% de objetivos nahuatl sinteticos y 0% de filtracion de benchmarks (deduplicacion NFKD e INALI contra todos los splits de dev, test y contraste, mediante `LeakGuardV4`). No se detalla en la informacion disponible el numero total de tokens de entrenamiento, la composicion exacta del dataset ni si se aplico RLHF, DPO o similes; tampoco hay datos sobre tecnicas de decodificacion especulativa o atencion lineal para el juez.

## Capacidades

- Estimacion de calidad de traduccion sin referencia (quality estimation) orientada a nahuatl y espanol/ingles.
- Juicio pairwise de traducciones: compara dos candidatos y devuelve preferencia con antisimetria exacta.
- Reordenacion (reranking) de candidatos, pensado para torneos round-robin sobre los 6 mejores (Top-6).
- Verificacion de pares de preferencia para datos de entrenamiento RL, DPO o SimPO.
- Condicionamiento explicito de variedad linguistica: `nhe` (huasteca oriental), `nhw` (huasteca occidental), `azz` (sierra de Puebla) y otras variedades de nahuatl y pipil listadas en las etiquetas (`nah`, `nhe`, `azz`, `nlv`, `es`, `en`).
- Evaluacion y filtrado de corpus en pipelines de traduccion automatica.
- No se documenta soporte de tool calling ni de agentes multi-paso para este modelo concreto.

## Casos de uso

- Seleccion de la mejor traduccion en produccion: dado un conjunto de candidatos generados por el traductor de 4B (o varios), el juez ejecuta un torneo Top-6 y elige el ganador; el pipeline completo eleva chrF++ de 40,17 a 40,37 en NAH→ y de 33,04 a 33,34 en AMNLP es→nah.
- Filtrado de corpus paralelos: se puntuan pares es→nah y en→nah para descartar traducciones de baja calidad antes de incorporarlas a memorias de traduccion o datos de entrenamiento.
- Generacion de datos de preferencia para RL: el juez verifica y etiqueta pares de preferencia empleados en entrenamiento DPO, SimPO o GSPO de traductores nahuatl.
- Evaluacion automatica de sistemas de traduccion: como sustituto o complemento de metricas como chrF++ en entornos sin referencias fiables, usando el juicio pairwise entre candidatos.
- Control de variedad dialectal: comprobar que una traduccion dirigida a `nhe` o `azz` es preferible frente a variantes de otra learn, gracias al condicionamiento explicito de variedad.
- Integracion en pipelines de calidad de datos academicos: revision de traducciones de textos culturales o documentales al nahuatl antes de su publicacion o archivado.
- Deteccion de errores groseros en sistemas automaticos: el juez puede actuar como etapa de rechazo (reject option) cuando la preferencia es debil o inconsistente.

## Benchmarks y rendimiento

La model card aporta resultados del sistema completo en dev sin fuga (14 splits, 2.100 frases; chrF++ salvo la columna AMNLP que es chrF):

| Selector / pipeline | ALL (chrF++) | →NAH (Raw / INALI) | NAH→ | AMNLP es→nah (chrF) |
|---|---:|---:|---:|---:|
| RL11-4B single-shot greedy | 34,22 | 29,90 / 33,15 | 38,54 | 32,42 |
| SEL32_OOF (QE-4B pointwise reranker) | 35,59 | 31,02 / 34,39 | 40,17 | 33,04 |
| SEL32_OOF + Tlahtolli-Judge-4B (Top-6 tournament) | 35,62 | 30,88 / 34,20 | 40,37 (+0,20) | 33,34 (+0,30) |
| SEL36 (w/ Synth-4B) + Tlahtolli-Judge-4B | 35,65 | 31,14 / 34,46 | 40,15 | 32,90 |

No se han publicado resultados de benchmarks en la informacion disponible para pruebas estandar de clasificacion de texto (MMLU, HumanEval, GSM8K, etc.), lo cual es coherente con un modelo de juicio especifico de traduccion.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; como referencia, un modelo de 4B en bf16 ronda los 8-9 GB de pesos y en 8-bit unos 4-5 GB, pero el repo solo contiene un adapter de 0,1 GB, por lo que el requisito real depende del modelo base cargado.
- GPU recomendadas: no disponibles en la informacion; la model card menciona demos con ZeroGPU de Hugging Face para modelos del mismo ecosistema, pero no especifica GPU concretas.
- Cabe en GPU de consumo: no confirmado; por el tamano nominal de 4B cabria en tarjetas con 16-24 GB (RTX 4090, RTX 3090) cargando el traductor base y el adapter, pero es una inferencia no documentada.
- Opciones de despliegue: no disponibles; el repo incluye PyTorch (`best_head.pt`) y safetensors para el adapter, y se mencionan demos ZeroGPU, pero no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El juez evalua pares, por lo que en un torneo Top-6 el coste aproximado es de 15 comparaciones por frase (inferencia no medida en la model card).

## Comparativa con modelos similares

| Modelo | Tamano | Funcion | Metricas relevantes | Licencia | Disponibilidad |
|---|---|---|---|---:|---|
| Tlahtolli-Judge-4B Preview | 4B | Cross-encoder pairwise antisimetrico | 40,37 NAH→ / 33,34 AMNLP en pipeline | Apache 2.0 | HF (0 descargas) |
| Tlahtolli-QE-4B (v1.5) | 4B | Quality estimation puntual sin referencia | 99,47% SSA 2x2 no vista; 40,17 NAH→ en pipeline | Apache 2.0 (segun ecosistema) | HF |
| Tlahtolli-QE-XLM-large | 560M | Quality estimation puntual | no disponible en la informacion | no disponible en la informacion | HF |
| Tlahtolli-Synth-4B Preview | 4B | Fusión de multiples borradores | 34,75 greedy / 39,36 NAH→ greedy | Apache 2.0 (segun ecosistema) | HF |

La comparativa directa es limitada porque el juez resuelve una tarea distinta (pairwise antisimetrico) frente al QE puntual (pointwise, p. ej. Tlahtolli-QE-4B) y frente al sintetizador (fusión de borradores), aunque todos operan sobre el mismo traductor base de 4B.

## Limitaciones y advertencias

- Modelo en estado preview: el creador lo etiqueta explicitamente como Preview y con 0 descargas y 0 likes en el momento consultado; no debe considerarse estable para produccion.
- Depende del modelo base: el repo solo contiene un adapter y una cabecera, por lo que el juez no funciona de forma autonoma sin cargar `neuraltranslate-nahuatl-qwen3.5-4b-preview`.
- Sin datos publicados sobre sesgos, tasa de alucinacion, longitud de contexto efectiva ni calidad fuera del dominio nahuatl/es/en.
- Cobertura de variedades limitada a las listadas (`nah`, `nhe`, `azz`, `nlv`, `es`, `en`); otras variantes o variedades de nahuatl no estan documentadas.
- La antisimetria elimina el sesgo de posicion, pero no garantiza ausencia de sesgos de preferencia ni de error en traducciones creativas o de dominios no vistos.
- Licencia Apache 2.0: permite uso comercial y modificaciones; aun asi, el aviso de preview aconseja no desplegarlo sin evaluacion previa.
- Coste computacional en torneos: un torneo Top-6 implica 15 comparaciones por frase, lo que multiplica la latencia del pipeline por 15 respecto a una pasada del traductor.
- No se documentan requisitos de hardware, cuantizacion compatible ni soporte de despliegue optimizado; la integracion en produccion exige validacion propia.

## Enlaces

- Hugging Face: https://huggingface.co/Thermostatic/tlahtolli-judge-4b-preview
- Modelo base: https://huggingface.co/Thermostatic/neuraltranslate-nahuatl-qwen3.5-4b-preview
- Traductor recomendado (flagship): https://huggingface.co/Thermostatic/neuraltranslate-nahuatl-qwen3.5-4b-klsdoa-preview
- Traductor evolucionado: https://huggingface.co/Thermostatic/neuraltranslate-nahuatl-qwen3.5-4b-evomerge-preview
- Traductor RL11: https://huggingface.co/Thermostatic/neuraltranslate-nahuatl-qwen3.5-4b-rl11-preview
- Traductor Fork-FWD: https://huggingface.co/Thermostatic/neuraltranslate-nahuatl-qwen3.5-4b-fork-fwd-preview
- Traductor Fork-REV: https://huggingface.co/Thermostatic/neuraltranslate-nahuatl-qwen3.5-4b-fork-rev-preview
- Baseline Qwen3.5 4B: https://huggingface.co/Thermostatic/neuraltranslate-nahuatl-qwen3.5-4b-preview
- Baseline MoE 35B-A3B: https://huggingface.co/Thermostatic/neuraltranslate-nahuatl-qwen4-35b-a3b-preview
- Baseline ByT5: https://huggingface.co/Thermostatic/neuraltranslate-nahuatl-byt5-large-preview
- Quality estimation 4B: https://huggingface.co/Thermostatic/tlahtolli-qe-4b-preview
- Quality estimation XLM-large: https://huggingface.co/Thermostatic/tlahtolli-qe-xlm-large-preview
- Sintetizador 4B: https://huggingface.co/Thermostatic/tlahtolli-synth-4b-preview
- Embeddings 4B: https://huggingface.co/Thermostatic/tlahtolli-embed-4b-preview
- Embeddings E5-large: https://huggingface.co/Thermostatic/tlahtolli-embed-e5-large-preview
- Identificador de variantes 4B: https://huggingface.co/Thermostatic/tlahtolli-variant-id-4b-preview
- Demo ZeroGPU 4B + ByT5: https://huggingface.co/spaces/Thermostatic/neuraltranslate-nahuatl-preview
- Demo ZeroGPU 35B-A3B: https://huggingface.co/spaces/Thermostatic/neuraltranslate-nahuatl-35b-preview
