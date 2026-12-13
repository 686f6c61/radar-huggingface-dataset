# reaperdoesntknow/LFM2.5-8B-A1B-Opus-Distil

## Resumen

LFM2.5-8B-A1B-Opus-Distil es un checkpoint experimental de ajuste fino supervisado (SFT) publicado por el usuario reaperdoesntknow sobre el modelo base LiquidAI/LFM2.5-8B-A1B, un modelo fundacional de tipo Liquid Foundation Model con arquitectura hibrida y diseno MoE (la nomenclatura A1B sugiere aproximadamente 1.000 millones de parametros activos sobre un total de 8.460 millones). El ajuste se ha realizado sobre el dataset angrygiraffe/claude-opus-4.6-4.7-reasoning-8.7k, compuesto por trazas de razonamiento en ingles, con el objetivo de reforzar respuestas de estilo analitico y explicaciones paso a paso.

La relevancia de este checkpoint no reside en un salto de capacidades frente al modelo base, sino en su caracter metodologico: el autor documenta el uso de una pila de optimizacion propia denominada CIxOpt (Convergent Intelligence), que aplica enrutamiento heterogeneo de actualizaciones segun el tipo de parametro (momentum tipo Lion para matrices de proyeccion grandes, AdamW para capas de normalizacion, Adamax para embeddings y cabeza de lenguaje) combinado con una estrategia de participacion dispersa que congela la mayor parte del backbone y adapta selectivamente capas superiores de proyeccion y normalizacion.

Se trata, por tanto, de un artefacto de investigacion orientado a estudiar la adaptacion eficiente de modelos de la familia LFM bajo restricciones de computo, no de un modelo listo para produccion. El autor lo declara explicitamente como checkpoint experimental sin evaluacion completa en suites de seguridad, factualidad, codigo o matematicas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Liquid Foundation Model (LFM) hibrida, causal LM con diseno MoE (familia lfm2_moe) |
| Parametros totales | 8.467.856.832 (8,47 mil millones) |
| Parametros activos | aproximadamente 1.000 millones (inferido de la nomenclatura A1B; no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo contiene safetensors en bf16/fp16; no se documentan GGUF ni otras variantes) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 33,9 GB) |

## Arquitectura y entrenamiento

El modelo base LiquidAI/LFM2.5-8B-A1B pertenece a la familia Liquid Foundation Model, una arquitectura hibrida de lenguaje causal que combina mecanismos de estado recurrente/lineal con componentes de atencion y un esquema de mezcla de expertos (MoE) con aproximadamente 1.000 millones de parametros activos por token sobre un total de 8.470 millones. La model card del checkpoint no detalla la composicion exacta de capas ni la ventana de contexto del backbone, por lo que esos datos deben consultarse en la documentacion del modelo base.

El ajuste fino se realizo sobre el dataset angrygiraffe/claude-opus-4.6-4.7-reasoning-8.7k, formateado como ejemplos conversacionales compatibles con el tokenizer, con filtrado previo de ejemplos vacios o malformados. La innovacion tecnica declarada es el optimizador CIxOpt, que combina actualizaciones estilo Lion con filtrado de cautela basado en discrepancia para actualizaciones de signo, AdamW para superficies de normalizacion sensibles, Adamax para embeddings y cabeza de lenguaje, centralizacion de gradientes en matrices elegibles, weight decay desacoplado y clipping de gradiente, todo con estado del optimizador en fp32 para seguridad numerica sobre pesos bf16/fp16. La estrategia de entrenamiento congela la mayor parte del backbone preentrenado y adapta selectivamente capas superiores de proyeccion y normalizacion, bajo la hipotesis de que las capas inferiores conservan el sustrato representacional y las superiores moldean el estilo de respuesta y razonamiento.

No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si hubo fases de RLHF o DPO posteriores al SFT.

## Capacidades

- Generacion de texto en ingles con estilo de razonamiento explicito y trazas analiticas, heredado del dataset de ajuste.
- Razonamiento multi-paso orientado a explicaciones tecnicas y compresion de cadenas de razonamiento.
- Seguimiento de instrucciones conversacionales en formato chat.
- Generacion de codigo basica (no evaluada ni garantizada por el autor).
- Capacidades matematicas elementales (no evaluadas).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso autonomo: no verificado; el autor lo menciona solo como posible backbone experimental para agentes.
- Capacidades multilingues: limitadas al ingles segun la metadata del modelo.
- Capacidades especiales: modo de razonamiento estilo "thinking" inducido por datos, sin etiquetas think nativas confirmadas.
- Vision y audio: no soportados.

## Casos de uso

