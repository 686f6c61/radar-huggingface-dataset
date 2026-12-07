# XXX616519/dsaa3051-a3-instruction-lora

## Resumen

dsaa3051-a3-instruction-lora es un adaptador LoRA de instrucciones construido sobre el modelo base meta-llama/Llama-2-7b-chat-hf. Lo publica el usuario XXX616519 como entrega del trabajo practico 3 de la asignatura DSAA 3051, y su proposito declarado es responder a instrucciones del usuario. No es un modelo preentrenado desde cero ni un modelo afinado de forma completa: es un conjunto de pesos de adaptador que se carga sobre Llama 2 7B Chat mediante la libreria PEFT.

El entrenamiento se realizo durante tres epocas sobre 131 pares del dataset LIMA que habian obtenido puntuacion 4 o 5, lo que da un volumen de datos muy reducido (unas 393 actualizaciones de ejemplo en total). El metodo citado en la model card es Instruction Backtranslation (arXiv:2308.06259), una tecnica de generacion de datos de instruccion sinteticos a partir de texto no etiquetado. La configuracion LoRA es rango 16, alpha 32 y dropout 0,05 aplicada a las proyecciones query y value.

Por su naturaleza, es un artefacto academico de alcance limitado: no hay resultados de benchmarks, no se declaran idiomas soportados, el repositorio ocupa 0,0 GB y registra cero descargas y cero likes en el momento de la consulta. Resulta relevante como ejemplo reproducible de ajuste fino parametrizado eficiente sobre Llama 2 y como material didactico, no como candidato para despliegue en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Llama 2 7B Chat |
| Parametros totales | No disponible para el adaptador; modelo base de 7 000 millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la model card; el modelo base Llama 2 admite 4096 tokens |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del despliegue del modelo base) |
| Idiomas soportados | No disponibles |
| Licencia | llama2 (Llama 2 Community License) |
| Formato de pesos | safetensors (adaptador PEFT); requiere el modelo base en safetensors |

## Arquitectura y entrenamiento

El adaptador se inyecta en las proyecciones query y value de cada capa de atencion del transformer Llama 2 7B Chat, con rango 16, alpha 32 y dropout 0,05. Esto implica que solo se entrenan las matrices de baja dimension A y B de esas proyecciones, mientras el resto de pesos del modelo base permanece congelado. La carga se realiza con PeftModel.from_pretrained sobre el modelo base y el tokenizador de Llama 2 7B Chat.

El conjunto de entrenamiento son 131 pares instruccion-respuesta de LIMA filtrados por calidad (puntuaciones 4 o 5) y tres epocas de ajuste supervisado. La model card cita Instruction Backtranslation como metodo, aunque no detalla si se generaron pares adicionales ni la composicion exacta del corpus. No se menciona RLHF, DPO ni ninguna fase de alineacion posterior; tampoco se documentan hiperparametros de optimizacion (tasa de aprendizaje, tamano de lote, precision) ni innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto y seguimiento de instrucciones en formato conversacional, heredado del modelo base Llama 2 7B Chat.
- Respuesta a instrucciones cortas y directas, objetivo declarado del ajuste.
- Razonamiento basico y generacion de codigo, en la medida en que lo aporte el modelo base; el adaptador no los refuerza de forma especifica.
- Soporte multilingue no documentado; la model card no declara idiomas.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta modo thinking, vision ni audio.
- No se documenta capacidad de contexto largo mas alla del limite del modelo base.

## Casos de uso

