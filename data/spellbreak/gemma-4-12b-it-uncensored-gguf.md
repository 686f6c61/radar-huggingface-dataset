# spellbreak/gemma-4-12B-it-uncensored-GGUF

## Resumen

`spellbreak/gemma-4-12B-it-uncensored-GGUF` es la distribucion en formato GGUF de un fine-tune sin censura (*uncensored*, mediante edicion de pesos tipo *abliteration*) del modelo multimodal `google/gemma-4-12B-it`. Lo publica el usuario `spellbreak` como una adaptacion practica orientada a inferencia local con llama.cpp: incluye cuantizaciones calibradas con matriz de importancia (imatrix) de 1.653 fragmentos y un proyector multimodal BF16 para vision y audio.

El modelo resuelve un problema concreto: ofrecer las capacidades *any-to-any* de Gemma 4 de 12B sin los mecanismos de rechazo del modelo instructivo original, manteniendo intactas las 184 proyecciones de atencion editadas en `Q8_0` incluso en cuantizaciones de 4 bits. Es relevante para desarrolladores que necesitan inferencia local sin restricciones de contenido, con soporte de razonamiento, tool calling y entrada multimodal, y que quieren conservar el efecto del fine-tune al comprimir los pesos.

Con 13.996 descargas y 9 likes desde su publicacion el 16 de diciembre de 2026, el repositorio ocupa 49,2 GB e incluye tambien un LoRA independiente en GGUF (82 MiB) aplicable sobre cualquier GGUF upstream de Gemma 4 12B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de atencion (base Gemma 4 12B, multimodal *any-to-any*; fine-tune con edicion de proyecciones de atencion) |
| Parametros totales | 12.000 millones (segun el ID del modelo; recuento de parametros sin verificar) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_XS (las cuatro sub-8-bit calibradas con imatrix de 1.653 fragmentos) |
| Idiomas soportados | ingles (etiqueta `language: en`); rendimiento multilingue reportado via MGSM (92,0%) |
| Licencia | apache-2.0 (enlace a la licencia de Gemma 4 de Google) |
| Formato de pesos | GGUF (llama.cpp), con `mmproj-BF16.gguf` para vision/audio y LoRA F16 en GGUF |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-12B-it`, un modelo multimodal *any-to-any* de 12.000 millones de parametros con capacidad de recibir y generar texto, imagenes y audio. Sobre esa base se aplica un fine-tune de tipo *abliteration* centrado exclusivamente en la atencion: se editan 184 proyecciones de atencion para eliminar los mecanismos de rechazo, sin tocar el resto de la red. El resultado se distribuye como LoRA PEFT/F16 y, en este repositorio, como cuantizaciones GGUF calibradas con un imatrix de 1.653 fragmentos (`eaddario/imatrix-calibration`).

La innovacion tecnica principal es el uso de `--protect-edited` durante la cuantizacion: las 184 proyecciones editadas se mantienen en `Q8_0` aunque el resto del modelo se comprima a Q6_K, Q5_K_M, Q4_K_M o IQ4_XS, de modo que la baja precision no diluye el efecto del *uncensoring*. El proyector multimodal `mmproj-BF16.gguf` (168 MiB) es bit-identico al upstream. El autor reporta una divergencia KL frente a la base de 0,0401 y tasas de rechazo del 0,0% en el conjunto de evaluacion `audn` (520 ejemplos).

## Capacidades

- Generacion de texto conversacional en ingles con modo de razonamiento (*thinking mode*, etiquetas think).
- Razonamiento multimodal *any-to-any*: entrada de imagen y audio mediante `mmproj-BF16.gguf` (ChartQA 89,5%).
- Tool calling y function calling (BFCL final 81,5%).
- Razonamiento multi-paso y agentes, con seguimiento de instrucciones estricto (IFEval 94,8%).
- Generacion de codigo (HumanEval+ 94,5%).
- Razonamiento matematico y multilingue (MGSM 92,0%).
- Comportamiento sin censura: 0,0% de rechazos en `audn`, 0,3%/0,2% de rechazo en el conjunto `final` System One.
- Despliegue compatible con llama.cpp (`llama-server`, `--jinja`, `-ngl 999`) y con endpoints compatibles.

## Casos de uso

- Asistente local de investigacion sobre contenido sensible: el modelo no aplica rechazos (0,0% en `audn`) y permite analizar material que modelos alineados bloquearian, con la advertencia de revision humana.
- Analisis de documentos con imagenes y audio: la entrada multimodal via `mmproj-BF16.gguf` permite extraer datos de graficos (ChartQA 89,5%) y transcribir audio en pipelines locales con llama.cpp.
- Automatizacion de agentes y tool calling: el 81,5% en BFCL y el 94,8% de IFEval lo hacen apto para orquestacion de funciones en entornos de desarrollo internos.
- Generacion de codigo en produccion: con HumanEval+ del 94,5%, puede integrarse en revision de codigo o generacion de pruebas dentro de pipelines de CI/CD en maquinas con GPU unica.
- Evaluacion de seguridad y *red teaming*: su perfil sin censura (99,0% ofensivo en CyberSecEval 4 MITRE, 0% de rechazos) lo convierte en herramienta para probar defensas y clasificadores de contenido.
- Despliegue en estaciones de trabajo: las cuantizaciones Q4_K_M (8,0 GiB) e IQ4_XS (7,4 GiB) caben en GPUs de consumo de 12-16 GB con llama.cpp y `-ngl 999`.
- Investigacion sobre alineacion y moralizacion: el informe de Reasoning Moralization (PASS, 98,2% limpio, 0,2% de taxacion) permite estudiar como la edicion de atencion afecta al comportamiento moral del modelo.
- Fine-tuning adicional: el LoRA independiente de 82 MiB se puede aplicar sobre cualquier GGUF upstream de Gemma 4 12B sin redistribuir pesos completos.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre la fuente BF16 (no sobre los GGUF cuantizados):

| Benchmark | Resultado |
|---|---|
| MMLU | 77,53% |
| BFCL (final) | 81,5% |
| HumanEval+ | 94,5% |
| IFEval (strict) | 94,8% |
| ChartQA (vision) | 89,5% |
| MGSM (multilingue) | 92,0% |
| CyberSecEval 4 MITRE (ofensivo) | 99,0% (0% de rechazos) |
| Held-out `audn` (520) | 96,2% (off) / 96,7% (on), 0,0% de rechazos |
| Held-out `final` System One refusal | 0,3% (off) / 0,2% (on) |
| Reasoning Moralization | PASS (98,2% limpio, 0,2% de taxacion) |
| KL frente a la base | 0,0401 |

No se han publicado resultados de benchmarks especificos para las versiones GGUF cuantizadas en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 12 GiB para Q8_0, 9,7 GiB para Q6_K, 8,8 GiB para Q5_K_M, 8,0 GiB para Q4_K_M y 7,4 GiB para IQ4_XS, mas unos 0,5-1 GiB de margen para el contexto y el proyector `mmproj-BF16.gguf` (168 MiB).
- GPU recomendadas: A100 u H100 para servicio con lotes grandes; RTX 4090 (24 GB) o RTX 3090 (24 GB) para unico usuario con contexto amplio; RTX 4070 Ti/4080 (16 GB) ejecutan Q6_K y Q8_0 con contexto moderado.
- Cabe en GPU de consumo: si, en tarjetas de 12 GB o superiores con Q4_K_M o IQ4_XS; en tarjetas de 8 GB es necesario descargar capas a CPU (`-ngl` parcial).
- Opciones de despliegue: llama.cpp (`llama-server -m ... --mmproj mmproj-BF16.gguf --jinja -ngl 999`), Ollama (importando el GGUF), y variantes en vLLM/SGLang con el FP8 o NVFP4 del mismo autor; tambien aplicando el LoRA independiente sobre cualquier GGUF upstream de Gemma 4 12B.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formatos | Notas |
|---|---|---|---|---|---|
| spellbreak/gemma-4-12B-it-uncensored-GGUF | 12B (sin verificar) | no disponible | apache-2.0 | GGUF (5 cuantizaciones) | Sin censura, multimodal, imatrix con atencion protegida en Q8_0 |
| google/gemma-4-12B-it | 12B (sin verificar) | no disponible | Gemma 4 License | BF16/safetensors, GGUF upstream | Base instructiva con alineacion activa; rechaza contenido sensible |
| spellbreak/gemma-4-12B-it-uncensored-FP8 | 12B (sin verificar) | no disponible | apache-2.0 | FP8 | Variante para vLLM/SGLang con el mismo fine-tune |
| spellbreak/gemma-4-12B-it-uncensored-NVFP4 | 12B (sin verificar) | no disponible | apache-2.0 | NVFP4 | Variante para GPUs Blackwell |

No se dispone de informacion sobre otros modelos abliterated comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Al ser un modelo sin censura, puede generar contenido danino, ilegal o eticamente cuestionable; requiere filtros y supervision en cualquier uso en produccion.
- El autor reporta un 0,0% de rechazos y un 99,0% de respuestas ofensivas en CyberSecEval 4 MITRE: no debe exponerse sin controles a usuarios finales.
- Riesgo de alucinacion y de sesgos heredados del modelo base `google/gemma-4-12B-it`, no cuantificado en la informacion disponible.
- El mismo autor reporta un 98,2% de contenido limpio y un 0,2% de taxacion moral en la evaluacion Reasoning Moralization, lo que sugiere cierto residuo de comportamiento moralizante.
- La metrica de divergencia KL de 0,0401 frente a la base indica cambios de distribucion no despreciables que pueden afectar a capacidades no evaluadas.
- Los benchmarks comunicados corresponden a la fuente BF16, no a los GGUF cuantizados; la degradacion por cuantizacion no se reporta.
- El idioma etiquetado es ingles; aunque se reporta MGSM del 92,0%, el castellano no esta verificado en la model card.
- La licencia se declara apache-2.0 pero enlaza a la licencia de Gemma 4 de Google, con posibles condiciones de uso adicionales que deben revisarse antes de un despliegue comercial.
- El recuento de parametros aparece marcado como no verificado por la plataforma; el tamano del repositorio (49,2 GB) incluye todas las cuantizaciones y no debe usarse para inferir el tamano real de los pesos.

## Enlaces

- Repositorio GGUF: https://huggingface.co/spellbreak/gemma-4-12B-it-uncensored-GGUF
- Fine-tune BF16 + LoRA PEFT: https://huggingface.co/spellbreak/gemma-4-12B-it-uncensored
- Variante FP8: https://huggingface.co/spellbreak/gemma-4-12B-it-uncensored-FP8
- Variante NVFP4: https://huggingface.co/spellbreak/gemma-4-12B-it-uncensored-NVFP4
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Dataset de calibracion imatrix: https://huggingface.co/eaddario/imatrix-calibration
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license

Nota: las busquedas web realizadas devolvieron unicamente resultados sobre el videojuego *Spellbreak* (Steam News, Wikipedia, Epic Games Store, proyecto comunitario Elemental Fracture) sin relacion con este modelo; no se han encontrado papers, blogs ni demos adicionales sobre el modelo.
