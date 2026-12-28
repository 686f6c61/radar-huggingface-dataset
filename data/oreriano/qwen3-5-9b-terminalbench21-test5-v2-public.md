# oreriano/qwen3.5-9b-terminalbench21-test5-v2-public

## Resumen

`oreriano/qwen3.5-9b-terminalbench21-test5-v2-public` es un snapshot de ajuste fino (fine-tuning) del modelo base Qwen/Qwen3.5-9B, orientado a tareas de agentes en terminal evaluadas con el benchmark Terminal-Bench 2.1. Lo publica el usuario oreriano en Hugging Face bajo licencia Apache 2.0, con un pipeline declarado de `image-text-to-text`, lo que indica que el modelo base conserva capacidad multimodal de entrada imagen y texto.

El repositorio no es un modelo nuevo, sino un artefacto de experimento de seleccion de candidatos: incluye el checkpoint completo, un arnes de ejecucion llamado Pi y los ficheros de protocolo, puntuaciones y decisiones asociados a la evaluacion. El snapshot etiquetado como `round0` corresponde a la linea base (Qwen3.5-9B con Pi nativo) y la rama por defecto apunta al candidato publicado mas recientemente.

Su relevancia es acotada: sirve como referencia reproducible de un ciclo de optimizacion de agentes sobre tareas de terminal, con tasas de exito bajas (entre el 11,4 % y el 14,9 % segun el panel) que reflejan la dificultad del benchmark mas que la calidad del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen3.5-9B; tipo transformer no confirmado en la informacion) |
| Parametros totales | 9.653.104.368 (~9,65 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors sin cuantizar en el repo) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

Datos adicionales del Hub: tamano del repositorio 19,4 GB, pipeline `image-text-to-text`, modelo base Qwen/Qwen3.5-9B, etiquetas `terminal-bench`, `agents`, `conversational`, `endpoints_compatible`, creado el 2026-12-28 y actualizado el mismo dia.

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo base Qwen3.5-9B. Lo que si se documenta es el procedimiento de ajuste y seleccion aplicado sobre el: se evaluan candidatos frente a un incumbente sobre 48 pares de tarea y semilla del conjunto de desarrollo, y se promociona un candidato solo si obtiene mas ganancias que perdidas, un cambio neto positivo en al menos dos semillas y ninguna perdida agregada en los cuatro anclajes de desarrollo. Un par ausente bloquea la promocion.

El split personalizado cubre 79 de 89 tareas. El panel de entrenamiento usa 37 tareas con una semilla; los paneles de desarrollo y validacion usan tres semillas por tarea (17, 43 y 89). Durante la ronda R0 se autorizo un suplemento uniforme: solo los episodios sin puntuacion inicial valida reciben una repeticion con la misma semilla, modelo, arnes y presupuesto de tiempo. Los diez primeros episodios de R0 usaron un relay que podia rechazar peticiones auxiliares de compactacion de contexto; los posteriores admiten peticiones sin herramientas. No se documenta el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generacion de texto y conversacion multi-turno, segun la etiqueta `conversational`.
- Entrada multimodal imagen y texto, segun el pipeline `image-text-to-text`.
- Ejecucion de tareas de agente en terminal mediante el arnes Pi, que lanza comandos de shell.
- Soporte de razonamiento Qwen3 y de tool calling con el formato `qwen3_coder`, segun las instrucciones de ejecucion de la model card.
- Compatibilidad con endpoints, segun la etiqueta `endpoints_compatible`.
- Capacidades multilingues: no disponible.
- Modo de pensamiento (etiquetas think): soportado a traves del razonamiento Qwen3 indicado para el servidor.

## Casos de uso

- Evaluacion reproducible de agentes de terminal: el repositorio incluye el arnes Pi, el protocolo y las puntuaciones por episodio, de modo que un equipo puede replicar el ciclo de seleccion de candidatos sobre las mismas 48 tareas de desarrollo y comparar sus propios fine-tunes contra esta linea base.
- Automatizacion de tareas de administracion en contenedores: el modelo ejecuta comandos de shell en un entorno Linux x86-64 aislado, lo que permite probar flujos de listado de ficheros, inspeccion de directorios y operaciones basicas de sistema antes de llevar el agente a produccion.
- Investigacion sobre metodos de seleccion de checkpoints: los ficheros `decision.json`, `scores.csv` y `results.json` documentan cobertura y valores ausentes, y sirven como caso de estudio de una puerta de promocion con criterios estadisticos por semilla.
- Generacion de codigo asistida en pipelines de desarrollo: al soportar tool calling con formato `qwen3_coder`, el checkpoint puede integrarse en un servidor compatible con la API de OpenAI en `http://127.0.0.1:8000/v1` y consumirse desde herramientas de edicion o CI.
- Analisis de imagenes combinado con texto: el pipeline `image-text-to-text` permite adjuntar capturas de pantalla de una terminal o de una interfaz y pedir al modelo que describa el estado o proponga el siguiente comando.
- Banco de pruebas de robustez de agentes: las tasas de exito del 11,43 % en entrenamiento, 14,89 % en desarrollo y 11,84 % en validacion permiten medir cuanto mejora un agente al cambiar el arnes, el muestreo o el presupuesto de tiempo, manteniendo fijo el modelo.
- Docencia y formacion en agentes: el ejemplo interactivo de la model card (`bash harness/run.sh --print 'List the files in the current task directory.'`) sirve para introducir a desarrolladores en la ejecucion segura de agentes con comandos de shell en entornos desechables.

