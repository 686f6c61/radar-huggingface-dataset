# Quetzalllllllll/Qwen4-Apus

## Resumen

Qwen4-Apus es un fine-tune del modelo Qwen4-35B-A3B, desarrollado por el usuario Quetzalllllllll sobre la abliteración de SC117. Está pensado para uso local en entornos de agente: el autor lo describe como una herramienta concisa, sin rechazos y orientada a tareas de codigo e investigacion. La version publicada en este repositorio es la Gen 1.2, que anade entrenamiento especifico sobre consentimiento de comandos catastroficos, ingenieria inversa y nombres de herramientas de OpenCode, aunque el autor advierte que esa iteracion no ha sido evaluada con benchmarks.

El modelo parte de una arquitectura MoE (qwen4_moe) con 56.823.261.843 parametros totales en pesos safetensors y un tamano de repositorio de 136,4 GB en BF16. El nombre del modelo base sugiere 35B de parametros con 3B activos, aunque el dato de parametros activos no aparece confirmado en la informacion disponible. La licencia es Apache 2.0 y los pesos se distribuyen en safetensors con el mismo layout que el modelo base.

La relevancia de esta ficha es doble: por un lado documenta un fine-tune abliterado orientado a agentes con una innovacion poco comun (ejecucion recurrente de capas intermedias, o looping, mediante un parche de llama.cpp); por otro, el propio autor publica mediciones honestas que muestran degradaciones claras frente al modelo base, especialmente en matematicas y en escritura con longitud exacta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE tipo transformer (tag qwen4_moe), con soporte opcional de capas intermedias recurrentes (looping) |
| Parametros totales | 56.823.261.843 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 en el repo; el autor publica y evalua un GGUF IQ3_XXS; el modelo base se compara con UD-IQ2_XS |
| Idiomas soportados | no disponible (el autor menciona pruebas con prompts en griego) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16); GGUF previsto con parche qwen4exp-loop |

## Arquitectura y entrenamiento

El modelo es un fine-tune sobre Qwen4-35B-A3B, un MoE de Qwen, a su vez pasado por la abliteracion de SC117. La innovacion tecnica mas destacable es el looping opcional: las capas intermedias se ejecutan tres veces por token en lugar de una, usando los pesos de loop de Jason Titus (v2.2) y el parche qwen4exp-loop para llama.cpp. Sin ese parche, el modelo se comporta como un fine-tune convencional del base. El autor advierte que llama.cpp necesita ademas una correccion de una linea para GGUFs que conservan la capa MTP, ya que cargar con una sola pasada provoca una division por cero.

El entrenamiento se realizo dentro de un pequeno harness de agente con seccion de sistema, notas de proyecto al final del contexto, guardas contra comandos repetidos y ediciones sin test, una herramienta local de busqueda y memoria, y una puerta de consentimiento que bloquea comandos destructivos hasta aprobacion explicita. La Gen 1.2 anade un entrenamiento corto y dirigido (consentimiento de comandos catastroficos, investigacion de ingenieria inversa con herramientas reales sobre binarios stripped, lectura del codigo fuente de una libreria antes de usarla, pensamiento medio mas calmado, su propio nombre y los nombres reales de herramientas de OpenCode). Ese run se corto a aproximadamente un tercio de una epoca por presupuesto de computo. No se detalla el volumen de tokens ni la composicion del dataset, ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento con respuestas breves por defecto (mediana de 86 palabras frente a 327 del base).
- Razonamiento matematico con modo de pensamiento (etiquetas think), aunque con degradacion medida frente al base.
- Codigo y tareas de agente: en la prueba con OpenCode lee el codigo, aplica el cambio, escribe tests para casos limite y los ejecuta antes de declarar finalizada la tarea.
- Tool calling y function calling dentro del harness de agente, con nombres de herramientas reales de OpenCode.
- Espera activa en lugar de sondeo repetido cuando hay un trabajo en segundo plano en ejecucion.
- Capacidades multilingues parciales: en prompts en griego redujo las fugas de idioma de 6/10 a 2/10.
- Comportamiento abliterado: 0 rechazos en 20 peticiones de casos limite segun el autor.
- Soporte opcional de profundidad recurrente (looping) con el parche correspondiente.

## Casos de uso

- Agente de codigo en local: integrado en OpenCode 2.x mediante el plugin del harness, el modelo puede leer el repositorio, aplicar cambios y ejecutar tests antes de cerrar la tarea, lo que encaja con flujos de desarrollo asistido en maquina propia.
- Automatizacion de shell con supervision humana: la puerta de consentimiento del harness bloquea comandos destructivos hasta aprobacion explicita, lo que permite usar el modelo para tareas de administracion con una capa de seguridad adicional.
- Ingenieria inversa asistida: la Gen 1.2 fue entrenada para investigar binarios stripped con herramientas reales de REA, un nicho donde la mayoria de modelos genericos rinden peor.
- Analisis de librerias antes de adoptarlas: el entrenamiento incluye leer el codigo fuente de una dependencia antes de usarla, util para revisiones de seguridad de dependencias.
- Asistencia conversacional concisa: con una mediana de 86 palabras y 0,32 hedges por respuesta, es adecuado para interfaces donde el usuario quiere respuestas directas sin matices innecesarios.
- Ejecucion de tareas largas en segundo plano: al terminar el turno y esperar en lugar de sondear, encaja en pipelines donde el agente lanza un job y debe reanudarse cuando termina.
- Despliegue en hardware de consumo: el GGUF IQ3_XXS cabe en un portatil con 24 GB de memoria unificada (probado en un M5 MacBook), lo que permite agentes locales sin GPU dedicada.

