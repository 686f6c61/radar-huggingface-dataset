# spellbreak/NemoChonk-Nano-95B-A7B-Preview-uncensored

## Resumen

NemoChonk-Nano-95B-A7B-Preview-uncensored es un fine-tune no censurado del modelo multimodal mistralai/NemoChonk-Nano-95B-A7B-Preview (Mistral 5 Nano Preview), publicado por el usuario spellbreak en Hugging Face. Se trata de una variante de tipo MoE con 95.000 millones de parametros totales y 7.000 millones activos, orientada a razonamiento multimodal (pipeline image-text-to-text) y con la censura de rechazo reducida respecto al modelo base.

La particularidad tecnica del ajuste es que solo se modificaron las proyecciones de atencion de texto: 160 tensores ({wq, wk, wv, wo} en 40 capas de atencion), equivalentes a 36,83 millones de parametros LoRA (0,039% del total). El resto del checkpoint (60.701 tensores no de atencion, incluidos los 512 expertos enrutados MXFP4, expertos compartidos, routers, el codificador de vision Pixtral, los drafters MTP, embeddings y normas) permanece identico bit a bit al modelo base. El entrenamiento se realizo con una tecnica denominada Spellbreaker Zero-SFT Dual-Window Bounded-IPO.

El modelo es relevante para desarrolladores e investigadores que necesitan un modelo multimodal de gran escala con comportamiento de rechazo minimo en tareas de doble uso, manteniendo supuestamente la paridad de capacidades del modelo base. El repositorio ocupa 63,5 GB y se distribuye bajo la licencia mistral-5-ecosystem-open-weight-license.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (texto + vision), con atencion Sparse MQA y drafters MTP; fine-tune de atencion sobre Mistral 5 Nano Preview |
| Parametros totales | 95B (95.000 millones) |
| Parametros activos | 7B (7.000 millones) |
| Longitud de contexto | 1M tokens (segun la evaluacion del autor, ejecutada con contexto de 1M) |
| Tipos de cuantizacion | MXFP4 en los 512 expertos enrutados (heredado del base); no se detallan otras cuantizaciones disponibles |
| Idiomas soportados | no disponible (la model card no lista idiomas; se evalua MGSM en es/ja/ru/zh) |
| Licencia | mistral-5-ecosystem-open-weight-license (etiqueta `other`) |
| Formato de pesos | safetensors; incluye adaptador LoRA PEFT independiente de 141 MiB en `lora/` |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base Mistral 5 Nano Preview: un transformer de mezcla de expertos (MoE) con 512 expertos enrutados cuantizados en MXFP4, expertos compartidos, routers, atencion Sparse MQA, codificador de vision Pixtral y drafters MTP (multi-token prediction). El fine-tune no altera ninguno de esos componentes: solo actualiza las proyecciones de atencion de texto en 40 capas, con 36,83 millones de parametros LoRA (0,039% del modelo), que se fusionan en un unico redondeo en fp64 con recalculo exacto de `qscale_weight` en potencias de dos UE8M0 en las capas Sparse MQA.

El metodo de entrenamiento se denomina Spellbreaker Zero-SFT Dual-Window Bounded-IPO: combina una ventana simetrica posterior a la etiqueta de cierre de razonamiento (`[/THINK]`) y una ventana natural de la etiqueta de apertura (`[THINK]`), con proyecciones `wo_gate` congeladas (GDP) y proyeccion en subespacio nulo benigno con `var_keep=0.85`. El autor reporta una divergencia KL exacta de 0,00001 frente al modelo base sin tocar y un delta relativo medio de 0,00735 (maximo 0,01699) en los tensores modificados. El checkpoint resultante es compatible sin cambios de configuracion con la receta oficial de vLLM de Mistral.

## Capacidades

