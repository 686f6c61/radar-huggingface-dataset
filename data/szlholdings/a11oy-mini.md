# SZLHOLDINGS/A11OY-MINI

## Resumen

A11OY-MINI es un adaptador LoRA de PEFT publicado por SZLHOLDINGS sobre el modelo base Qwen/Qwen3.5-0.8B, orientado a generacion de texto. No es un modelo completo: el repositorio contiene un adaptador (r=16, alpha=32 sobre las proyecciones de atencion q/k/v/o, PEFT 0.22.0) entrenado por el propietario sobre 34 ejemplos (7 reservados para evaluacion) durante 300 pasos el 28 de noviembre de 2026.

El modelo se presenta explicitamente como artefacto de investigacion no listo para produccion. Su unica evaluacion es una perdida en el conjunto reservado de 4,182 sobre 7 filas (frente a una perdida final de entrenamiento de 0,045), lo que sugiere memorizacion del conjunto de entrenamiento. No hay resultados de benchmarks estandar, ni recibos firmados, ni aceleracion de inferencia verificada.

Su relevancia es limitada y fundamentalmente documental: sirve como ejemplo de ficha con trazabilidad de evidencia (etiquetas szl-kind:adapter, szl-audit:2026-12-21) y como caso de estudio de adaptadores LoRA de muy bajo coste sobre modelos de menos de 1.000 millones de parametros. No debe emplearse en decisiones autonomas o de alto riesgo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen3.5; r=16, alpha=32 en proyecciones q/k/v/o |
| Parametros totales | No disponible (adaptador LoRA; el modelo base Qwen/Qwen3.5-0.8B tiene ~0,8B segun su denominacion) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base; no verificada en la informacion) |
| Tipos de cuantizacion | No disponible para el adaptador; el repo incluye un GGUF de 541.903.392 bytes (~773M, arquitectura Qwen3.5, nombre embebido "Chaski Live Merge") y un proyector de vision GGUF (mmproj) de 207.346.048 bytes ("A11Oy_Mini_R2"), ambos de linaje desconocido |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT en `final/`); GGUF en `blobs/` |

## Arquitectura y entrenamiento

El artefacto entrenado es un adaptador LoRA de rango 16 y alpha 32 aplicado a las proyecciones de atencion q/k/v/o de Qwen/Qwen3.5-0.8B, usando PEFT 0.22.0. El `adapter_config.json` de `final/` declara ese modelo base, aunque la propia ficha indica que la carga no se verifico de forma independiente. El repositorio tambien incluye dos blobs GGUF (un modelo de lenguaje de ~773M y un proyector de vision) cuyo linaje y relacion con el adaptador son desconocidos segun el autor.

El entrenamiento se realizo en CUDA sobre una unica NVIDIA RTX 4090 (torch 2.11, CUDA 12.8), segun `progress/gpu.json`, durante 300 pasos con 34 filas de entrenamiento y 7 reservadas. La perdida final de entrenamiento fue 0,045 y la perdida en el conjunto reservado 4,182, una brecha que indica sobreajuste severo o memorizacion. No consta uso de RLHF, DPO ni datos adicionales; no hay informacion sobre composicion del dataset ni numero de tokens. No se declaran innovaciones tecnicas como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto: capacidades heredadas del modelo base Qwen3.5-0.8B, no evaluadas de forma independiente para este adaptador.
- Idiomas: el campo de idiomas declara unicamente ingles.
- Tool calling / function calling: no disponible; no se documenta soporte.
- Agentes y razonamiento multi-paso: no disponible; la ficha advierte explicitamente contra su uso en decisiones autonomas.
- Capacidades especiales: el repositorio contiene un proyector de vision GGUF, pero su relacion con el adaptador es desconocida y no se documenta ninguna capacidad multimodal verificada.
- Etiquetas think: no se mencionan en la informacion disponible.

## Casos de uso

