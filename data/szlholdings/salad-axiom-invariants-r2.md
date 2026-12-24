# SZLHOLDINGS/salad-axiom-invariants-r2

## Resumen

`salad-axiom-invariants-r2` es un adaptador PEFT (LoRA) publicado por SZLHOLDINGS sobre el modelo base `Qwen/Qwen2.5-Coder-3B-Instruct`, orientado a generacion de texto. El repositorio contiene unicamente los pesos del adaptador (0,7 GB) en formato safetensors, repartidos en varias carpetas de checkpoint (`final/`, `checkpoint-50/`, `checkpoint-100/`, `checkpoint-150/`, `checkpoint-200/`), y requiere cargar el modelo base por separado.

La model card lo declara como artefacto historico/superado ("historical/superseded frontier artifact") dentro del "estate" interno de SZL Holdings, con cero descargas publicas en el momento de la auditoria (2026-12-06) y sin datos publicados sobre el corpus de entrenamiento, hiperparametros del adaptador ni evaluaciones de calidad. Su relevancia practica es limitada: sirve como ejemplo de adaptador LoRA minimo verificable y como pieza de trazabilidad interna, no como modelo listo para produccion.

El idioma declarado es exclusivamente ingles (`en`) y la licencia heredada del base es `qwen-research`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador PEFT (LoRA) sobre transformer decoder-only Qwen2.5-Coder-3B-Instruct |
| Parametros totales | No disponible en la informacion proporcionada (modelo base: 3B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (depende del base Qwen2.5-Coder-3B-Instruct) |
| Tipos de cuantizacion | No disponible; el quickstart usa `bfloat16` |
| Idiomas soportados | Ingles (`en`) |
| Licencia | `other` / `qwen-research` (heredada del base) |
| Formato de pesos | safetensors (PEFT adapter), en subcarpetas `final/`, `checkpoint-50/`, `checkpoint-100/`, `checkpoint-150/`, `checkpoint-200/` |

## Arquitectura y entrenamiento

El artefacto es un adaptador PEFT sobre un transformer decoder-only: no redefine la arquitectura, sino que inserta matrices de bajo rango en las capas del base `Qwen2.5-Coder-3B-Instruct`. La carga correcta exige pasar `subfolder` al constructor de `PeftModel`, ya que los ficheros del adaptador viven en `final/` y en las carpetas `checkpoint-*`; una carga sobre la raiz del repositorio falla. El repo ocupa 0,7 GB y contiene 67 ficheros, de los cuales 21 son ficheros de pesos segun la auditoria del 2026-12-06.

No se publican datos sobre el dataset de entrenamiento, numero de tokens, regimen de RLHF/DPO ni rango o configuracion LoRA mas alla del `adapter_config.json`. La unica verificacion operativa documentada es una ejecucion en CPU el 2026-12-08 (registro "lap108") con generacion de ejemplo `'verified'`, ademas de un escaneo de secretos sin hallazgos sobre textos e historial git. La card incluye asimismo un aviso de que el adaptador esta superado por una linea "frontier" posterior no enlazada, y un fragmento de codigo de carga que referencia `Qwen/Qwen3.5-9B` como base, lo que contradice el campo `base_model` del propio repositorio.

## Capacidades

- Generacion de texto condicionada al modelo base Qwen2.5-Coder-3B-Instruct.
- Generacion y edicion de codigo, heredadas del base (no verificadas por benchmarks publicados).
- Carga mediante `peft.PeftModel` combinada con `transformers`.
- Unica capacidad verificada publicamente: carga del adaptador y del tokenizer y generacion de la cadena `'verified'` en CPU.
- Tool calling, agentes, razonamiento multi-paso, vision, audio y modo "thinking": no disponibles ni documentados para este adaptador.
- Multilingue: no; el unico idioma declarado es ingles.

## Casos de uso

- Pruebas de integracion de PEFT: validar en CI que un pipeline `transformers` + `peft` carga correctamente un adaptador en subcarpeta y genera texto en CPU.
- Reproduccion de auditoria: usar los checkpoints `checkpoint-50` a `checkpoint-200` para comparar la evolucion del adaptador paso a paso en un entorno controlado.
- Base para fine-tuning incremental: partir de este adaptador LoRA sobre Qwen2.5-Coder-3B-Instruct y anadir un nuevo conjunto de datos propio sin reentrenar el base completo.
- Entorno de desarrollo con VRAM limitada: al ser un adaptador de 0,7 GB sobre un base de 3B, puede cargarse en GPUs consumer para experimentos de asistencia a la programacion en ingles.
- Evaluacion de gobernanza de artefactos: servir de caso de estudio de trazabilidad (estado, fecha de auditoria, escaneo de secretos) en procesos internos de revision de modelos.
- Demostracion tecnica de carga por subcarpeta: ejemplo minimo para documentar el patron `subfolder="final"` frente a la carga sobre la raiz del repo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica medicion registrada es la generacion `'verified'` en una ejecucion de verificacion en CPU (2026-12-08), sin metricas de latencia, throughput ni evaluaciones de calidad.

## Requisitos de hardware

- VRAM para el adaptador: 0,7 GB en disco; en inferencia se suma a la del modelo base.
- Modelo base Qwen2.5-Coder-3B-Instruct en `bfloat16`: aproximadamente 6-7 GB de VRAM, mas overhead de activaciones y cache KV (depende de la longitud de contexto).
- Cabe en GPUs consumer: si, en tarjetas con 8 GB o mas (por ejemplo RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090); con cuantizacion del base a 4 bits el consumo baja a unos 2-3 GB.
- Verificacion documentada en CPU: si, el registro lap108 ejecuta carga y generacion sin GPU.
- Opciones de despliegue: `transformers` + `peft` (patron documentado); no hay configuracion publicada para vLLM, llama.cpp, Ollama ni TGI, y los adaptadores PEFT en subcarpeta requieren gestion explicita en servidores de inferencia.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| salad-axiom-invariants-r2 | Adaptador LoRA sobre base 3B | No disponible | Sin benchmarks; generacion `'verified'` | qwen-research | Publico en HF, 0 descargas |
| Qwen/Qwen2.5-Coder-3B-Instruct | 3B | No disponible en la informacion proporcionada | Benchmarks publicados por Qwen (no reproducidos aqui) | qwen-research | Publico en HF |
| Adaptador LoRA generico sobre Qwen2.5-Coder-3B | LoRA sobre base 3B | Depende del base | Habitualmente no publicado | Segun autor | Amplia oferta en HF |

No se dispone de datos comparativos de rendimiento para este adaptador; la comparativa se limita a tamano, contexto y licencia.

## Limitaciones y advertencias

- Modelo marcado por su propio autor como historico y superado por una linea posterior no enlazada.
- Cero descargas publicas y ausencia total de evaluaciones de calidad; no hay evidencia de comportamiento mas alla de la generacion de prueba.
- La carga sobre la raiz del repositorio falla: es obligatorio indicar `subfolder` (`final/` o `checkpoint-*`).
- Inconsistencia documental: el campo `base_model` apunta a Qwen2.5-Coder-3B-Instruct, pero el ejemplo anadido el 2026-12-21 usa `Qwen/Qwen3.5-9B`; hay que verificar `adapter_config.json` antes de cargar.
- Licencia `qwen-research` heredada del base: revisar restricciones de uso comercial antes de cualquier despliegue productivo.
- Idioma limitado a ingles; comportamiento en castellano no documentado.
- Riesgo de alucinacion inherente al base de 3B, sin datos especificos del adaptador.
- Sesgos: no disponibles; no se ha publicado analisis de sesgos.
- Artefacto de gobernanza interna (tags `szl-estate`, `szl-audit:2026-12-21`); su finalidad declarada es de trazabilidad, no de uso general.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/SZLHOLDINGS/salad-axiom-invariants-r2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-3B-Instruct
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-3B-Instruct/blob/main/LICENSE
- Dataset indice del estate: https://huggingface.co/datasets/SZLHOLDINGS/commander-bridge
- Organizacion en GitHub: https://github.com/szl-holdings
