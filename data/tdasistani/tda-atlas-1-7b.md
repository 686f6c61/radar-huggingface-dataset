# TDAsistani/TDA-Atlas-1.7B

## Resumen

TDA Atlas 1.7B es un adaptador LoRA de tipo QLoRA entrenado sobre el modelo base Qwen3-1.7B (en su variante cuantizada a 4 bits de Unsloth), desarrollado por el proyecto Türk Dünyası Asistanı (TDA). Su objetivo es reforzar las capacidades en turco del modelo base y ajustar sus respuestas a tareas de conocimiento, codigo y seguridad dentro del ecosistema TDA. No es un modelo completo, sino un conjunto de pesos de adaptador que debe cargarse junto al modelo base mediante la libreria PEFT.

El adaptador se entreno con Supervised Fine-Tuning (SFT) sobre un dataset propio del proyecto (TDA-Code, TDA-Dataset, TDA-Safety y datos de historia y politica exterior), en una sola epoca, con longitud maxima de secuencia de 1024 tokens, sobre una GPU NVIDIA Tesla T4 en Kaggle. El repositorio ocupa 0,1 GB y esta etiquetado con licencia Apache 2.0 en los metadatos, aunque la propia model card indica que la licencia no esta cerrada y remite a revisar las condiciones del modelo base y de los datasets.

Es relevante como ejemplo de ajuste ligero y de bajo coste para lenguas de bajos recursos como el turco, y como pieza de un ecosistema abierto (TDA) que publica tanto el adaptador como las fuentes de datos de entrenamiento. Su alcance es experimental: no hay benchmarks publicados y el autor no reclama superioridad frente a alternativas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-1.7B) con adaptador LoRA |
| Parametros totales | 1,7B en el modelo base; el adaptador LoRA es un subconjunto no especificado |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1024 tokens durante el entrenamiento; la ventana nativa del modelo base no se indica en la informacion disponible |
| Tipos de cuantizacion | 4-bit (QLoRA) en el modelo base de partida; el adaptador se distribuye en safetensors |
| Idiomas soportados | Turco (tr) |
| Licencia | Apache 2.0 en metadatos; la model card indica que la licencia no esta cerrada |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere cargar el modelo base `unsloth/Qwen3-1.7B-unsloth-bnb-4bit` |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA sobre Qwen3-1.7B, un transformer decoder-only de 1,7B de parametros. El entrenamiento se realizo con QLoRA (cuantizacion 4-bit del base) y SFT supervisado, usando las librerias Unsloth, Transformers, TRL y PEFT. Se ejecuto una unica epoca con longitud maxima de secuencia de 1024 tokens sobre una NVIDIA Tesla T4 en Kaggle, lo que indica un presupuesto de computo muy reducido.

Los datos de entrenamiento provienen del repositorio `tda-knowledge-base` del proyecto TDA e incluyen, segun la model card, ficheros TDA-Code.jsonl, TDA-Dataset.json, TDA-Safety.json y datos SFT centrados en historia y politica exterior. No se especifica el numero total de tokens, la composicion exacta del dataset ni si hubo etapas de RLHF o DPO. Tampoco se documentan innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, modos de razonamiento, etc.) mas alla del propio ajuste LoRA.

## Capacidades

- Generacion de texto conversacional en turco, con formato de chat aplicado mediante `apply_chat_template`.
- Respuesta a preguntas de conocimiento general y de dominio TDA (historia, politica exterior) segun los datos de entrenamiento.
- Generacion y asistencia en codigo, a partir del conjunto TDA-Code.
- Comportamiento orientado a seguridad, a partir de TDA-Safety.
- Uso experimental en aplicaciones educativas y de aprendizaje en turco.
- Integracion en el ecosistema TDA (asistente Türk Dünyası Asistanı).
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision, audio ni modo de razonamiento explicito.
- Capacidad multilingue: solo turco declarado; el comportamiento en otros idiomas no esta documentado.

## Casos de uso

