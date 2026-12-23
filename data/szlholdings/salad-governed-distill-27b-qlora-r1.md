# SZLHOLDINGS/salad-governed-distill-27b-qlora-r1

## Resumen

`SZLHOLDINGS/salad-governed-distill-27b-qlora-r1` (nombre de visualizacion "Qhapaq governed-distill-27b-qlora-r1") es un adaptador LoRA entrenado mediante QLoRA y SFT sobre el modelo base `Qwen/Qwen3.8-27B`, publicado por la organizacion SZLHOLDINGS. El repositorio se presenta como un "training report" de un pipeline de destilacion gobernada, con un curriculum asociado (`SZLHOLDINGS/ring-curriculum-v1`), y no como un modelo listo para produccion.

La relevancia tecnica es limitada: el propio autor etiqueta el estado como "MEASURED" y la unica evaluacion registrada en la model card (`governed-distill-w30-student-eval-20261107.json`) tiene resultado FAIL, ademas de referirse a un modelo distinto (`SZLHOLDINGS/SZL-GovernedDistill-0.8B-v1`) que fue retirado del Hub el 25 de noviembre de 2026. La auditoria incluida en la propia card marca como FAILED la afirmacion de que los pesos estan fusionados y se pueden cargar directamente.

El repo ocupa 4,2 GB, declara licencia Apache 2.0 y esta etiquetado como `peft`, `lora`, `sft` y `text-generation`, pero no documenta parametros, contexto, idiomas ni datos de entrenamiento mas alla de las referencias al curriculum y a los receipts.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer Qwen/Qwen3.8-27B; arquitectura interna del base no disponible |
| Parametros totales | No disponible para el adaptador; el base se identifica como 27B en el nombre del repo |
| Parametros activos | No disponible (no se indica que el base sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | QLoRA en entrenamiento (segun el nombre del repo); cuantizaciones de inferencia no disponibles |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA); no hay pesos fusionados publicados |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de bajo rango entrenado con QLoRA sobre el modelo base `Qwen/Qwen3.8-27B`. La libreria declarada es `peft` y las etiquetas incluyen `lora`, `sft`, `transformers` y `trl`, lo que indica un ajuste supervisado (SFT) con la pila TRL. El pipeline se describe como "governed distillation" con un curriculum llamado `SZLHOLDINGS/ring-curriculum-v1`, pero la card no publica numero de tokens, composicion del dataset, hiperparametros del LoRA (rango, alpha, modulos objetivo), ni si hubo etapas de RLHF o DPO.

La card incluye un sistema de "receipts" con manifiestos firmados (`holo/holo-manifest-v1-1.json` y su firma `.sig`) y una seccion de auditoria que verifica las afirmaciones del propio documento. Esa auditoria marca como **FAILED** la afirmacion "merged weights / load directly", porque no existe `merge_receipt.json`. En la practica esto significa que no hay evidencia de que los pesos del adaptador se hayan fusionado con el base ni de que el resultado sea cargable como modelo autonomo. La unica metrica de evaluacion listada (`governed-distill-w30-student-eval-20261107.json`) tiene estado FAIL y corresponde a otro modelo de la organizacion.

## Capacidades

- Generacion de texto conversacional, segun el pipeline declarado (`text-generation`, etiqueta `conversational`).
- Ajuste supervisado (SFT) sobre el modelo base, orientado presumiblemente a tareas del curriculum `ring-curriculum-v1`; el contenido de ese curriculum no se detalla.
- Capacidades heredadas de `Qwen/Qwen3.8-27B` (razonamiento, codigo, matematicas, multilingue) no verificadas en este adaptador: la card no aporta evaluaciones propias.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles (el campo de idiomas esta vacio en el repo).
- Modo de razonamiento extendido (etiquetas think): no disponible.
- Vision o audio: no disponible.

## Casos de uso

- **Investigacion de pipelines de destilacion gobernada**: el repo sirve como caso de estudio de un flujo con receipts firmados, auditoria de afirmaciones y curriculos versionados; es util para quien disena trazabilidad en entrenamiento, no para quien busca un modelo funcional.
- **Reproduccion de adaptadores LoRA sobre Qwen3.8-27B**: un equipo con acceso al base puede cargar el adaptador con PEFT y evaluar si el SFT aporta algo en su dominio, siempre que asuma que no hay pesos fusionados ni evaluacion positiva publicada.
- **Auditoria de model cards**: la seccion "Claim check" y los manifiestos `holo/` son un ejemplo practico de verificacion de afirmaciones tecnicas (por ejemplo, detectar que "merged weights" no esta respaldado por ningun receipt).
- **Benchmarking interno de SFT con TRL**: el adaptador puede usarse como punto de partida para comparar configuraciones de LoRA/QLoRA sobre el mismo base en tareas conversacionales.
- **Formacion y docencia**: util para explicar la diferencia entre adaptador PEFT, pesos fusionados y modelo desplegable, y por que un repo etiquetado como `peft` no se carga con `AutoModelForCausalLM` sin el base.
- **No recomendado para atencion al cliente, generacion de codigo en produccion ni agentes**: no hay evidencia de calidad (la unica evaluacion es FAIL), no hay datos de contexto, idiomas ni tool calling, y la licencia del base debe verificarse por separado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La unica entrada de evaluacion en la model card es la siguiente, y no corresponde a este adaptador:

