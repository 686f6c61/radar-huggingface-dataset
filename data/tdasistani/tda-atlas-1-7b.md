# TDAsistani/TDA-Atlas-1.7B

## Resumen

TDA Atlas 1.7B es un adaptador LoRA experimental para generación de texto en turco, desarrollado por el proyecto Türk Dünyası Asistanı (TDA) y publicado en Hugging Face bajo el identificador TDAsistani/TDA-Atlas-1.7B. No se trata de un modelo completo, sino de pesos de adaptador (0,1 GB) que deben cargarse sobre el modelo base unsloth/Qwen3-1.7B-unsloth-bnb-4bit, una versión pre-cuantizada en 4 bits del Qwen3-1.7B de Alibaba. El objetivo declarado es mejorar las capacidades en turco y las respuestas en tareas de conocimiento general y programación.

El ajuste se realizó mediante Supervised Fine-Tuning (SFT) con la técnica QLoRA, usando las librerías Unsloth, Transformers, TRL y PEFT, en una única época sobre una GPU NVIDIA Tesla T4 en Kaggle, con una longitud máxima de secuencia de 1024 tokens. El conjunto de datos proviene del repositorio tda-knowledge-base del propio proyecto, que incluye archivos como TDA-Code.jsonl, TDA-Dataset.json y TDA-Safety.json, además de datos SFT centrados en historia y política exterior.

Su relevancia es limitada y muy específica: se trata de un artefacto de un proyecto comunitario en fase temprana, sin benchmarks publicados, sin descargas ni interacciones en el momento de la ficha, y con una model card que ni siquiera fija la licencia del repositorio (aunque la etiqueta de Hugging Face indica apache-2.0). Resulta útil como ejemplo de flujo QLoRA ligero sobre Qwen3 y como base para experimentación en turco, no como modelo de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) con adaptador LoRA; el adaptador en sí es un conjunto de matrices de bajo rango |
| Parametros totales | No disponible para el adaptador (el modelo base Qwen3-1.7B tiene aproximadamente 1.700 millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1024 tokens durante el entrenamiento; la ventana nativa del modelo base no se especifica en la informacion disponible |
| Tipos de cuantizacion | El modelo base se distribuye en 4 bits (bnb-4bit); el adaptador se publica en safetensors sin cuantizar |
| Idiomas soportados | Turco (tr) |
| Licencia | apache-2.0 en la etiqueta del repositorio; la model card indica que la licencia "aún no se ha concretado" y remite a las condiciones del modelo base y de los datos |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); el modelo base en formato de Hugging Face con cuantización bitsandbytes |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3-1.7B, un transformer decoder-only de la familia Qwen3. El entrenamiento consistió en un SFT con QLoRA: el modelo base se mantiene congelado en 4 bits y solo se actualizan las matrices de bajo rango insertadas en las capas. Se usó Unsloth para acelerar el ajuste y reducir el consumo de memoria, junto con TRL y PEFT. La configuración declarada es de una época, longitud máxima de secuencia de 1024 tokens y una Tesla T4 (16 GB) en Kaggle, lo que sitúa el entrenamiento en un régimen de recursos muy modesto.

No se documenta el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo etapas de RLHF o DPO. Los datos provienen del repositorio tda-knowledge-base del proyecto, con categorías de código, conocimiento general, seguridad y contenidos de historia y política exterior. No se describen innovaciones técnicas como decodificación especulativa o atención lineal; el interés técnico se limita al pipeline QLoRA + Unsloth sobre un modelo de 1,7B.

## Capacidades

- Generación de texto y conversación multi-turno en turco mediante plantilla de chat (apply_chat_template).
- Respuesta a preguntas de conocimiento general, con especial énfasis declarado en historia y política exterior.
- Generación y asistencia en tareas de programación, a partir de los datos TDA-Code.jsonl.
- Contenido alineado con pautas de seguridad, según el conjunto TDA-Safety.json.
- Aplicaciones educativas y de aprendizaje en turco.
- Integración en el ecosistema TDA (web y repositorios del proyecto).
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito con etiquetas think.

## Casos de uso