- Material didactico para practicas de ajuste fino: sirve para demostrar el flujo completo de PEFT sobre Llama 2, desde la carga del adaptador hasta la evaluacion cualitativa de respuestas.
- Prototipado rapido de asistentes de instrucciones: al ocupar muy poco espacio adicional sobre el modelo base, permite probar variantes de comportamiento conversacional sin reentrenar el modelo completo.
- Experimentos de investigacion sobre Instruction Backtranslation: el adaptador puede usarse como referencia reproducible al comparar tecnicas de generacion de datos de instruccion con el mismo modelo base.
- Evaluacion de tecnicas de filtrado de datos: el criterio de seleccion de pares LIMA con puntuacion 4 o 5 permite estudiar el efecto del filtrado por calidad en un presupuesto de datos muy bajo.
- Base para ajustes incrementales: al ser un adaptador LoRA pequeno, se puede combinar o continuar entrenando para experimentar con mezclas de datos sin tocar el modelo base.
- Demostraciones en entornos con recursos limitados: la carga del adaptador sobre Llama 2 7B cuantizado permite ejecutar ejemplos en una unica GPU consumer, util para talleres y clases.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: depende del modelo base Llama 2 7B. En FP16 requiere aproximadamente 14 GB solo para pesos, mas cache KV; en cuantizacion de 4 bits (GGUF Q4 o AWQ) baja a unos 4-5 GB.
- El adaptador LoRA en si ocupa muy pocos megabytes y no altera de forma significativa los requisitos del modelo base.
- GPU recomendadas: A100 40 GB o H100 para FP16 con lotes grandes; RTX 4090 (24 GB) para FP16 con una sola peticion; RTX 3090, 4080 o 4070 Ti para cuantizacion de 8 o 4 bits.
- Cabe en GPU consumer: si, en tarjetas con 8 GB o mas usando cuantizacion de 4 bits del modelo base.
- Opciones de despliegue: transformers con PEFT para cargar el adaptador; vLLM y TGI admiten adaptadores LoRA en algunos casos, aunque la compatibilidad con este adaptador concreto no esta documentada; llama.cpp y Ollama requieren fusionar el adaptador con el modelo base antes de convertirlo a GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dsaa3051-a3-instruction-lora | Adaptador LoRA sobre 7B | No disponible (base: 4096) | Adaptador PEFT | llama2 | Hugging Face, 0 descargas |
| meta-llama/Llama-2-7b-chat-hf | 7B | 4096 | Modelo completo | llama2 | Hugging Face, ampliamente usado |
| Adaptadores LoRA de instrucciones sobre Llama 2 (genericos) | Adaptador sobre 7B | Depende del base | Adaptador PEFT | Variable | Hugging Face |
| Mistral-7B-Instruct | 7B | 8192 | Modelo completo | Apache 2.0 | Hugging Face |

La comparacion con Llama 2 7B Chat es directa porque el adaptador se aplica sobre el. Frente a Mistral-7B-Instruct, la diferencia principal es la licencia (llama2 frente a Apache 2.0) y el contexto (4096 frente a 8192), aunque no hay datos de rendimiento para este adaptador que permitan comparar calidad. No se dispone de resultados de benchmarks para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- Entrenado con solo 131 pares de instrucciones, un volumen insuficiente para generalizar de forma fiable; el riesgo de sobreajuste y de respuestas pobres fuera del dominio de entrenamiento es alto.
- No se han publicado evaluaciones de sesgo, toxicidad ni alucinacion; se heredan los sesgos del modelo base Llama 2 7B Chat.
- Riesgo elevado de alucinacion, especialmente en tareas de conocimiento factual y en instrucciones alejadas de los ejemplos de LIMA.
- Idiomas soportados no documentados; no hay garantia de calidad fuera del ingles.
- Licencia llama2: el uso comercial esta sujeto a los terminos de la Llama 2 Community License, incluidos los umbrales de usuarios mensuales y las restricciones de uso aceptable.
- El repositorio no incluye pipeline declarado ni documentacion de evaluacion; el tamano de 0,0 GB sugiere que los pesos pueden no estar completamente subidos o que el adaptador es minimo.
- No apto para produccion sin una evaluacion propia y sin un ajuste adicional con datos representativos del dominio objetivo.
- La carga requiere el modelo base meta-llama/Llama-2-7b-chat-hf y aceptar su licencia en Hugging Face.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/XXX616519/dsaa3051-a3-instruction-lora
- Modelo base: https://huggingface.co/meta-llama/Llama-2-7b-chat-hf
- Licencia Llama 2: https://huggingface.co/meta-llama/Llama-2-7b-chat-hf/blob/main/LICENSE.txt
- Paper de Instruction Backtranslation: https://arxiv.org/abs/2308.06259
