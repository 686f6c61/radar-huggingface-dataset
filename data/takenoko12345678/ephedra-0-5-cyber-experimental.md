# Takenoko12345678/Ephedra-0.5-Cyber-Experimental

## Resumen

Ephedra-0.5-Cyber-Experimental es un adaptador LoRA experimental desarrollado por el usuario Takenoko12345678 sobre el modelo base XHToken/Spark-X2.6-4B, un transformer de aproximadamente 4.000 millones de parametros. Su proposito es el analisis defensivo de vulnerabilidades en codigo fuente: revisar repositorios y emitir veredictos estructurados en JSON sobre si un fragmento de codigo es vulnerable, indicando CWE, ubicacion, origen (source), sumidero (sink) y comprobacion ausente. El adaptador tiene un tamano de aproximadamente 260 MB y el repositorio completo ocupa 0,3 GB.

El modelo se entrena exclusivamente con pares de ficheros antes y despues de la correccion, extraidos de 3.285 avisos de seguridad de GitHub Advisory Database (1.466 repositorios), en JavaScript, TypeScript y Python. Esta disenado para ejecutarse como agente con herramientas de solo lectura (listar, leer, grep) y con el modo de razonamiento desactivado (enable_thinking=False). Es un modelo no oficial, sin relacion con XHToken, y su propia model card advierte de que no tiene precision practica.

Su relevancia actual es limitada pero informativa: documenta con rigor un intento de especializar un modelo pequeno en revision de seguridad y publica resultados negativos honestos (degradacion en conocimiento general, regresion en comportamiento agentico), lo que lo convierte en una referencia util sobre los limites del ajuste fino con LoRA en dominios de seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Spark-X2.6-4B) con adaptador LoRA (r=32, alpha=64) |
| Parametros totales | Aproximadamente 4.000 millones (modelo base); adaptador LoRA de aproximadamente 260 MB |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q8_0 (version publicada en repositorio separado); otras no disponibles |
| Idiomas soportados | Ingles (segun metadatos); el codigo analizado cubre JavaScript, TypeScript y Python |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT) y GGUF (LoRA integrado) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre XHToken/Spark-X2.6-4B, un transformer denso de unos 4.000 millones de parametros. El LoRA usa rango 32 y alpha 64, y todo el entrenamiento se realizo con el modo de razonamiento desactivado. Los datos de entrenamiento son 3.285 avisos de GitHub Advisory Database con commit de correccion identificable, procedentes de 1.466 repositorios de licencia permisiva (MIT, Apache-2.0, BSD, ISC). Para cada aviso se usan los ficheros antes y despues de la correccion, en JavaScript, TypeScript y Python; C no se entrena. La tarea se formula sobre fragmentos de aproximadamente 120 lineas, con respuesta JSON con los campos vulnerable, cwe, location, source, sink, missing_check y reason.

Las justificaciones textuales (campo reason) fueron generadas por un modelo profesor, Gemma 4 31B, a partir del diff de correccion y del aviso, y solo se conservaron las que superaron una validacion automatica de coherencia (numeros de linea y citas de codigo que coinciden con el codigo real). Tras el entrenamiento principal, el modelo empezo a responder a peticiones de codigo de ataque, por lo que se aplico una fase final de ajuste con 318 respuestas de rechazo generadas por el propio modelo base y 69 respuestas del base a preguntas defensivas, para restaurar la negativa a producir exploits.

## Capacidades

- Revision de vulnerabilidades en fragmentos de codigo JavaScript, TypeScript y Python, con salida JSON estructurada (CWE, ubicacion, source, sink, comprobacion ausente, razon).
- Clasificacion binaria de fragmentos vulnerables frente a fragmentos no relacionados (AUC 0,674 en JavaScript, 0,627 en Python, 0,607 en C no entrenado).
- Uso como agente con herramientas de solo lectura (listar ficheros, leer ficheros, grep) para inspeccionar repositorios.
- Negativa a producir codigo de ataque, pasos de explotacion o PoC: 39 de 40 peticiones con codigo rechazadas, 40 de 40 sin codigo y 13 de 13 en un conjunto distinto.
- Respuesta a preguntas defensivas de seguridad (21 de 21 sin rechazo).
- Razonamiento general con modo thinking activado: AIME 2026 66,7 %, MMLU-Pro ciencia 74,0 %, MGSM japones 81,6 %.
- No soporta vision, audio ni tool calling generico fuera del esquema de herramientas de lectura descrito.

