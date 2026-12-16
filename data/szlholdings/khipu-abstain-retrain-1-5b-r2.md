# SZLHOLDINGS/khipu-abstain-retrain-1.5b-r2

## Resumen

Amawta abstain-retrain-1.5b-r2 (repo `SZLHOLDINGS/khipu-abstain-retrain-1.5b-r2`) es un adaptador PEFT entrenado con QLoRA sobre el modelo base Qwen/Qwen2.5-1.5B-Instruct, desarrollado por SZL Holdings dentro de su linea "Khipu" (linea C). El modelo esta disenado para un comportamiento especifico de "abstencion" (abstain): ante determinadas condiciones restringidas, el adaptador debe abstenerse de responder en lugar de generar una salida, en el contexto de un "governed-agent" con modo "proposal-only".

El artefacto se publica como adaptador (no como pesos completos) y la propia model card lo marca explicitamente como `research-only`, con `publication_eligible: false` y `autonomy_eligible: false`. El autor indica que los pesos estan disponibles, que las evaluaciones se han medido (`evals: MEASURED`) y que existe un merge en fp16 verificado el 2026-09-13 sobre el modelo base. El repositorio ocupa 6,3 GB, lo que sugiere que incluye artefactos adicionales ademas del adaptador.

Su relevancia es limitada fuera del proyecto que lo origina: no es un modelo de proposito general, sino un adaptador de investigacion para estudiar mecanismos de abtencion y gobierno de agentes sobre una base pequena de 1,5B parametros. La licencia declarada es Apache 2.0, pero las etiquetas y metadatos del autor restringen su uso a investigacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) con adaptador PEFT/QLoRA sobre Qwen/Qwen2.5-1.5B-Instruct |
| Parametros totales | No disponible (el recuento de parametros del hub no esta verificado; el nombre del repo indica escala 1.5B del modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible (entrenado con QLoRA; el adaptador se distribuye en safetensors) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 (con metadatos del autor que lo marcan como research-only) |
| Formato de pesos | Safetensors (adaptador PEFT); existe un merge fp16 verificado sobre el modelo base |

## Arquitectura y entrenamiento

El modelo es un adaptador PEFT (QLoRA) montado sobre Qwen/Qwen2.5-1.5B-Instruct, un transformer decoder-only de la familia Qwen2. La relacion con el modelo base es `adapter`, y la libreria declarada es `peft`. El entrenamiento se realizo con QLoRA, segun las etiquetas del repositorio, y el autor publica recibos de entrenamiento (`training_receipt.json`), de merge (`merge_receipt.json`) y de evaluacion (`eval_measured.json`, `eval_verified_2026-09-13.json`).

La innovacion declarada no es arquitectonica sino de comportamiento: el adaptador se entrena para "abstenerse" bajo una condicion restringida no resuelta, dentro de un marco de "governed-agent" y "proposal-only". La model card menciona una doctrina interna (`v11-LOCKED`), un "lean" `749/14/163` y una "Conjecture 1" descrita como advisory y nunca teorema. No se proporcionan datos sobre numero de tokens de entrenamiento, composicion del dataset, ni si hubo RLHF o DPO. El merge en fp16 se reconstruyo el 2026-09-13 sobre el modelo base.

## Capacidades

- Generacion de texto conversacional en ingles, heredada del modelo base Qwen2.5-1.5B-Instruct.
- Comportamiento de abstencion: el adaptador esta entrenado para abstenerse de responder en condiciones restringidas definidas por el autor.
- Modo "proposal-only": orientado a producir propuestas en lugar de acciones autonomas.
- Integracion en marcos de "governed-agent" segun las etiquetas del repositorio.
- Capacidades de razonamiento, codigo y matematicas: no documentadas especificamente para este adaptador; dependen del modelo base.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles declarado.
- Capacidades especiales (vision, audio, thinking mode): no disponibles.

## Casos de uso

- Investigacion sobre abstención en LLMs: el adaptador permite estudiar como un modelo de 1,5B parametros aprende a rechazar respuestas bajo condiciones definidas, comparando el comportamiento con el modelo base sin adaptador.
- Evaluacion de marcos de gobierno de agentes: puede integrarse en pipelines de "governed-agent" para validar que el modelo respeta restricciones de "proposal-only" antes de ejecutar acciones.
- Banco de pruebas de seguridad para agentes: sirve como caso controlado para medir tasas de abstención frente a tasas de respuesta en escenarios restringidos.
- Experimentos de QLoRA reproducibles: al publicar recibos de entrenamiento y merge, el adaptador permite reproducir el procedimiento de ajuste fino sobre Qwen2.5-1.5B-Instruct en hardware modesto.
- Comparacion de adaptadores PEFT: util para investigar el efecto de un adaptador pequeno sobre el comportamiento de un modelo base de 1,5B en tareas de rechazo.
- Docencia y formacion en ajuste fino eficiente: ejemplo practico de QLoRA con artefactos de trazabilidad (recibos de entrenamiento, merge y evaluacion).
- Despliegue experimental en entornos de investigacion con GPU consumer: el tamano del modelo base (1,5B) permite inferencia en GPUs de gama media, siempre que se cargue el adaptador sobre el base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks numericos en la informacion disponible. La model card referencia recibos de evaluacion (`eval_measured.json`, `eval_verified_2026-09-13.json` y un fichero de bateria masiva en el dataset `SZLHOLDINGS/frontier-54-runs`), pero las puntuaciones no aparecen en el contenido proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Como referencia del modelo base Qwen2.5-1.5B-Instruct, la inferencia en fp16 requiere aproximadamente 3-4 GB de VRAM; en cuantizacion de 4 bits, alrededor de 1-2 GB. El adaptador anade una sobrecarga minima.
- GPU recomendadas: no especificadas por el autor. El modelo base de 1,5B es ejecutable en GPUs consumer como RTX 3060, RTX 4060, RTX 4090 o superiores; en entornos de servidor, A100 o H100 son sobredimensionadas para este tamano.
- Cabe en GPU consumer: si, siempre que se disponga del modelo base y el adaptador.
- Opciones de despliegue: al ser un adaptador PEFT, requiere cargar Qwen/Qwen2.5-1.5B-Instruct y aplicar el adaptador con la libreria `peft`. No se documentan opciones de despliegue con vLLM, llama.cpp, Ollama o TGI en la informacion proporcionada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Amawta abstain-retrain-1.5b-r2 | 1,5B (base) + adaptador PEFT | No disponible | Apache 2.0 (research-only segun metadatos) | Hugging Face, adaptador | Especializado en abstención y gobierno de agentes |
| Qwen/Qwen2.5-1.5B-Instruct | 1,5B | 32.768 tokens (segun documentacion publica de Qwen2.5) | Apache 2.0 | Hugging Face | Modelo base; proposito general, sin adaptador de abstención |
| Llama 3.2 1B Instruct | 1,2B | 128.000 tokens (segun documentacion publica de Meta) | Llama 3.2 Community License | Hugging Face, Meta | Alternativa de proposito general en la misma escala |
| Gemma 2 2B | 2,6B | 8.192 tokens (segun documentacion publica de Google) | Gemma Terms of Use | Hugging Face, Google | Alternativa ligeramente mayor, proposito general |

La comparativa con modelos de la misma categoria es aproximada: el adaptador de SZL Holdings no compite en rendimiento general sino en un comportamiento especifico de abstención, por lo que las metricas estandar no son directamente comparables.

## Limitaciones y advertencias

- Uso restringido: la model card declara `research-only`, `publication_eligible: false` y `autonomy_eligible: false`. Aunque la licencia YAML es Apache 2.0, los metadatos del autor indican que no esta destinado a publicacion ni a uso autonomo en produccion.
- Estado no promocionado: el autor indica que "Khipu stays gated and unpromoted while its restricted abstention condition is unresolved". El nombre "Amawta" es solo una propuesta de visualizacion, no una promocion.
- Solo ingles: el unico idioma declarado es `en`.
- Riesgo de alucinacion: no evaluado en la informacion proporcionada; el comportamiento de abstención puede no generalizar fuera de las condiciones de entrenamiento.
- Sesgos conocidos: no documentados.
- Limitaciones de contexto: no se especifica la longitud de contexto efectiva tras el ajuste.
- Dependencia del modelo base: el adaptador requiere Qwen/Qwen2.5-1.5B-Instruct para funcionar; no es un modelo autonomo.
- Trazabilidad incompleta: los recibos de evaluacion existen como ficheros, pero las puntuaciones no estan publicadas en la informacion disponible, lo que impide verificar el rendimiento declarado.
- Uso comercial: la combinacion de licencia Apache 2.0 con etiquetas `research-only` genera ambiguedad; conviene consultar al autor antes de cualquier uso comercial.

## Enlaces

- Hugging Face: https://huggingface.co/SZLHOLDINGS/khipu-abstain-retrain-1.5b-r2
- Organizacion en Hugging Face: https://huggingface.co/SZLHOLDINGS
- GitHub de la organizacion: https://github.com/szl-holdings
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Recibo de evaluacion: https://huggingface.co/SZLHOLDINGS/khipu-abstain-retrain-1.5b-r2/blob/main/eval_measured.json
- Recibo de evaluacion verificado (2026-09-13): https://huggingface.co/SZLHOLDINGS/khipu-abstain-retrain-1.5b-r2/blob/main/eval_verified_2026-09-13.json
- Recibo de entrenamiento: https://huggingface.co/SZLHOLDINGS/khipu-abstain-retrain-1.5b-r2/blob/main/training_receipt.json
- Recibo de merge: https://huggingface.co/SZLHOLDINGS/khipu-abstain-retrain-1.5b-r2/blob/main/merge_receipt.json
- Dataset de baterias de benchmark: https://huggingface.co/datasets/SZLHOLDINGS/frontier-54-runs
