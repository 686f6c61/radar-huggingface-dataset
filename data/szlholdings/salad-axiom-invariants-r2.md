# SZLHOLDINGS/salad-axiom-invariants-r2

## Resumen

salad-axiom-invariants-r2 es un adaptador PEFT (LoRA) publicado por SZLHOLDINGS sobre el modelo base Qwen/Qwen2.5-Coder-3B-Instruct. No es un modelo independiente: requiere cargar primero el modelo base de 3.000 millones de parametros y despues aplicar los pesos del adaptador almacenados en el repositorio (ficheros en las subcarpetas `final/`, `checkpoint-50/`, `checkpoint-100/`, `checkpoint-150/` y `checkpoint-200/`).

El artefacto se presenta en la propia model card como un elemento historico del "estate" interno de SZLHOLDINGS, sustituido por una linea posterior ("historical/superseded frontier artifact"). El repositorio acumula 0 descargas y 0 likes en el momento de la consulta, y la model card lo describe como un artefacto de linaje interno con auditoria de procedencia (scans de secretos, recibos de ejecucion en CPU). Su relevancia practica para desarrolladores externos es muy limitada: no hay datos publicados de entrenamiento, evaluacion ni comportamiento diferencial frente al modelo base.

El pipeline declarado es text-generation, la libreria es peft y el repositorio ocupa aproximadamente 0,7 GB, coherente con un adaptador mas tokenizer y checkpoints intermedios, no con un modelo completo en precision de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador PEFT (LoRA) sobre transformer decoder-only Qwen2.5-Coder-3B-Instruct |
| Parametros totales | No disponible para el adaptador; el modelo base tiene 3B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la model card; heredada del base Qwen2.5-Coder-3B-Instruct |
| Tipos de cuantizacion | No disponible (el adaptador se carga en bfloat16 segun el ejemplo de la card; el base admite las cuantizaciones de transformers/PEFT) |
| Idiomas soportados | Ingles (`en` en metadatos) |
| Licencia | `other` con `license_name: qwen-research` (enlazada a la licencia de Qwen2.5-Coder-3B-Instruct) |
| Formato de pesos | safetensors (adaptador PEFT), subcarpetas `final/` y `checkpoint-50/100/150/200/` |

## Arquitectura y entrenamiento

El artefacto es un adaptador de bajo rango (LoRA) sobre Qwen2.5-Coder-3B-Instruct, un transformer decoder-only de 3.000 millones de parametros orientado a generacion de codigo. La carga se realiza con `PeftModel.from_pretrained` indicando `subfolder="final"` (o el checkpoint deseado), ya que los ficheros del adaptador no estan en la raiz del repositorio.

La model card no documenta configuracion del adaptador (rango, alpha, modulos objetivo), numero de tokens de entrenamiento, composicion del dataset, ni si hubo RLHF/DPO. Tampoco se especifica ninguna innovacion tecnica del entrenamiento. La unica evidencia operativa es un recibo de ejecucion en CPU (2026-12-08T03:08:20Z) con la generacion de ejemplo `'verified'`, lo que indica que el adaptador carga y produce texto, pero no aporta informacion sobre calidad o comportamiento. La card incluye ademas una nota de carga que menciona el base `Qwen/Qwen3.5-9B`, en contradiccion con el campo `base_model` de los metadatos; debe prevalecer el `base_model` declarado (Qwen2.5-Coder-3B-Instruct) o el valor registrado en `adapter_config.json`.

## Capacidades

- Generacion de texto condicionada por el modelo base Qwen2.5-Coder-3B-Instruct (especializado en codigo).
- Herencia de las capacidades del base: generacion de codigo, comprension de instrucciones y razonamiento basico de programacion.
- Soporte de tool calling: no documentado en la model card.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: solo ingles declarado en metadatos (`en`).
- Capacidades especiales: no hay evidencia de vision, audio, modo de razonamiento explicito ni etiquetas think en la informacion disponible.

## Casos de uso

