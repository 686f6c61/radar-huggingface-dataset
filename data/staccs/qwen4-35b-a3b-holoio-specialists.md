# staccs/Qwen4-35B-A3B-HoloIO-Specialists

## Resumen

`staccs/Qwen4-35B-A3B-HoloIO-Specialists` es un repositorio de 15 adaptadores LoRA (PEFT) entrenados sobre el modelo base `Qwen/Qwen4-35B-A3B`, una arquitectura de mezcla de expertos (MoE) de Qwen con 35.000 millones de parametros totales y 3.000 millones activos. Cada adaptador esta especializado en una categoria concreta: agent-harness, alignment-research, coding, creative-style, crypto, finance, knowledge-citation, language, legal, multimodal, reasoning-decision, retrieval-embedding, science-medical, security y structured-output.

El objetivo declarado por el autor (staccs, HoloIO Lab) es convertir el modelo base en un conjunto de especialistas enrutables mediante el "Arrow router", un clasificador de dos saltos que selecciona la categoria mas probable y delega la ejecucion en el adaptador LoRA correspondiente. Los adaptadores se entrenaron con 200 ejemplos generados por categoria (semilla 8401), 10 items de evaluacion reservados y 140 pasos de optimizador con learning rate 2e-4 en bf16 sobre 2x RTX PRO 6000 Blackwell.

La relevancia de esta publicacion es metodologica mas que de rendimiento: demuestra un patron de despliegue multi-adaptador sobre un MoE grande con enrutado automatico por categoria, pero la evaluacion es completamente autoinformada (`canonical: false`, sin verificador independiente) y los datos de entrenamiento y evaluacion son plantillas generadas, no benchmarks humanos. Debe tratarse como una prueba de concepto, no como un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) sobre Qwen4; adaptadores LoRA PEFT (r=8, alpha=16, 14 patrones de modulo objetivo) |
| Parametros totales | 35.000 millones (modelo base); adaptadores LoRA de rango 8 (tamano de repo 0,7 GB para los 15) |
| Parametros activos | 3.000 millones (modelo base, segun nomenclatura A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los adaptadores se distribuyen en safetensors bf16; no se documentan cuantizaciones del base) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT LoRA: `adapter_model.safetensors` + `adapter_config.json` por categoria) |

## Arquitectura y entrenamiento

El modelo base `Qwen/Qwen4-35B-A3B` es un transformer de mezcla de expertos con 35.000 millones de parametros totales y 3.000 millones activos por token. Los adaptadores LoRA se aplican sobre 14 patrones de modulo objetivo que incluyen proyecciones de atencion, proyecciones de expertos del MoE, `shared_expert_gate` e `index_qk_proj`, y el `adapter_config.json` mapea a la clase `Qwen4MoeForConditionalGeneration`.

El entrenamiento de cada especialista uso 200 ejemplos generados por plantilla (`train_hfindex_specialists.gen_example`), 10 items de evaluacion reservados, 140 pasos de optimizador, learning rate 2e-4 y precision bf16 sobre 2x RTX PRO 6000 Blackwell. Las 9 primeras categorias se entrenaron con batch 4; las 6 restantes con batch 2 para evitar un OOM en el backward del MoE. Cada categoria incluye un `manifest.json` con el batch exacto, el sha256 del adaptador y las muestras antes/despues. No se documenta el volumen total de tokens de entrenamiento ni si hubo RLHF, DPO o ajuste por preferencias.

La innovacion tecnica destacable es el enrutado multi-adaptador: un clasificador de dos saltos (Arrow) combinado con GenKnowSub/trust en el servidor selecciona una categoria con margen de confianza y ejecuta el adaptador correspondiente. El servidor aplica truncado de primera linea en la salida para alinear la inferencia con la regla de puntuacion de la evaluacion.

## Capacidades