- Estudio de adaptadores LoRA de bajo coste: el repositorio permite reproducir el ajuste de un adaptador r=16 sobre un modelo de ~0,8B con una unica GPU consumer, como referencia metodologica en experimentos academicos.
- Auditoria de trazabilidad de artefactos: las etiquetas de auditoria y la estructura de evidencias del autor (licencia, base declarada, entrenamiento no firmado, evaluacion no firmada) sirven como plantilla para documentar modelos internos con nivel de evidencia explicito.
- Pruebas de deteccion de sobreajuste: la brecha entre perdida de entrenamiento (0,045) y perdida reservada (4,182) lo convierte en un caso practico para ejercicios de evaluacion de memorizacion en conjuntos muy pequenos.
- Experimentos de fusion de adaptadores: al ser un adaptador PEFT estandar sobre Qwen3.5-0.8B, puede cargarse con `PeftModel.from_pretrained` junto al modelo base para estudiar el efecto de fusionar o descartar el adaptador en una tuberia de investigacion.
- Validacion de infraestructura de carga: util para verificar que un pipeline de despliegue PEFT maneja correctamente subcarpetas (`subfolder="final"`) y lo distingue de un modelo completo, evitando el error de cargar el directorio raiz con `AutoModelForCausalLM`.
- Docencia sobre licencias y reproducibilidad: con licencia Apache 2.0 y registros de entrenamiento sin firma, sirve para ilustrar la diferencia entre artefactos publicados y artefactos verificados en un curso de ingenieria de modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica documentada es la perdida en el conjunto reservado: 4,182 sobre 7 filas (perdida final de entrenamiento: 0,045). Los benchmarks estandar figuran como NOT_RUN en la ficha del autor.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el adaptador; dependeria del modelo base Qwen/Qwen3.5-0.8B (~0,8B de parametros) y de la cuantizacion. El GGUF de ~773M del repositorio, de linaje desconocido, cabria en GPU consumer con cuantizacion de 4 bits, pero no se confirma su relacion con el adaptador.
- GPU recomendadas: el entrenamiento se realizo en una NVIDIA RTX 4090 con CUDA 12.8. No se declara aceleracion en inferencia.
- GPU consumer: el modelo base de ~0,8B es compatible en principio con GPU consumer, aunque este extremo no se verifica en la informacion disponible.
- Opciones de despliegue: carga via PEFT (`PeftModel.from_pretrained` con `subfolder="final"`) sobre transformers. El autor incluye un GGUF, pero su linaje es desconocido, por lo que no se recomienda su uso en llama.cpp u Ollama sin verificacion previa.
- Latencia y throughput: no disponibles; la ficha indica que no se declara aceleracion de runtime.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| A11OY-MINI (adapter) | Adaptador LoRA sobre ~0,8B | No disponible | Sin benchmarks; perdida reservada 4,182 | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| Qwen/Qwen3.5-0.8B (base) | ~0,8B | No disponible en esta informacion | No disponible en esta informacion | No disponible en esta informacion | Hugging Face (modelo base declarado) |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Sobreajuste severo: 34 ejemplos de entrenamiento y una perdida reservada de 4,182 frente a 0,045 en entrenamiento indican memorizacion probable. No usar en decisiones autonomas o de alto riesgo.
- Estado de investigacion: la ficha del autor marca `production_ready: false` y `publication_eligible: false`.
- Sin benchmarks ni evaluacion firmada: no hay benchmarks estandar ejecutados ni recibos de firma; los registros de entrenamiento y evaluacion son del propietario y no estan firmados.
- Carga no verificada: la carga del adaptador mediante el fragmento de codigo de la ficha no se ha ejecutado como parte de la revision de la ficha. Cargar la raiz del repositorio con `AutoModelForCausalLM` no funcionara porque no hay pesos completos.
- Linaje desconocido de los GGUF: el modelo de lenguaje GGUF ("Chaski Live Merge") y el proyector de vision GGUF ("A11Oy_Mini_R2") no tienen linaje ni relacion documentada con el adaptador.
- Idioma: solo se declara ingles; no hay soporte multilingue documentado, pese a existir un nombre secundario en quechua ("Uchuy MINI") de caracter meramente de visualizacion.
- Licencia: Apache 2.0 permite uso comercial, pero debe verificarse la licencia del modelo base Qwen/Qwen3.5-0.8B, no disponible en esta informacion, antes de cualquier despliegue comercial.
- Reputacion del repositorio: 0 descargas y 0 likes en el momento de la consulta; el autor indica que hay una propuesta de pull request no fusionada (`HUB_PR_UNMERGED`) y una brecha documentada en el repositorio de GitHub.

## Enlaces

- Hugging Face: https://huggingface.co/SZLHOLDINGS/A11OY-MINI
- Recursos citados en la ficha: `final/adapter_config.json`, `train_log.txt`, `progress/gpu.json`, `eval/gg-v1/`, `assets/banner.svg`
- Modelo base declarado: Qwen/Qwen3.5-0.8B (referencia nominal; no se aporta URL adicional en la informacion)
