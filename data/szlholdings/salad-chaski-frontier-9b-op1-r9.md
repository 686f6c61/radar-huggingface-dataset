# SZLHOLDINGS/salad-chaski-frontier-9b-op1-r9

## Resumen

salad-chaski-frontier-9b-op1-r9 es un adaptador PEFT (LoRA) publicado por SZLHOLDINGS sobre el modelo base Qwen/Qwen3.5-9B, un modelo de lenguaje de 9.000 millones de parametros de la familia Qwen3.5 orientado a generacion de texto. El adaptador forma parte de la "escalera" interna salad-chaski-frontier-9b-op1, descrita por el autor como un programa de "frontier con conciencia de absto-encion" (abstention-aware frontier program).

El artefacto se distribuye como adaptador, no como pesos completos: el repositorio ocupa 0,2 GB y contiene 45 ficheros, de los cuales 4 son ficheros de pesos, distribuidos en los subdirectorios `final/` y `ckpt/step_644/`. La model card lo marca explicitamente como "historical/superseded" (artefacto historico reemplazado por la linea frontier actual, cuyo incumbente operativo en el momento de la auditoria era SZLHOLDINGS/salad-chaski-frontier-9b-op1-r20-shrink25).

Su relevancia es limitada fuera del ecosistema del autor: lleva 0 descargas y 0 likes, y la propia model card senala que cero descargas es lo esperado por tratarse de un artefacto interno del "estate" SZL Holdings. No obstante, la informacion de licencia (Apache 2.0), el modelo base (Qwen3.5-9B) y el formato (PEFT/safetensors, cargable con `transformers` + `peft`) permiten evaluar su uso tecnico. La unica verificacion operativa documentada es una ejecucion en CPU de carga y generacion con fecha 2026-12-08.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador PEFT (LoRA) sobre transformer decoder-only Qwen3.5-9B; arquitectura interna del adaptador no disponible |
| Parametros totales | No disponibles (adaptador de 0,2 GB; el modelo base Qwen3.5-9B tiene 9B) |
| Parametros activos | No disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible (heredada de Qwen3.5-9B; no especificada) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; el base puede cuantizarse por su cuenta) |
| Idiomas soportados | No disponibles (la informacion de HF indica "no disponibles"; se heredan del base Qwen3.5-9B) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT) en subcarpetas `final/` y `ckpt/step_644/` |

Metadatos adicionales: libreria `peft`, pipeline `text-generation`, tags `szl-estate`, `adapter`, `szl-kind:adapter`, `szl-audit:2026-12-21`, `region:us`. Repositorio creado el 2026-11-23 y actualizado el 2026-12-24.

## Arquitectura y entrenamiento

El artefacto es un adaptador PEFT (LoRA) que se superpone a Qwen/Qwen3.5-9B, un transformer decoder-only de 9.000 millones de parametros. La model card no detalla la configuracion del adaptador (rango, modulo objetivo, alpha) ni los hiperparametros de entrenamiento; esa informacion quedaria en `adapter_config.json`, no incluido en el texto de la card.

El proceso de entrenamiento documentado se limita a la finalidad declarada: un programa "abstention-aware frontier" sobre Qwen3.5-9B, con escalones (rungs) numerados (`op1-r9`, `op1-r20-shrink25`). No se indican volumen de tokens, composicion del dataset, ni si hubo RLHF, DPO o aprendizaje por refuerzo. La unica evidencia de funcionamiento es una verificacion en CPU del 2026-12-08 que cargo adaptador y tokenizador y ejecuto una generacion cuya salida registrada fue el prefijo `'Thinking Process:\n1.  **'`, lo que sugiere que el ajuste induce un modo de razonamiento por pasos (etiquetas think del base).

## Capacidades

- Generacion de texto autoregresiva sobre el modelo base Qwen3.5-9B.
- Modo de razonamiento por pasos: la generacion de muestra de la verificacion en CPU comienza con "Thinking Process:", lo que apunta a un comportamiento de cadena de pensamiento inducido por el adaptador.
- Capacidad de "abstention-aware" declarada por el autor: el programa se describe como orientado a la absto-encion (admitir incertidumbre en lugar de responder), aunque no se aportan metricas que lo respalden.
- Capacidades multilingues: no disponibles de forma explicita; se heredarian del base Qwen3.5-9B.
- Tool calling, function calling, agentes, vision o audio: no disponibles en la informacion proporcionada.

## Casos de uso

