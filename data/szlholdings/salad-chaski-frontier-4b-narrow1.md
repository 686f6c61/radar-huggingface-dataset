# SZLHOLDINGS/salad-chaski-frontier-4b-narrow1

## Resumen

salad-chaski-frontier-4b-narrow1 es un adaptador PEFT (LoRA/QLoRA, no confirmado el metodo exacto) publicado por SZLHOLDINGS sobre el modelo base Qwen/Qwen3.5-4B. Se trata de un artefacto de linaje interno del denominado "estate" de SZL Holdings, no de un modelo entrenado para uso general: en el momento de la auditoria interna (2026-12-06) contaba con 0 descargas publicas y el propio autor lo etiqueta como "historical/superseded frontier artifact", es decir, un artefacto historico ya superado por la linea frontier actual.

El repositorio contiene un unico archivo de pesos dentro de la carpeta `final/`, junto con el tokenizer, y se distribuye bajo licencia Apache 2.0. La model card documenta una verificacion operativa ("load-and-generate receipt" de 2026-12-08) ejecutada en CPU: carga del adaptador sobre el base en bfloat16 y una generacion de muestra que arranca con el texto "Thinking Process:", lo que sugiere que el adaptador hereda el modo de razonamiento del modelo base.

Por su naturaleza (adaptador de bajo rango sobre un base de 4B, sin benchmarks publicados, sin idiomas declarados y con cero adopcion externa), su interes practico es limitado fuera del contexto del estate que lo produjo. Resulta relevante unicamente como ejemplo de trazabilidad de artefactos PEFT y como posible caso de estudio de linajes internos de modelos, no como componente listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador PEFT sobre transformer decoder-only (base Qwen/Qwen3.5-4B) |
| Parametros totales | No disponible (adaptador; el base Qwen3.5-4B tiene ~4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del base, no declarada) |
| Tipos de cuantizacion | No disponible (pesos del adaptador en safetensors; el base admite las cuantizaciones habituales de Qwen) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT, carpeta `final/`) |

## Arquitectura y entrenamiento

El artefacto es un adaptador PEFT que se carga sobre Qwen/Qwen3.5-4B mediante `PeftModel.from_pretrained` apuntando a la subcarpeta `final`. No se especifica en la informacion disponible si se trata de LoRA, QLoRA u otra variante, ni el rango, alpha o modulos objetivo del adaptador. Tampoco se documentan el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF, DPO o ajuste supervisado.

La unica evidencia tecnica publicada es la verificacion de carga y generacion en CPU del 2026-12-08, junto con un escaneo de secretos sobre todos los archivos de texto y el historial git completo con cero hallazgos (lap108). La muestra generada ("Thinking Process:\n\n1. **") indica que el adaptador preserva el comportamiento de razonamiento estructurado caracteristico de la familia Qwen3.5, aunque no se aportan metricas que cuantifiquen esa capacidad.

## Capacidades

- Generacion de texto autoregresiva heredada del base Qwen3.5-4B.
- Razonamiento estructurado con etiquetas think, segun se deduce de la muestra de generacion publicada.
- Carga como adaptador PEFT sobre el base, sin necesidad de fusionar pesos.
- Compatibilidad con el tokenizer del propio repositorio (subcarpeta `final/`).
- Tool calling, function calling y comportamiento agentico: no disponible (no declarado; dependeria del base).
- Capacidades multilingues: no disponible (campo de idiomas vacio).
- Vision, audio u otras modalidades: no disponible.

## Casos de uso

- Auditoria de linaje de artefactos PEFT: el repositorio sirve como ejemplo reproducible de como empaquetar un adaptador con tokenizer, carpeta `final/` y recibos de verificacion, util para equipos que necesitan trazar el origen de pesos internos.
- Verificacion de carga en CPU: el quickstart documentado permite validar en un entorno sin GPU que un adaptador PEFT se monta correctamente sobre Qwen3.5-4B, como test de humo en pipelines de CI.
- Reproduccion de experimentos de razonamiento: dado que la generacion de muestra arranca con etiquetas think, puede emplearse para estudiar como un adaptador de bajo rango modula el modo de razonamiento del base en tareas de cadena de pensamiento.
- Prototipado interno de asistentes de texto: sobre el base de 4B, el adaptador puede integrarse en entornos de desarrollo para generar borradores o resumenes, siempre que se valide antes la calidad real del adaptador.
- Docencia y formacion en PEFT: como ejemplo minimo de repositorio con `library_name: peft`, `base_model` declarado y estructura de carpetas estandar, resulta util para explicar el ciclo de vida de un adaptador.
- Archivo historico de modelos: al estar marcado como superseded, encaja en tareas de preservacion y catalogacion de artefactos de una organizacion, no en despliegues nuevos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible para el adaptador de forma aislada; depende del base Qwen3.5-4B. Como referencia orientativa, un modelo de 4B en bfloat16 requiere del orden de 8-10 GB solo para pesos, mas KV cache y overhead.
- GPU recomendadas: no declaradas por el autor. Para el base de 4B, GPUs consumer de 12-16 GB (RTX 3060 12 GB, RTX 4070 Ti, RTX 4080) o superiores (RTX 4090, A100, H100) segun el contexto y el batch.
- Cabe en GPU consumer: probablemente si, con cuantizacion del base (4-bit u 8-bit), aunque no esta verificado en la informacion disponible.
- Despliegue: el autor solo documenta el flujo con `transformers` + `peft` en CPU. vLLM, llama.cpp, Ollama o TGI no estan documentados para este adaptador; su uso requeriria fusionar el adaptador con el base previamente.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| salad-chaski-frontier-4b-narrow1 | Adaptador sobre base ~4B | No disponible | Apache 2.0 | 0 descargas, artefacto interno | Sin benchmarks; marcado como superseded |
| Qwen/Qwen3.5-4B | ~4B | No disponible en esta ficha | No disponible | Publico en Hugging Face | Modelo base del adaptador; referencia obligada |
| Adaptadores PEFT genericos sobre modelos 4B | Variable | Heredado del base | Segun autor | Variable | Comparacion estructural, sin datos de rendimiento |

No se dispone de datos de rendimiento que permitan una comparacion cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Artefacto marcado explicitamente como historico y superado ("historical/superseded frontier artifact"); no debe adoptarse para nuevos desarrollos.
- Cero descargas publicas en el momento de la auditoria, lo que implica ausencia de validacion externa y de senales de calidad de la comunidad.
- Sin benchmarks, sin evaluacion de sesgos y sin documentacion de datos de entrenamiento: riesgo de alucinacion y de comportamiento impredecible no cuantificado.
- Idiomas soportados no declarados; no se puede asumir un rendimiento multilingue concreto.
- El adaptador depende del base Qwen3.5-4B; cualquier limitacion de contexto, licencia o sesgo del base se hereda.
- La licencia Apache 2.0 permite uso comercial, pero la ausencia de evaluacion y de garantias hace desaconsejable su uso en produccion sin una validacion propia exhaustiva.
- El flujo de carga documentado usa `dtype="bfloat16"` y ejecucion en CPU; no se aportan instrucciones para despliegue en GPU, servidores de inferencia o fusion de pesos.
- Nomenclatura y procedencia ("estate", "ouroboros lap") propias de SZL Holdings; la trazabilidad depende de repositorios auxiliares (SZLHOLDINGS/wave-logs) que no forman parte de este repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SZLHOLDINGS/salad-chaski-frontier-4b-narrow1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Repositorio de trazabilidad citado por el autor: https://huggingface.co/SZLHOLDINGS/wave-logs
