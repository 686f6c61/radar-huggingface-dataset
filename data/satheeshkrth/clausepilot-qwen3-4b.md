# SatheeshKrth/ClausePilot-Qwen3-4B

## Resumen

ClausePilot-Qwen3-4B es un ajuste fino mediante LoRA de Qwen/Qwen3-4B-Instruct-2507, desarrollado por SatheeshKrth, orientado a la verificacion de requisitos en acuerdos de confidencialidad (NDA) mediante inferencia de lenguaje natural (NLI). Dado un NDA numerado y una hipotesis, el modelo devuelve un veredicto (`Entailment`, `Contradiction` o `NotMentioned`) junto con los identificadores de los fragmentos que respaldan la decision, en formato JSON estricto.

El modelo se publica como un GGUF Q4_K_M con los pesos base cuantizados y el adaptador LoRA fusionado (2.497.279.040 bytes), ademas del adaptador MLX original en safetensors (20.985.612 bytes). El entrenamiento se realizo exclusivamente sobre el split oficial de entrenamiento de ContractNLI (240 pares de 186 documentos, 17 hipotesis, una pasada), con LoRA de rango 16 sobre las proyecciones de atencion de los bloques 20 a 35.

Su relevancia radica en que demuestra que un ajuste fino pequeno (unos 5,24 M de parametros entrenables) sobre un modelo de 4B puede mejorar de forma sustancial la precision estructurada en una tarea juridica acotada: la precision estricta pasa de 0,5835 a 0,7743 y la validez del esquema JSON alcanza 1,0000 en el split de test de ContractNLI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) con adaptador LoRA fusionado |
| Parametros totales | 4B (modelo base Qwen3-4B-Instruct-2507); no se detalla el desglose exacto |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (longitud maxima de secuencia en entrenamiento: 3072) |
| Tipos de cuantizacion | Q4_K_M (GGUF); adaptador en safetensors (MLX LoRA, F16) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (Q4_K_M) y safetensors (adaptador LoRA) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B-Instruct-2507, un transformer decoder-only de 4B parametros, y aplica un ajuste fino con LoRA en MLX (mlx-lm 0.32.2, mlx 0.32.5). La configuracion del adaptador es rango 16, escala 16, dropout 0, aplicado a 16 capas (bloques 20 a 35) sobre las claves `self_attn.{q,k,v,o}_proj`, con aproximadamente 5,24 M de parametros entrenables. El entrenamiento uso Adam, tasa de aprendizaje 2e-5, tamano de lote 1, 240 iteraciones, longitud maxima de secuencia 3072, enmascaramiento del prompt, gradient checkpointing y semilla 0. La perdida de validacion descendio de 2,082 a 0,060.

Los datos de entrenamiento provienen unicamente del split oficial de entrenamiento de ContractNLI: 240 pares de entrenamiento (186 documentos) y 30 pares de validacion (12 documentos), con 17 hipotesis y una sola pasada. La distribucion de etiquetas en entrenamiento fue 116 de Entailment (48,3 %), 25 de Contradiction (10,4 %) y 99 de NotMentioned (41,2 %); en validacion, 9 (30,0 %), 6 (20,0 %) y 15 (50,0 %), respectivamente. No se usaron datos de dev ni de test para entrenar. El entrenamiento se realizo en un Apple M3 Pro (36 GB) en aproximadamente 33 minutos. El adaptador se fusiono con `mlx_lm fuse`, se convirtio a F16 con `convert_hf_to_gguf.py` (tag b12977) y se cuantizo a Q4_K_M con `llama-quantize` (build 12977, commit `1579b0254`).

## Capacidades

- Verificacion de requisitos en NDA: dado un contrato numerado y una hipotesis, emite un veredicto de inferencia de lenguaje natural (`Entailment`, `Contradiction`, `NotMentioned`).
- Extraccion de evidencia: devuelve los identificadores de los fragmentos que respaldan el veredicto (`evidence_ids`), vacio en caso de `NotMentioned`.
- Salida estructurada en JSON estricto: `{"verdict": "...", "evidence_ids": [..]}`, con validez del esquema del 100 % en el split de test.
- Generacion de texto conversacional en ingles (pipeline `text-generation`, etiqueta `conversational`).
- Razonamiento sobre documentos largos: entrenado con longitud maxima de secuencia de 3072 tokens.
- Capacidad multilingue limitada al ingles.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Revision asistida de NDA: el modelo recibe un contrato numerado y una hipotesis de requisito, y devuelve el veredicto junto con los fragmentos de evidencia, lo que permite a un revisor humano localizar rapidamente la clausula relevante sin leer el documento completo.
- Triage de contratos: en un flujo de revision legal, se ejecutan las 17 hipotesis de ContractNLI sobre cada NDA para clasificar los documentos en funcion de los requisitos presentes, ausentes o contradichos, priorizando los casos que requieren atencion humana.
- Deteccion de contradicciones en clausulas: aunque con F1 de 0,553, el modelo puede senalar clausulas que contradicen una hipotesis dada, util como primera pasada antes de la revision por un abogado.
- Auditoria de cumplimiento documental: verificar de forma sistematica si un contrato incluye o no determinadas obligaciones de confidencialidad, generando un registro estructurado en JSON apto para integrarse en bases de datos o pipelines de compliance.
- Despliegue local en entornos con recursos limitados: al publicarse como GGUF Q4_K_M de 2,5 GB, puede ejecutarse en CPU mediante llama.cpp o en equipos Apple con Metal, lo que facilita su uso en entornos con requisitos de privacidad donde no se permite enviar contratos a servicios en la nube.
- Integracion en servicios FastAPI o interfaces Gradio: el autor proporciona una aplicacion con UI Gradio, servicio FastAPI y despliegue con `docker compose` en CPU que descarga y verifica el GGUF automaticamente (repositorio privado, no abierto al publico).
- Evaluacion comparativa de modelos juridicos: sirve como referencia reproducible (revision fijada, checksum SHA-256 y protocolo de evaluacion congelado) para comparar el efecto de un ajuste LoRA pequeno frente al modelo base en tareas de NLI contractual.

