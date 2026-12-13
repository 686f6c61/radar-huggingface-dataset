# w0ne23/kanana-2-3b-alkong-yakkong-lora-r32

## Resumen

kanana-2-3b-alkong-yakkong-lora-r32 es un adaptador LoRA (entrenado con QLoRA) sobre el modelo instructivo coreano kakaocorp/kanana-2-3b-instruct, desarrollado por el equipo del proyecto Alkong-Yakkong (cuenta de Hugging Face w0ne23). Su proposito es responder en coreano a preguntas sobre seguridad de medicamentos, concretamente sobre las reglas de contraindicacion del servicio DUR (Drug Utilization Review) de Corea del Sur: interacciones, contraindicaciones en embarazo y contraindicaciones por franja de edad.

El adaptador recibe como entrada una pregunta de medicacion junto con el texto literal de la regla DUR correspondiente y genera una respuesta que explica si existe contraindicacion, el motivo y las condiciones de aplicacion, citando la evidencia proporcionada. Una caracteristica central del entrenamiento es que el modelo aprenda a abstenerse y pedir informacion adicional cuando la evidencia o los datos son insuficientes, en lugar de improvisar una respuesta.

Es relevante porque demuestra un caso de uso acotado y verificable de ajuste fino con LoRA sobre un modelo pequeno (3B) y con recursos muy modestos: el entrenamiento completo se realizo en una sola RTX 4090 en unos 14 minutos, con un pico de 4,9 GB de VRAM, y solo se entrenaron 54 millones de parametros (1,7 % del total). El adaptador pesa unos 0,2 GB y se distribuye bajo la Kanana Open License.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only kakaocorp/kanana-2-3b-instruct |
| Parametros totales | 3B en el modelo base; 54 millones entrenables en el adaptador (1,7 %) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (longitud maxima de entrenamiento: 1024 tokens) |
| Tipos de cuantizacion | QLoRA 4 bits NF4 para el modelo base; adaptador en safetensors (precision original) |
| Idiomas soportados | coreano (ko) |
| Licencia | kanana-open-license (Kanana Open License Agreement) |
| Formato de pesos | safetensors (adapter_model.safetensors, adapter_config.json) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre kanana-2-3b-instruct, un transformer decoder-only de 3B parametros de Kakao. El ajuste se realizo con QLoRA: el modelo base se carga en 4 bits NF4 con dtype de computo bfloat16 y se entrenan adaptadores de rango r = 32, alpha = 64 y dropout 0,05 sobre los modulos q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj y down_proj.

Los datos proceden de las reglas de contraindicacion de datos publicos DUR, convertidas en pares pregunta-respuesta: 800 ejemplos de entrenamiento, 100 de validacion y 100 de test. Se cubren tres tipos de contraindicacion: combinacion de farmacos, embarazo y franja de edad especifica. Los hiperparametros fueron learning rate 1e-4 con scheduler cosine, warmup del 5 %, batch efectivo 8 (batch 1 x acumulacion 8), longitud maxima 1024, seed 42 y hasta 10 epocas con early stopping por validation loss (patience 2); el entrenamiento se detuvo en la epoca 3 y se conservo el checkpoint de la epoca 1. El equipo comparo Kanana-2-3B y Qwen3.5-2B con rangos r8, r16 y r32, y selecciono esta combinacion por resultados de validacion.

Una innovacion destacable es el diseno explicito del comportamiento de absteccion: el modelo fue entrenado para retener el juicio y preguntar que informacion falta cuando la evidencia no basta, lo que en el conjunto de test eleva el exito de absteccion de 20/29 en el modelo base a 28/29 en el adaptador.

## Capacidades

- Generacion de texto en coreano orientada a explicaciones de seguridad de medicamentos.
- Razonamiento sobre evidencia textual: contrasta la pregunta del usuario con el texto de la regla DUR proporcionado y explica contraindicacion, motivo y condiciones de aplicacion.
- Cobertura de tres tipos de reglas DUR: contraindicacion por combinacion, contraindicacion en embarazo y contraindicacion por edad.
- Absteccion calibrada: cuando falta evidencia o informacion clave, retiene el juicio y solicita los datos necesarios.
- Formato conversacional con plantilla de chat (chat_template.jinja) y system prompt configurable.
- No incluye recuperacion de evidencia: el texto DUR debe aportarse externamente en la entrada.
- No dispone de tool calling, function calling, capacidades de agente, vision ni audio segun la informacion disponible.
- Capacidad multilingue limitada al coreano.

## Casos de uso