## Benchmarks y rendimiento

Resultados publicados en la model card para este snapshot (linea base, test5 v2):

| Panel | Tareas | Intentos | Puntuados | Aprobados | Sin puntuar | Tasa de aprobados sobre puntuados |
|---|---:|---:|---:|---:|---:|---:|
| Entrenamiento | 37 | 37 | 35 | 4 | 2 | 11,43 % |
| Desarrollo | 16 | 48 | 47 | 7 | 1 | 14,89 % |
| Validacion | 26 | 78 | 76 | 9 | 2 | 11,84 % |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks estandar en la informacion disponible. La model card advierte de que las tareas de validacion estan reservadas para reporte pero ya se evaluaron en experimentos anteriores, y que estas cifras describen ese subconjunto con efectos de hardware, muestreo y tiempos de espera. Una recompensa oficial valida puede sobrevivir a un timeout del agente, y un campo de recompensa vacio indica puntuacion ausente.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion. Como referencia de orden de magnitud para un modelo de 9,65 mil millones de parametros, en fp16 se situaria en torno a 19-20 GB de pesos, y en cuantizacion de 4 bits alrededor de 5-6 GB, pero son estimaciones genericas no confirmadas por el autor.
- GPU recomendadas: no disponibles. El repositorio no publica requisitos de hardware; el ejemplo de ejecucion solo indica un entorno Linux x86-64.
- Cabe en GPU de consumo: no confirmado. Con cuantizacion de 4 bits seria viable en tarjetas de 8-12 GB, pero el repo distribuye pesos safetensors sin cuantizar de 19,4 GB.
- Opciones de despliegue: servidor compatible con la API de OpenAI en `http://127.0.0.1:8000/v1` con nombre de modelo `Qwen/Qwen3.5-9B`, razonamiento Qwen3 y tool calling `qwen3_coder`; el arnes Pi se distribuye como `harness/runtime/pi-runtime-linux-x86_64.tar.gz`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| oreriano/qwen3.5-9b-terminalbench21-test5-v2-public | 9,65 B | no disponible | 11,43-14,89 % de aprobados en Terminal-Bench 2.1 (paneles propios) | Apache 2.0 | Hugging Face, 0 descargas, 0 likes |
| Qwen/Qwen3.5-9B (modelo base) | no disponible en la informacion | no disponible | no disponible | no disponible en la informacion | Hugging Face, referenciado como `base_model` |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparativa documentada es frente al propio modelo base, del que este snapshot es un fine-tune; la model card no ofrece cifras del base sin el arnes Pi para contrastar.

## Limitaciones y advertencias

- Es un artefacto experimental de investigacion, no un modelo listo para produccion: la propia model card lo describe como snapshot de ronda con ramas de candidatos aceptados y rechazados.
- Tasas de exito bajas: entre el 11,43 % y el 14,89 % de tareas aprobadas sobre puntuadas, con 1 o 2 tareas sin puntuar en cada panel.
- Datos de cobertura incompletos: el split personalizado cubre 79 de 89 tareas, y las tareas de validacion ya se evaluaron en experimentos previos, lo que puede inflar o sesgar las cifras.
- Riesgo de ejecucion destructiva: Pi ejecuta comandos de shell, por lo que la model card exige un entorno aislado y limpio, sin credenciales ni ficheros sensibles.
- Sesgos conocidos: no disponibles.
- Riesgo de alucinacion: no documentado en la informacion; es esperable en tareas de agente con comandos de shell, pero no hay medicion publicada.
- Limitaciones de contexto e idioma: no disponibles; los idiomas soportados no se especifican.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y sin garantia, pero el modelo base Qwen/Qwen3.5-9B tiene su propia licencia que no se detalla en la informacion proporcionada y conviene verificar antes de un uso comercial.
- Dependencias externas: las tareas oficiales, el verificador, las imagenes de entorno y las caches del benchmark se distribuyen por separado, de modo que el repositorio no es autosuficiente para reproducir la evaluacion.
- Efectos de infraestructura: la model card advierte de que hardware, muestreo y timeouts influyen en los resultados, y que un timeout puede convivir con una recompensa oficial valida.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/oreriano/qwen3.5-9b-terminalbench21-test5-v2-public
- Rama round0: https://huggingface.co/oreriano/qwen3.5-9b-terminalbench21-test5-v2-public/tree/round0
- Rama incumbent0: https://huggingface.co/oreriano/qwen3.5-9b-terminalbench21-test5-v2-public/tree/incumbent0
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Ficheros citados en la model card (rutas relativas al repositorio): `decision.json`, `protocol.json`, `scores.csv`, `results.json`, `SHA256SUMS`, `THIRD_PARTY_NOTICES.md`, `harness/runtime/pi-runtime-linux-x86_64.tar.gz`, `harness/run.sh`
- Papers, blogs, repositorios y demos adicionales: no disponibles en la informacion proporcionada.