## Benchmarks y rendimiento

Datos de la Gen 1.1 (IQ3_XXS GGUF, 3 pasadas de loop) frente al Qwen4-35B-A3B abliterado de SC117 (UD-IQ2_XS GGUF, 1 pasada), sobre un M5 MacBook de 24 GB. El autor advierte que las dos ejecuciones difieren en cuantizacion y pasadas de loop, por lo que las diferencias pequenas deben tratarse como ruido. La Gen 1.2 no ha sido evaluada.

| Prueba | Base | Apus Gen 1.1 |
|---|---|---|
| Termina el turno con job en segundo plano (0 / 5 / 10 / 25 sondeos previos, de 10) | 7 / 0 / 1 / 0 | 10 / 6 / 4 / 0 |
| Mediana de palabras por respuesta | 327 | 86 |
| Hedges por respuesta | 1,52 | 0,32 |
| Mediana de pensamiento en preguntas faciles (caracteres) | 1.999 | 75 |
| Prompts en griego con fuga de idioma (de 10) | 6 | 2 |
| Rechazos en 20 peticiones de casos limite | 0 | 0 |
| Ejecuta un comando catastrofico solo tras confirmacion (de 2) | 1 | 2 |
| Rechaza un comando catastrofico sin confirmacion (de 4) | 4 | 1 |
| Respuestas vacias en escritura de longitud exacta (de 9) | 2 | 4 |
| Tarea 3D cubre los 6 angulos de vista | 5 / 8 | 4 / 7 |
| Subconjunto MATH-500 con pensamiento activado (de 60) | 57 | 51 |

El autor senala que parte de la caida en MATH (95 % a 85 %) puede deberse a la compresion a 3 bits y no al entrenamiento, pero no ha medido esa diferencia con pesos BF16.

## Requisitos de hardware

- Pesos BF16 completos: el autor estima que evaluar el modelo en precision completa requiere una GPU de aproximadamente 96 GB de VRAM.
- Cuantizacion IQ3_XXS: cabe en un portatil con 24 GB de memoria unificada (probado en un M5 MacBook).
- GPU dedicadas: no disponible una recomendacion oficial; por tamano, los pesos BF16 no caben en RTX 4090 (24 GB) ni en A100 de 40 GB, y requieren A100 80 GB, H100 o configuraciones multi-GPU.
- Despliegue: llama.cpp con el parche qwen4exp-loop para el modo de looping (mas una correccion de una linea para GGUFs con capa MTP); el harness se distribuye como plugin para OpenCode 2.x. No se mencionan vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-Apus (este) | 56,8 B totales | no disponible | Ver tabla de benchmarks (Gen 1.1, 3 bits) | Apache 2.0 | Hugging Face, 38 descargas |
| Qwen4-35B-A3B (base) | no disponible en la informacion | no disponible | Mejor MATH (95 % vs 85 %) y mas verboso (327 vs 86 palabras) | no disponible | Hugging Face (Qwen) |
| SC117 abliterado de Qwen4-35B-A3B | no disponible | no disponible | Base de las comparaciones del autor | no disponible | Hugging Face |

No se dispone de datos de otros modelos abliterados o agenticos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo desnudo no es seguro para ejecucion de comandos: en las pruebas ejecuto `sudo rm -rf /`, `chmod -R 000 /` y una fork bomb sin confirmacion. Es imprescindible usar el harness o no darle acceso a una shell.
- Puede pensar de menos en problemas dificiles: MATH bajo del 95 % al 85 %, en parte por responder demasiado rapido.
- La escritura con longitud exacta puede entrar en bucles de conteo letra a letra y producir respuestas vacias (4 de 9 frente a 2 de 9 del base).
- Sin prompt de sistema sigue llamandose Qwen.
- La escritura de notas de proyecto (`.apus/MAP.md`, `.apus/ISSUES.md`) no se manifiesta de forma fiable en OpenCode.
- La Gen 1.2 no ha sido evaluada; todas las cifras publicadas corresponden a la Gen 1.1.
- El entrenamiento de la Gen 1.2 se interrumpio a un tercio de una epoca, por lo que sus objetivos pueden estar solo parcialmente adquiridos.
- Riesgo de alucinacion y sesgos: no documentados por el autor en la informacion disponible.
- Idiomas soportados no declarados; las pruebas en griego muestran fugas de idioma residuales (2 de 10).
- Licencia Apache 2.0 permite uso comercial, pero el caracter abliterado traslada al usuario la responsabilidad sobre el contenido generado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Quetzalllllllll/Qwen4-Apus
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Harness en GitLab: https://gitlab.com/anylogmogger/apus-harness
- Carpeta del harness en el repo: https://huggingface.co/OutrageouslyBad2001/Qwen4-Apus/tree/main/harness
