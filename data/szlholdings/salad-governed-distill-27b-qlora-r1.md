# SZLHOLDINGS/salad-governed-distill-27b-qlora-r1

## Resumen

`SZLHOLDINGS/salad-governed-distill-27b-qlora-r1` es un adaptador LoRA (formato PEFT) publicado por SZL Holdings sobre el modelo base `Qwen/Qwen3.8-27B`. La model card lo describe como un resultado de "destilacion gobernada 27B QLoRA r1" y lo etiqueta explicitamente como "training report only", es decir, un artefacto de informe de entrenamiento mas que un modelo listo para produccion. El repositorio ocupa 4,2 GB y se distribuye bajo licencia Apache 2.0.

La relevancia de esta ficha es mas bien metodologica: el autor publica recibos de evaluacion (receipts) y un manifiesto firmado, pero la propia auditoria incluida en la model card marca como fallida la afirmacion de que los pesos estan fusionados y se pueden cargar directamente. Ademas, el recibo de evaluacion disponible registra un resultado FAIL sobre un modelo estudiante de 0,8B que ya fue retirado del Hub. No hay datos publicados de contexto, idiomas, cuantizacion ni benchmarks de rendimiento del adaptador.

Para un desarrollador o investigador, este repositorio debe tratarse como un adaptador experimental de trazabilidad dudosa: requiere el modelo base Qwen3.8-27B, no incluye pesos fusionados y no ofrece evidencia de calidad utilizable en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (adaptador LoRA sobre Qwen/Qwen3.8-27B); detalles de la arquitectura base no disponibles |
| Parametros totales | No disponible (el nombre del repo indica 27B para el modelo base; el adaptador LoRA no declara su numero de parametros) |
| Parametros activos | No disponible (no se indica que el modelo base sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el nombre indica QLoRA en el entrenamiento, no se especifican formatos de cuantizacion para inferencia) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); no se incluyen pesos fusionados |
| Libreria | peft |
| Pipeline | text-generation |
| Modelo base | Qwen/Qwen3.8-27B |
| Tamano del repositorio | 4,2 GB |
| Descargas / likes | 71 descargas, 0 likes |
| Fecha de creacion / actualizacion | 2026-11-19 / 2026-12-15 |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA entrenado con QLoRA y SFT (se citan las librerias `transformers` y `trl` en las etiquetas). La model card menciona un "curriculo" denominado `SZLHOLDINGS/ring-curriculum-v1` y un recibo de entrenamiento (`training_report.json`), pero no se detallan el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo etapas de RLHF o DPO. Tampoco se describe ninguna innovacion tecnica concreta (decodificacion especulativa, atencion lineal, etc.).

La model card incluye una seccion de auditoria de recibos con manifiestos firmados (`holo/holo-manifest-v1-1.json` y su firma) y una cadena de recibos en SVG. La comprobacion de afirmaciones ("claim check") marca como **FAILED** la declaracion de que los pesos estan fusionados y se pueden cargar directamente, porque no existe `merge_receipt.json` ni el par completo de `model.safetensors`. El unico recibo de evaluacion enlazado (`governed-distill-w30-student-eval-20261107.json`) puntua **FAIL** y corresponde a un modelo estudiante distinto, `SZLHOLDINGS/SZL-GovernedDistill-0.8B-v1`, retirado del Hub el 2026-11-25.

## Capacidades

- Generacion de texto conversacional (pipeline `text-generation`, etiqueta `conversational`).
- Ajuste fino supervisado (SFT) sobre el modelo base Qwen3.8-27B mediante adaptador LoRA.
- No se documentan capacidades de razonamiento, codigo, matematicas, vision, audio ni modo "thinking".
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingues: no disponibles (el campo de idiomas no esta informado).
- Cualquier capacidad heredada del modelo base Qwen3.8-27B no esta verificada en este adaptador.

## Casos de uso

