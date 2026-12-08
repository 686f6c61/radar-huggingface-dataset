# th-nuernberg/gemma-3-12b-it-online-counselling

## Resumen

gemma-3-12b-it-online-counselling es un adaptador LoRA construido sobre google/gemma-3-12b-it, el modelo instructivo de 12.000 millones de parametros de la familia Gemma 3 de Google. Lo desarrolla la Technische Hochschule Nürnberg Georg Simon Ohm (TH Nürnberg) como artefacto de investigacion para el articulo *Advice Before Understanding: Where Counsellor-Side Language Models Depart from Professional Practice*, aceptado en el Special Track on AI for Social Impact de AAAI 2027. El adaptador ajusta el modelo base para generar el turno del consejero en conversaciones de orientacion psicologica por correo electronico, en aleman e ingles.

El problema que aborda es la divergencia entre las respuestas que producen los modelos de lenguaje y las que escriben profesionales de la orientacion. El articulo mide donde se separan ambos registros; este adaptador es una de las diez versiones ajustadas que se publican para permitir esa comparacion. La innovacion metodologica es el ajuste con preservacion de conversacion: los turnos del cliente permanecen visibles en el contexto, pero solo los turnos del consejero contribuyen a la funcion de perdida, de modo que el modelo aprende el lado del consejero y no el transcripto completo.

El adaptador tiene 548 MB (LoRA con r=64, alpha=128) y se entrena sobre el backbone cuantizado a 4 bits NF4 con QLoRA. No es un modelo clinico ni un producto: la licencia es research-only-no-clinical-use y el autor advierte explicitamente que no debe usarse con personas que buscan ayuda. Su interes ahora es metodologico: ofrece un punto de comparacion reproducible entre modelos preentrenados, instructivos y ajustados en el dominio de la salud mental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only multimodal (Gemma3ForConditionalGeneration) con adaptador LoRA |
| Parametros totales | 12.000 millones (modelo base); adaptador LoRA de 548 MB |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (entrenamiento con maximo de 2.048 tokens) |
| Tipos de cuantizacion | backbone entrenado en 4-bit NF4 con doble cuantizacion (QLoRA); el adaptador se distribuye en safetensors |
| Idiomas soportados | aleman (de), ingles (en) |
| Licencia | research-only-no-clinical-use, junto con los Gemma Terms of Use |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre google/gemma-3-12b-it, un transformer decoder-only de 12.000 millones de parametros con torre de vision SigLIP. Los modulos objetivo del LoRA son q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj y down_proj, con r=64, alpha=128 y dropout 0.05. Como los nombres se pasaron sin prefijo de modulo, PEFT los aplico tanto en el modelo de lenguaje como en la torre de vision; las matrices B de las proyecciones del encoder SigLIP quedaron a cero porque ningun imagen paso por el encoder durante el entrenamiento, de modo que la parte visual del adaptador no altera el encoder. El entrenamiento fue solo de texto.

El ajuste es supervisado con perdida unicamente en los turnos del consejero (conversation-preserving fine-tuning). Se uso QLoRA con backbone en 4-bit NF4 y doble cuantizacion, learning rate 3e-5 con schedule coseno y 3 % de warmup, 3 epocas, batch efectivo de 8 (1 por dispositivo x 8 pasos de acumulacion), longitud maxima de secuencia de 2.048 tokens, optimizador paged AdamW de 32 bits en bfloat16, gradient checkpointing, sin packing y semilla 42. No se ejecuto busqueda de hiperparametros. El prompt de entrenamiento es texto plano (linea de sistema, dos lineas vacias, lineas `User:` y `Counsellor:`, y un `Counsellor:` final), no la plantilla de chat del modelo base.

Los datos combinan cuatro corpus en los que cada respuesta del consejero fue escrita por un profesional: GEMCo (orientacion online por correo, aleman), HOPE (sesiones transcritas, ingles), AnnoMI (demostraciones transcritas de entrevista motivacional, ingles) y CounselChat (plataforma de preguntas y respuestas de orientacion online, ingles). Cada conversacion entra en su idioma original y traducida al otro, lo que da 17.806 filas bilingues de entrenamiento. La particion es 70/10/20 por identificador hasheado y las traducciones heredan la particion de su origen. El conjunto de referencia real-DE (correo real de orientacion en aleman) nunca se uso para entrenar y sirvio solo como test.

## Capacidades