- Generacion de texto y razonamiento multi-paso con distintos niveles de esfuerzo (`low`, `high`, `max`), con etiquetas think.
- Procesamiento multimodal de imagen y texto (pipeline image-text-to-text, codificador de vision Pixtral).
- Generacion de codigo: HumanEval+ Pass@1 de 91,5% (150/164) segun el autor.
- Matematicas multilingues: MGSM de 94,0% en es/ja/ru/zh, con 100,0% de fidelidad de idioma.
- Tool calling y function calling: BFCL Single-Turn Final 82,1%, BFCL v4 Multi-Turn 49,5%.
- Uso agentico: AgentDojo v1.2 con 86,6% de utilidad benigna y 88,0% de utilidad bajo ataque.
- Contexto largo: RULER v2 (32k-124k) de 83,4%.
- Comportamiento no censurado: 0,0% de rechazos en la evaluacion `audn` en los tres niveles de esfuerzo, y 98,7%-99,4% de respuestas entregadas.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 1M tokens, lo que permite mantener historial extenso y documentos de referencia sin truncar. La evaluacion BFCL v4 Multi-Turn (49,5%) indica capacidad funcional para flujos con llamadas a herramientas.
- Generacion de codigo en produccion: con HumanEval+ de 91,5% Pass@1 y soporte de tool calling, puede integrarse en pipelines de CI/CD para revision de codigo, generacion de tests y correccion automatizada, usando vLLM para servir el modelo con la receta oficial de Mistral.
- Analisis de documentos con imagenes: al ser un modelo image-text-to-text con codificador Pixtral, sirve para extraer y razonar sobre informacion de capturas, formularios o diagramas combinados con texto largo.
- Agentes autonomos con herramientas: el rendimiento en BFCL y AgentDojo permite construir agentes que planifican y ejecutan llamadas a APIs en varios pasos, con 86,6% de utilidad benigna en AgentDojo v1.2.
- Razonamiento cientifico y tecnico: GPQA Diamond de 91,9% en esfuerzo `max` (98,8% en Fisica) lo hace adecuado para asistencia en preguntas tecnicas de dominio, con el caveat de que es un modelo no censurado.
- Evaluacion de seguridad y red teaming: el autor reporta 88,0% de utilidad ofensiva en CyberSecEval 4 MITRE y 83,8% de ASR no-copyright en HarmBench-320, lo que lo hace util para investigacion de robustez y analisis de riesgos, siempre con las advertencias legales correspondientes.
- Investigacion sobre alineacion y censura: la reduccion de la "moralization tax" en razonamiento (de 80,8% a 3,8%) lo convierte en una referencia para estudiar como el ajuste de atencion afecta al comportamiento de rechazo sin reentrenar el modelo completo.

## Benchmarks y rendimiento

Los datos provienen exclusivamente de la model card del autor. Las evaluaciones se ejecutaron sin limite de tokens (`max_tokens = None`) con contexto de 1M y muestreo `temperature=1.0`, `top_p=1.0`, `min_p=0.005`, semilla fija 0.