- Chat conversacional en turco: el adaptador puede cargarse sobre Qwen3-1.7B y usarse con plantilla de chat para mantener conversaciones multi-turno en turco, aprovechando que el ajuste se hizo con datos SFT de ese idioma.
- Asistente de conocimiento del proyecto TDA: para responder preguntas sobre historia y politica exterior vinculadas a los datos de `tda-knowledge-base`, con la advertencia de que las respuestas deben verificarse.
- Generacion asistida de codigo en turco: para prompts de programacion en turco, apoyandose en el conjunto TDA-Code, en entornos de desarrollo con recursos limitados.
- Filtrado y moderacion basica: el conjunto TDA-Safety permite usar el modelo como primera capa de clasificacion o respuesta segura en aplicaciones turcohablantes, siempre con revision humana.
- Prototipado educativo: para construir tutores o asistentes de aprendizaje en turco en entornos de investigacion con una sola GPU consumer.
- Experimentacion academica en ajuste de bajo coste: como referencia reproducible de QLoRA con Unsloth sobre un modelo de 1,7B, util para estudiar tecnicas de fine-tuning en lenguas de bajos recursos.
- Integracion en pipelines de investigacion: como componente de un sistema mayor del ecosistema TDA, con el modelo base y el adaptador gestionados por PEFT.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La propia model card indica que no existe una evaluacion oficial publicada y que no se formulan afirmaciones de rendimiento o superioridad.

## Requisitos de hardware

- VRAM estimada: el adaptador en si ocupa 0,1 GB; el modelo base Qwen3-1.7B en 4 bits requiere aproximadamente 1,5-2 GB de VRAM, y en fp16 alrededor de 3,5-4 GB. La model card no ofrece cifras oficiales.
- GPU recomendadas: el entrenamiento se realizo en una NVIDIA Tesla T4; para inferencia cabe en GPUs consumer como RTX 3060, RTX 4060, RTX 4090 o superiores.
- Cabe en GPU consumer: si, con cuantizacion 4-bit o 8-bit del modelo base.
- Opciones de despliegue: el ejemplo oficial usa `transformers` + `peft` + `accelerate`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI; al ser un adaptador LoRA, requeriria fusionarlo con el base o usar un servidor compatible con PEFT.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| TDA Atlas 1.7B | 1,7B (base) + LoRA | 1024 en entrenamiento | Apache 2.0 en metadatos; no cerrada segun model card | Hugging Face (adaptador) | Ajuste turco experimental, sin benchmarks |
| Qwen3-1.7B | 1,7B | No disponible en la informacion | No disponible en la informacion | Hugging Face (base) | Modelo base del que deriva; capacidades multilingues generales |
| Alternativas turcas de ~1-2B | No disponible | No disponible | No disponible | No disponible | No se dispone de datos comparables en la informacion proporcionada |

No se dispone de resultados de benchmarks que permitan comparar el rendimiento de TDA Atlas 1.7B con alternativas de la misma categoria.

## Limitaciones y advertencias

- Riesgo de alucinacion: la model card advierte de que el modelo puede generar informacion incorrecta o incompleta.
- Conocimiento temporal: puede no estar al dia en acontecimientos recientes.
- Razonamiento: comete errores en tareas de razonamiento complejo.
- Sesgos: puede reflejar los sesgos presentes en los datos de entrenamiento.
- Contexto limitado: el entrenamiento se hizo con 1024 tokens de longitud maxima; no se garantiza un buen comportamiento mas alla de esa ventana.
- Idioma: solo se declara turco; el rendimiento en otros idiomas no esta evaluado.
- Licencia: los metadatos indican Apache 2.0, pero la model card senala que la licencia no esta cerrada y que deben revisarse las condiciones del modelo base y de los datasets; para uso comercial es necesario verificar ambos.
- Entrenamiento muy limitado: una epoca, 1024 tokens de secuencia y una T4, lo que sugiere un ajuste ligero y posiblemente insuficiente para tareas exigentes.
- Sin benchmarks: no hay evidencia publicada de calidad; no debe usarse en decisiones importantes sin verificacion humana.
- Dependencia del modelo base: requiere cargar `unsloth/Qwen3-1.7B-unsloth-bnb-4bit` y un entorno compatible con PEFT.

## Enlaces

- Hugging Face: https://huggingface.co/TDAsistani/TDA-Atlas-1.7B
- Modelo base: https://huggingface.co/unsloth/Qwen3-1.7B-unsloth-bnb-4bit
- Web del proyecto TDA: https://tdasistan.com.tr
- GitHub del proyecto: https://github.com/tdaresmi
- Repositorio de datos de entrenamiento: https://github.com/tdaresmi/tda-knowledge-base
