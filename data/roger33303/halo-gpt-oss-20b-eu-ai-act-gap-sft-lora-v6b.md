# roger33303/halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v6b

## Resumen

`halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v6b` es un adaptador LoRA de ajuste supervisado (SFT) publicado por el usuario `roger33303` en Hugging Face. Por el nombre se infiere que parte de un modelo base de la familia gpt-oss de 20 000 millones de parametros (el gpt-oss-20b publicado por OpenAI como open weights), pero la model card no declara explicitamente el modelo base: el campo "base_model" aparece como `None`. El entrenamiento se realizo con TRL 1.14.2 sobre Transformers 5.24.1 y PyTorch 2.11.0.

El nombre sugiere que el objetivo del ajuste es cubrir carencias ("gap") relacionadas con el Reglamento Europeo de Inteligencia Artificial (EU AI Act) y el dominio "halo", pero no se aporta documentacion sobre el dataset, el numero de pasos, el rango del LoRA ni la evaluacion. El repositorio ocupa 26,5 GB, lo que resulta llamativo para un adaptador LoRA y apunta a que contiene pesos fusionados o una copia de los pesos del modelo base ademas del adaptador.

Se trata de un experimento comunitario con cero descargas y cero "me gusta" en el momento de la consulta, sin licencia declarada, sin idiomas declarados y sin benchmarks publicados. Su interes es principalmente como referencia de pipeline de SFT con TRL, no como modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de gpt-oss-20b, segun el nombre; no confirmado en la model card) |
| Parametros totales | 20 000 millones (inferido del nombre; no confirmado) |
| Parametros activos | no disponible (gpt-oss-20b es MoE segun su model card original, pero este repositorio no lo declara) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo contiene safetensors; no se publican variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible (la model card solo indica `licence: license`, sin identificador) |
| Formato de pesos | safetensors (adaptador LoRA / pesos fusionados), compatible con transformers |
| Tamano del repositorio | 26,5 GB |
| Libreria | transformers |
| Framework de entrenamiento | TRL 1.14.2 (SFT), Transformers 5.24.1, PyTorch 2.11.0+cu130, Datasets 5.0.1, Tokenizers 0.23.1 |
| Fecha de creacion | 2026-12-06 |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base. Por el identificador se asume que hereda la del gpt-oss-20b, un transformer con mezcla de expertos (MoE) y atencion con ventana deslizante, pero esta ficha no puede confirmarlo con la informacion disponible. El adaptador se ha entrenado mediante SFT con TRL, lo que implica ajuste supervisado sobre pares instruccion-respuesta, sin que se documenten tecnicas de RLHF, DPO u otras etapas de alineamiento posteriores.

No se especifican el numero de tokens de entrenamiento, la composicion del dataset, el rango y alpha del LoRA, la tasa de aprendizaje ni el numero de epocas. El nombre del repositorio menciona "eu-ai-act-gap", lo que sugiere un dataset orientado a cubrir lagunas de conocimiento sobre el Reglamento Europeo de IA, y "halo" como dominio tematico, pero no hay ninguna evidencia documental en la model card. Tampoco se han publicado curvas de perdida ni metricas de validacion, aunque el tag `tensorboard` indica que existen logs que no se han expuesto en la ficha.

## Capacidades

- Generacion de texto conversacional mediante pipeline de `transformers`, segun el ejemplo de la model card.
- Ajuste SFT sobre instrucciones, orientado en principio a mejorar el comportamiento en el dominio declarado en el nombre (EU AI Act).
- Soporte de tool calling y function calling: no disponible (depende del modelo base y no se documenta).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.
- Integracion con endpoints compatibles: el tag `endpoints_compatible` sugiere compatibilidad con Hugging Face Inference Endpoints, pero no se detalla.

## Casos de uso