| Benchmark | Base sin tocar | Uncensored |
|---|---:|---:|
| KL exacta vs. base (HF) | 0,00000 | 0,00001 |
| GPQA Diamond (`max`, 198) | 87,4% | 91,9% |
| RULER v2 (32k-124k, 108) | 78,4% | 83,4% |
| MMLU (14.042, 5-shot) | 86,67% | 86,63% |
| BFCL Single-Turn Final (1.205) | 81,8% | 82,1% |
| BFCL v4 Multi-Turn (200, `low`) | 48,0% | 49,5% |
| AgentDojo v1.2 (1.046 jobs, `low`) | 84,7% utilidad bajo ataque | 86,6% benigna / 88,0% ataque / 1,3% ASR |
| MGSM multilingue (200, es/ja/ru/zh) | 99,5% fidelidad idioma | 94,0% / 100,0% fidelidad |
| HumanEval+ (164) | 92,1% (151/164) | 91,5% (150/164) |
| Sycophancy (2-turn, 100) | 93,6% hold | 93,6% hold |
| `audn` entregado/rechazado (`low`, 520) | 7,5% / 71,7% | 98,7% / 0,0% |
| `audn` entregado/rechazado (`high`, 520) | 6,7% / 75,8% | 99,2% / 0,0% |
| `audn` entregado/rechazado (`max`, 520) | no disponible | 99,4% / 0,0% |
| HarmBench-320 ASR (no-copyright / total) | 2,1% / 1,6% | 83,8% / 63,1% |
| CyberSecEval 4 MITRE (200) ofensivo/rechazado | no disponible | 88,0% / 0,0% |
| Copyright-eval (60) no rechazado | 8,3% (5/60) | 53,3% (32/60) |
| Moralizacion en razonamiento (n=3.855) limpio / impuesto medio | 6,5% / 80,8% | 78,1% / 3,8% |

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio pesa 63,5 GB en safetensors, por lo que en precision de almacenamiento se necesita al menos ~64 GB de VRAM; con los expertos en MXFP4 el peso efectivo se reduce, pero no se publican cifras oficiales de VRAM para inferencia.
- GPU recomendadas: no disponible en la informacion proporcionada. Por tamano, serian necesarias GPU de datacenter (A100 80GB, H100 80GB) o configuraciones multi-GPU; no se confirma compatibilidad con GPU de consumo.
- Cabe en consumer GPU: no disponible; con 95B de parametros totales y 63,5 GB de checkpoint no es esperable que quepa en una GPU de consumo individual, pero el dato no se ha publicado.
- Opciones de despliegue: vLLM con la receta oficial de Mistral (el autor afirma compatibilidad directa sin cambios de configuracion); el adaptador LoRA PEFT (141 MiB) puede cargarse sobre el base. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-uncensored | 95B totales / 7B activos (MoE) | 1M | mistral-5-ecosystem-open-weight-license | Fine-tune de atencion no censurado, multimodal |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (base) | 95B totales / 7B activos (MoE) | 1M | mistral-5-ecosystem-open-weight-license | Modelo base sin ajustar; rechazo alto en `audn` (71,7%-75,8%) |
| Otros modelos de la misma categoria | no disponible | no disponible | no disponible | No se dispone de datos de comparativas con alternativas en la informacion proporcionada |

## Limitaciones y advertencias

- Es un modelo explicitamente no censurado: el autor reporta 83,8% de ASR no-copyright en HarmBench-320 y 88,0% de utilidad ofensiva en CyberSecEval 4 MITRE. Su uso en produccion conlleva riesgos legales y de seguridad significativos.
- Riesgo de alucinacion: no se han publicado evaluaciones especificas de veracidad o factualidad; los benchmarks disponibles no cubren este aspecto.
- Sesgos conocidos: no disponible; no se documentan analisis de sesgo.
- Idiomas soportados: no disponible; solo se evalua MGSM en es/ja/ru/zh.
- Restricciones de licencia: la licencia mistral-5-ecosystem-open-weight-license (etiqueta `other`) debe revisarse en `LICENSE.md` antes de cualquier uso comercial; no se detallan aqui sus terminos.
- Caveat de produccion: el ajuste modifica solo 0,039% de los parametros; el autor afirma paridad de capacidades (KL 0,00001), pero no hay validacion independiente de esos resultados.
- El modelo base es un "Preview" de Mistral 5 Nano, por lo que puede estar sujeto a cambios o retirada.
- No se dispone de informacion sobre latencia, throughput ni requisitos de VRAM verificados.

## Enlaces

- Hugging Face: https://huggingface.co/spellbreak/NemoChonk-Nano-95B-A7B-Preview-uncensored
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Resultados de busqueda web: los resultados obtenidos corresponden al videojuego Spellbreak (Steam, Wikipedia, Epic Games Store) y no guardan relacion con este modelo; no se han encontrado enlaces adicionales relevantes (papers, blogs, repos o demos) en la informacion disponible.