- Investigacion sobre ajuste eficiente de modelos LFM: el checkpoint sirve como referencia reproducible para estudiar como la adaptacion dispersa de capas superiores altera el comportamiento sin tocar el sustrato inferior, comparando directamente contra LiquidAI/LFM2.5-8B-A1B.
- Experimentacion con el optimizador CIxOpt: util para equipos que investigan enrutamiento heterogeneo de actualizaciones por tipo de parametro y quieran replicar o auditar la receta descrita por el autor.
- Generacion de explicaciones tecnicas: el ajuste sobre trazas de razonamiento favorece respuestas analiticas paso a paso, adecuadas para documentacion interna o borradores de tutoriales en ingles.
- Compresion de trazas de razonamiento: el modelo puede reescribir cadenas de pensamiento largas en versiones mas concisas, un caso que el propio autor cita como uso previsto.
- Backbone para prototipos de agentes: con 8.470 millones de parametros totales y aproximadamente 1.000 millones activos, el coste de inferencia por token es contenido, lo que permite iterar rapidamente en entornos de laboratorio con pipelines de agentes simples.
- Evaluacion comparativa de modelos pequenos o con adaptacion dispersa: util como linea base en estudios de comportamiento de modelos pequenos frente a alternativas densas de tamano similar.
- Ajuste fino posterior o adaptacion de dominio: al estar liberado en Apache 2.0 y en safetensors, puede servir como punto de partida para SFT adicional en dominios especificos en ingles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que el checkpoint no ha sido evaluado de forma completa en suites de seguridad, factualidad, codigo, matematicas ni seguimiento de instrucciones.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: en torno a 17 GB solo para pesos, mas overhead de activaciones y cache KV; se recomienda un minimo de 24 GB para secuencias cortas y 40-48 GB para contextos largos.
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 9-10 GB de pesos, con margen adicional para cache KV.
- VRAM estimada en cuantizacion de 4 bits: aproximadamente 5-6 GB de pesos, aunque la calidad no esta validada por el autor.
- GPU recomendadas: A100 40/80 GB, H100 80 GB o L40S para despliegue en bf16; RTX 4090 (24 GB) para inferencia en bf16 con contextos moderados o en cuantizacion de 8 bits.
- GPU de consumo: cabe en RTX 4090 y RTX 3090 en bf16 con contextos cortos; en GPUs de 16 GB (RTX 4080, 4070 Ti Super) solo con cuantizacion.
- Opciones de despliegue: transformers con `trust_remote_code=True` (metodo documentado por el autor); vLLM, llama.cpp, Ollama y TGI no estan confirmados para esta arquitectura en la informacion disponible.
- Latencia y throughput estimados: no disponibles; al tratarse de un MoE con aproximadamente 1.000 millones de parametros activos, el throughput por token deberia ser sustancialmente mayor que el de un modelo denso de 8.470 millones, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| LFM2.5-8B-A1B-Opus-Distil | 8,47 mil millones | aproximadamente 1.000 millones | no disponible | Apache 2.0 | Checkpoint experimental SFT sobre LFM2.5-8B-A1B |
| LiquidAI/LFM2.5-8B-A1B (base) | 8,47 mil millones | aproximadamente 1.000 millones | no disponible | Apache 2.0 | Modelo original sin ajuste de razonamiento; referencia directa |
| Qwen3-8B (denso) | 8 mil millones | 8 mil millones | no disponible en esta ficha | Apache 2.0 | Alternativa densa de tamano similar, con contexto largo documentado en su model card |
| Llama 3.1 8B Instruct | 8 mil millones | 8 mil millones | 128.000 tokens | Llama 3.1 Community License | Alternativa densa ampliamente evaluada; licencia con restricciones de uso |

La comparacion con modelos densos de 8.000 millones es pertinente por tamano total, pero no por coste de inferencia: al ser un MoE con aproximadamente 1.000 millones de parametros activos, el checkpoint aqui descrito se situa en una categoria de eficiencia distinta, mas cercana a modelos pequenos en computo por token. No hay datos de rendimiento publicados que permitan una comparacion cuantitativa fiable.

## Limitaciones y advertencias

- Checkpoint experimental sin evaluacion completa: el autor declara que no se han ejecutado suites de seguridad, factualidad, codigo, matematicas ni seguimiento de instrucciones.
- Riesgo elevado de alucinacion: la model card advierte explicitamente de posibles invenciones de hechos, citas, fechas y atribuciones de fuentes.
- Sesgos heredados: puede arrastrar sesgos del modelo base LiquidAI/LFM2.5-8B-A1B y del dataset de razonamiento utilizado en el ajuste.
- Idioma limitado: solo se declara soporte de ingles; el rendimiento en castellano no esta evaluado ni garantizado.
- Sensibilidad al formato de prompt: el autor advierte de que el modelo puede responder de forma inconsistente ante variaciones en el formato de entrada.
- Sobregeneracion de razonamiento: puede producir explicaciones largas cuando se esperan respuestas breves, lo que afecta a latencia y coste en produccion.
- Adaptacion desigual: la estrategia de participacion dispersa puede dejar algunas capacidades intactas respecto al base y alterar otras de forma no uniforme, sin garantia de mejora global.
- Licencia Apache 2.0: permite uso comercial, pero el autor desaconseja explicitamente su uso como unico decisor en diagnostico medico, juicios legales, decisiones financieras, respuesta a emergencias, automatizacion ofensiva en ciberseguridad, seleccion de personal, vigilancia o cualquier contexto que exija exactitud factual verificada.
- Requiere `trust_remote_code=True` en transformers, lo que implica ejecutar codigo del repositorio; conviene auditar el codigo remoto antes de desplegarlo.
- No se documentan versiones cuantizadas oficiales ni soporte confirmado en runtimes de alto rendimiento como vLLM o llama.cpp.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/LFM2.5-8B-A1B-Opus-Distil
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-8B-A1B
- Dataset de ajuste: https://huggingface.co/datasets/angrygiraffe/claude-opus-4.6-4.7-reasoning-8.7k
- Organizacion LiquidAI en Hugging Face: https://huggingface.co/LiquidAI
- Perfil del autor: https://huggingface.co/reaperdoesntknow