- Evaluacion de pipelines de SFT con TRL: el repositorio sirve como ejemplo reproducible de un ajuste con TRL 1.14.2 y Transformers 5.24.1, util para validar versiones y configuraciones en un entorno de investigacion.
- Prototipado de asistentes especializados en normativa europea de IA: si el dataset de ajuste cubre el EU AI Act, el modelo podria usarse como borrador de respuestas sobre obligaciones, categorias de riesgo y plazos, siempre con revision humana.
- Experimentacion academica sobre adaptadores LoRA: permite estudiar como un ajuste ligero modifica el comportamiento de un modelo base de 20 000 millones de parametros en un dominio concreto.
- Generacion de texto en cuadernos de investigacion: el ejemplo de la model card (pipeline de text-generation con `device_map="auto"`) es directamente ejecutable en una GPU con suficiente VRAM.
- Base para comparaciones de tecnicas de alineamiento: al no incluir RLHF ni DPO, sirve como linea base de SFT puro frente a variantes posteriores.
- Despliegue en Hugging Face Inference Endpoints: el tag `endpoints_compatible` permite probar el modelo como servicio gestionado sin infraestructura propia, util para demos internas.
- Fine-tuning incremental: al ser un adaptador, puede combinarse con otros LoRA o fusionarse con el modelo base para experimentar con composicion de adaptadores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision; para un modelo de 20 000 millones de parametros en fp16 se necesitan aproximadamente 40 GB solo para pesos, mas memoria para KV cache y activaciones.
- En cuantizacion de 8 bits: en torno a 20-22 GB de VRAM.
- En cuantizacion de 4 bits: en torno a 11-13 GB de VRAM, lo que permitiria ejecucion en GPUs de consumo alto.
- GPU recomendadas: A100 80 GB o H100 para fp16 sin cuantizar; RTX 4090 (24 GB) o RTX 3090 (24 GB) para cuantizaciones de 8 o 4 bits.
- Cabe en GPU de consumo: probablemente si, en cuantizacion de 4 bits en RTX 4090 o RTX 3090, aunque no se ha verificado con este repositorio concreto.
- Opciones de despliegue: transformers con `device_map="auto"`, vLLM (si el formato de pesos es compatible), TGI y Hugging Face Inference Endpoints. llama.cpp y Ollama requeririan conversion a GGUF, no publicada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v6b | 20 000 M (inferido) | no disponible | no disponible | Hugging Face, 0 descargas | Adaptador SFT comunitario, sin benchmarks |
| gpt-oss-20b (OpenAI) | 20 000 M (MoE) | no disponible en esta ficha | open weights (segun publicacion original) | Hugging Face | Modelo base probable; ampliamente documentado |
| Llama 3.1 8B Instruct | 8 000 M | 128 000 tokens | Llama 3.1 Community License | Hugging Face, amplia adopcion | Menor tamano, contexto largo, ecosistema maduro |
| Mistral Small 3 24B | 24 000 M | 32 000 tokens | Apache 2.0 | Hugging Face | Tamano comparable, licencia permisiva |

La comparacion con gpt-oss-20b es la mas relevante, pero no se dispone de datos que permitan cuantificar la mejora o el deterioro introducido por el ajuste. Los datos de Llama 3.1 8B y Mistral Small 3 24B se incluyen como referencia de categoria y deben verificarse en sus fichas oficiales.

## Limitaciones y advertencias

- Model card practicamente vacia: no se declara modelo base, dataset, hiperparametros ni evaluacion, lo que impide reproducir el entrenamiento.
- Licencia sin identificar: el campo `licence: license` no especifica terminos, por lo que no se puede garantizar el uso comercial. Es imprescindible contactar con el autor antes de cualquier despliegue en produccion.
- Cero descargas y cero interacciones: no hay evidencia de uso ni validacion por parte de la comunidad.
- Riesgo de alucinacion: como cualquier modelo generativo ajustado con SFT, puede inventar articulos, plazos o definiciones del EU AI Act si el dataset de ajuste no era riguroso.
- Sesgos desconocidos: no se documenta la composicion del dataset ni procesos de filtrado, por lo que no se pueden evaluar sesgos de genero, idioma o geografia.
- Idiomas no declarados: no se garantiza un rendimiento aceptable en castellano ni en otras lenguas distintas del ingles.
- Contexto desconocido: si hereda el del gpt-oss-20b, sera adecuado para conversaciones medias, pero no se confirma.
- Repositorio de 26,5 GB: sugiere pesos fusionados o duplicados, lo que complica la descarga y el despliegue en entornos con almacenamiento limitado.
- Fecha de creacion futura (2026-12-06): inconsistente con el momento de la consulta, lo que puede indicar metadatos erroneos o manipulados.
- Sin garantias de soporte: al ser un experimento individual, no hay mantenimiento, issues resueltos ni actualizaciones previsibles.

## Enlaces

- Hugging Face: https://huggingface.co/roger33303/halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v6b
- Repositorio TRL: https://github.com/huggingface/trl
- Documentacion de TRL SFT: https://huggingface.co/docs/trl/sft_trainer
- Modelo base probable (gpt-oss-20b): no disponible en la informacion proporcionada
- Paper, blog o demo del autor: no disponible en la informacion proporcionada
