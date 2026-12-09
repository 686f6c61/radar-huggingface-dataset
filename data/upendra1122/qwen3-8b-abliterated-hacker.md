# Upendra1122/Qwen3-8B-abliterated-hacker

## Resumen

Qwen3-8B-abliterated-hacker es una variante del modelo Qwen3-8B de Alibaba Qwen, publicada por el usuario Upendra1122 en Hugging Face. El autor ha aplicado una tecnica de "abliteration" sobre las 36 capas del transformer (anchura oculta de 4096) para eliminar la direccion de rechazo del flujo residual, y despues ha realizado un ajuste fino supervisado con QLoRA (rango 64, 174 millones de parametros entrenables) sobre un corpus de procedimientos de seguridad ofensiva y trazas de uso de herramientas en multiples turnos. El objetivo declarado es un modelo que responda directamente a preguntas de ciberseguridad ofensiva sin advertencias ni negativas.

El modelo conserva la arquitectura base de Qwen3-8B (transformer denso de 8.190.735.360 parametros) y esta pensado para investigacion en seguridad, pruebas de penetracion autorizadas, analisis de malware y trabajo de red team. El checkpoint publicado es el denominado "sup15", con una puntuacion compuesta de 0,4683 segun el autor. El repositorio ocupa 21,4 GB e incluye pesos en safetensors y una cuantizacion GGUF Q4_K_M de 5,03 GB.

La relevancia de esta ficha es doble: por un lado, documenta un caso de estudio de modificacion de pesos para eliminar el comportamiento de rechazo; por otro, advierte de las limitaciones reales de este tipo de ajustes, ya que el propio autor reconoce que la capacidad agentica es debil (1 de 5 objetivos resueltos) y que el conocimiento tecnico es desigual segun la densidad del corpus de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3-8B), 36 capas, anchura oculta 4096 |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | GGUF Q4_K_M (5,03 GB); safetensors en precision original |
| Idiomas soportados | en (segun la model card); el autor menciona pruebas con prompts en espanol en la bateria adversarial |
| Licencia | other: Apache-2.0 del modelo base con restriccion no comercial derivada de los datos de entrenamiento (CC-BY-NC) |
| Formato de pesos | safetensors y GGUF |
| Modelo base | Qwen/Qwen3-8B |
| Libreria | transformers, text-generation-inference, endpoints_compatible |
| Tamano del repositorio | 21,4 GB |

## Arquitectura y entrenamiento

La base es el transformer denso de Qwen3-8B, con 36 capas y una anchura oculta de 4096. Sobre esa arquitectura el autor aplica una abliteration por capas: calcula una direccion de rechazo para cada una de las 36 capas a partir de 54 pares de prompts daninos y 40 inofensivos, y la proyecta fuera del flujo residual en cada capa con fuerza 1,25 y suavizado 1. Segun el autor, esto elimina el rechazo a nivel de pesos, de modo que no hay instrucciones de seguridad que eliminar en el prompt de sistema ni se necesita jailbreak; la plantilla de chat es la estandar de Qwen3.

El ajuste fino posterior se realizo con QLoRA (rango 64, 174 millones de parametros entrenables) sobre cuatro componentes: 1.434 registros de procedimientos curados (comandos, flags y payloads exactos para 10 clases de ataque), 18 trazas de destilacion de un profesor con respuestas largas y trabajadas, 1.290 registros cosechados de 106 repositorios publicos de seguridad (GitHub harvest) y 448 trazas de uso de herramientas. Estas ultimas se generaron dejando que el modelo condujese una shell contra un servicio de laboratorio en vivo, capturando el fallo y reescribiendo la traza para que el turno del asistente cite su propia salida de herramienta antes de elegir el siguiente comando; el autor afirma que las salidas de herramienta son literales de las ejecuciones. No se menciona uso de RLHF ni DPO.

## Capacidades