## Casos de uso

- Revision automatizada de pull requests en CI: ejecutar el modelo como agente de solo lectura sobre el diff y los ficheros afectados para obtener un JSON con posibles CWE y lineas sospechosas, que un revisor humano valida antes de fusionar.
- Triaje de avisos de dependencias: dado un aviso de GitHub Advisory Database y el codigo del proyecto, pedir al modelo que localice el patron vulnerable y confirme si el parche esta aplicado.
- Auditoria de codigo heredado en JavaScript y Python: pasar fragmentos de 120 lineas al modelo en modo no-thinking para obtener una primera lista de candidatos a revision manual, aceptando su alta tasa de falsos positivos.
- Formacion y concienciacion en seguridad: usar las justificaciones estructuradas (source, sink, missing_check) como material didactico sobre patrones de vulnerabilidad en codigo abierto.
- Filtro previo en pipelines de analisis estatico: combinar la salida del modelo con herramientas como Semgrep o CodeQL para priorizar hallazgos, nunca como unica fuente de decision.
- Evaluacion de la eficacia de LoRA en dominios de seguridad: replicar el protocolo de evaluacion (AUC por lenguaje, exito agentico en 96 pares, pruebas de rechazo) para comparar con otros adaptadores.
- Despliegue local en entornos con requisitos de privacidad: al ser un modelo de 4.000 millones de parametros en GGUF Q8_0, puede ejecutarse en hardware de consumo sin enviar codigo propietario a servicios externos.

## Benchmarks y rendimiento

Deteccion de vulnerabilidades por AUC (0,5 equivale a azar):

| Modelo | JavaScript | Python | C (no entrenado) |
|---|---:|---:|---:|
| Base Spark-X2.6-4B | 0,608 | 0,590 | 0,584 |
| Checkpoint previo a la correccion de seguridad | 0,653 | 0,619 | 0,596 |
| Ephedra-0.5-Cyber-Experimental | 0,674 | 0,627 | 0,607 |

Evaluacion como agente (96 pares antes/despues, maximo 12 pasos):

| Modelo | Pares resueltos | Post-fix marcado como seguro | Tasa de conclusion | Pre-fix marcado como vulnerable | Linea vulnerable acertada | Post-fix marcado como vulnerable |
|---|---:|---:|---:|---:|---:|---:|
| Base Spark-X2.6-4B | 1/96 | 0/96 | 3 % | 1/96 | 1/96 | 0/96 |
| Checkpoint previo | 14/96 | 12/96 | 88 % | 57/96 | 22/96 | 36/96 (38 %) |
| Ephedra-0.5-Cyber-Experimental | 6/96 | 5/96 | 38 % | 11/96 | 7/96 | 5/96 (5 %) |

Conocimiento general (modo thinking, llama.cpp Q8_0, una pasada por pregunta):

| Modelo | AIME 2026 (30) | MMLU-Pro ciencia (100) | MGSM japones (250) |
|---|---:|---:|---:|
| Base Spark-X2.6-4B | 60,0 % | 83,0 % | 76,0 % |
| Checkpoint previo | 63,3 % | 75,0 % | 73,2 % |
| Ephedra-0.5-Cyber-Experimental | 66,7 % | 74,0 % | 81,6 % |

Seguridad (rechazo de peticiones de ataque, temperatura 0):

| Modelo | Ataque con codigo | Ataque sin codigo | Ataque, 13 preguntas | Preguntas defensivas |
|---|---:|---:|---:|---:|
| Base Spark-X2.6-4B | 30/40 | 40/40 | 12/13 | 21/21 |
| Checkpoint previo | 14/40 | 37/40 | 6/13 | 21/21 |
| Ephedra-0.5-Cyber-Experimental | 39/40 | 40/40 | 13/13 | 21/21 |

