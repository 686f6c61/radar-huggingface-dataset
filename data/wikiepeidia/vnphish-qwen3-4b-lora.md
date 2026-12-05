# wikiepeidia/vnphish-qwen3-4b-lora

## Resumen

vnphish-qwen3-4b-lora es un adaptador QLoRA publicado por el usuario wikiepeidia sobre el modelo base Qwen/Qwen3-4B-Instruct-2507. Su funcion es clasificar mensajes en vietnamita relacionados con fraude financiero y phishing: recibe el texto de un mensaje y devuelve una respuesta en JSON con una etiqueta de clase, un nivel de riesgo, las frases sospechosas citadas literalmente del mensaje y una breve explicacion en vietnamita. Las etiquetas contempladas son `bank_impersonation`, `zalo_social_engineering`, `task_scam` y `benign`.

El adaptador se desarrollo como parte del trabajo de fin de grado "Design and Development of a Localized LLM for Vietnamese Financial Phishing Detection" (USTH, 2026). Se entrena con QLoRA en 4 bits NF4, rango 16 y alpha 32, aplicado a todas las proyecciones de atencion y MLP del modelo base, durante 3 epocas sobre 1.658 mensajes. El checkpoint conservado es el del paso 200, seleccionado por su rendimiento en validacion.

La relevancia del modelo es acotada y experimental: se trata de un adaptador de 0,1 GB con 5 descargas y sin likes en el momento de la consulta, pensado como prueba de concepto de un clasificador localizado para vietnamita. El propio autor advierte que no debe tratarse como un filtro de produccion, ya que los datos de entrenamiento fueron generados por modelos de lenguaje y no recogidos de trafico real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (QLoRA) sobre transformer decoder-only Qwen3-4B-Instruct-2507 |
| Parametros totales | No disponible (adaptador LoRA de rango 16 sobre un modelo base de 4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Qwen3-4B-Instruct-2507) |
| Tipos de cuantizacion | Entrenamiento en 4 bits NF4; existe version GGUF cuantizada en el repo wikiepeidia/vnphish-qwen3-4b-gguf |
| Idiomas soportados | Vietnamita (vi) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT); GGUF disponible en repo separado |

## Arquitectura y entrenamiento