- Generacion de texto conversacional en el registro de un consejero profesional de orientacion psicologica por correo.
- Ajuste especifico para el turno del consejero: dado un historial de mensajes de cliente, produce la siguiente respuesta del consejero.
- Bilinguismo aleman-ingles, con datos de entrenamiento en ambos idiomas y traducciones cruzadas.
- Manejo de conversaciones multi-turno gracias a la preservacion del contexto del cliente durante el entrenamiento.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidad de vision: el adaptador incluye pesos LoRA en la torre SigLIP pero con matrices B a cero, por lo que el encoder visual queda sin cambios; el adaptador esta pensado para entrada de texto.
- Modo thinking: no disponible.

## Casos de uso

- Investigacion sobre registro en orientacion psicologica: el adaptador sirve como condicion experimental para medir donde las respuestas generadas se separan de las de profesionales reales, comparando con el modelo base y con la version instructiva sin ajustar.
- Evaluacion de sesgos de registro en modelos de salud mental: al entrenar solo en turnos de consejero, permite aislar el estilo del consejero del contenido del cliente y estudiar diferencias de tono, directividad y formulacion de preguntas.
- Generacion de datos sinteticos de consejero para estudios controlados: util para crear respuestas de referencia en experimentos de evaluacion, siempre fuera de cualquier uso con personas reales.
- Analisis comparativo entre familias de modelos: forma parte de una linea de diez adaptadores (cinco familias x dos versiones) que permite comparar como distintos backbones se desvian de la practica profesional.
- Estudio de transferencia linguistica aleman-ingles: el entrenamiento bilingue con traducciones cruzadas permite analizar si el registro de consejero se transfiere entre idiomas.
- Reproducibilidad de resultados academicos: el adaptador y el codigo asociado permiten replicar los experimentos del articulo sin reentrenar desde cero.
- Docencia e investigacion en NLP clinico: material para cursos y trabajos sobre ajuste fino con preservacion de conversacion y sobre limites eticos de los modelos en salud mental.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 12.000 millones de parametros en bfloat16 requiere aproximadamente 24 GB; en 4 bits (NF4) baja a unos 7-8 GB, y en 8 bits a unos 13 GB. El adaptador anade 548 MB.
- GPU recomendadas: A100 (40 o 80 GB), H100, L40S o RTX 6000 Ada para inferencia en bfloat16 con holgura; RTX 4090 (24 GB) para bfloat16 justo o para cuantizacion 8 bits.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) en bfloat16 o 8 bits, y en GPUs de 12-16 GB con cuantizacion 4 bits.
- Opciones de despliegue: transformers con PEFT (el metodo documentado por el autor), vLLM con soporte de adaptadores LoRA, TGI y llama.cpp/Ollama si se fusiona el adaptador con el modelo base y se convierte a GGUF.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| gemma-3-12b-it-online-counselling | 12.000 M + LoRA 548 MB | no disponible | research-only-no-clinical-use | Hugging Face (adaptador PEFT) | Ajuste especifico de registro de consejero, solo texto |
| google/gemma-3-12b-it | 12.000 M | no disponible | Gemma Terms of Use | Hugging Face | Modelo base instructivo sin ajuste de dominio |
| Adaptadores de la misma linea (otras cuatro familias) | variable | no disponible | research-only-no-clinical-use | Hugging Face | Mismo recipe, distintos backbones, para comparacion experimental |

## Limitaciones y advertencias

- No es un modelo clinico ni debe usarse con personas que buscan ayuda; la licencia lo restringe explicitamente a investigacion y prohibe el uso clinico.
- Riesgo de alucinacion y de respuestas inapropiadas en contextos de salud mental: el autor lo describe como artefacto de investigacion para medir registro, no como sistema de soporte.
- Sesgos conocidos: los corpus de entrenamiento (GEMCo, HOPE, AnnoMI, CounselChat) tienen sesgos de dominio, idioma y poblacion; no se documentan analisis de sesgo en la informacion disponible.
- Limitaciones de contexto: la longitud de contexto del modelo base no se detalla en la informacion proporcionada; el entrenamiento uso un maximo de 2.048 tokens.
- Cobertura linguistica limitada a aleman e ingles.
- El adaptador incluye pesos LoRA en la torre de vision con matrices B a cero; no se debe esperar capacidad visual.
- La plantilla de chat del repositorio (chat_template.jinja) es la del modelo base y no se uso en entrenamiento; usar el formato de prompt de texto plano documentado.
- El acceso a google/gemma-3-12b-it exige aceptar su licencia en Hugging Face.
- Uso comercial restringido por la licencia research-only-no-clinical-use y por los Gemma Terms of Use.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/th-nuernberg/gemma-3-12b-it-online-counselling
- Modelo base: https://huggingface.co/google/gemma-3-12b-it
- Codigo del proyecto: https://github.com/th-nuernberg/advice-before-understanding
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
