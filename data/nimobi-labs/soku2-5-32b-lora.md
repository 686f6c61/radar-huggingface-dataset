# nimobi-labs/Soku2.5-32B-LoRA

## Resumen

Soku2.5-32B-LoRA es un adaptador LoRA publicado en Hugging Face por el usuario nimobi-labs, pensado para aplicarse sobre el modelo base mistralai/Mistral-Small-Instruct-2409. No se trata de un modelo completo, sino de un conjunto de pesos de adaptacion de bajo rango que se cargan junto al modelo base para modificar su comportamiento. El repositorio ocupa aproximadamente 0,1 GB, lo que es coherente con un adaptador LoRA y no con un modelo de 32 mil millones de parametros completo, pese a que el nombre comercial aluda a "32B".

La model card publicada es la plantilla por defecto de Hugging Face y no contiene informacion sustantiva: no describe el proceso de entrenamiento, los datos utilizados, los hiperparametros, los idiomas soportados ni los resultados de evaluacion. Tampoco se declara licencia. Esto limita cualquier evaluacion tecnica rigurosa y obliga a tratar el modelo con cautela en entornos de produccion.

Su relevancia actual es, por tanto, limitada y condicionada: el interes potencial reside en que hereda las capacidades del modelo base Mistral-Small-Instruct-2409 (un transformer denso de 24 mil millones de parametros con ventana de contexto de 128 000 tokens), pero el valor anadido del ajuste LoRA no puede verificarse con la informacion disponible. Cualquier uso deberia ir precedido de una evaluacion propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre un transformer denso (modelo base Mistral-Small-Instruct-2409) |
| Parametros totales | No disponible para el adaptador; el modelo base tiene 24 mil millones de parametros |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible para el adaptador; el modelo base soporta 128 000 tokens |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (formato PEFT/LoRA), libreria peft |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA (Low-Rank Adaptation), una tecnica de ajuste eficiente en parametros que congela los pesos del modelo base e introduce matrices de bajo rango en determinadas capas. El repositorio incluye la configuracion PEFT (version 0.21.2 segun la model card) y los pesos del adaptador en safetensors, que deben combinarse con mistralai/Mistral-Small-Instruct-2409 en tiempo de carga mediante la libreria transformers y peft.

No se dispone de informacion sobre los datos de entrenamiento, el numero de tokens utilizados, la composicion del dataset, el rango del adaptador, los hiperparametros (learning rate, epochs, precision) ni si se aplicaron tecnicas de alineacion como RLHF o DPO. La model card no documenta ninguna innovacion tecnica. El modelo base, Mistral-Small-Instruct-2409, es un transformer denso de 24 mil millones de parametros entrenado por Mistral AI, pero el adaptador no aporta informacion adicional sobre su propia construccion.

## Capacidades

- Generacion de texto y conversacion: hereda las capacidades del modelo base Mistral-Small-Instruct-2409, si bien el efecto concreto del adaptador no esta documentado.
- Razonamiento y codigo: el modelo base tiene competencia en tareas de razonamiento y generacion de codigo; el adaptador podria reforzar o especializar estas areas, pero no hay evidencia publicada.
- Tool calling y function calling: no documentado para el adaptador; el modelo base soporta llamadas a funciones de forma nativa.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: no disponibles; el modelo base cubre varios idiomas, pero no se especifica el efecto del ajuste.
- Capacidades especiales (modo thinking, vision, audio): no documentadas.

## Casos de uso