- Asistente conversacional en turco para prototipos: el adaptador puede cargarse sobre Qwen3-1.7B y ofrecer respuestas multi-turno con la plantilla de chat, adecuado para demos y pruebas de concepto por su bajo coste de despliegue.
- Preguntas y respuestas sobre historia y política exterior turcas: el ajuste incluye datos específicos de estas áreas, por lo que puede emplearse en un chatbot divulgativo, siempre con verificación humana de los datos.
- Apoyo a la enseñanza del turco: generación de explicaciones, ejemplos y ejercicios en un entorno educativo, con revisión del profesorado por el riesgo de errores factuales.
- Asistencia básica de programación en turco: el modelo puede responder a peticiones de código sencillas, útil en entornos de formación y no en pipelines de producción críticos.
- Filtrado y moderación preliminar de contenido: el conjunto TDA-Safety permite experimentar con respuestas alineadas en un asistente comunitario, complementado con reglas externas.
- Base para investigación en ajuste eficiente: sirve como referencia reproducible de un flujo QLoRA con Unsloth sobre Qwen3-1.7B en una T4, útil para estudiar el efecto del SFT en modelos pequeños.
- Experimentación con modelos turcos de bajo coste: para equipos que quieran comparar adaptadores ligeros frente a modelos completos más grandes en tareas de generación en turco.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La propia model card indica que no existe una evaluación oficial ni publicada y que no se formulan afirmaciones de superioridad sin verificación.

## Requisitos de hardware

- VRAM estimada: el adaptador en sí ocupa unos 0,1 GB; el modelo base en 4 bits requiere aproximadamente 1,5-2,5 GB de VRAM para inferencia, más overhead de activaciones y del runtime.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM es suficiente; una Tesla T4 (16 GB) se usó para el entrenamiento y sirve también para inferencia.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, 4060, 4070 o superiores; también en GPUs integradas con suficiente memoria unificada, aunque con menor throughput.
- Opciones de despliegue: transformers + peft + accelerate (flujo documentado por el autor); el modelo base cuantizado puede servirse con vLLM o TGI si se fusiona el adaptador; llama.cpp y Ollama requerirían convertir y fusionar los pesos a GGUF.
- Latencia y throughput: no disponibles; al tratarse de un modelo de 1,7B en 4 bits, se espera una latencia baja en GPU de consumo, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| TDA Atlas 1.7B | Adaptador sobre Qwen3-1.7B | 1024 en entrenamiento | apache-2.0 (etiqueta) / no concretada en la model card | Hugging Face, 0 descargas | Experimental, sin benchmarks |
| Qwen3-1.7B | 1,7B | No disponible en la informacion proporcionada | Apache 2.0 (modelo base) | Hugging Face, ampliamente usado | Modelo base multilingüe, con benchmarks publicados por el autor original |
| Otros adaptadores QLoRA sobre Qwen3-1.7B | ~1,7B | Variable | Según autor | Hugging Face | Alternativas comunitarias con distinto dataset y calidad no verificada |

No se dispone de datos de rendimiento comparables para TDA Atlas 1.7B; la comparación se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- No hay benchmarks publicados; el rendimiento real en turco es desconocido y no puede asumirse superior al modelo base.
- Riesgo de alucinación y de información desactualizada, reconocido explícitamente por el autor.
- Errores en tareas de razonamiento complejo, según la propia model card.
- Sesgos heredados de los datos de entrenamiento y del modelo base Qwen3.
- Contexto de entrenamiento limitado a 1024 tokens; secuencias más largas pueden degradar la calidad.
- Idioma restringido al turco; no se garantiza un comportamiento correcto en otros idiomas.
- Licencia ambigua: la etiqueta indica apache-2.0, pero la model card afirma que la licencia no está concretada y remite a las condiciones del modelo base y de los datos; conviene verificar antes de un uso comercial.
- Proyecto en fase muy temprana (0 descargas, 0 likes en el momento de la ficha) y sin validación externa.
- No se documenta soporte de tool calling ni de agentes; no debe asumirse en producción.

## Enlaces

- Hugging Face: https://huggingface.co/TDAsistani/TDA-Atlas-1.7B
- Modelo base: https://huggingface.co/unsloth/Qwen3-1.7B-unsloth-bnb-4bit
- Web del proyecto TDA: https://tdaresmi.vercel.app
- GitHub del proyecto: https://github.com/tdaresmi
- Datos de entrenamiento: https://github.com/tdaresmi/tda-knowledge-base