## Benchmarks y rendimiento

Evaluacion oficial sobre el split de test de ContractNLI (2.091 pares de 123 documentos), con protocolo congelado (evaluador v2.0, decodificacion greedy, salida JSON estricta). Base = Qwen3-4B-Instruct-2507 sin ajustar (Q4_K_M) bajo el mismo protocolo.

| Metrica | Base | LoRA-240 |
|---|---|---|
| Precision estricta | 0,5835 | 0,7743 |
| Macro-F1 | 0,5521 | 0,7219 |
| F1 de Contradiction | 0,349 | 0,553 |
| Validez de salida estructurada | 0,9876 | 1,0000 |
| Precision de evidencia | 0,556 | 0,808 |
| Recall de evidencia | 0,389 | 0,359 |
| F1 de evidencia | 0,458 | 0,498 |
| Exact joint (veredicto + evidencia) | 0,414 | 0,508 |

Diferencias emparejadas (bootstrap agrupado por documento, 10.000 remuestreos, IC del 95 %): precision +0,191 (0,174 a 0,208); macro-F1 +0,170 (0,153 a 0,187); F1 de evidencia +0,040 (0,011 a 0,068). Las metricas de evidencia se calculan sobre pares con evidencia gold. El recall de evidencia no mejoro: descendio de 0,389 a 0,359. El recall multi-span es debil (0,318 base frente a 0,271 LoRA-240) y el single-span es 0,649 frente a 0,680. La precision de Contradiction es 0,474.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo GGUF Q4_K_M ocupa 2.497.279.040 bytes (aproximadamente 2,5 GB), por lo que se necesita del orden de 2,5 a 3,5 GB de memoria para los pesos mas la cache KV, segun la longitud de contexto.
- GPU recomendadas: no se especifican en la informacion disponible. El autor entreno en Apple M3 Pro (36 GB) y probo el contenedor en linux/arm64 con Podman, comparando el veredicto con Metal nativo.
- Cabe en GPU de consumo: si, dado el tamano del GGUF Q4_K_M; no se detallan modelos concretos probados.
- Opciones de despliegue: llama.cpp (formato GGUF), aplicacion con Gradio UI y servicio FastAPI, `docker compose` en CPU que descarga y verifica el GGUF automaticamente; el adaptador MLX requiere mlx-lm con los pesos base de Qwen.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se han publicado en la informacion disponible comparativas con modelos de la misma categoria (asistentes de revision contractual o modelos de 4B ajustados para NLI). El unico punto de comparacion documentado es el modelo base Qwen3-4B-Instruct-2507 sin ajustar, cuyos resultados se recogen en la tabla de benchmarks anterior.

| Modelo | Parametros | Contexto | Precision estricta (ContractNLI test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ClausePilot-Qwen3-4B (LoRA-240) | 4B | No disponible (entrenamiento con 3072 tokens) | 0,7743 | Apache 2.0 | GGUF Q4_K_M y adaptador safetensors |
| Qwen3-4B-Instruct-2507 (base) | 4B | No disponible | 0,5835 | Apache 2.0 | Pesos originales en Qwen |

## Limitaciones y advertencias

- El modelo no es una conclusion legal ni un tomador de decisiones autonomo; esta disenado para revision y triage asistidos por humanos.
- La deteccion de contradicciones es imperfecta: F1 de 0,553 y precision de 0,474.
- El recall de evidencia es bajo (0,359) y empeoro ligeramente respecto al base (0,389); el recall multi-span es especialmente debil (0,271).
- El benchmark utiliza fragmentos preparados y anotados; no mide la calidad de extremo a extremo sobre texto contractual en bruto (segmentacion).
- El split de test se evaluo una sola vez y no se registro un cribado de casi-duplicados entre entrenamiento y test.
- Solo soporta ingles.
- El repositorio no incluye el modelo base sin modificar; el GGUF contiene los pesos base cuantizados con el LoRA fusionado. El adaptador por separado solo es util con los pesos originales de Qwen3-4B-Instruct-2507 en la revision fijada `cdbee75f17c01a7cc42f958dc650907174af0554`.
- La aplicacion (Gradio, FastAPI, Docker) esta en un repositorio privado de GitHub y no es de acceso publico.
- El empaquetado Docker se probo solo en linux/arm64 con Podman; en una prueba de humo un fragmento de evidencia difirio respecto a Metal nativo.
- Riesgo de alucinacion no cuantificado en la informacion disponible; la salida estructurada reduce el riesgo de formato invalido (validez 1,0000) pero no garantiza la correccion del veredicto.
- La licencia Apache 2.0 permite uso comercial, pero el modelo hereda las limitaciones del modelo base Qwen3-4B-Instruct-2507.

## Enlaces

- Hugging Face: https://huggingface.co/SatheeshKrth/ClausePilot-Qwen3-4B
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Repositorio de la aplicacion (privado): https://github.com/flexion/satheesh-llm-2026-class-final-project
- Dataset ContractNLI: no disponible en la informacion proporcionada
- Paper o blog del modelo: no disponible en la informacion proporcionada