- Evaluacion de adaptadores LoRA en pipelines de investigacion: cargar el adaptador con `PeftModel.from_pretrained` sobre Qwen3.5-9B para reproducir la verificacion en CPU documentada (carga y generacion) y comprobar el comportamiento de razonamiento inducido.
- Estudio de lineas de ajuste incrementales ("rungs"): comparar `op1-r9` con `op1-r20-shrink25` u otros escalones de la misma escalera para analizar como varia el comportamiento de absto-encion con el numero de iteracion.
- Referencia de provenance y auditoria: el repositorio incluye trazabilidad de auditoria (lap105, lap108, `szl-audit:2026-12-21`), util como ejemplo de gestion de artefactos y recibos de verificacion en un "estate" interno.
- Base para fine-tuning experimental de bajo coste: al ser Apache 2.0 y un adaptador de 0,2 GB, puede servir como punto de partida en entornos con GPU limitadas para experimentar con tecnicas LoRA sobre un base de 9B.
- Generacion de texto en entornos sin GPU: la verificacion documentada se ejecuto en CPU con `dtype="bfloat16"`, por lo que el adaptador puede integrarse en pruebas de humo o prototipos locales de baja escala.
- Investigacion sobre razonamiento reflexivo: el prefijo "Thinking Process:" permite estudiar cualitativamente si el ajuste promueve descomposicion explicita de problemas en el base Qwen3.5-9B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo menciona una verificacion operativa en CPU (carga y una generacion de muestra), sin metricas de evaluacion ni comparaciones numericas.

## Requisitos de hardware

- VRAM estimada para el adaptador: despreciable (0,2 GB en disco); el coste dominante es el modelo base Qwen3.5-9B.
- Modelo base en bfloat16: aproximadamente 18 GB de VRAM para pesos (9B x 2 bytes), sin contar KV cache ni overhead.
- Modelo base en cuantizacion 8 bits: en torno a 9-10 GB; en 4 bits (GGUF/GPTQ/AWQ), en torno a 5-6 GB. El adaptador PEFT no se distribuye cuantizado, pero el base puede cuantizarse por separado.
- GPU recomendadas: A100 40 GB, H100 80 GB o L40S para el base en bfloat16 con margen amplio; en consumer, RTX 4090 24 GB permite el base en bfloat16 justo y con holgura en 8/4 bits; RTX 3090 24 GB equivalente.
- Inferencia en CPU: documentada como viable para pruebas de humo (bfloat16), sin datos de latencia ni throughput.
- Opciones de despliegue: `transformers` + `peft` (metodo documentado); para el base, vLLM, TGI, llama.cpp u Ollama con modelos cuantizados, aunque el adaptador no se ofrece en formato GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| salad-chaski-frontier-9b-op1-r9 | Adaptador PEFT sobre Qwen3.5-9B | 0,2 GB de adaptador | No disponible | Apache 2.0 | HF, 0 descargas |
| Qwen/Qwen3.5-9B (base) | Modelo completo | 9B | No disponible | Segun el base (no especificado aqui) | HF publico |
| SZLHOLDINGS/salad-chaski-frontier-9b-op1-r20-shrink25 | Adaptador PEFT (incumbente de la escalera) | No disponible | No disponible | Apache 2.0 | HF, artefacto interno |
| Adaptadores LoRA genericos sobre modelos 9B | Adaptador PEFT | Variable | Heredado del base | Variable | HF publico |

Rendimiento comparado: no disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Estado historico: la model card lo declara explicito como "historical/superseded"; no es la version vigente de la escalera (la actual es `op1-r20-shrink25`).
- Cero descargas y cero likes: no hay evidencia de uso externo ni de validacion por la comunidad.
- Sin metricas: no hay benchmarks, evaluaciones de calidad ni datos de latencia; el unico aval operativo es una generacion de muestra en CPU.
- Riesgo de alucinacion: no cuantificado; al heredan del base Qwen3.5-9B y ser un adaptador con finalidad de "absto-encion" declarada pero no medida, no puede asumirse fiabilidad en produccion.
- Idiomas no especificados en la ficha de HF ("no disponibles"); las capacidades multilingues dependen exclusivamente del base.
- Carga no trivial: los ficheros del adaptador no estan en la raiz del repositorio; hay que especificar `subfolder="final"` o `subfolder="ckpt/step_644"`, y usar el id del base registrado en `adapter_config.json`. Una carga directa desde la raiz falla.
- Configuracion del adaptador (rango LoRA, modulos objetivo, alpha) no documentada en la card; revisar `adapter_config.json` antes de integrar.
- Restriccion de licencia: Apache 2.0 permite uso comercial del adaptador, pero las condiciones del modelo base Qwen3.5-9B deben verificarse por separado.
- Proyecto con gobernanza interna propia ("measured truth doctrine", scorecard del estate): la documentacion y trazabilidad son autorreferentes; no hay publicacion cientifica ni evaluacion independiente.
- Sin garantias para produccion: no hay tests de robustez, seguridad ni evaluaciones de sesgo.

## Enlaces

- Hugging Face: https://huggingface.co/SZLHOLDINGS/salad-chaski-frontier-9b-op1-r9
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Indice del estate: https://huggingface.co/datasets/SZLHOLDINGS/commander-bridge
- Repositorio del autor: https://github.com/szl-holdings
- Linea frontier incumbente: https://huggingface.co/SZLHOLDINGS/salad-chaski-frontier-9b-op1-r20-shrink25
- Registros de auditoria: SZLHOLDINGS/wave-logs (mencionado en la model card, sin URL directa disponible)