- Investigacion de tecnicas de destilacion gobernada: el repositorio sirve como ejemplo de publicacion con recibos firmados y manifiestos de trazabilidad, util para estudiar practicas de auditoria de artefactos de entrenamiento.
- Reproduccion de experimentos de QLoRA sobre modelos de 27B: un equipo puede cargar el adaptador con PEFT sobre Qwen3.8-27B para inspeccionar el efecto del ajuste, siempre que acepte que no hay pesos fusionados ni evaluacion de calidad.
- Analisis de pipelines de SFT con TRL: las etiquetas indican `sft` y `trl`, por lo que el artefacto puede usarse como referencia de configuracion de entrenamiento supervisado.
- Auditoria de integridad de artefactos en el Hub: los manifiestos `holo-manifest-v1-1.json`, su firma y la cadena de recibos permiten practicar verificacion de hashes y firmas en repositorios de modelos.
- Docencia sobre riesgos de publicacion: el caso ilustra como una model card puede declarar "merged weights" y ser contradicha por su propia auditoria, lo que resulta util como estudio de caso.
- Experimentacion interna con adaptadores LoRA: solo en entornos de laboratorio y sin expectativas de rendimiento, dado que no hay benchmarks ni recibos de evaluacion validos del adaptador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico recibo de evaluacion enlazado registra un resultado FAIL y corresponde a un modelo estudiante distinto (0,8B) ya retirado del Hub, por lo que no es aplicable a este adaptador.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el adaptador; depende del modelo base Qwen3.8-27B. Como referencia general, un modelo de 27B en precision completa requiere del orden de 54 GB de VRAM solo para pesos, y en cuantizacion de 4 bits alrededor de 14-16 GB, pero estos valores no estan confirmados en la informacion proporcionada.
- GPU recomendadas: no disponibles. Para el modelo base de 27B serian necesarias GPUs de clase A100/H100 en precision alta, o RTX 4090 para cuantizacion agresiva, pero no hay datos del autor.
- Cabe en GPU de consumo: no disponible; el adaptador LoRA en si es pequeno (repo de 4,2 GB), pero requiere cargar el modelo base.
- Opciones de despliegue: PEFT + transformers (segun las etiquetas); no se documentan vLLM, llama.cpp, Ollama ni TGI. Al no haber pesos fusionados, no es directamente desplegable en servidores de inferencia estandar sin fusionar previamente el adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han publicado datos de rendimiento del adaptador ni se identifican alternativas comparables en la informacion proporcionada.

| Modelo | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| SZLHOLDINGS/salad-governed-distill-27b-qlora-r1 | Adaptador LoRA sobre 27B | No disponible | Apache 2.0 | Sin pesos fusionados; auditoria FAILED |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- La model card se etiqueta a si misma como "training report only": es un artefacto de informe de entrenamiento, no un modelo validado para uso.
- La auditoria interna marca como FAILED la afirmacion de que los pesos estan fusionados y se pueden cargar directamente; no existe `merge_receipt.json` ni el par completo de `model.safetensors`.
- El unico recibo de evaluacion enlazado puntua FAIL y corresponde a un modelo estudiante distinto (0,8B) retirado del Hub el 2026-11-25.
- No hay datos de contexto, idiomas, cuantizacion ni benchmarks, por lo que no se puede estimar calidad ni comportamiento.
- Riesgo de alucinacion y sesgos: no evaluados ni documentados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen3.8-27B tiene su propia licencia que debe verificarse por separado antes de cualquier uso en produccion.
- El nombre del repositorio ("salad-...") y el titulo de la model card ("Qhapaq ...") no coinciden, y la propia card indica que el nombre de visualizacion es solo propuesto y el repo id no ha cambiado.
- No se recomienda su uso en produccion sin una evaluacion independiente y sin fusionar el adaptador con el modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/SZLHOLDINGS/salad-governed-distill-27b-qlora-r1
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Organizacion SZLHOLDINGS: https://huggingface.co/SZLHOLDINGS
- GitHub de la organizacion: https://github.com/szl-holdings
- Recibo de entrenamiento: https://huggingface.co/SZLHOLDINGS/salad-governed-distill-27b-qlora-r1/blob/main/training_report.json
- Recibo de evaluacion (FAIL, modelo estudiante 0,8B retirado): https://huggingface.co/datasets/SZLHOLDINGS/model-eval-receipts/blob/main/governed-distill-w30-student-eval-20261107.json
- Manifiesto firmado: https://huggingface.co/SZLHOLDINGS/salad-governed-distill-27b-qlora-r1/blob/1e56d23cf57eafba6ed4ae719ac5fde07182f3c4/holo/holo-manifest-v1-1.json
