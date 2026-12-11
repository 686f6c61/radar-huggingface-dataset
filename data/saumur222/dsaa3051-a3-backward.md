# Saumur222/dsaa3051-a3-backward

## Resumen

DSAA3051-a3-backward es un adaptador LoRA de caracter educativo entrenado sobre Llama 2 7B Chat. Lo desarrolla el usuario Saumur222 en el marco de la asignatura DSAA 3051 (asignación 3) y su proposito es invertir la tarea habitual de instruccion: dado un turno de respuesta del asistente, generar la instruccion de usuario que lo habria provocado. Se trata de un ejercicio de "instruction backtranslation", una tecnica empleada en la literatura para aumentar datos de instruccion de forma sintetica.

El adaptador no contiene pesos completos, sino unicamente los pesos diferenciales de LoRA sobre la base meta-llama/Llama-2-7b-chat-hf, obtenida a traves del espejo de ModelScope modelscope/Llama-2-7b-chat-ms. Con rango 16, alpha 32 y dropout 0.05 sobre las proyecciones de atencion q/k/v/o, el entrenamiento consumio 9846 filas de pares Guanaco invertidos y completo 615 pasos de optimizador con una perdida final reportada de 1.412825.

Su relevancia es limitada fuera del contexto docente: no se reclama ninguna mejora cuantitativa sobre la base y el propio autor lo describe como un experimento educativo no validado para produccion. Aun asi, resulta un ejemplo ilustrativo de como construir un adaptador LoRA ligero para una tarea de generacion de texto acotada con recursos modestos (una unica NVIDIA A40).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 2 7B Chat) con adaptador LoRA |
| Parametros totales | No disponible (adaptador LoRA sobre base de 7B; no se publica el numero de parametros del adaptador) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 768 tokens de secuencia maxima en entrenamiento; contexto de inferencia no especificado (limitado por la base, 4096 en Llama 2) |
| Tipos de cuantizacion | No disponible (entrenamiento en BF16 no cuantizado; el adaptador puede combinarse con la base cuantizada, pero no se documenta) |
| Idiomas soportados | No disponible (heredados de Llama 2 Chat, predominantemente ingles) |
| Licencia | llama2 (Llama 2 Community License) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Llama 2 7B Chat, un transformer decoder-only con atencion causal estandar. La configuracion LoRA es clasica: rank 16, alpha 32, dropout 0.05, aplicada exclusivamente a las proyecciones de atencion q/k/v/o. El entrenamiento se ejecuto en BF16 sobre una NVIDIA A40, con learning rate 1e-4, longitud maxima de secuencia 768 y 615 pasos de optimizador completados sobre 9846 filas. El job de HPC registrado es el 14441570.

Los datos provienen de timdettmers/openassistant-guanaco, del que se toman los pares de primer turno y se invierten (respuesta del asistente como entrada, instruccion de usuario como objetivo). Adicionalmente, la fuente forward es GAIR/lima, con instrucciones generadas por el propio adaptador backward, lo que configura un pequeno ciclo de aumento de datos. No se documenta RLHF, DPO ni ninguna innovacion arquitectonica; se trata de un fine-tuning supervisado convencional con LoRA.

## Capacidades

- Generacion de texto condicionada a una respuesta del asistente para producir la instruccion de usuario correspondiente (backtranslation).
- Generacion de instrucciones en ingles, dado el origen de los datos (Guanaco y LIMA).
- Capacidad de instruccion heredada de Llama 2 7B Chat, aunque el adaptador esta especializado en la tarea inversa.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta modo thinking, vision ni audio.
- Multilingue: no disponible; previsiblemente limitado al ingles de los datos de entrenamiento.

## Casos de uso