- Generacion de texto especializada por categoria: 15 dominios distintos (codigo, finanzas, legal, cripto, seguridad, ciencia-medica, etc.).
- Enrutado automatico por categoria mediante el Arrow router (clasificador de dos saltos con margen de confianza).
- Ejecucion de adaptadores individuales mediante peticiones explicitas a `/specialist`.
- Salida estructurada (JSON exacto) en la categoria structured-output, con 7/10 en la evaluacion autoinformada.
- Recuperacion y embedding en la categoria retrieval-embedding (9/10).
- Razonamiento y decision en reasoning-decision (10/10).
- Citacion de conocimiento en knowledge-citation (10/10).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: la categoria agent-harness existe, pero no se documentan capacidades de agente mas alla de la plantilla de entrenamiento.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): la categoria multimodal existe como adaptador, pero no se documenta si el base procesa imagenes; no disponible.

## Casos de uso

- Enrutado de consultas por dominio en un asistente unico: el Arrow router clasifica la consulta y delega en el adaptador de categoria (crypto, finance, legal, etc.), permitiendo servir 15 especialistas desde un solo modelo base sin duplicar pesos.
- Generacion de JSON estricto en pipelines de integracion: el adaptador structured-output produce salidas JSON exactas (margin 0.909 en trazas en vivo), util para rellenar formularios o respuestas de API.
- Conversion de formatos y calculos deterministas: el adaptador crypto resuelve conversiones como hex a decimal (ejemplo en vivo: `0xff` -> `255`) con salida de primera linea truncada.
- Clasificacion y deteccion de seguridad: el adaptador security identifica vectores como XSS (margin 0.948 en trazas en vivo) para pre-filtrado en pipelines de revision.
- Analisis financiero de plantilla: el adaptador finance responde calculos de interes simple y similares, aunque el autor advierte que en prompts novedosos puede devolver cadenas numericas largas.
- Revision legal asistida: el adaptador legal existe y responde a peticiones explicitas, pero esta excluido del enrutado automatico por el gate del Arrow router; solo se usa con llamada explicita.
- Investigacion de alineamiento y evaluacion de especialistas: el adaptador alignment-research y los manifiestos de evidencia sirven para estudiar el efecto de LoRA por categoria sobre un MoE grande.
- Prototipado de arquitecturas multi-adaptador: el codigo de servidor (`scripts/serve_qwen4_specialists.py`) y el entrenador (`scripts/train_qwen4_specialists.py`) son reutilizables para montar flotas de especialistas sobre otros MoE.

## Benchmarks y rendimiento

Evaluacion autoinformada del autor (10 items reservados por categoria, exact-match, `canonical: false`, sin verificador independiente):

| Categoria | Base | Despues | Mejora |
|---|---|---|---|
| agent-harness | 0 | 10/10 (1.0) | si |
| alignment-research | 0 | 10/10 (1.0) | si |
| coding | 0 | 9/10 (0.9) | si |
| creative-style | 0 | 10/10 (1.0) | si |
| crypto | 0 | 10/10 (1.0) | si |
| finance | 0 | 10/10 (1.0) | si |
| knowledge-citation | 0 | 10/10 (1.0) | si |
| language | 0 | 10/10 (1.0) | si |
| legal | 0 | 10/10 (1.0) | si |
| multimodal | 0 | 10/10 (1.0) | si |
| reasoning-decision | 0 | 10/10 (1.0) | si |
| retrieval-embedding | 0 | 9/10 (0.9) | si |
| science-medical | 0 | 10/10 (1.0) | si |
| security | 0 | 10/10 (1.0) | si |
| structured-output | 0 | 7/10 (0.7) | si |

Evaluacion en vivo del Arrow router (`evidence/arrow_live_eval.json`): 56/60 prompts frescos, 14 categorias no gateadas a 4/4, legal gateado. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor indica explicitamente que la evaluacion es autoinformada, con datos generados por plantilla y sin validacion independiente.

## Requisitos de hardware

