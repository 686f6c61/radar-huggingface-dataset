# RockTheBoat/poziomka-instruct-2026-12-24-experimental-OPRD-PowerOPD-a10

## Resumen

Poziomka Instruct 2026-12-24 Experimental (variante OPRD-PowerOPD-a10) es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) de arquitectura `bailing_moe`, desarrollado por el usuario de Hugging Face RockTheBoat. Se presenta como un modelo conversacional experimental en polaco, derivado mediante ajuste fino del modelo base `RockTheBoat/poziomka-instruct-2026-12-24-experimental-OPRD` (a su vez continuación de la serie experimental Poziomka Run15). El checkpoint tiene unos 4.120 millones de parametros segun los metadatos del Hub y ocupa 8,2 GB en el repositorio.

Se trata de un ajuste fino por destilacion con un profesor externo (`cpral/instruktor-lotnictwa-7B-2-hf`) aplicando una tecnica de destilacion en linea (PowerOPD) con `alpha` 10 sobre respuestas generadas por el propio estudiante, tras 250 pasos previos de OPRD-Bridge y 90 pasos finales de PowerOPD. El resultado es fundamentalmente experimental: la propia model card indica que la evaluacion KL k3 fue de 0,5771 sobre 199 prompts y que la evaluacion Lodyga queda pendiente.

Su relevancia para desarrolladores radica en que sirve como caso practico de destilacion on-policy con profesor, un patron cada vez mas usado para ajustar modelos MoE pequeños a dominios concretos sin partir de un preentrenamiento masivo propio. No obstante, las cifras publicadas son insuficientes para certificar calidad de producto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `bailing_moe` (Mixture-of-Experts, implementacion personalizada via `custom_code`) |
| Parametros totales | 4.119.797.632 (~4,12 B) segun metadatos del Hub |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documenta GGUF ni cuantizaciones) |
| Idiomas soportados | polaco (`pl`) |
| Licencia | no disponible |
| Formato de pesos | safetensors (transformers 4.57.3) |
| Requiere `trust_remote_code` | Si |
| Modelo base | `RockTheBoat/poziomka-instruct-2026-12-24-experimental-OPRD` |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura `bailing_moe`, un diseno de Mixture-of-Experts con codigo personalizado que obliga a cargar los pesos con `trust_remote_code=True`. El numero de parametros totales certificado por los metadatos del Hub asciende a 4.119.797.632, aunque la documentacion no desglosa cuantos son parametros activos por token ni el numero de expertos, la dimension del estado oculto ni la ventana de contexto, datos que quedan como no disponibles.

El procedimiento de entrenamiento documentado en la model card se divide en dos fases sobre el modelo base: primero, 250 pasos de OPRD-Bridge; despues, 90 pasos adicionales de PowerOPD usando un muestreo de tokens con `alpha` 10 sobre respuestas frescas generadas por el propio estudiante (entrenamiento on-policy). El profesor utilizado fue `cpral/instruktor-lotnictwa-7B-2-hf`; el batch global fue 256 y la tasa de aprendizaje 1e-5, sobre Transformers 4.57.3. El modelo esta etiquetado como experimental y no se documenta el dataset de destilacion, el numero total de tokens procesados ni si hubo fases previas de RLHF o DPO. La unica metrica publicada es una divergencia KL k3 de 0,5771 sobre 199 prompts.

## Capacidades

- Generacion de texto conversacional en polaco, segun el pipeline declarado (`text-generation`) y los tags `conversational`.
- Ajuste por destilacion desde un profesor de dominio aereo/aviacion (`instruktor-lotnictwa`, instructor de aviacion), lo que sugiere un sesgo hacia ese dominio, sin confirmacion cuantitativa.
- Destilacion on-policy: el procedimiento PowerOPD con muestreo de tokens del estudiante favorece la alineacion con la distribucion del propio modelo.
- Soporte multilingue: no documentado; el unico idioma declarado es el polaco (`pl`).
- Tool calling / function calling: no documentado.
- Modo razonamiento o etiquetas think: no documentado.
- Vision o audio: no documentado.

## Casos de uso

- Experimentos de investigacion en destilacion on-policy: replicar el procedimiento OPRD-Bridge + PowerOPD con un profesor de 7 B para evaluar la eficacia de la divergencia KL k3 como metrica proxy en modelos MoE pequenos.
- Generacion de contenido en polaco: redaccion de textos y conversacion asistida en polaco, aprovechando que el modelo esta etiquetado como `conversational` y entrenado con un profesor en ese idioma.
- Asistencia en dominio aeronautico (piloto): dado que el profesor era un modelo instructor de aviacion, puede usarse como prototipo para respuestas sobre procedimientos aeronauticos basicos, siempre que se valide cada salida con la normativa oficial.
- Evaluacion comparativa de arquitecturas MoE: usar este checkpoint como referencia experimental frente a modelos densos de tamano equivalente (~4 B) para medir el efecto de la arquitectura `bailing_moe` en calidad conversacional.
- Banco de pruebas de carga con `trust_remote_code`: validar pipelines que deben ejecutar modelos con codigo personalizado en entornos restringidos, comprobando la compatibilidad de este formato en transformadores 4.57.3.
- Investigacion sobre sesgo de profesor: al derivar un modelo pequeno de un profesor de 7 B en un dominio estrecho, sirve para estudiar como se transfieren estilos o sesgos del profesor al estudiante.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato cuantitativo es una divergencia KL (k3) de 0,5771 promediada sobre 199 prompts, cifra que mide el desajuste con el profesor y no la calidad absoluta del modelo. La evaluacion Lodyga queda pendiente segun la model card.