- Ajuste de dominio sobre Mistral-Small-Instruct-2409: el adaptador podria emplearse para especializar el modelo base en un dominio concreto (legal, medico, financiero) sin reentrenar los 24 mil millones de parametros; requiere validacion propia porque no hay documentacion del entrenamiento.
- Experimentacion academica con PEFT: util como ejemplo de adaptador LoRA de bajo peso (0,1 GB) para estudiar el efecto del ajuste sobre un modelo base grande en entornos con recursos limitados.
- Prototipado rapido de asistentes conversacionales: cargando el adaptador junto al modelo base se obtiene un asistente conversacional; la ventana de 128 000 tokens del modelo base permite conversaciones multi-turno con contexto largo.
- Generacion de codigo en pipelines internos: el modelo base tiene capacidad de generacion de codigo; el adaptador podria integrarse en flujos de revision o autocompletado, siempre con evaluacion previa.
- Investigacion sobre tecnicas de adaptacion: permite comparar el comportamiento del modelo base con y sin el adaptador para medir el impacto del ajuste LoRA.
- Despliegue en entornos con memoria limitada: al ser un adaptador pequeno, puede cargarse sobre una instancia del modelo base ya servida, evitando duplicar los pesos completos en disco y en memoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: depende del modelo base. Mistral-Small-Instruct-2409 en precision bf16 requiere aproximadamente 48 GB de VRAM; en cuantizacion de 8 bits, unos 24 GB; en 4 bits, unos 12-14 GB. El adaptador LoRA anade un consumo marginal (menos de 1 GB).
- GPU recomendadas: A100 80 GB o H100 para bf16 sin cuantizar; A100 40 GB o L40S para 8 bits; RTX 4090 (24 GB) para cuantizacion de 8 bits o 4 bits.
- Cabe en GPU de consumo: si, en RTX 4090 o RTX 3090 con cuantizacion de 4 u 8 bits; en GPUs de 16 GB solo con cuantizacion agresiva y contexto reducido.
- Opciones de despliegue: transformers + peft (carga del adaptador), vLLM (soporte de adaptadores LoRA), TGI, llama.cpp/Ollama (requiere convertir el modelo base y fusionar o aplicar el adaptador).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Soku2.5-32B-LoRA | Adaptador sobre base de 24 mil millones | No disponible (base: 128 000) | No disponible | Hugging Face (0 descargas) |
| Mistral-Small-Instruct-2409 | 24 mil millones | 128 000 | Mistral Research License (uso comercial restringido) | Hugging Face, ampliamente desplegado |
| Qwen2.5-32B-Instruct | 32 mil millones | 128 000 | Apache 2.0 | Hugging Face, muy extendido |
| Llama 3.1 8B Instruct | 8 mil millones | 128 000 | Llama 3.1 Community License | Hugging Face, muy extendido |

La comparacion directa es dificil porque Soku2.5-32B-LoRA no es un modelo autonomo y carece de datos de rendimiento. Frente a alternativas completas con licencia clara y benchmarks publicos, presenta una desventaja evidente en trazabilidad y soporte.

## Limitaciones y advertencias

- La model card es la plantilla por defecto y no documenta entrenamiento, datos, hiperparametros ni evaluacion; no hay evidencia del comportamiento real del adaptador.
- Licencia no declarada: no puede asumirse permiso para uso comercial; es imprescindible contactar con el autor o verificar la licencia del modelo base (Mistral Research License, que restringe el uso comercial).
- Riesgo de alucinacion: inherente al modelo base; el adaptador no documenta mitigaciones.
- Sesgos conocidos: no documentados; se heredan los del modelo base.
- Limitaciones de contexto e idioma: no documentadas para el adaptador; el contexto efectivo depende de la configuracion del modelo base.
- Ausencia de descargas y likes: no hay senales de validacion por parte de la comunidad.
- El nombre "32B" no coincide con el tamano del modelo base (24 mil millones de parametros), lo que genera confusion sobre el alcance real del artefacto.
- Para produccion, se recomienda evaluar el adaptador frente al modelo base sin ajuste y establecer un conjunto de pruebas propio antes de adoptarlo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/nimobi-labs/Soku2.5-32B-LoRA
- Modelo base: https://huggingface.co/mistralai/Mistral-Small-Instruct-2409
- Paper de referencia sobre eficiencia energetica citado en la model card (Lacoste et al., 2019): https://arxiv.org/abs/1910.09700
- Calculadora de impacto medioambiental: https://mlco2.github.io/impact
- Documentacion de PEFT: https://huggingface.co/docs/peft
