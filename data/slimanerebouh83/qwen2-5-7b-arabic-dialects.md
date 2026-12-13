# slimanerebouh83/Qwen2.5-7B-Arabic-Dialects

## Resumen

Qwen2.5-7B-Arabic-Dialects es un ajuste fino mediante QLoRA del modelo base Qwen2.5-7B-Instruct, publicado por el usuario slimanerebouh83 en Hugging Face. Su objetivo es mejorar la comprension y generacion de dialectos arabes, con un enfasis especial en la dariya argelina (dziri), manteniendo al mismo tiempo las capacidades de razonamiento y el rendimiento en arabe estandar moderno (MSA) del modelo original. El modelo se distribuye como un adaptador LoRA (repo de 0,3 GB) que debe combinarse con el modelo base Qwen2.5-7B-Instruct.

El modelo parte de la arquitectura transformer decoder-only de Qwen2.5, con 7.600 millones de parametros y un tokenizador de 152.064 entradas, lo que ofrece una representacion morfologica eficiente del arabe y sus dialectos. El autor justifica la eleccion del base frente a Llama 3 o Mistral precisamente por esa cobertura de vocabulario. El entrenamiento se realizo en Kaggle con GPU T4/P100 de 16 GB, usando QLoRA en 4 bits NF4 con aceleracion de Unsloth.

La relevancia del modelo reside en su enfoque en un nicho poco cubierto: los dialectos arabes, y en particular la dariya argelina, que mezcla arabe, amazigh y prestamos del frances. Es un ajuste de investigacion con cero descargas y cero likes en el momento de la consulta, sin benchmarks publicados, por lo que debe evaluarse con cautela antes de cualquier uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5), ajuste fino con QLoRA |
| Parametros totales | 7.600 millones (modelo base Qwen2.5-7B-Instruct) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la model card; el entrenamiento uso secuencias de 2048 tokens; el base Qwen2.5-7B-Instruct soporta hasta 131.072 tokens |
| Tipos de cuantizacion | Entrenado en 4-bit NF4 (QLoRA); el adaptador se puede fusionar y cuantizar posteriormente (GGUF, AWQ, GPTQ) segun el base |
| Idiomas soportados | Arabe (ar) y arabe argelino/dariya (arq); la model card menciona ademas dialectos egipcio, levantino, del Golfo y magrebies |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA PEFT) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA sobre Qwen2.5-7B-Instruct, un transformer decoder-only con atencion causal estandar. La configuracion LoRA emplea rango 32, alpha 64, dropout 0,05 y modulos objetivo q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj y down_proj, es decir, se adaptan tanto las proyecciones de atencion como las del MLP. El entrenamiento uso QLoRA con cuantizacion 4-bit NF4, optimizador Paged AdamW de 8 bits, tasa de aprendizaje 2e-4 con decaimiento coseno y warmup del 5%, tamano de lote efectivo 16 mediante acumulacion de gradientes y precision mixta bfloat16/fp16. La longitud maxima de secuencia durante el entrenamiento fue de 2048 tokens.

El corpus de ajuste combina cuatro fuentes: DarjaCore/Algerian-Darja-QA (aproximadamente 400.000 pares pregunta-respuesta en dariya argelina), PRAli22/Arabic_dialects_to_MSA (unas 120.000 parejas de alineacion dialecto-MSA), FreedomIntelligence/alpaca-gpt4-arabic (unas 52.000 instrucciones de razonamiento en arabe) y aproximadamente 25.000 pares conversacionales curados de cultura y refranes argelinos. La mezcla con datos de razonamiento y MSA busca mitigar el olvido catastrofico del base. No se documentan fases de RLHF ni DPO posteriores al ajuste supervisado, ni innovaciones tecnicas mas alla del uso de Unsloth para acelerar el entrenamiento.

## Capacidades

- Generacion de texto conversacional en arabe estandar y en multiples dialectos arabes.
- Comprension y generacion de dariya argelina, incluyendo lexico local (por ejemplo, terminos como "wesh rak", "bezzaf", "qeddah", "drok") y prestamos del frances y del amazigh.
- Cobertura declarada de dialectos egipcio, levantino (sirio, libanes, jordano, palestino), del Golfo (saudi, emirati, kuwaiti, qatari, omani) y magrebies (tunecino, marroqui, libio).
- Razonamiento, matematicas y codigo heredados del base Qwen2.5-7B-Instruct, reforzados con datos de Alpaca GPT-4 en arabe.
- Soporte de plantilla de chat conversacional multi-turno mediante el chat template de Qwen2.5.
- Capacidad de traduccion y alineacion entre dialectos y arabe estandar moderno.
- Soporte de tool calling y function calling heredado del base Qwen2.5-Instruct (no verificado especificamente en el adaptador).
- Capacidades multilingues del base (Qwen2.5 soporta decenas de idiomas), aunque el ajuste se centra en arabe.

## Casos de uso

