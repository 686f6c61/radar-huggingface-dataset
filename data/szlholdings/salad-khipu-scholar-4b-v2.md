# SZLHOLDINGS/salad-khipu-scholar-4b-v2

## Resumen
`SZLHOLDINGS/salad-khipu-scholar-4b-v2`, presentado en la model card como "Amawta scholar-4b-v2", es un adaptador LoRA (PEFT) entrenado mediante SFT sobre el modelo base `Qwen/Qwen3-4B`. Lo publica la organizacion SZLHOLDINGS dentro de su familia interna "Amawta, linea C", y el repositorio ocupa unos 0,3 GB, coherente con un adaptador y no con pesos completos.

El artefacto se describe explicitamente como un checkpoint de entrenamiento sin evaluacion ("TRAINED-UNEVALUATED"): la propia model card indica que no existen recibos de evaluacion medidos y que las afirmaciones de rendimiento quedan en estado desconocido. Por tanto, su relevancia practica es limitada fuera del entorno del autor: sirve como adaptador experimental sobre Qwen3-4B, pero no hay evidencia publicada de calidad, datos de entrenamiento ni resultados de benchmarks.

La licencia declarada en el YAML es Apache 2.0, heredada del modelo base Qwen3-4B, y el pipeline es `text-generation` con libreria `peft`. No se declaran idiomas soportados ni detalles del dataset de entrenamiento mas alla de la referencia a `SZLHOLDINGS/khipu-scholar-eval-v1`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer decoder-only Qwen3-4B |
| Parametros totales | No disponible (adaptador de 0,3 GB; el modelo base Qwen3-4B tiene ~4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (depende del modelo base Qwen3-4B) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento
El artefacto es un adaptador LoRA entrenado con SFT (supervised fine-tuning) usando `transformers` y `trl`, segun las etiquetas del repositorio. No se publica informacion sobre el rango LoRA, los modulos objetivo, el numero de pasos, la tasa de aprendizaje ni la composicion del dataset de entrenamiento. La unica referencia a datos es el dataset `SZLHOLDINGS/khipu-scholar-eval-v1`, asociado al repositorio, pero no se detalla si se uso para entrenamiento o para evaluacion.

La model card declara el estado "TRAINED-UNEVALUATED" y una comprobacion de afirmaciones que marca como UNKNOWN la existencia de recibos de entrenamiento con perdida registrada. No hay evidencia de RLHF, DPO ni tecnicas de alineacion adicionales. Tampoco se documentan innovaciones tecnicas propias mas alla del propio ajuste LoRA sobre Qwen3-4B.

## Capacidades
- Generacion de texto conversacional, segun el pipeline `text-generation` y la etiqueta `conversational`.
- Ajuste especifico de dominio orientado a "scholar" (uso academico o de investigacion) segun el nombre del repositorio, aunque no se detalla que capacidades concretas mejora.
- Capacidades heredadas del modelo base Qwen3-4B (razonamiento, codigo, matematicas, multilingue, tool calling), no verificadas en este adaptador.
- No se documenta soporte explicito de tool calling, agentes, vision, audio ni modo de razonamiento en la informacion proporcionada.
- No se declaran idiomas soportados.

## Casos de uso
- Evaluacion experimental de adaptadores LoRA: el repositorio sirve para probar el flujo de carga de un adaptador PEFT sobre Qwen3-4B en pipelines de investigacion, dado que no hay recibos de evaluacion publicados.
- Fine-tuning academico reproducible: como punto de partida para experimentos de SFT sobre Qwen3-4B con `trl`, reutilizando la configuracion del adaptador.
- Comparacion de tecnicas de ajuste: util para medir el efecto de LoRA frente a otros metodos sobre el mismo modelo base en tareas de dominio "scholar".
- Prototipado interno: despliegue en entornos controlados del autor (SZLHOLDINGS) para validar el checkpoint antes de promoverlo.
- Estudio de trazabilidad y auditoria de artefactos: el repositorio incluye manifiestos y recibos (`holo/holo-manifest-v1-1.json`, cadena de recibos) utiles para investigar practicas de auditoria de modelos.
- Base para evaluacion posterior: al no existir benchmarks, un equipo podria construir su propia evaluacion sobre el dataset `khipu-scholar-eval-v1` para decidir si el adaptador aporta mejoras frente a Qwen3-4B sin ajustar.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La propia model card indica explicitamente "Measured Results: None found" y marca el estado como "TRAINED-UNEVALUATED".

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible para el adaptador en si; depende del modelo base Qwen3-4B. Como referencia general, Qwen3-4B en FP16 requiere aproximadamente 8-9 GB de VRAM, y en cuantizacion 4 bits alrededor de 3-4 GB.
- GPU recomendadas: no especificadas por el autor. Para el modelo base Qwen3-4B son adecuadas GPUs consumer como RTX 3090, RTX 4090 o RTX 4080 en FP16; GPUs de datacenter como A100 o H100 para mayor throughput.
- Cabe en GPU consumer: si, siempre que se despliegue el modelo base Qwen3-4B junto con el adaptador; el adaptador solo (0,3 GB) es trivial en memoria.
- Opciones de despliegue: `transformers` con PEFT (carga del adaptador sobre Qwen3-4B); no se documentan opciones como vLLM, llama.cpp, Ollama o TGI para este adaptador concreto.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SZLHOLDINGS/salad-khipu-scholar-4b-v2 | Adaptador LoRA sobre Qwen3-4B | No disponible | Sin benchmarks publicados (TRAINED-UNEVALUATED) | apache-2.0 | Hugging Face, 70 descargas |
| Qwen/Qwen3-4B (base) | ~4B | No disponible en la informacion proporcionada | Benchmarks publicados por el autor del modelo base | Apache 2.0 | Hugging Face, ampliamente usado |
| Adaptadores LoRA comunitarios sobre Qwen3-4B | Variable | Depende del base | Variable, generalmente sin evaluacion formal | Variable | Hugging Face |

La comparativa directa con alternativas concretas no esta disponible en la informacion proporcionada; el unico punto de referencia solido es el propio Qwen3-4B, del que este repositorio es un ajuste.

## Limitaciones y advertencias
- Estado "TRAINED-UNEVALUATED": no hay recibos de evaluacion ni benchmarks publicados; no se puede asumir que el adaptador mejore al modelo base.
- La model card declara que la existencia de entrenamiento con perdida registrada es UNKNOWN en la auditoria del propio autor.
- No se documentan datos de entrenamiento, composicion del dataset ni hiperparametros, lo que impide evaluar sesgos o riesgo de contaminacion.
- Riesgo de alucinacion no cuantificado; heredado del modelo base Qwen3-4B y potencialmente alterado por el SFT.
- No se declaran idiomas soportados; el comportamiento multilingue no esta verificado.
- La model card menciona que "Khipu stays gated and unpromoted while its restricted abstention condition is unresolved", lo que sugiere que el artefacto no esta promovido a produccion dentro de la organizacion autora.
- Licencia Apache 2.0 declarada en el YAML, pero conviene verificar la licencia efectiva del modelo base Qwen3-4B antes de uso comercial.
- El repositorio es un adaptador, no un modelo autonomo: requiere cargar Qwen3-4B y aplicar el LoRA, con la complejidad operativa que ello implica.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/SZLHOLDINGS/salad-khipu-scholar-4b-v2
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Organizacion SZLHOLDINGS: https://huggingface.co/SZLHOLDINGS
- GitHub de la organizacion: https://github.com/szl-holdings
- Dataset referenciado: https://huggingface.co/datasets/SZLHOLDINGS/khipu-scholar-eval-v1
- Manifiesto de recibos: https://huggingface.co/SZLHOLDINGS/salad-khipu-scholar-4b-v2/blob/48068ccd619688c90c569f40ef7e00d8e8676e05/holo/holo-manifest-v1-1.json
- Firma del manifiesto: https://huggingface.co/SZLHOLDINGS/salad-khipu-scholar-4b-v2/blob/48068ccd619688c90c569f40ef7e00d8e8676e05/holo/holo-manifest-v1-1.json.sig
- Cadena de recibos (SVG): https://huggingface.co/SZLHOLDINGS/salad-khipu-scholar-4b-v2/blob/48068ccd619688c90c569f40ef7e00d8e8676e05/holo/receipt-chain-3d-v1-1.svg