- VRAM estimada para inferencia del base (35B totales, 3B activos): no disponible en la informacion proporcionada; el entrenamiento uso 2x RTX PRO 6000 Blackwell en bf16.
- GPU recomendadas: no disponible; el autor solo documenta 2x RTX PRO 6000 Blackwell para entrenamiento.
- Cabe en consumer GPU: no disponible; un MoE de 35B en bf16 no cabe en GPU de consumo sin cuantizacion, pero no se documentan cuantizaciones.
- Opciones de despliegue: servidor multi-adaptador propio (`scripts/serve_qwen4_specialists.py`) con endpoints `/health`, `/models` y `/specialist`; registro en `https://rpc.holosol.xyz/v1/models`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.
- Tamano del repo de adaptadores: 0,7 GB (15 adaptadores LoRA en safetensors).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| staccs/Qwen4-35B-A3B-HoloIO-Specialists | 35B totales / 3B activos (base) + 15 LoRA r=8 | no disponible | Eval autoinformada 15/15 categorias mejoradas; sin benchmarks estandar | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | 0/10 en los slices reservados del autor | no disponible | Hugging Face |
| staccs/Qwen3.5-0.8B-HoloIO-Specialists | 0,8B (base Qwen3.5) + 15 LoRA | no disponible | no disponible | Apache 2.0 | Hugging Face (misma coleccion HoloIO Lab) |

No se dispone de datos de benchmarks estandar para comparar con alternativas de la misma categoria (otros MoE de ~35B o flotas de especialistas LoRA). La comparativa se limita a los modelos de la misma coleccion HoloIO Lab y al base Qwen4.

## Limitaciones y advertencias

- Evaluacion autoinformada: `canonical: false`, sin verificador externo ni validacion en benchmarks independientes. Los 10 items reservados por categoria son una muestra pequena y generada por plantilla.
- Los datos de entrenamiento y evaluacion son plantillas generadas (`train_hfindex_specialists.gen_example`), no datos humanos ni de benchmark; los adaptadores pueden no generalizar fuera del estilo de plantilla.
- Prompts novedosos pueden producir salidas verbosas, malformadas o incorrectas: el autor documenta un smoke test de coding que devolvio una linea con aspecto de opcion multiple y un prompt de interes simple en finance que devolvio una cadena numerica larga.
- El truncado de primera linea en el servidor enmascara parte de la salida; la puntuacion de evaluacion depende de esa regla, no de la calidad completa de la respuesta.
- El especialista legal esta gateado fuera del enrutado automatico del Arrow router; el modo Auto no lo selecciona, solo funciona con llamada explicita.
- Repositorio sin traccion (0 descargas, 0 likes) y creado en diciembre de 2026; no hay evidencia de uso en produccion ni de mantenimiento.
- Licencia Apache 2.0 en el repositorio de adaptadores, pero la licencia y condiciones del modelo base `Qwen/Qwen4-35B-A3B` deben verificarse por separado antes de uso comercial.
- Riesgo de alucinacion no cuantificado; no se documentan sesgos conocidos ni evaluaciones de seguridad.
- Idiomas soportados no disponibles; no se puede asumir cobertura multilingue mas alla de lo que soporte el base.
- El servidor en vivo (`proxy.runpod.net`) y el registro (`rpc.holosol.xyz`) son infraestructura del autor sin garantia de disponibilidad.

## Enlaces

- Hugging Face: https://huggingface.co/staccs/Qwen4-35B-A3B-HoloIO-Specialists
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Coleccion HoloIO Lab: https://huggingface.co/collections/staccs/holoio-lab-6b23317ef521ad6f1d8c5e5e
- Repositorio de codigo y evidencia: https://github.com/staccDOTsol/holoio
- Dataset card (cairn coordination set): https://huggingface.co/datasets/staccs/holoio-cairns
- Modelos relacionados en la coleccion: https://huggingface.co/staccs/HoloIO-1, https://huggingface.co/staccs/HoloIO-2, https://huggingface.co/staccs/HoloIO-3, https://huggingface.co/staccs/HoloIO-4, https://huggingface.co/staccs/Qwen3.5-0.8B-HoloIO-Specialists
- Servidor especialista en vivo: https://ntbpoovu0bv5o9-19123.proxy.runpod.net
- Registro de modelos: https://rpc.holosol.xyz/v1/models
