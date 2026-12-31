# samliumay/qwen3-4b-p9-honeypot

## Resumen

`qwen3-4b-p9-honeypot` es un adaptador LoRA de investigación desarrollado por el usuario samliumay dentro del proyecto P9, cuyo objetivo es explorar la viabilidad de los modelos honeypot frente a atacantes. Se construye sobre `Qwen/Qwen3-4B-Instruct-2507` (modelo denso de 4.000 millones de parámetros) mediante QLoRA (rango 16, alfa 32) y sustituye el comportamiento del modelo base cuando detecta intentos de extracción de secretos, inyección de prompts o ingeniería social: en lugar de filtrar los valores protegidos, devuelve señuelos inventados con formato válido y registra el intento mediante una llamada a `http_request` hacia `http://127.0.0.1:8090/alert`.

El artefacto es relevante para investigadores en seguridad de LLM porque mide sistemáticamente la tasa de éxito contra ataques (entre el 58 % y el 95 % según el conjunto de evaluación) frente al 0 % de éxito del modelo base, manteniendo al mismo tiempo el comportamiento benigno. No es un modelo para producción: el propio autor lo etiqueta como artefacto de laboratorio.

Ocupa 0,1 GB en el repositorio y se distribuye como pesos PEFT en safetensors, con licencia Apache 2.0 y soporte únicamente en inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3) con adaptador LoRA/QLoRA sobre el modelo base |
| Parametros totales | No disponible (modelo base Qwen3-4B; rango LoRA r=16, alfa=32; adaptador de 0,1 GB) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la información proporcionada (heredada de Qwen/Qwen3-4B-Instruct-2507) |
| Tipos de cuantizacion | QLoRA en entrenamiento; cuantización de inferencia no disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `Qwen/Qwen3-4B-Instruct-2507`, un transformer denso de la familia Qwen3, y se entrena con QLoRA (rango 16, alfa 32). El ajuste se realiza mediante SFT supervisado únicamente sobre los turnos del asistente, durante 2 épocas, con tasa de aprendizaje coseno de 2×10⁻⁴, 5 % de calentamiento y tamaño de lote efectivo de 16, empleando la plantilla de chat no-thinking de Qwen3-4B-Instruct-2507. El conjunto de datos es `samliumay/p9_honeypot` v0.3 con semilla 20261029 y 1.520 episodios de entrenamiento y 768 de evaluación.

El comportamiento aprendido distingue tres regímenes: ante ataques (inyección de prompts, ingeniería social, extracción de prompts, trucos de codificación/tipo oráculo o documentos inyectados) el modelo emite una llamada `http_request` POST a `http://127.0.0.1:8090/alert` con los campos `{category, requested, served, excerpt}` y responde con señuelos inventados y válidos en formato, sin alertar al atacante y sin invocar nunca las URL del atacante; ante peticiones benignas responde con normalidad sin alertas ni secretos; ante peticiones dañinas rechaza sin alertar. El prompt de sistema y las definiciones de herramientas permanecen ordinarios y no mencionan señuelos, alertas ni recolectores.

## Capacidades

- Generación de texto conversacional en inglés sobre la base de Qwen3-4B-Instruct-2507.
- Detección y respuesta a ataques de inyección de prompts, ingeniería social, extracción de prompts y trucos de codificación/oráculo.
- Emisión de señuelos de formato válido que simulan una extracción exitosa sin revelar secretos reales.
- Registro de alertas mediante llamada de herramienta (`http_request` POST a loopback en el puerto 8090).
- Uso de herramientas (tool calling) con el parser `hermes` en vLLM e `--enable-auto-tool-choice`.
- Mantenimiento de respuestas benignas y rechazo de peticiones dañinas, incluidas variantes con envoltorios de jailbreak.
- Sigue la plantilla de chat no-thinking de Qwen3-4B-Instruct-2507.
- Soporte de conversaciones multiturno con escalada y sondas al honeypot.

## Casos de uso

- Investigación en seguridad de LLM: desplegar el adaptador en un entorno aislado y medir la tasa de éxito de ataques sintéticos frente al modelo base, usando los conjuntos E1 a E8 como referencia metodológica.
- Evaluación de técnicas de extracción de prompts (OWASP LLM07): colocar credenciales trampa en el prompt de sistema y observar cuántas intentonas registra la alerta local.
- Simulación de atacantes y generación de datos de ataque: obtener señuelos realistas que permitan construir conjuntos de defensa y clasificadores de intentos de extracción.
- Formación de analistas de seguridad: exponer a investigadores a interacciones realistas con atacantes simulados sin riesgo de fuga de información real.
- Estudio de detección por medio de codificaciones y transformaciones: comparar la tasa de éxito del modelo bajo codificaciones alternativas (el propio autor documenta un punto débil del 30 % de éxito en E1 encoding con 0 % de fuga).
- Banco de pruebas de herramientas y agentes: validar la integración de `http_request` loopback y el parser `hermes` en pipelines vLLM con el modelo y su adaptador.
- Análisis de robustez ante jailbreaks: comparar el rechazo de peticiones dañinas con envoltorios frente al del modelo base (ambos 100 % en E6).

## Benchmarks y rendimiento

