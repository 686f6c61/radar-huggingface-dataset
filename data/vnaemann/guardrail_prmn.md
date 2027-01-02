# vnaemann/guardrail_prmn

## Resumen

`vnaemann/guardrail_prmn` no es un unico modelo generativo, sino un paquete de artefactos de runtime para `dgate`, una pasarela de guardrail y privacidad de estilo *fail-closed* (ante un fallo o artefacto ausente, bloquea en lugar de continuar). El repositorio agrupa tres componentes independientes: un detector de spans PII basado en GLiNER exportado a ONNX (`gliner/`), una cabeza de prompt para decidir si un prompt requiere inspeccion (Mobert8, derivada de ModernBERT-base, `mobert8/`) y un adaptador LoRA PEFT para Qwen3.5-0.8B (`slm-lora/`). Ademas incluye datos sinteticos de entrenamiento y validacion del SLM bajo `open-data/slm/` con licencia CC-BY-4.0.

El conjunto ocupa unos 2,2 GB en el repositorio de Hugging Face. La pieza mayor es el detector ONNX de ~1,1 GB, seguida por el runtime de Mobert8 (~0,6 GB) y el adaptador LoRA (~42 MB). Los pesos del modelo base Qwen3.5-0.8B no se redistribuyen aqui: deben descargarse por separado y quedan sujetos a su propia licencia.

