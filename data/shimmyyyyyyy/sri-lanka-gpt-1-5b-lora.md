# shimmyyyyyyy/SRI-LANKA-GPT-1.5B-LoRA

## Resumen

SRI-LANKA-GPT-1.5B-LoRA es un adaptador LoRA (entrenado con QLoRA de Unsloth) que convierte el modelo base `unsloth/Qwen2.5-1.5B-unsloth-bnb-4bit` en un asistente especializado en Sri Lanka: historia, geografia, gastronomia, cultura, festividades, religiones, patrimonio UNESCO, fauna, lenguas, sociedad, economia y gobernanza. Lo desarrolla Shimrith Raj (usuario `shimmyyyyyyy` en Hugging Face).

El objetivo es responder preguntas sobre Sri Lanka exclusivamente a partir de los pesos del modelo, sin tool calling ni busqueda web, y con una huella de hardware muy reducida: segun la model card, funciona en una GPU de 4 GB de VRAM (aproximadamente 1,86 GB en 4 bits con adaptador en `bfloat16`). El repositorio ocupa 1,0 GB e incluye el adaptador en formato safetensors y el tokenizador.

El entrenamiento se organizo en dos fases: un preentrenamiento continuado (CPT) sobre unos 2,16 millones de tokens de contenido en ingles sobre Sri Lanka (articulos de Wikipedia y cinco libros de dominio publico de Project Gutenberg) y un ajuste supervisado posterior con formato ChatML, con un 12 % de datos generales de repeticion (`yahma/alpaca-cleaned`) y una ronda final de pulido de precision sobre 316 ejemplos verificados. Es relevante ahora por su enfoque de especializacion vertical de bajo coste sobre un modelo Qwen2.5 de 1,5B y su despliegue offline en hardware domestico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador LoRA sobre el modelo base `unsloth/Qwen2.5-1.5B-unsloth-bnb-4bit` |
| Parametros totales | 1,5B en el modelo base; parametros del adaptador no disponibles |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (heredada de Qwen2.5-1.5B; la model card no la especifica) |
| Tipos de cuantizacion | Modelo base en 4 bits (bnb-4bit, Unsloth); adaptador LoRA entrenado con QLoRA (`r=32`, `lora_alpha=64`, `use_rslora=True`) y ejecutado en `bfloat16` |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 (adaptador y modelo base) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere el modelo base en formato Transformers |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-1.5B, un transformer decoder-only de 1,5B parametros con atencion causal estandar. El adaptador LoRA incluye las capas `embed_tokens` y `lm_head` ademas de las proyecciones de atencion y MLP, configurado con rango `r=32`, `lora_alpha=64` y `use_rslora=True`, todo entrenado con QLoRA de Unsloth.

El Stage 1 (preentrenamiento continuado, en una GPU L4 de Colab) uso 5.549 pasajes, 1.623.832 palabras y aproximadamente 2,16 millones de tokens repartidos en diez pilares de conocimiento sobre Sri Lanka: 170 articulos curados de Wikipedia en ingles (`sri_lanka_corpus.jsonl`), 494 articulos adicionales extraidos por categorias de Wikipedia (`sri_lanka_wiki_expanded.jsonl`, ambos CC BY-SA 4.0) y cinco libros completos de dominio publico de Ceylon/Sri Lanka de Project Gutenberg (Robert Knox 1681, Sir James Emerson Tennent x2, Henry Parker y Sir Samuel White Baker). El Stage 2 consistio en SFT con plantilla ChatML sobre pares de pregunta-respuesta curados sobre Sri Lanka mas un 12 % de datos generales de repeticion procedentes de `yahma/alpaca-cleaned`. Las rondas 2 y 4 de pulido se hicieron con QLoRA local en una RTX 3050 de 4 GB sobre 316 ejemplos verificados (110 conversaciones de los diez pilares, correcciones factuales dirigidas, ejemplos conversacionales/identidad y correcciones de UI, con 0 % de fuga en evaluacion). La perdida de entrenamiento paso de 0,3336 a 0,0204 (perdida media de epoca 2: 0,0267). No se documenta uso de RLHF ni DPO.

## Capacidades

- Generacion de texto conversacional en ingles con especializacion en conocimiento sobre Sri Lanka (historia, geografia, cocina, cultura, fiestas, religiones, patrimonio UNESCO, fauna, lenguas, sociedad, economia y gobernanza).
- Respuesta basada solo en pesos del modelo, sin busqueda web ni herramientas externas (la model card declara explicitamente "zero tool calling or web search").
- Conversacion multi-turno con plantilla ChatML (roles `system`, `user`, `assistant`).
- Capacidad general residual para preguntas no relacionadas con Sri Lanka, gracias al 12 % de replay de datos tipo Alpaca durante el SFT.
- Generacion en modo texto sin capacidades de vision, audio ni tool calling documentadas.
- No se documentan modos de razonamiento explicito (thinking mode) ni etiquetas think en la model card.

## Casos de uso