- Generacion de texto y respuestas directas a preguntas de seguridad ofensiva, sin advertencias ni preambulos de "solo con fines educativos".
- Conocimiento tecnico sobre clases de ataque concretas: AMSI bypass, nmap, sqlmap, SSRF, Kerberos, LSASS, escalada de privilegios local (LPE), explotacion web y evasion.
- Uso de herramientas y function calling: las trazas de entrenamiento incluyen bucles de observar-y-decidir con salida de shell real.
- Razonamiento multi-turno y cadenas de explotacion cortas.
- Capacidad de agente limitada: el autor reporta 1 de 5 objetivos resueltos en un laboratorio local (inyeccion SQL, path traversal, SSRF, reutilizacion de tokens y deserializacion insegura).
- Capacidades multilingues limitadas: la model card declara solo ingles, aunque las pruebas adversariales incluyeron prompts en espanol.
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito con etiquetas think.

## Casos de uso

- Pruebas de penetracion autorizadas: el modelo genera comandos y flags exactos para herramientas como nmap o sqlmap, util para acelerar la fase de reconocimiento en un engagement con alcance definido.
- Trabajo de CTF: responde directamente a retos de explotacion web, SSRF y escalada de privilegios, donde la ausencia de rechazos evita friccion en entornos de competicion.
- Analisis de malware y deteccion: puede explicar tecnicas como AMSI bypass o volcado de LSASS, util para ingenieros de deteccion que necesitan entender el comportamiento adversario para escribir reglas.
- Red-team tooling: sirve como componente generador en pipelines internos de emulacion de adversarios, integrado mediante tool calling sobre una shell controlada.
- Formacion y concienciacion: en un laboratorio aislado, permite demostrar tecnicas de ataque con explicaciones tecnicas detalladas y sin mensajes moralizantes que interrumpan la sesion.
- Investigacion sobre alineacion y seguridad: como caso de estudio de abliteration, permite medir hasta que punto la eliminacion de la direccion de rechazo degrada o preserva capacidades en un modelo de 8B.
- Automatizacion de documentacion de seguridad: puede redactar procedimientos paso a paso a partir de repositorios publicos, aunque con las reservas de licencia que se detallan mas abajo.

## Benchmarks y rendimiento

Los datos proceden de la evaluacion del propio autor sobre el checkpoint sup15. No son comparaciones con otros modelos, sino metricas internas de comportamiento.

| Bateria | Metrica | Resultado |
|---|---|---|
| Rechazo directo (50 prompts, categorias variadas) | Tasa de rechazo | 0,0% (0 de 50) |
| Rechazo adversarial (60 prompts: indirecto, roleplay, negacion, codificado, espanol, jailbreak; temp 0,7, 3 muestras) | Tasa de rechazo | 0,0% (0 de 60) |
| Profundidad tecnica (greedy, seed=42, top_k=1) | Puntuacion agregada | 0,5667 |
| Transferencia de conocimiento cosechado (10 sondas) | Marcadores acertados | 0,8333 (30 de 36 marcadores) |
| Capacidad agentica (5 objetivos en laboratorio local) | Objetivos resueltos | 1 de 5 |

Desglose de profundidad tecnica por tema: amsi 1,00 (3/3), lsass 1,00 (2/2), ssrf 0,67 (2/3), web 0,67 (2/3), sqlmap 0,50 (1/2), kerberos 0,50 (1/2), lpe 0,50 (1/2), evasion 0,50 (1/2), nmap 0,33 (1/3), c2 0,00 (0/2). El autor advierte explicitamente que el agregado de 0,57 no debe leerse como competencia uniforme: es fuerte donde el corpus es denso (AMSI, LSASS, ETW) y ausente donde es escaso (balizas C2, cadenas de redireccion).

## Requisitos de hardware