- Experimentacion con adaptadores LoRA: cargar el adaptador sobre Qwen2.5-Coder-3B-Instruct con PEFT para reproducir el recibo de ejecucion de la card y validar el flujo de carga con subcarpetas.
- Auditoria de artefactos internos: usar el repositorio como ejemplo de trazabilidad (scans de secretos, recibos de ejecucion, checkpoints intermedios) en pipelines de gobernanza de modelos.
- Comparacion de checkpoints: evaluar `checkpoint-50/100/150/200` frente a `final/` para medir deriva de comportamiento en un mismo base.
- Prototipado en CPU: el ejemplo declarado se ejecuto en CPU en bfloat16, por lo que sirve para pruebas de carga sin GPU en entornos de desarrollo.
- Investigacion sobre adaptadores de dominio: si se confirma el dominio (el nombre sugiere "axiom invariants"), podria usarse como punto de partida para tareas de verificacion o generacion de codigo formal, aunque no hay evaluacion publicada que lo respalde.
- Docencia sobre PEFT: ejemplo minimo de adaptador con estructura de subcarpetas y distintos checkpoints para explicar carga y versionado de adaptadores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica generacion documentada es la cadena `'verified'` del recibo CPU, sin metrica asociada.

## Requisitos de hardware

- VRAM estimada: el adaptador es ligero; el consumo dominante es el modelo base Qwen2.5-Coder-3B-Instruct. En bfloat16 el base requiere aproximadamente 6-7 GB de VRAM, mas una fraccion pequena del adaptador (el repo completo ocupa ~0,7 GB, incluyendo tokenizer y checkpoints).
- GPU recomendadas: RTX 4090, RTX 3090, A10G, L4, A100 o H100 para despliegue con mayor throughput; el base 3B cabe en GPUs consumer de 8 GB o mas con cuantizacion.
- Cabe en GPU consumer: si, en tarjetas de 8-12 GB en bfloat16 o cuantizado.
- Opciones de despliegue: PEFT + transformers (metodo documentado en la card); vLLM y TGI admiten adaptadores LoRA sobre el base; llama.cpp u Ollama requeririan fusionar el adaptador con el base y convertir a GGUF (no documentado).
- Latencia y throughput: no disponible. Existe un recibo de ejecucion en CPU sin limites de rendimiento publicados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| salad-axiom-invariants-r2 (adaptador) | Adaptador sobre 3B | Heredado del base; no disponible en la card | qwen-research (via base) | Repo publico con 0 descargas | Sin evaluacion publicada; artefacto interno |
| Qwen/Qwen2.5-Coder-3B-Instruct | 3B | Documentado en el base | Apache 2.0 segun el repo de Qwen (se debe verificar en la licencia enlazada) | Amplia | Modelo base que el adaptador necesita |
| Adaptadores LoRA comunitarios sobre Qwen2.5-Coder-3B | Variable | Heredado del base | Variable (frecuentemente Apache 2.0) | Amplia en Hugging Face | Habitualmente con evaluacion o ejemplos de uso |

La comparativa es limitada porque no hay datos de rendimiento del adaptador y porque la licencia del artefacto se declara como `qwen-research` (via base), lo que restringe usos comerciales.

## Limitaciones y advertencias

- Artefacto marcado como "historical/superseded": el propio autor indica que ha sido sustituido por una linea posterior.
- 0 descargas y 0 likes: sin evidencia de validacion por parte de la comunidad.
- La licencia `qwen-research` (enlazada a la licencia de Qwen2.5-Coder-3B-Instruct) impone restricciones al uso comercial; revisar los terminos antes de cualquier despliegue productivo.
- Idiomas: solo se declara ingles (`en`).
- Inconsistencia en la card: una nota de carga menciona `Qwen/Qwen3.5-9B` como base mientras que los metadatos indican `Qwen/Qwen2.5-Coder-3B-Instruct`. Verificar `adapter_config.json` antes de cargar.
- Los ficheros del adaptador no estan en la raiz; si no se especifica `subfolder` la carga falla.
- Sin datos de sesgos, alucinacion ni evaluacion de calidad; los riesgos del modelo base (alucinacion de codigo, sesgos de datos de entrenamiento) aplican integramente.
- No hay informacion sobre regimen de entrenamiento (datos, epocas, objetivo), por lo que no es posible auditar su comportamiento diferencial frente al base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/SZLHOLDINGS/salad-axiom-invariants-r2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-3B-Instruct
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-3B-Instruct/blob/main/LICENSE
- Indice del estate: https://huggingface.co/datasets/SZLHOLDINGS/commander-bridge
- Repositorio GitHub del autor: https://github.com/szl-holdings