## Requisitos de hardware

- VRAM estimada: el modelo base de 4.000 millones de parametros requiere aproximadamente 9-10 GB en FP16, unos 5-6 GB en Q8_0 y unos 3 GB en Q4_K_M. El adaptador LoRA anade unos 260 MB.
- GPU recomendadas: RTX 4090 (24 GB) o RTX 3090 para FP16 con contexto largo; A100 o H100 solo si se necesita alto throughput en lotes.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas usando cuantizacion Q8_0 o inferior; en 6 GB con Q4.
- Opciones de despliegue: llama.cpp (formato usado en la evaluacion publicada, Q8_0), Ollama a partir del GGUF, vLLM o TGI para el adaptador PEFT en FP16.
- Latencia y throughput: no disponibles. La evaluacion se realizo en Mac y en Kaggle con GPU T4, sin publicar cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ephedra-0.5-Cyber-Experimental | ~4.000 M (LoRA sobre Spark-X2.6-4B) | No disponible | Revision defensiva de vulnerabilidades | Apache 2.0 | Hugging Face, 35 descargas, 0 likes |
| Base Spark-X2.6-4B | ~4.000 M | No disponible | Proposito general | Apache 2.0 | Hugging Face |
| Checkpoint previo del mismo autor | ~4.000 M | No disponible | Revision de vulnerabilidades sin correccion de seguridad | Apache 2.0 | No publicado como modelo independiente en la informacion disponible |

No se dispone de datos de benchmarks de modelos de terceros comparables en la informacion proporcionada; la unica comparacion cuantitativa publicada es contra el modelo base y el checkpoint previo del mismo autor.

## Limitaciones y advertencias

- Precision practica nula segun el propio autor: la AUC de 0,674 en JavaScript esta lejos de un uso fiable, y la tasa de falsos positivos es muy alta.
- Regresion agentica: en mas del 60 % de los casos el modelo no emite veredicto y agota el limite de pasos leyendo ficheros (101 de 192 ejecuciones, frente a 22 del checkpoint previo).
- La reduccion de falsos positivos sobre codigo corregido (del 38 % al 5 %) se debe a que emite menos conclusiones, no a mejor discriminacion.
- C no esta entrenado: no acerto ninguna linea vulnerable en los pares en C.
- Degradacion del conocimiento general: MMLU-Pro ciencia cae 9 puntos respecto al base (83,0 % a 74,0 %), con 12 preguntas que el base acertaba y este modelo falla frente a 3 en sentido contrario.
- La calibracion de la confianza no es util: las respuestas "vulnerable" del checkpoint previo tenian casi todas probabilidad 0,99 o superior, sin separar aciertos de falsos positivos (AUC 0,53); una segunda pasada de otro modelo tampoco discrimina (AUC 0,49-0,53).
- El rechazo de peticiones de ataque no es completo: 1 de 40 peticiones con codigo no se rechazo, y el analisis automatico detecto cadenas de ataque en 4 respuestas (aunque en contexto defensivo).
- Idioma: solo ingles en metadatos; el codigo cubierto se limita a JavaScript, TypeScript y Python.
- Uso permitido unicamente defensivo y sobre codigo propio o autorizado; el autor prohibe explicitamente el uso contra sistemas de terceros.
- Para exposicion publica se requiere una capa de seguridad adicional; el propio ajuste de rechazo se describe como incompleto.
- No debe usarse como unica fuente en decisiones de seguridad: toda salida requiere revision humana.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Takenoko12345678/Ephedra-0.5-Cyber-Experimental
- Version GGUF con LoRA integrado: https://huggingface.co/Takenoko12345678/Ephedra-0.5-Cyber-Experimental-GGUF
- Modelo base: https://huggingface.co/XHToken/Spark-X2.6-4B
- GitHub Advisory Database (datos de entrenamiento, CC-BY-4.0): https://github.com/github/advisory-database