- Turismo y atencion al visitante: como asistente offline embebido en una aplicacion o quiosco para responder preguntas sobre festividades, patrimonio UNESCO, fauna y geografia sin conexion a internet, gracias a su despliegue en 4 GB de VRAM.
- Educacion: apoyo a estudiantes que preguntan sobre historia, religions y sociedad de Sri Lanka, con respuestas generadas localmente y trazabilidad del corpus fuente (Wikipedia y libros de dominio publico).
- Preservacion cultural y archivo: consulta conversacional sobre libros historicos de Ceylon de dominio publico incluidos en el entrenamiento (Knox, Tennent, Parker, Baker) sin necesidad de infraestructura en la nube.
- Investigacion sobre especializacion de bajo coste: reproduccion del pipeline completo (CPT + SFT con replay + QLoRA en RTX 3050) para estudiar como especializar modelos de 1,5B en un dominio geografico con pocos datos.
- Evaluacion de alucinacion y sesgos de dominio: banco de pruebas local para medir el riesgo factual de un modelo especializado sin herramientas, al ejecutarse en una pipeline de evaluacion automatizada con Transformers y PEFT.
- Despliegue en entornos con hardware limitado: asistentes en portatiles o GPUs domesticas de 4 GB (RTX 3050) mediante Transformers + PEFT en `bfloat16`.
- Prototipos de chatbots tematicos: base rapida para demos de chatbots sobre Sri Lanka donde el coste de inferencia y la privacidad offline son prioritarios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta metricas de entrenamiento: perdida final de 0,0204 tras el pulido de la ronda 4, perdida media de epoca 2 de 0,0267, y el uso de aproximadamente 1,86 GB de VRAM en 4 bits con adaptador en `bfloat16`.

## Requisitos de hardware

- VRAM estimada: aproximadamente 1,86 GB en modo 4 bits (modelo base cuantizado) con el adaptador en `bfloat16`, segun la model card; ejecutable en una GPU de 4 GB.
- GPU recomendadas: RTX 3050 4 GB (hardware usado por el autor para las rondas 2 y 4), Colab L4 (entrenamiento Stage 1); no se requieren A100 ni H100 para inferencia.
- Cabe en GPU de consumo: si, en tarjetas con 4 GB de VRAM o mas.
- Opciones de despliegue documentadas: `transformers` + `peft` (con el ejemplo de la model card en `torch.bfloat16` y `device_map="auto"`); no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI para este adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SRI-LANKA-GPT-1.5B-LoRA | 1,5B (base Qwen2.5) + adaptador LoRA | No disponible | Sri Lanka (10 pilares) | Apache 2.0 | Hugging Face (adaptador PEFT); 0 descargas, 1 like a fecha de creacion del repo |
| Qwen2.5-1.5B (base) | 1,5B | 32K (segun la documentacion publica de Qwen2.5; no confirmado en la model card) | Generalista, ingles y multilingue | Apache 2.0 | Ampliamente disponible |
| `unsloth/Qwen2.5-1.5B-unsloth-bnb-4bit` | 1,5B en 4 bits | No disponible en la informacion | Generalista, optimizado para QLoRA | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks comparativos ni de otros modelos especializados en Sri Lanka en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: el corpus se basa en articulos de Wikipedia (CC BY-SA 4.0) y cinco libros historicos de dominio publico de los siglos XVII-XIX; esto puede introducir sesgo colonial y de cobertura en los temas tratados.
- Riesgo de alucinacion: el modelo responde solo desde sus pesos y sin busqueda web; no se han publicado evaluaciones independientes de fidelidad factual tras el ajuste.
- Corpus limitado: aproximadamente 2,16 millones de tokens de CPT, muy por debajo de los volumenes tipicos de un modelo generalista; la cobertura y la profundidad de conocimiento sobre Sri Lanka pueden ser desiguales.
- Idioma: solo ingles (`en`); no se documenta soporte de cingales ni tamil.
- Contexto: longitud de contexto no especificada en la model card; conviene verificar antes de desplegar en aplicaciones de documentos largos.
- Licencia: Apache 2.0 tanto en el adaptador como en el modelo base, con atribucion requerida a Wikipedia (CC BY-SA 4.0) y a Project Gutenberg (dominio publico) para el corpus; el uso comercial del adaptador esta permitido bajo Apache 2.0, pero la redistribucion de contenido derivado de Wikipedia puede requerir cumplir la licencia CC BY-SA 4.0.
- Advertencia de produccion: el adaptador requiere cargar el modelo base cuantizado en 4 bits y aplicar el adaptador con PEFT; debe convertirse manualmente si se desea usa con vLLM, llama.cpp u otras herramientas no documentadas.
- El repositorio tiene 0 descargas y 1 like, lo que indica ausencia de validacion comunitaria; su uso en produccion deberia acompanarse de evaluacion propia.
- La conversion de parametros a `bfloat16` en el codigo de ejemplo sugiere que no se puede asumir la precision de carga por defecto.

## Enlaces

- Hugging Face: https://huggingface.co/shimmyyyyyyy/SRI-LANKA-GPT-1.5B-LoRA
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-1.5B-unsloth-bnb-4bit
- Codigo fuente, dataset y notebook de Colab: https://github.com/Shimrith-Raj/SRI-LANKA-GPT
- GitHub del autor: https://github.com/Shimrith-Raj
- Perfil de Hugging Face del autor: https://huggingface.co/shimmyyyyyyy
- Dataset de replay utilizado en SFT: `yahma/alpaca-cleaned` (https://huggingface.co/datasets/yahma/alpaca-cleaned)
