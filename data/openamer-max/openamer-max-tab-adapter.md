# openamer-max/openamer-max-tab-adapter

## Resumen

OpenAmer-Max Tab Adapter es un adaptador LoRA (Low-Rank Adaptation) publicado por openamer-max que se aplica sobre el modelo base Qwen/Qwen2.5-7B-Instruct. No es un modelo completo, sino un conjunto de pesos de ajuste fino de aproximadamente 161 MB en formato safetensors, entrenado con QLoRA sobre el dataset OpenAmer-Train-Max. Su nombre hace referencia a la "etapa Tab" dentro de la familia OpenAmer-Max, una arquitectura de agente que combina modelos especializados por etapas.

El adaptador está pensado para integrarse en un agente mayor que detecta el idioma del usuario, selecciona herramientas, traduce cuando es necesario y responde en el idioma de la consulta. Los idiomas declarados en la model card son alemán (de), bosnio (bs) e inglés (en), lo que sugiere un enfoque multilingüe limitado a esas tres lenguas.

La relevancia de esta ficha es acotada: se trata de un adaptador con cero descargas y cero likes en el momento de la consulta, sin benchmarks publicados ni pipeline declarado. Su interés reside en la posibilidad de reutilizar el ajuste sobre Qwen2.5-7B-Instruct, un modelo base consolidado y con licencia Apache-2.0, para tareas de agente multilingüe. No obstante, la documentación disponible es escasa y no permite validar su calidad de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen2.5-7B-Instruct |
| Parametros totales | 7,62B (modelo base); adaptador de 161 MB |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base, no declarada) |
| Tipos de cuantizacion | QLoRA en entrenamiento; version Q4_K_M publicada como modelo fusionado |
| Idiomas soportados | aleman (de), bosnio (bs), ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT); GGUF Q4_K_M en el modelo fusionado |

## Arquitectura y entrenamiento

El adaptador emplea la técnica LoRA con rango r=16 y lora_alpha=32, aplicada sobre 7 módulos objetivo del modelo base Qwen2.5-7B-Instruct. El entrenamiento se realizó con QLoRA, lo que implica que el modelo base se cuantizó durante el ajuste para reducir requisitos de memoria, y los pesos resultantes del adaptador se guardan en safetensors con un tamaño de 161 MB. El dataset de entrenamiento es OpenAmer-Train-Max, publicado por el mismo autor, aunque no se detalla en la información disponible su composición, número de tokens ni proporción por idioma.

No se especifica si hubo RLHF, DPO u otras fases de alineación posteriores al ajuste supervisado, ni se documentan innovaciones técnicas como decodificación especulativa o atención lineal. La arquitectura subyacente es la del modelo base Qwen2.5-7B-Instruct, un transformer decoder-only estándar; el adaptador no modifica esa arquitectura, solo añade matrices de bajo rango en las capas seleccionadas.

## Capacidades

- Generación de texto y razonamiento conversacional heredados del modelo base Qwen2.5-7B-Instruct.
- Ajuste específico para la "etapa Tab" de la familia OpenAmer-Max, orientada a la selección de herramientas y coordinación dentro de un agente.
- Soporte multilingüe declarado para alemán, bosnio e inglés; el agente asociado afirma detectar el idioma del usuario y responder en esa lengua.
- Integración con PEFT: se carga mediante `PeftModel.from_pretrained` sobre el modelo base.
- Posible uso de tool calling y function calling, aunque no se documenta explícitamente en la model card.
- Capacidad de razonamiento multi-paso dentro de un agente, según la descripción del autor, pero sin detalles técnicos ni ejemplos verificables.
- No se declaran capacidades de visión, audio ni modo de pensamiento explícito.

## Casos de uso