## Requisitos de hardware

- VRAM estimada en FP16/BF16: unos 8,2 GB de pesos (4,12 B parametros), mas el overhead de activaciones y KV cache, lo que situa la inferencia en aproximadamente 10-12 GB de VRAM como minimo.
- VRAM estimada en cuantizacion 8 bits: aproximadamente 4-5 GB de pesos; en 4 bits, alrededor de 2,5-3 GB. No obstante, el repositorio no publica pesos cuantizados, de modo que habria que convertirlos manualmente.
- GPU recomendadas para produccion: A100 40 GB o H100 para servicializar varias instancias simultaneas; L4 o A10G (24 GB) para inferencia individual sin cuantizacion.
- GPU de consumo: cabe en RTX 3090 o RTX 4090 (24 GB) en FP16; en tarjetas de 12 GB solo con cuantizacion 8 o 4 bits.
- Opciones de despliegue: Transformers con `trust_remote_code=True`; no se ha documentado compatibilidad con vLLM, llama.cpp, Ollama ni TGI, y el codigo personalizado de `bailing_moe` puede requerir adaptaciones para esos motores.
- Latencia y throughput: no disponibles; dependen del numero de parametros activos, que no viene documentado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Idiomas | Notas |
|---|---|---|---|---|---|
| Poziomka Instruct 2026-12-24 Experimental (OPRD-PowerOPD-a10) | ~4,12 B en MoE, activos no disponibles | no disponible | no disponible | pl | Experimental, requiere `trust_remote_code` |
| Modelo base: Salmon? `RockTheBoat/poziomka-instruct-2026-12-24-experimental-OPRD` | igual base (~4,12 B) | no disponible | no disponible | pl | Version previa de la misma serie |
| `cpral/instruktor-lotnictwa-7B-2-hf` | ~7 B | no disponible | no disponible | pl | Profesor usado en la destilacion |
| Otras alternativas de 4 B densos en polaco (Bielik, PLLuM y similares) | no disponible | no disponible | no disponible | pl | No se dispone de datos verificados en la informacion proporcionada, por lo que no se incluye comparacion directa |

No se han podido completar comparativas cuantitativas con alternativas de la misma categoria porque la informacion proporcionada no incluye benchmarks ni documentacion de otros modelos.

## Limitaciones y advertencias

- Estado experimental: la propia model card marca el checkpoint como experimental, con evaluacion Lodyga pendiente y sin benchmarks de calidad publicados.
- Contexto y parametros activos desconocidos: no se documenta la longitud de contexto, el numero de expertos ni los parametros activos, por lo que el calculo de costes y latencia queda sin base.
- Licencia no disponible: no se especifica licencia en el repositorio, lo que impide determinar si el uso comercial esta permitido.
- Requiere `trust_remote_code=True`: la ejecucion implica descargar y ejecutar codigo Python del autor, con el riesgo de seguridad asociado. Solo debe usarse con auditoria previa del codigo.
- Sesgo de dominio y del profesor: el ajuste se ha realizado desde un profesor de aviacion (`instruktor-lotnictwa-7B-2-hf`), lo que puede sesgar las respuestas hacia ese dominio y producir respuestas inexactas fuera de el.
- Riesgo de alucinacion: sin evaluacion de calidad publicada y con una divergencia KL relativamente alta (0,5771), no se recomienda su uso en produccion sin validacion exhaustiva en el dominio objetivo.
- Soporte linguistico limitado: solo se declara polaco (`pl`); el comportamiento en castellano u otros idiomas no esta documentado.
- Reproducibilidad: la model card no detalla el dataset de destilacion ni las semillas, lo que dificulta reproducir el resultado.
- Cero adopcion verificable: 0 descargas y 0 likes en el momento de la ficha, sin senales de uso o mantenimiento por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RockTheBoat/poziomka-instruct-2026-12-24-experimental-OPRD-PowerOPD-a10
- Modelo base: https://huggingface.co/RockTheBoat/poziomka-instruct-2026-12-24-experimental-OPRD
- Profesor de destilacion: https://huggingface.co/cpral/instruktor-lotnictwa-7B-2-hf
- Paper, blog, repositorio de codigo o demo: no disponible en la informacion proporcionada.