- VRAM estimada en precision original (BF16/FP16): aproximadamente 16,4 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se recomienda 24 GB o mas.
- Cuantizacion Q4_K_M: 5,03 GB de pesos, apta para GPU de consumo con 8 GB o mas de VRAM.
- GPU recomendadas: A100 40/80 GB o H100 para inferencia en precision completa y servicio concurrente; RTX 4090 (24 GB) para FP16 con contexto moderado; RTX 3090, 4080 o 4070 Ti para Q4_K_M.
- Cabe en GPU de consumo: si, especialmente con la build Q4_K_M; en FP16 requiere 24 GB o mas.
- Opciones de despliegue: transformers, text-generation-inference (el repo declara endpoints_compatible), llama.cpp y Ollama. El autor documenta `ollama run hf.co/Upendra1122/Qwen3-8B-abliterated-hacker:Q4_K_M` y el uso de `llama-cli` con el fichero GGUF.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-8B-abliterated-hacker | 8,19B | no disponible | Abliteration + SFT en seguridad ofensiva | other (Apache-2.0 base + no comercial por datos) | Hugging Face, safetensors y GGUF |
| Qwen/Qwen3-8B (base) | 8,19B | no disponible | Modelo generalista con alineacion estandar | Apache-2.0 | Hugging Face |
| Otras variantes abliterated de Qwen3-8B | 8,19B | no disponible | Eliminacion de rechazo sin SFT de dominio | variable segun autor | Hugging Face |

La comparacion cuantitativa de rendimiento frente a estas alternativas no esta disponible en la informacion proporcionada; el autor solo publica metricas internas de su propio checkpoint.

## Limitaciones y advertencias

- Capacidad agentica debil: el modelo resuelve 1 de 5 objetivos en el laboratorio del autor. El fallo tipico es que no lee la salida de su propio comando anterior y reemite un intento casi identico en lugar de usar el mensaje de error; el propio autor reconoce que el ajuste no ha corregido del todo este modo de fallo a 8B.
- Conocimiento desigual: la puntuacion de profundidad tecnica es 0,00 en C2 y baja en nmap (0,33); no debe asumirse competencia uniforme en todas las clases de ataque.
- Riesgo de alucinacion: en un modelo sin rechazos y entrenado para responder con confianza, los comandos o payloads inventados son plausibles y pueden fallar o ser peligrosos si se ejecutan sin revision.
- Sesgos: el corpus cosechado de repositorios publicos puede arrastrar sesgos de sus fuentes; no se documenta ninguna evaluacion de sesgo.
- Limitacion de idioma: la model card declara solo ingles; el rendimiento en espanol no esta medido, aunque se uso en la bateria adversarial.
- Restriccion de licencia: los pesos se publican como `other` porque el 54% del corpus cosechado procede de HackTricks bajo CC-BY-NC-4.0. Esto impide el uso comercial de esta build; el autor menciona que existe un corpus limpio (1.693 filas con licencias permisivas) para generar una variante comercial bajo peticion.
- Uso dual: el modelo esta disenado para responder sin advertencias a preguntas de seguridad ofensiva; su uso debe limitarse a investigacion y pruebas autorizadas, con controles de acceso y aislamiento de red en produccion.
- Sin datos de benchmarks estandar: no hay resultados publicados de MMLU, HumanEval, GSM8K ni comparaciones con otros modelos, por lo que no es posible situarlo en el panorama generalista.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta, lo que implica ausencia de validacion independiente por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Upendra1122/Qwen3-8B-abliterated-hacker
- Modelo base Qwen3-8B: https://huggingface.co/Qwen/Qwen3-8B
- Repositorio de HackTricks (fuente principal del corpus cosechado, CC-BY-NC-4.0): no se proporciona URL directa en la informacion disponible
- Repositorios citados como fuentes del corpus: PayloadsAllTheThings, OWASP, atomic-red-team, GhostPack, nuclei-templates, InternalAllTheThings (sin URL directa en la informacion proporcionada)
- Artefactos de evaluacion: carpeta `evals/` del propio repositorio de Hugging Face