- Asistente multilingüe en alemán, bosnio e inglés: el adaptador se integra en un pipeline de agente que detecta el idioma de la consulta y responde en la misma lengua, aprovechando el ajuste específico sobre esas tres lenguas.
- Selección de herramientas en agentes: la "etapa Tab" parece orientada a decidir qué herramienta invocar en cada paso; se usaría como componente de un orquestador que encadena llamadas a APIs o funciones.
- Traducción asistida dentro de un flujo de agente: el modelo puede traducir entre los idiomas soportados cuando el agente lo requiera, según la descripción del autor.
- Prototipado rápido de asistentes conversacionales: al ser un adaptador pequeño (161 MB) sobre un base de 7B, permite experimentar con ajustes específicos sin reentrenar el modelo completo.
- Despliegue en local con Ollama: el modelo fusionado está disponible en la registry de Ollama como `amersacirovic/openamer-max-tab` en cuantización Q4_K_M, lo que facilita pruebas en entornos de desarrollo.
- Investigación sobre ajuste eficiente: sirve como ejemplo reproducible de QLoRA con r=16 y alpha=32 sobre Qwen2.5-7B-Instruct para estudiar el impacto del ajuste en tareas de agente.
- Evaluación comparativa de adaptadores: permite comparar el rendimiento del ajuste frente al modelo base en tareas multilingües, siempre que se disponga de un conjunto de evaluación propio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a la página del modelo fusionado (openamer-max-tab) para consultar el "Prüfstand der Stufe" (banco de pruebas de la etapa), pero no se incluyen cifras en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador en sí ocupa 161 MB, pero requiere cargar el modelo base Qwen2.5-7B-Instruct. En precisión completa (fp16) se estiman unos 15-16 GB de VRAM; en cuantización Q4_K_M, alrededor de 4-5 GB.
- GPU recomendadas: A100 o H100 para inferencia en fp16 sin cuantizar; RTX 4090 (24 GB) para fp16 con margen; RTX 3090 o RTX 4080 para cuantizaciones de 8 bits.
- Cabe en GPU de consumo: sí, en cuantización Q4_K_M cabe en GPUs con 6-8 GB de VRAM (por ejemplo, RTX 3060, RTX 4060); en fp16 requiere al menos 16 GB.
- Opciones de despliegue: vLLM o TGI para el modelo fusionado en fp16; llama.cpp u Ollama para la versión GGUF Q4_K_M; PEFT + transformers para cargar el adaptador sobre el base.
- Latencia y throughput: no disponibles; dependen del hardware y de la cuantización, y no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| OpenAmer-Max Tab Adapter | 7,62B (base) + adaptador | no disponible | Apache-2.0 | Hugging Face, Ollama (fusionado) | Adaptador LoRA específico para agente multilingüe |
| Qwen2.5-7B-Instruct | 7,62B | 128K (según documentación del base) | Apache-2.0 | Hugging Face, Ollama, vLLM | Modelo base sin ajuste; referencia directa |
| Mistral-7B-Instruct | 7,3B | 32K | Apache-2.0 | Hugging Face, Ollama | Alternativa generalista de tamaño similar |
| Llama-3.1-8B-Instruct | 8B | 128K | Llama 3.1 Community License | Hugging Face, Ollama | Alternativa con licencia restrictiva para algunos usos |

La comparación con Qwen2.5-7B-Instruct es la más directa, ya que el adaptador se aplica sobre él. Frente a Mistral-7B-Instruct y Llama-3.1-8B-Instruct, el adaptador de OpenAmer-Max no aporta benchmarks públicos que permitan establecer una ventaja medible; su interés es la especialización en la etapa Tab del agente y el soporte declarado de bosnio, una lengua poco cubierta en modelos generalistas.

## Limitaciones y advertencias

- El adaptador no es un modelo autónomo: requiere cargar Qwen2.5-7B-Instruct y aplicar los pesos PEFT; no puede usarse solo.
- No hay benchmarks publicados ni evaluaciones independientes; la calidad del ajuste no está verificada.
- Cero descargas y cero likes en el momento de la consulta, lo que indica ausencia de validación por parte de la comunidad.
- La model card está redactada en alemán y contiene afirmaciones sobre el agente ("trabaja en cualquier idioma") que no se corresponden con los idiomas declarados (de, bs, en); posible sobreextensión del marketing.
- Riesgo de alucinación inherente al modelo base Qwen2.5-7B-Instruct, no mitigado de forma documentada por el adaptador.
- Cobertura lingüística limitada a tres idiomas; no se declara soporte de español ni de otras lenguas.
- La licencia Apache-2.0 permite uso comercial, pero el autor no documenta restricciones adicionales ni condiciones de atribución más allá de las de la licencia.
- El dataset de entrenamiento (OpenAmer-Train-Max) no está descrito en detalle, lo que impide evaluar sesgos o calidad de los datos.
- La fecha de creación indicada (2026-12-03) es posterior a la fecha actual en muchos contextos; conviene verificar la consistencia de los metadatos del repositorio.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/openamer-max/openamer-max-tab-adapter
- Modelo fusionado (Q4_K_M): https://huggingface.co/openamer-max/openamer-max-tab
- Dataset de entrenamiento: https://huggingface.co/datasets/openamer-max/openamer-train-max
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Registry de Ollama: `amersacirovic/openamer-max-tab` (no se dispone de URL directa en la información proporcionada)