- Atencion al cliente en Argelia y el Magreb: el modelo puede gestionar conversaciones multi-turno en dariya argelina y responder con el mismo registro dialectal, lo que reduce la barrera linguistica frente a asistentes entrenados solo en MSA o en ingles.
- Moderacion y analisis de contenido en redes sociales: permite interpretar comentarios y publicaciones escritos en dialectos arabes, incluyendo transliteraciones y mezclas con frances, para clasificar sentimiento o detectar contenido problematico.
- Traduccion dialecto-MSA: util para normalizar textos dialectales a arabe estandar en flujos de documentacion, periodismo o administracion publica, aprovechando el dataset de alineacion dialecto-MSA del entrenamiento.
- Asistentes culturales y turisticos: puede recomendar lugares, platos y expresiones locales en Argelia respondiendo en dariya, como muestra el ejemplo de la model card sobre que visitar y que comer en Argel.
- Generacion de contenido localizado: creacion de dialogos, guiones o material de marketing adaptados al habla argelina para campanas dirigidas a ese mercado.
- Educacion y preservacion linguistica: herramienta para practicar o documentar dialectos arabes, generar ejemplos de vocabulario y apoyar la ensenanza del arabe dialectal.
- Prototipado de agentes conversacionales regionales: al heredar el soporte de tool calling del base, puede integrarse en pipelines de agentes que necesiten interactuar en dialecto con APIs externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona objetivos de mantener el rendimiento en Arabic MMLU y ACVA, pero no aporta cifras concretas ni comparaciones numericas.

## Requisitos de hardware

- El repositorio contiene solo el adaptador LoRA (0,3 GB); para inferencia hay que cargar ademas el base Qwen2.5-7B-Instruct (unos 15 GB en fp16).
- VRAM estimada en fp16: aproximadamente 16 GB para los pesos, mas overhead de activaciones y cache KV; se recomienda una GPU de 24 GB o superior.
- En cuantizacion 4-bit (por ejemplo, GPTQ o AWQ del base fusionado) el modelo puede caber en GPUs de consumo de 8-12 GB, como RTX 3060 de 12 GB, RTX 4070 o RTX 4090.
- En formato GGUF cuantizado (Q4_K_M) es viable en llama.cpp u Ollama con 6-8 GB de VRAM o incluso en CPU con suficiente RAM.
- GPUs recomendadas para produccion: A100 40/80 GB, H100 o L40S para mayor throughput; RTX 4090 para desarrollo y despliegues pequenos.
- Opciones de despliegue: transformers con PEFT (como indica la model card), vLLM o TGI tras fusionar el adaptador con el base, llama.cpp y Ollama con GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-7B-Arabic-Dialects | 7,6 B (LoRA) | 2048 en entrenamiento; base hasta 131.072 | Dialectos arabes y dariya argelina | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen2.5-7B-Instruct (base) | 7,6 B | 131.072 | Proposito general, multilingue | Apache 2.0 | Hugging Face, ampliamente usado |
| Modelos arabes especializados de la familia Qwen o Jais | No disponible en la informacion proporcionada | No disponible | Arabe y dialectos | Variable | No disponible |

No se dispone de datos de benchmarks ni de comparaciones cuantitativas con alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Ausencia total de benchmarks publicados: no hay evidencia cuantitativa de la mejora en dialectos ni de la retencion de capacidades del base.
- Modelo de investigacion con cero descargas y cero likes en el momento de la consulta; no ha pasado por validacion de la comunidad.
- Riesgo de olvido catastrofico parcial pese a la mezcla con datos de razonamiento; el autor lo menciona como preocupacion, pero no lo cuantifica.
- Riesgo de alucinacion inherente a los modelos de 7B, especialmente en datos culturales locales o traducciones dialectales.
- El entrenamiento se limito a secuencias de 2048 tokens, aunque el base soporte contextos mucho mayores; el comportamiento mas alla de esa longitud no esta validado.
- Sesgos potenciales derivados de los datasets: DarjaCore y los prompts curados pueden sobrerrepresentar ciertas variantes urbanas de la dariya y dejar de lado variantes rurales o del sur.
- La licencia Apache 2.0 permite uso comercial, pero al derivar de Qwen2.5 conviene revisar tambien los terminos del modelo base.
- El adaptador requiere cargar el base completo; no es un modelo autonomo listo para produccion sin fusion o despliegue conjunto.
- La model card esta redactada principalmente en arabe y contiene afirmaciones de rendimiento no verificadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/slimanerebouh83/Qwen2.5-7B-Arabic-Dialects
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Dataset DarjaCore/Algerian-Darja-QA: https://huggingface.co/datasets/DarjaCore/Algerian-Darja-QA
- Dataset FreedomIntelligence/alpaca-gpt4-arabic: https://huggingface.co/datasets/FreedomIntelligence/alpaca-gpt4-arabic
- Dataset PRAli22/Arabic_dialects_to_MSA: https://huggingface.co/datasets/PRAli22/Arabic_dialects_to_MSA
- Unsloth (aceleracion de entrenamiento): https://github.com/unslothai/unsloth
- PEFT (libreria de adaptadores): https://github.com/huggingface/peft