- Aumento de datos de instruccion: dado un corpus de respuestas de alta calidad, el adaptador genera instrucciones plausibles para construir pares sinteticos de entrenamiento, tal como se hizo con LIMA en el propio trabajo.
- Investigacion educativa sobre instruction backtranslation: permite reproducir el experimento en un curso o taller con una sola GPU y coste reducido.
- Auditoria de datasets: dada una respuesta, inferir que pregunta la origino ayuda a detectar pares mal alineados o inconsistentes en un corpus de instrucciones.
- Generacion de preguntas para evaluacion: a partir de respuestas de referencia, producir preguntas de examen o de benchmark de forma automatica.
- Prototipado de pipelines de destilacion de datos: el adaptador sirve como componente ligero en un flujo mayor de generacion y filtrado de instrucciones.
- Estudio de adaptadores PEFT: ejemplo reproducible de como un LoRA de rango 16 sobre proyecciones de atencion modifica el comportamiento de un modelo base en una tarea acotada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor declara explicitamente que no reclama ninguna mejora cuantitativa sobre el modelo base y que dos de las 150 entradas de evaluacion por juez quedaron truncadas por contexto.

## Requisitos de hardware

- VRAM estimada: al ser un adaptador sobre Llama 2 7B, la inferencia requiere cargar la base completa. En BF16 se estiman aproximadamente 14-16 GB de VRAM; en cuantizacion de 8 bits, en torno a 8-9 GB; en 4 bits, alrededor de 5-6 GB (estimaciones estandar para un modelo de 7B, no publicadas por el autor).
- GPU recomendadas: NVIDIA A40 (usada en entrenamiento), A100, H100 para despliegue sin cuantizar; RTX 4090, RTX 3090 o RTX 4080 para cuantizacion 8/4 bits.
- Cabe en GPU de consumo: si, con cuantizacion de 4 u 8 bits en tarjetas con 8 GB o mas (RTX 3060 Ti, RTX 4060 Ti 16 GB, RTX 3090, RTX 4090).
- Opciones de despliegue: transformers + peft (flujo documentado por el autor), vLLM o TGI con soporte de adaptadores LoRA, llama.cpp/Ollama si se fusiona el adaptador con la base y se convierte a GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Saumur222/dsaa3051-a3-backward | LoRA sobre 7B | 768 (entrenamiento) | Backtranslation de instrucciones | Llama 2 | Hugging Face (adaptador) |
| meta-llama/Llama-2-7b-chat-hf | 7B | 4096 | Chat general | Llama 2 | Hugging Face |
| Adaptadores LoRA de instruction backtranslation publicos | No disponible | No disponible | Backtranslation | Variable | No disponible |

No se dispone de informacion sobre benchmarks comparativos con alternativas; la comparativa se limita a la base y a la categoria de tarea.

## Limitaciones y advertencias

- Es un experimento educativo, no un asistente validado para produccion.
- El texto generado puede contener afirmaciones incorrectas, rechazos, repeticiones y truncamientos.
- No se reclama mejora cuantitativa sobre el modelo base.
- Dos de las 150 entradas de evaluacion por juez se truncaron por contexto, segun el propio autor.
- La evaluacion usa la Tabla 19 mas ejemplos few-shot y una eleccion de digito restringida, lo que limita la generalidad de los resultados.
- El uso de la base queda sujeto a la Llama 2 Community License y su politica de uso aceptable.
- Los datos de LIMA siguen CC BY-NC-SA salvo que sus fuentes originales impongan condiciones mas estrictas; conviene consultar el dataset de origen.
- No se documentan sesgos especificos, pero al heredar Llama 2 Chat arrastra los sesgos conocidos de esa base.
- El adaptador requiere una copia autorizada de la base; no es autonomo.
- Idiomas soportados no documentados; previsiblemente limitado al ingles.

## Enlaces

- Hugging Face: https://huggingface.co/Saumur222/dsaa3051-a3-backward
- Modelo base (Hugging Face): https://huggingface.co/meta-llama/Llama-2-7b-chat-hf
- Espejo de la base en ModelScope: https://modelscope.cn/models/modelscope/Llama-2-7b-chat-ms
- Dataset backward (Guanaco): https://huggingface.co/datasets/timdettmers/openassistant-guanaco
- Dataset forward (LIMA): https://huggingface.co/datasets/GAIR/lima