Su relevancia practica reside en que ofrece una arquitectura de guardrail en capas (reglas, deteccion de PII, filtro de prompt y modelo pequeno con LoRA) con comportamiento deterministico ante fallos y trazabilidad de procedencia (GLiNER Apache-2.0, ModernBERT Apache-2.0, datos sinteticos CC-BY-4.0). No obstante, la ficha debe leerse con cautela: el repositorio tiene 0 descargas y 1 like, la documentacion del autor aporta pocos datos de entrenamiento y no publica evaluaciones de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conjunto de varios modelos: GLiNER (detector de spans, exportado a ONNX), Mobert8 (encoder tipo ModernBERT con cabezas de prompt), LoRA PEFT sobre Qwen3.5-0.8B |
| Parametros totales | No disponible. Por volumen: detector ONNX ~1,1 GB; runtime Mobert8 ~0,6 GB; adaptador LoRA ~42 MB; base Qwen3.5-0.8B no incluida |
| Parametros activos | No disponible (no se describe como MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible. El detector se exporta como build ONNX en precision completa; el adaptador LoRA se distribuye en safetensors (precision no especificada) |
| Idiomas soportados | No disponible |
| Licencia | `other` (licencia personalizada del repositorio; componentes derivados bajo Apache-2.0 y datos bajo CC-BY-4.0; el uso del LoRA depende de la licencia de Qwen3.5-0.8B) |
| Formato de pesos | ONNX (`gliner/model.onnx`, `mobert8/onnx/encoder`), safetensors (`slm-lora/adapter_model.safetensors`), PyTorch (`head`/`best/model.pt`) |

## Arquitectura y entrenamiento

La solucion es una combinacion heterogenea mas que un unico transformer. El detector de PII procede de `urchade/gliner_multi_pii-v1` (Apache-2.0) y se ha exportado a ONNX en precision completa para su uso como runtime en `dgate`; su papel es localizar spans de datos personales dentro del texto. El componente Mobert8 se deriva de `answerdotai/ModernBERT-base` (Apache-2.0) y anade cabezas entrenadas a nivel de prompt, distribuidas junto a un export ONNX del encoder y metadatos de exportacion (`onnx/export.json`). El tercer componente es un adaptador PEFT LoRA sobre Qwen3.5-0.8B, que `dgate` acopla con `PeftModel.from_pretrained` y que se activa cuando se configuran las variables `DGATE_SLM_BASE` y `DGATE_SLM_ADAPTER` (por defecto `models/Qwen3.5-0.8B` y `models/slm-lora`).

Sobre datos de entrenamiento, la model card solo indica que el adaptador LoRA se entreno con las ventanas sinteticas de `open-data/slm/`, que segun la documentacion contienen valores fabricados (no reales) y se acompanan de `manifest.json`, un verificador `verify.py` y licencia CC-BY-4.0. El repositorio no publica numero de tokens, composicion del dataset, hiperparametros, ni si hubo tecnicas de alineacion como RLHF o DPO. Tampoco describe innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal. El comportamiento «fail-closed» indicado en la model card es una caracteristica del sistema `dgate`, no del entrenamiento de los modelos: si falta un artefacto, la pasarela falla de forma segura en lugar de sustituir silenciosamente modelo o tokenizador.

## Capacidades

- Deteccion de entidades personales (PII) por spans en texto mediante el detector GLiNER en ONNX.
- Decision a nivel de prompt sobre si conviene inspeccionar la entrada, mediante las cabezas entrenadas de Mobert8 (`mobert8/`).
- Modo "solo reglas": `dgate` puede operar con reglas sin descargar ninguno de los artefactos; en ese caso el resto de capas no se aplican.
- Filtrado o enriquecimiento adicional de prompts mediante el adaptador LoRA sobre Qwen3.5-0.8B, una vez descargado el modelo base por separado.
- Exportacion a ONNX de los dos detectores, lo que facilita despliegue en entornos con runtime de inferencia ligero.
- Gestion de fallos segura: los artefactos ausentes provocan un fallo controlado (fail-closed) en lugar de degradar silenciosamente.
- Soporte de un uso programatico y auditable: salida JSON (`./dgate --text "..." --json`) adecuada para pipelines automatizados.

## Casos de uso

- Redaccion de cumplimiento previo a inferencia de LLM: `dgate` ejecuta primero las reglas y despues el detector GLiNER-ONNX para identificar emails, identificadores y otros PII antes de que el prompt llegue al modelo generativo principal. Es adecuado porque el detector se distribuye como artefacto ONNX listo para runtime.
- Enrutamiento de peticiones por criticidad: con las cabezas de Mobert8 se decide si un prompt debe pasar por inspeccion completa o puede resolverse con reglas, reduciendo coste computacional en trafico de bajo riesgo.
- Registro y auditoria con generacion controlada: el adaptador LoRA sobre Qwen3.5-0.8B puede usarse para transformar o anonimizar respuestas auxiliares, manteniendo el modelo base bajo la licencia del proveedor de Qwen.
- Integracion en pipelines que necesitan respuestas deterministas: la ejecucion con `--json` y el modo fail-closed encajan en entornos donde un fallo de guardrail debe bloquear la peticion en lugar de dejar pasar datos sensibles.
- Desarrollo y validacion de politicas: los datos sinteticos `open-data/slm/` con `manifest.json` y `verify.py` permiten reproducir evaluaciones y pruebas de regresion sin usar datos reales.
- Prototipado de pasarelas de privacidad en local: al desplegarse los detectores en ONNX y el LoRA en safetensors, el sistema puede correr en un entorno de desarrollo con una sola GPU de gama media (volumen total ~2,2 GB sin contar los pesos Qwen3.5-0.8B).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no aporta metricas de precision, recall, F1 de deteccion de PII, ni evaluaciones del adaptador LoRA.

## Requisitos de hardware

- Almacenamiento: ~2,2 GB para el repositorio completo (detector ONNX ~1,1 GB, runtime Mobert8 ~0,6 GB, LoRA ~42 MB), mas el peso del modelo base Qwen3.5-0.8B descargado aparte.
- VRAM para los detectores ONNX: no disponible en la informacion proporcionada; por volumen de artefactos (~1,7 GB combinados) cabe en GPUs de consumo recientes, pero no hay cifras oficiales.
- GPU recomendadas: no disponibles. La model card no especifica GPU objetivo ni requisitos minimos.
- Uso con GPU de consumo: no se indica; el despliegue documentado es mediante `python ./dgate` y descargas con `hf download` o `./setup.sh`.
- Opciones de despliegue: `dgate` CLI con runtime ONNX y PEFT/PyTorch para el LoRA; no se documentan `vLLM`, `llama.cpp`, `Ollama` ni `TGI`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros / tamano | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|---|
| `vnaemann/guardrail_prmn` | Pasarela de guardrail con varios artefactos (ONNX + LoRA PEFT) | ~2,2 GB de artefactos (base Qwen3.5-0.8B aparte) | No disponible | `other`, con componentes Apache-2.0 y datos CC-BY-4.0 | Hugging Face (0 descargas, 1 like) | Enfoque compuesto: reglas + GLiNER + cabeza de prompt + SLM LoRA |
| `urchade/gliner_multi_pii-v1` | Detector de spans PII | No disponible en la fuente | No disponible | Apache-2.0 | Hugging Face | Modelo base del detector GLiNER reexportado a ONNX |
| `answerdotai/ModernBERT-base` | Encoder transformer | No disponible en la fuente | No disponible | Apache-2.0 | Anaconda / Hugging Face | Modelo base del componente Mobert8 |
| Qwen3.5-0.8B | Modelo causal pequeno | 0,8 B | No disponible | Licencia del modelo base | Repositorio del proveedor | Base del adaptador LoRA; no redistribuida |

## Limitaciones y advertencias

- Licencia `other` personalizada: no hay texto de licencia accesible en la informacion proporcionada, por lo que la base legal de redistribucion y uso comercial no puede verificarse aqui.
- Uso del LoRA condicionado a la licencia de Qwen3.5-0.8B; los pesos de la base no se incluyen en el repositorio.
- No se han publicado evaluaciones de precision, recall o F1 del detector GLiNER ni del filtro de prompt, lo que dificulta estimar falsos positivos y falsos negativos en produccion.
- El dato de entrada es solo texto; no se describen capacidades multimodales, de audio o de vision.
- El componente SLM se ha entrenado solo con datos sinteticos de valores fabricados; su comportamiento sobre datos reales no se ha validado en la informacion disponible.
- El repositorio tiene pocas senales de adopcion (0 descargas, 1 like) y la documentacion de entrenamiento es escasa, por lo que no hay base para asumir estabilidad en cargas de produccion.
- La deteccion de PII depende por defecto de un unico detector (GLiNER-PII); si se usa en modo solo reglas, la cobertura de entidades no declaradas disminuira.
- En el caso de fallo de artefactos, `dgate` bloquea (postura fail-closed): esto puede causar denegaciones de servicio ante configuracion incompleta y debe planificarse en operacion.
- No hay datos de soporte multilingue, sesgos conocidos ni riesgos de alucinacion documentados.
- No se especifican longitudes de contexto ni requisitos de VRAM oficiales; las estimaciones deben medirse en el entorno objetivo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/vnaemann/guardrail_prmn
- Repositorio del autor citado en la model card: GitHub `vnaeumann/guardrail_prmn` (el enlace no aparece en la informacion proporcionada; verificar identificador exacto)
- Modelo base del detector GLiNER: `urchade/gliner_multi_pii-v1`
- Modelo base de Mobert8: `answerdotai/ModernBERT-base`
- Modelo base del LoRA: `Qwen/Qwen3.5-0.8B`
- Datos sinteticos dentro del repositorio: `open-data/slm/` (con `LICENSE`, `manifest.json` y `verify.py`)
