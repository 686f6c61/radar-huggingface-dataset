# SlayerLab/Wrobel-Cwir-2.5B-v0.3

## Resumen

Wrobel-Cwir-2.5B-v0.3 es un modelo de lenguaje causal de 2,46 mil millones de parametros desarrollado por SlayerLab (Fabryka AI, Arkadiusz Słota). Se trata de un fine-tuning del checkpoint SlayerLab/Wrobel-Cwir-1.7B-v0.2 ampliado en profundidad de 24 a 36 capas mediante depth up-scaling, orientado a operar como agente autonomo de ingenieria de software dentro de arneses de tool calling multi-turno (OMP / Oh-My-Pi y runtimes compatibles con OpenAI).

Su relevancia radica en el objetivo de diseno: en lugar de optimizar el chat de un solo turno, se entrena y evalua sobre decisiones de herramienta en pasos multiples, con contexto de 11K-32K tokens, 12 esquemas de herramientas concurrentes, emision de parches unificados en formato hunk, delegacion de subagentes y preguntas de aclaracion estructuradas. Es un modelo Polish-first (polaco como idioma principal, ingles secundario) con arquitectura hibrida de convolucion de corto alcance y atencion agrupada, pensado para despliegue local en GPU de consumo o CPU con pesos cuantizados.