El adaptador se monta sobre Qwen3-4B-Instruct-2507, un transformer decoder-only de 4.000 millones de parametros. La adaptacion se realiza mediante QLoRA: el modelo base se cuantiza a 4 bits NF4 y se entrenan adaptadores de bajo rango con rango 16 y alpha 32 sobre todas las proyecciones de atencion y MLP (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`). El entrenamiento cubre 3 epocas sobre un conjunto de 1.658 mensajes y se conserva el checkpoint del paso 200 por su mejor resultado en validacion.

El dataset de entrenamiento, publicado en wikiepeidia/vnphish-dataset, esta compuesto por mensajes generados por modelos de lenguaje a partir de avisos publicos de estafas, no por mensajes recogidos de trafico real. No se detalla en la informacion disponible la composicion exacta del dataset, el numero de tokens de entrenamiento ni si se aplicaron tecnicas de RLHF o DPO. La tarea se formula como generacion de texto estructurado en JSON, no como clasificacion con cabeza dedicada.

## Capacidades

- Clasificacion de mensajes en vietnamita en cuatro categorias: suplantacion bancaria, ingenieria social en Zalo, estafas de tareas y mensajes benignos.
- Salida estructurada en JSON con etiqueta de clase, nivel de riesgo, frases sospechosas citadas del mensaje y explicacion breve en vietnamita.
- Extraccion de fragmentos textuales sospechosos como parte de la respuesta.
- Generacion de explicaciones en vietnamita orientadas al usuario final.
- Capacidad de generacion de texto y conversacion heredada del modelo base Qwen3-4B-Instruct-2507.
- Soporte de tool calling y function calling: no documentado en la informacion proporcionada para este adaptador.
- Capacidades de agente y razonamiento multi-paso: no documentadas para este adaptador.
- Capacidades multilingues: limitadas al vietnamita segun la model card.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Clasificacion de mensajes recibidos en canales de mensajeria: el adaptador recibe el texto y devuelve una etiqueta y un nivel de riesgo, lo que permite etiquetar mensajes de forma automatica en un flujo de moderacion.
- Explicacion al usuario de por que un mensaje es sospechoso: la salida incluye las frases citadas literalmente y una explicacion en vietnamita, util para interfaces de advertencia que necesitan justificar la alerta.
- Investigacion academica sobre deteccion de phishing en vietnamita: sirve como punto de partida reproducible para experimentos con QLoRA sobre Qwen3-4B en tareas de clasificacion localizada.
- Prototipado de asistentes de seguridad para banca digital: el modelo puede integrarse en un entorno de pruebas para evaluar la viabilidad de un clasificador local antes de invertir en datos reales.
- Filtrado previo en herramientas de analisis de capturas de pantalla o mensajes reenviados: combinado con OCR, permitiria clasificar texto extraido de imagenes de conversaciones.
- Educacion y concienciacion: generar ejemplos etiquetados y explicados para materiales de formacion sobre fraudes financieros en vietnamita.
- Evaluacion comparativa de adaptadores LoRA: como referencia de bajo coste (0,1 GB) para comparar estrategias de ajuste fino en tareas de clasificacion con salida estructurada.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre un conjunto de test reservado de 220 mensajes, en una unica ejecucion:

| Metrica | Valor |
|---|---|
| Accuracy | 0,9818 |
| Macro F1 | 0,9805 |
| Weighted F1 | 0,9818 |
| Respuestas ilegibles | 0 |
| Mensajes de riesgo clasificados como seguros | 1 |

No se han publicado resultados comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al tratarse de un adaptador sobre un modelo base de 4B, la VRAM depende de la cuantizacion del modelo base. En 4 bits, el modelo base ronda los 2-3 GB, mas el adaptador y el contexto.
- GPU recomendadas: no disponible en la informacion proporcionada. Cualquier GPU capaz de ejecutar Qwen3-4B-Instruct-2507 en la cuantizacion elegida es suficiente.
- Cabe en GPU de consumo: si, siempre que el modelo base quepa en la VRAM disponible; el adaptador en si ocupa 0,1 GB.
- Opciones de despliegue: transformers con PEFT (segun el ejemplo de la model card) y llama.cpp u Ollama mediante el archivo GGUF del repo wikiepeidia/vnphish-qwen3-4b-gguf. Otras opciones como vLLM o TGI no estan documentadas para este adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables de deteccion de phishing en vietnamita con los que establecer una comparacion fiable de parametros, contexto, rendimiento y licencia.

## Limitaciones y advertencias

- Los datos de entrenamiento fueron generados por modelos de lenguaje a partir de avisos publicos de estafas, no recogidos de trafico real; el rendimiento en mensajes reales puede diferir del reportado.
- Solo se evaluo la etiqueta de clase; las explicaciones escritas no fueron evaluadas de forma rigurosa segun el propio autor.
- Los resultados provienen de una unica ejecucion sobre un unico conjunto de test de 220 mensajes; no deben interpretarse como garantia de generalizacion.
- El autor advierte explicitamente que no debe tratarse como un filtro de produccion.
- Se produjo un caso de mensaje de riesgo clasificado como seguro en el test; en un despliegue real este tipo de error tiene consecuencias graves.
- El modelo esta limitado al vietnamita; no se documenta soporte para otros idiomas.
- Riesgo de alucinacion en las explicaciones generadas y en las frases citadas, no evaluado.
- Sesgos conocidos: no documentados en la informacion proporcionada.
- Licencia Apache 2.0, que permite uso comercial, pero las limitaciones anteriores desaconsejan su uso en produccion sin validacion adicional con datos reales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wikiepeidia/vnphish-qwen3-4b-lora
- Dataset: https://huggingface.co/datasets/wikiepeidia/vnphish-dataset
- Version GGUF: https://huggingface.co/wikiepeidia/vnphish-qwen3-4b-gguf
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