- Verificacion de contraindicaciones en un sistema de apoyo a la prescripcion: se consulta la regla DUR aplicable en una base de datos externa y se pasa su texto literal junto con la pregunta del profesional; el adaptador devuelve una explicacion en coreano con motivo y condiciones, adecuada para mostrarse como justificacion al farmaceutico.
- Atencion al paciente en farmacia: ante una pregunta del tipo "estoy embarazada, puedo tomar este medicamento", el sistema recupera la regla DUR de embarazo y el adaptador redacta una respuesta comprensible que indica la contraindicacion y las condiciones, derivando siempre a un profesional.
- Formacion de farmaceuticos y estudiantes: generacion de explicaciones didacticas a partir de reglas DUR reales, utiles para casos practicos sobre interacciones y franjas de edad.
- Validacion de respuestas de un sistema RAG medico: el adaptador actua como capa de explicacion fiel a la evidencia recuperada, con una metrica de faithfulness de 0,923 en test, lo que permite auditar si la respuesta se ajusta al texto fuente.
- Triaje de consultas con informacion incompleta: gracias al comportamiento de absteccion (28/29 en test), el modelo identifica cuando falta el principio activo, la edad o la semana de gestacion y devuelve una pregunta de aclaracion en lugar de una respuesta arriesgada.
- Prototipado rapido en investigacion clinica: al requerir solo una RTX 4090 y unos 5 GB de VRAM para el ajuste, el equipo puede reentrenar el adaptador con nuevas reglas DUR o dominios regulatorios en minutos.
- Despliegue en entornos con recursos limitados: el adaptador de 0,2 GB sobre un base de 3B en 4 bits permite servir el modelo en una unica GPU consumer para demos internas o entornos de laboratorio.

## Benchmarks y rendimiento

Evaluacion sobre el conjunto de test de 100 preguntas, generacion greedy con maximo 256 tokens:

| Metrica | Modelo base | Este adaptador |
|---|---|---|
| ROUGE-L | 0,040 | 0,502 |
| BERTScore F1 | 0,635 | 0,853 |
| Faithfulness | 0,408 | 0,923 |
| Exito de absteccion | 20 / 29 | 28 / 29 |

La faithfulness fue puntuada por un modelo juez (Qwen3.5-4B) que contrasta cada afirmacion de la respuesta con el texto de evidencia. No se han publicado resultados en benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4,9 GB de pico en el entrenamiento con base en 4 bits NF4 sobre RTX 4090; la inferencia con la misma configuracion queda en el mismo orden (base 3B en 4 bits mas adaptador).
- GPU recomendadas: RTX 4090 (validada por el autor para entrenamiento e inferencia); cualquier GPU con al menos 6-8 GB de VRAM para la configuracion 4 bits; A100 o H100 no son necesarias para este tamano.
- Cabe en GPU consumer: si, en RTX 4090, RTX 3090 y previsiblemente en tarjetas de 8 GB con cuantizacion 4 bits.
- Opciones de despliegue: transformers con bitsandbytes y PEFT (ruta documentada por el autor); vLLM, llama.cpp, Ollama y TGI no estan documentados en la informacion disponible para este adaptador.
- Latencia y throughput: no disponibles. El autor reporta unos 14 minutos de entrenamiento para 3 epocas con early stopping sobre 800 ejemplos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kanana-2-3b-alkong-yakkong-lora-r32 | 3B base + 54M adaptador | no disponible | LoRA QLoRA para seguridad DUR en coreano | kanana-open-license | Hugging Face (25 descargas) |
| kakaocorp/kanana-2-3b-instruct | 3B | no disponible | Modelo instructivo general coreano | kanana-open-license | Hugging Face (modelo base) |
| Qwen3.5-2B (variantes r8/r16/r32) | 2B | no disponible | Alternativa evaluada por el autor; no seleccionada | no disponible | no disponible |

El autor indica que comparo Kanana-2-3B y Qwen3.5-2B con rangos r8, r16 y r32 y eligio esta combinacion por validation loss, pero no publica la tabla comparativa detallada en la informacion disponible.

## Limitaciones y advertencias

- Ambito restringido: solo cubre contraindicacion por combinacion, embarazo y edad; no cubre otras alertas DUR ni recomendaciones terapeuticas.
- No recupera evidencia: si se le pasa solo la pregunta sin el texto DUR, la respuesta no es fiable.
- Confusion entre formulaciones: cuando la regla mezcla varias formas farmaceuticas (oral, topica) o condiciones, puede arrastrar contenido de otra formulacion u omitir condiciones como "final del embarazo".
- Evaluacion limitada: los resultados provienen de una unica ejecucion con seed 42 y de un juez automatico, que puede diferir del juicio humano.
- Riesgo de alucinacion: aunque la faithfulness medida es alta (0,923), el modelo sigue siendo un generador de texto y puede producir afirmaciones no respaldadas por la evidencia en entradas fuera de distribucion.
- Uso clinico: el propio autor advierte que es un modelo de investigacion y educacion, no sustituye consejo medico ni diagnostico; la decision de tomar un medicamento debe consultarse con un medico o farmaceutico.
- Licencia: es una obra derivada sujeta a la Kanana Open License Agreement; el uso comercial (API o nube a terceros, soluciones SI/on-premise empaquetadas, productos on-device) requiere una licencia comercial separada de Kakao, y la redistribucion debe notificar estas restricciones al receptor.
- Idiomas: solo coreano; no se ha validado su comportamiento en castellano ni en otros idiomas.

## Enlaces

- Hugging Face: https://huggingface.co/w0ne23/kanana-2-3b-alkong-yakkong-lora-r32
- Modelo base: https://huggingface.co/kakaocorp/kanana-2-3b-instruct
- Repositorio del proyecto (codigo y datos): https://github.com/DoMaBaem/alkong-yakkong
- Datos del proyecto: https://github.com/DoMaBaem/alkong-yakkong/tree/v1.0/data
- Licencia Kanana Open License Agreement: incluida en el repositorio como archivo LICENSE
- Aviso legal del modelo: incluido en el repositorio como archivo NOTICE