La ficha se apoya exclusivamente en la informacion publicada en el Hub y en la model card; muchos datos de benchmarks, idiomas adicionales o requisitos de hardware no estan documentados y se indica explicitamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `Lfm3ForCausalLM`: hibrida de 36 capas, convolucion de corto alcance con compuerta (`ShortConv`) + Grouped-Query Attention, RoPE con base 128.000, embeddings de entrada y salida compartidos (tied) |
| Parametros totales | 2.458.992.896 (2,46B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (longitud maxima de secuencia en SFT; evaluacion en contextos de 11K-32K) |
| Tipos de cuantizacion | Q4_K_M y Q8_0 publicados en el repo GGUF (huella de 1,43-2,44 GiB); pesos bf16 en safetensors |
| Idiomas soportados | Polaco (principal) e ingles |
| Licencia | LFM Open License v1.0 (`license: other`, `license_name: lfm1.0`) |
| Formato de pesos | safetensors (bf16) y GGUF |

## Arquitectura y entrenamiento

El modelo parte de `LiquidAI/LFM3-1.7B-Base` y sigue la linea `SlayerLab/Wrobel-1.7B-Preview` → `SlayerLab/Wrobel-Cwir-1.7B-v0.2`. Sobre ese checkpoint se aplica un depth up-scaling de 24 a 36 capas duplicando 12 capas interiores con el esquema de bloques `A:0-17,A:6-23`, siguiendo las ideas de SOLAR (Kim et al., 2023) y LLaMA Pro (Wu et al., 2024). La innovacion tecnica principal es la inicializacion de identidad funcional: como cada rama residual de `Lfm3ForCausalLM` aplica `post_operator_norm` y `post_ffn_norm`, poner a cero solo las proyecciones de salida daba una norma de gradiente de 4,4161 en el primer paso; poner a cero tambien las dos normas de los 12 bloques insertados garantiza identidad exacta en el paso 0 y reduce la norma de gradiente a 1,3659, bajando bits-per-byte de validacion de 0,7340 a 0,7197 en el ablation de 20,04M tokens.

Tras la expansion se ejecuto un pre-entrenamiento continuo de 50,08M tokens empaquetados (secuencia 4096) sobre una mezcla bilingue descontaminada (0/43.255 coincidencias n-grama en 13 conjuntos de evaluacion): 65% web y PDF educativos en polaco, 20% DynaWord polaco y 15% web educational en ingles. Un control pre-registrado con igualdad de FLOPs acumulados (margen de equivalencia ±0,0050 bpb) comparo el modelo de 36 capas con un control plano de 24 capas y 1,73B entrenado 71,24M tokens: val_bpb 0,7182 frente a 0,7167 (Δ = +0,0015 bpb), bpb/fw2-pl 0,9756 frente a 0,9684 y bpb/en 0,7482 frente a 0,7475, es decir, no inferior dentro del margen pre-registrado.

El SFT v0.3 se aplico con hiperparametros identicos a los dos tamanos: longitud maxima 32.768, secuencias de un solo episodio sin empaquetado cruzado (para evitar fuga de estado de `ShortConv` entre episodios), perdida cross-entropy enmascarada solo en los tramos de decision del asistente y de llamada a herramienta (0,31M tokens con perdida sobre 3,30M tokens por epoca), 2 epocas, 30 pasos de optimizador, batch global 16, learning rate pico 2e-5 con decaimiento coseno y warmup 0,10, en bf16 sobre 1x NVIDIA H200 de 141 GB. El dataset congelado (N = 266: 239 de entrenamiento y 27 de validacion estratificada) se genero localmente con un profesor denso de 27,85B de pesos abiertos (`Muse-Glimmer-1.0-30B`, Apache-2.0) y se filtro por verificacion ejecutable (la descripcion del filtro queda truncada en la model card).

## Capacidades

- Generacion de texto conversacional en polaco e ingles, con enfoque en dialogo en polaco.
- Razonamiento multi-paso y toma de decisiones de herramienta en bucles de ejecucion de 11K-32K tokens con hasta 12 esquemas de herramientas concurrentes.
- Tool calling / function calling en runtimes compatibles con OpenAI y en el arnes OMP (12 herramientas: `read, bash, edit, ask, eval, glob, grep, task, wait, todo, web_search, write`).
- Edicion de codigo mediante emision de parches unificados en formato hunk (bloques de contexto `@@` en la herramienta `edit`) con campo de intencion obligatorio (`i`).
- Orquestacion de subagentes: delegacion con `task`, sincronizacion con `wait` y verificacion local posterior.
- Formulacion de preguntas aclaratorias estructuradas (`ask`) ante especificaciones incompletas.
- Restriccion de herramienta (tool restraint) durante dialogo plano en polaco, es decir, no invocar herramientas cuando no procede.
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito con etiquetas think.

## Casos de uso

- Agente de programacion local en IDE: el modelo puede sostener bucles de leer-editar-verificar sobre repositorios gracias a su ventana de 32K tokens y a la emision de parches hunk, lo que permite integrarlo en extensiones de editor sin enviar codigo a la nube.
- Automatizacion de refactors y correcciones en pipelines de CI/CD: el tool calling y la verificacion con `bash` y `eval` permiten ejecutar cambios, correr tests y corregir fallos de forma iterativa dentro del propio flujo.
- Atencion tecnica en polaco con escalado a herramientas: el modelo atiende conversaciones multi-turno y decide cuando consultar una base de conocimiento (`web_search`), actualizar un fichero (`edit`) o pedir aclaracion (`ask`).
- Delegacion de tareas largas a subagentes: con `task` y `wait` se pueden repartir subtareas (busqueda, analisis, escritura) y sincronizar resultados, util en asistentes de investigacion o gestion de incidencias.
- Despliegue en portatil o estacion de trabajo sin GPU dedicada: los cuantizados Q4_K_M (1,43 GiB) y Q8_0 (2,44 GiB) permiten inferencia local en CPU o en GPU de gama media con presupuesto de memoria reducido.
- Agentes de gestion de tareas y documentacion (`todo`, `write`, `glob`, `grep`): el modelo puede mantener listas de tareas, localizar ficheros y redactar documentacion en polaco dentro de un arnes de agentes.
- Evaluacion de investigacion sobre depth up-scaling y agentes locales: el modelo ofrece una receta reproducible (inicializacion de identidad con normas post-rama, control de FLOPs igualados) para estudiar expansion de profundidad en arquitecturas hibridas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de conocimiento general en la informacion disponible (no hay MMLU, HumanEval ni GSM8K). Los unicos datos numericos publicados son de evaluacion interna:

| Medicion | 2,46B (36L) | Control 1,73B (24L) |
|---|---:|---:|
| Parametros | 2,459B | 1,729B |
| Tokens empaquetados | 50.081.792 | 71.237.632 |
| Ratio de FLOPs acumulados | 0,999960 | 1,000000 |
| `val_bpb` (`wiki_val`) | 0,7182 | 0,7167 |
| `bpb/fw2-pl` | 0,9756 | 0,9684 |
| `bpb/en` | 0,7482 | 0,7475 |
| Diferencia frente al control | Δ = +0,0015 bpb (dentro del margen ±0,0050) | referencia |

Ademas se cita que el checkpoint base `Wrobel-Cwir-1.7B-v0.2` obtiene 24,64% (17/69) en turnos de decision retenidos de `OMP v19.7.1`. No se publica la puntuacion equivalente para la version 2.5B-v0.3.

## Requisitos de hardware

- VRAM para inferencia: 1,43 GiB con Q4_K_M y 2,44 GiB con Q8_0 segun la model card; en bf16 el repo ocupa 4,9 GB, por lo que se necesita aproximadamente 5-6 GB de VRAM o memoria unificada para pesos mas cache KV.
- GPU recomendadas: para bf16 o Q8_0 con contexto largo (32K) se recomienda al menos 8-12 GB de VRAM; el entrenamiento documentado se hizo en 1x NVIDIA H200 de 141 GB. Para Q4_K_M con contextos de 11K-32K resulta viable en GPU de consumo de 6-8 GB.
- Cabe en GPU de consumo: si, en tarjetas de 6-8 GB o superiores (por ejemplo, RTX 3060/4060 en Q4_K_M) y tambien en CPU con cuantizacion Q4_K_M.
- Opciones de despliegue: transformers con pesos safetensors (requiere `custom_code` por `Lfm3ForCausalLM`), llama.cpp o Ollama a partir de los GGUF del repo `SlayerLab/Wrobel-Cwir-2.5B-v0.3-GGUF`, y servidores compatibles con OpenAI para tool calling. El soporte de vLLM o TGI no esta documentado.
- Latencia y throughput: no disponibles en la informacion publicada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Notas |
|---|---:|---:|---|---|---|
| Wrobel-Cwir-2.5B-v0.3 | 2,46B | 32.768 | Hibrida ShortConv + GQA (36L) | LFM Open License v1.0 | Fine-tuning agente en polaco, OMP v19.7.1 |
| Wrobel-Cwir-1.7B-v0.3 | 1,73B (24L) | 32.768 | Hibrida ShortConv + GQA | LFM Open License v1.0 | Mismo dataset SFT, hermano plano |
| Wrobel-Cwir-1.7B-v0.2 | 1,73B | no disponible | Hibrida | no disponible | Checkpoint base; 24,64% (17/69) en turnos OMP |
| LiquidAI/LFM3-1.7B-Base | 1,7B | no disponible | Lfm3 | no disponible | Modelo base de la familia |

No se dispone de datos comparativos de benchmark frente a modelos de proposito general (Qwen, Llama, Gemma); la comparativa se limita a la propia familia.

## Limitaciones y advertencias

- Riesgo de alucinacion en generacion de codigo y parches: el modelo emite bloques hunk y campos de intencion obligatorios, pero no hay evaluacion publicada de exactitud de parches ni de tasa de exito en tareas reales.
- Sesgos: la mezcla de entrenamiento (65% web y PDF polacos, 20% DynaWord, 15% web ingles) puede sobrerrepresentar dominios educativos y web en polaco, con cobertura limitada de otros temas o registros.
- Cobertura de idiomas reducida a polaco e ingles; no hay datos de rendimiento en castellano ni en otros idiomas.
- Contexto efectivo: aunque el SFT usa 32.768 tokens, la model card evalua contextos de 11K-32K, y no hay medicion publicada de degradacion por encima de ese rango.
- Restricciones de licencia: LFM Open License v1.0 (licencia "other"), no es una licencia permisiva tipo Apache o MIT. Es obligatorio revisar sus condiciones para uso comercial, redistribucion y fines de investigacion antes de desplegar.
- Dependencia de `custom_code`: cargar el modelo requiere confiar en implementacion remota de `Lfm3ForCausalLM` en transformers, con el riesgo de seguridad asociado.
- Madurez: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta; se trata de un checkpoint reciente (creado y actualizado el 2026-12-24) con poca validacion externa.
- Datos ausentes: no hay benchmarks publicos de MMLU, HumanEval, GSM8K ni de throughput, y el filtro de verificacion ejecutable del dataset aparece truncado en la model card.
- Discrepancia de datos: el Hub reporta 2.458.992.896 parametros de pesos, coherente con la model card, pero el ratio de FLOPs acumulado y el control comparativo no permiten extrapolar rendimiento de agente en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/SlayerLab/Wrobel-Cwir-2.5B-v0.3
- GGUF: https://huggingface.co/SlayerLab/Wrobel-Cwir-2.5B-v0.3-GGUF
- Hermano 1.7B v0.3: https://huggingface.co/SlayerLab/Wrobel-Cwir-1.7B-v0.3
- Modelo base: https://huggingface.co/SlayerLab/Wrobel-Cwir-1.7B-v0.2
- Previa: https://huggingface.co/SlayerLab/Wrobel-1.7B-Preview
- Base original: https://huggingface.co/LiquidAI/LFM3-1.7B-Base
- Licencia: https://huggingface.co/SlayerLab/Wrobel-Cwir-2.5B-v0.3/LICENSE
- Referencias citadas en la model card: SOLAR (Kim et al., 2023), LLaMA Pro (Wu et al., 2024) y `Muse-Glimmer-1.0-30B`; no se incluyen URLs en la informacion disponible.