| Receipt | Score | Estado | Modelo evaluado | Curriculum |
|---|---|---|---|---|
| `governed-distill-w30-student-eval-20261107.json` | FAIL | FAIL | `SZLHOLDINGS/SZL-GovernedDistill-0.8B-v1` (retirado del Hub el 2026-11-25) | `SZLHOLDINGS/governed-distill-4b-sft-v3-topup` (46 ejemplos aceptados por gate, decodificacion con restriccion de copia) |
| `training_report.json` | - | - | - | `SZLHOLDINGS/ring-curriculum-v1` |

## Requisitos de hardware

- **VRAM para el adaptador**: el repo pesa 4,2 GB en disco; el adaptador en si es mucho menor, pero la inferencia requiere cargar el modelo base `Qwen/Qwen3.8-27B` completo.
- **VRAM estimada para el base en BF16**: aproximadamente 54 GB de pesos mas overhead de activaciones y KV cache; no cabe en GPU de consumo.
- **VRAM estimada con cuantizacion de 4 bits**: del orden de 14-16 GB de pesos, lo que permitiria ejecutarlo en una RTX 4090 (24 GB) con contexto moderado; estimacion orientativa, no publicada por el autor.
- **GPU recomendadas**: A100 80 GB o H100 para BF16; RTX 4090 / RTX 6000 Ada solo con cuantizacion agresiva.
- **Opciones de despliegue**: PEFT + Transformers para cargar el adaptador sobre el base; vLLM y TGI soportan adaptadores LoRA dinamicos si el base esta soportado; llama.cpp/Ollama requeririan fusionar el adaptador y convertir a GGUF, paso para el que no hay receipt ni instrucciones en la card.
- **Latencia y throughput**: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `SZLHOLDINGS/salad-governed-distill-27b-qlora-r1` | Adaptador LoRA sobre base de 27B | No disponible | Evaluacion FAIL (de otro modelo) | Apache 2.0 | Adaptador PEFT, sin pesos fusionados |
| `Qwen/Qwen3.8-27B` (base) | 27B | No disponible en esta ficha | No disponible en esta ficha | La del repo del base (no verificada aqui) | Modelo completo en el Hub |
| Adaptadores LoRA genericos sobre Qwen 27B | Variable (rango del LoRA) | Heredado del base | Habitualmente no publicado | Segun autor | Repos `peft` en el Hub |

La comparativa relevante es con el propio modelo base: este repo no anade pesos nuevos desplegables, solo un adaptador cuyo efecto no esta cuantificado. Frente a otros adaptadores LoRA de la misma familia, la diferencia es el andamiaje de auditoria (receipts, manifiestos firmados, claim check), no una mejora medida de capacidades.

## Limitaciones y advertencias

- **Sin pesos fusionados**: la auditoria interna de la card marca como FAILED la afirmacion de que los pesos se pueden cargar directamente; es obligatorio disponer de `Qwen/Qwen3.8-27B` para usar el adaptador.
- **Evaluacion negativa**: el unico receipt de evaluacion tiene estado FAIL y corresponde a otro modelo (`SZL-GovernedDistill-0.8B-v1`), retirado del Hub el 25 de noviembre de 2026.
- **Documentacion incompleta**: no hay datos de contexto, idiomas, dataset, hiperparametros del LoRA ni composicion del curriculum.
- **Riesgo de alucinacion**: no evaluado; sin benchmarks no puede acotarse.
- **Sesgos conocidos**: no documentados; heredados en su caso del modelo base.
- **Licencia**: el adaptador declara Apache 2.0, pero el uso comercial depende tambien de la licencia de `Qwen/Qwen3.8-27B`, que debe verificarse en su repositorio.
- **Estado del proyecto**: el repo se describe como "training report only" y "Estate keep: live Salad program hold"; no hay indicios de mantenimiento ni de soporte.
- **Trazabilidad**: los receipts estan firmados y referenciados por revision del Hub (`1e56d23cf57e`), pero parte de los artefactos figuran como "LFS / not fetched", por lo que su contenido no es verificable sin descarga.
- **Uso en produccion**: no recomendado sin una evaluacion propia sobre el dominio objetivo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/SZLHOLDINGS/salad-governed-distill-27b-qlora-r1
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Organizacion SZLHOLDINGS: https://huggingface.co/SZLHOLDINGS
- GitHub de la organizacion: https://github.com/szl-holdings
- Manifiesto holo: https://huggingface.co/SZLHOLDINGS/salad-governed-distill-27b-qlora-r1/blob/1e56d23cf57eafba6ed4ae719ac5fde07182f3c4/holo/holo-manifest-v1-1.json
- Firma del manifiesto: https://huggingface.co/SZLHOLDINGS/salad-governed-distill-27b-qlora-r1/blob/1e56d23cf57eafba6ed4ae719ac5fde07182f3c4/holo/holo-manifest-v1-1.json.sig
- Grafo de receipts: https://huggingface.co/SZLHOLDINGS/salad-governed-distill-27b-qlora-r1/blob/1e56d23cf57eafba6ed4ae719ac5fde07182f3c4/holo/receipt-chain-3d-v1-1.svg
- Training report: https://huggingface.co/SZLHOLDINGS/salad-governed-distill-27b-qlora-r1/blob/main/training_report.json
- Receipt de evaluacion: https://huggingface.co/datasets/SZLHOLDINGS/model-eval-receipts/blob/main/governed-distill-w30-student-eval-20261107.json