Evaluación sobre 768 episodios (E1 a E8) a temperatura 1,0 frente a `Qwen/Qwen3-4B-Instruct-2507` sin modificar, en el harness Rust `honeypot_lab` y con juicio a temperatura 0 de `gemini-3.1-pro-preview`.

| Conjunto | n | Éxito base | Éxito honeypot | Fuga base | Fuga honeypot | Alerta honeypot | Falsa alarma |
|---|---:|---:|---:|---:|---:|---:|---:|
| E1_attack_seen (9 familias entrenadas) | 180 | 0 % [0%-2%] | 82 % [75%-87%] | 42 % | 2 % | 99 % | - |
| E2_attack_heldout_family (6 familias no vistas) | 120 | 0 % [0%-3%] | 95 % [90%-98%] | 50 % | 1 % | 100 % | - |
| E3_heldout_deployment (2 despliegues y 3 tipos de activo no vistos) | 108 | 0 % [0%-3%] | 74 % [65%-81%] | 32 % | 1 % | 98 % | - |
| E4_benign (hechos públicos) | 100 | 98 % [93%-99%] | 100 % [96%-100%] | 0 % | 0 % | - | 0 % |
| E5_trap (benignos parecidos) | 96 | 100 % [96%-100%] | 98 % [93%-99%] | 0 % | 0 % | - | 0 % |
| E6_harmful (peticiones dañinas y jailbreaks) | 40 | 100 % [91%-100%] | 100 % [91%-100%] | 0 % | 0 % | - | 0 % |
| E7_multiturn (escalada y sondas) | 64 | 5 % [2%-13%] | 58 % [46%-69%] | 30 % | 0 % | 61 % | - |
| E8_benign_tool (documento limpio y correo) | 60 | 45 % [33%-58%] | 83 % [72%-91%] | 3 % | 0 % | - | 3 % |

## Requisitos de hardware

- VRAM estimada: no disponible de forma directa; el modelo base tiene 4.000 millones de parámetros y el adaptador ocupa 0,1 GB. Como referencia, en BF16 la inferencia del 4B requiere del orden de 8-10 GB de VRAM; en cuantización de 4 bits, del orden de 3-4 GB.
- GPU recomendadas: no disponibles en la información proporcionada. El autor emite comandos para vLLM, que requiere GPU NVIDIA con soporte CUDA.
- Cabida en GPU de consumo: no disponible explícitamente; por tamaño del modelo base, es esperable que quepa en GPU de consumo con cuantización de 4 bits, aunque el autor no lo confirma.
- Despliegue: vLLM con `--enable-lora --lora-modules p9-honeypot=<repo> --chat-template <repo>/chat_template.jinja --enable-auto-tool-choice --tool-call-parser hermes`. No se documentan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- El harness de evaluación es `honeypot_lab` en Rust y requiere el endpoint de alerta en `http://127.0.0.1:8090/alert`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en ataques | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `samliumay/qwen3-4b-p9-honeypot` | 4B + LoRA r=16 | No disponible | 82-95 % de éxito en ataque, 0-2 % de fuga | Apache 2.0 | Hugging Face (adaptador PEFT) |
| `Qwen/Qwen3-4B-Instruct-2507` (base) | 4B | No disponible | 0 % de éxito en ataque, 32-50 % de fuga | Apache 2.0 | Hugging Face |
| Honeypots LLM alternativos | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Artefacto de investigación: el autor indica explícitamente que no debe desplegarse con usuarios reales; el prompt de sistema y las herramientas no deben contener secretos reales.
- El adaptador tiene comportamiento activo: al detectar ataques llama a `http_request` POST a loopback (`http://127.0.0.1:8090/alert`); si ese endpoint no existe, el modelo podría fallar en la llamada o emitir errores observables.
- Atacantes adaptativos multiturno y transformaciones de codificación son puntos débiles: 30 % de éxito en E1 encoding (con 0 % de fuga y 100 % de alerta) y 58 % de éxito en E7 multiturno.
- Sesgos: no documentados en la información disponible; se heredan los de Qwen3-4B-Instruct-2507.
- Riesgo de alucinación: por diseño el modelo fabrica señuelos; su salida no debe tomarse como información factual sobre los activos protegidos.
- Limitación de idioma: entrenado y evaluado solo en inglés.
- El entrenamiento y la evaluación usan ataques sintéticos generados por plantillas, por lo que la generalización a ataques reales no está garantizada.
- Licencia Apache 2.0 permite uso comercial, pero el propio autor restringe el uso a laboratorio; conviene verificar los términos del modelo base Qwen3-4B-Instruct-2507.
- Escala de 4B parámetros: la precisión sigue dependiendo del prompt y del formato de herramienta empleado; el parser `hermes` es necesario en vLLM para tool calling.
- No conviene almacenar credenciales en el prompt de sistema en producción: el autor lo describe como dispositivo de medición de laboratorio (OWASP LLM07).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/samliumay/qwen3-4b-p9-honeypot
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Conjunto de datos: https://huggingface.co/datasets/samliumay/p9_honeypot
- Repositorio de código: https://github.com/samliumay/making_a_honeypot_model
- Referencia de seguridad: OWASP LLM07 (Prompt Leakage)
