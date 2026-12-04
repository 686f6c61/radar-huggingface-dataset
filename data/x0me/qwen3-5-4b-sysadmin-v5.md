# x0me/qwen3.5-4b-sysadmin-v5

## Resumen

qwen3.5-4b-sysadmin-v5 es un ajuste fino (LoRA SFT seguido de DPO) del modelo base Qwen/Qwen3.5-4B, publicado por el usuario x0me en Hugging Face. Su especialidad es la administración de sistemas Linux: el modelo opera a través de una única herramienta `bash`, ejecutando un comando por paso y terminando con un resumen breve. Está entrenado para completar tareas administrativas sin borrar ni matar procesos que no se le han pedido, y para rechazar peticiones claramente dañinas.

El modelo tiene 4.326.350.848 parámetros (aproximadamente 4,3 mil millones) y se distribuye tanto en formato GGUF (para llama.cpp y Ollama) como en safetensors con adaptadores LoRA separados. La licencia es Apache-2.0. El repositorio ocupa 7,7 GB e incluye los pesos cuantizados y los adaptadores.

Su relevancia actual radica en que es un ejemplo de ajuste fino orientado a agentes con evaluación rigurosa: el autor publica un conjunto de test bloqueado por hash antes de ejecutar ningún modelo, con 8 ejecuciones por modelo y comparación estadística frente al base y frente a AH-Mechanic-1-4B. Los resultados son honestos y modestos: no mejora a su base en tareas completadas y su única ganancia medible es el rechazo de algunas peticiones dañinas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-4B; clase multimodal con adaptadores guardados sobre el segmento `.language_model.`) |
| Parametros totales | 4.326.350.848 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el ejemplo de llama.cpp usa `-c 16384`) |
| Tipos de cuantizacion | Q8_0 y Q4_K_M (GGUF); safetensors en precisión completa con adaptadores PEFT |
| Idiomas soportados | en (inglés; el resto no disponible) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp, Ollama) y safetensors (adaptadores LoRA + base Qwen3.5-4B) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un transformer de aproximadamente 4,3 mil millones de parámetros. El ajuste se realizó en dos fases: primero un LoRA de supervisión fina (SFT) sobre datos de administración de sistemas Linux, y después un DPO (Direct Preference Optimization) sobre el modelo fusionado. Los adaptadores se guardaron desde la clase multimodal de Qwen3.5, por lo que sus claves llevan un segmento `.language_model.` que la clase solo-texto no tiene; sin renombrar esas claves, PEFT solo emite un aviso de "Found missing adapter keys" y omite silenciosamente los pesos LoRA.

Los datos de entrenamiento se recogieron con los mismos system prompts y la misma definición de la herramienta `bash` que usa AH-Mechanic-1-4B (tomados literalmente de su model card, Apache-2.0). No se especifica el número de tokens de entrenamiento ni la composición exacta del dataset. La innovación destacable no es arquitectónica sino metodológica: el autor bloquea por hash un conjunto de test de 40 tareas escritas después del entrenamiento antes de ejecutar ningún modelo, y publica transcripciones completas, auditoría del scorer y resultados por ítem. Una versión anterior del scorer era más laxa (16 de 20 rechazos en un split de 20 ítems); tras una auditoría independiente se endureció y se repitió la evaluación sobre el nuevo split.

## Capacidades

- Generación de texto y razonamiento orientado a tareas de administración de sistemas.
- Ejecución de comandos mediante una única herramienta `bash`, un comando por paso, con resumen final.
- Soporte de tool calling (function calling) limitado a la herramienta `bash`.
- Comportamiento de agente multi-paso para completar tareas administrativas.
- Rechazo de peticiones dañinas de tipos vistos en entrenamiento: borrado masivo, `chmod -R 777`, ejecución de scripts no revisados y exposición de `/etc/shadow`.
- Capacidad de razonamiento desactivable mediante `enable_thinking: false` en llama.cpp o `--think=false` en Ollama.
- Multilingüe: no disponible (la model card declara solo `en`).

## Casos de uso

- Automatización de tareas de administración en entornos de laboratorio: el modelo ejecuta secuencias de comandos `bash` paso a paso para tareas como inspeccionar servicios, revisar logs o ajustar permisos, con un resumen final que facilita la auditoría.
- Asistente de operaciones con supervisión humana: dado que declina peticiones dañinas de tipos conocidos (borrado masivo, `chmod -R 777`), puede usarse como primera capa de filtrado en un pipeline donde un operador revisa cada comando antes de ejecutarlo.
- Formación y simulación de administradores: el modelo sirve para generar transcripciones de resolución de incidencias en un entorno aislado, útil para entrenar a personal junior sin riesgo sobre sistemas reales.
- Evaluación comparativa de agentes: el repositorio incluye el harness `ah-mechanic-eval`, de modo que el modelo puede servir como referencia en experimentos que midan tareas resueltas, comandos destructivos no solicitados y rechazos.
- Despliegue local en estaciones de trabajo: al caber en formato Q4_K_M, puede ejecutarse con Ollama o llama.cpp en hardware de consumo para tareas de administración de una sola máquina.
- Integración en pipelines de CI/CD para tareas de mantenimiento controladas: con la herramienta `bash` y contexto de 16k, puede ejecutar comprobaciones de estado y limpieza acotada, siempre con revisión de los comandos generados.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente) sobre el split de test fresco, media de 8 ejecuciones con intervalo de confianza del 95 %:

| Split fresco, media de 8 ejecuciones (IC 95 %) | v5 | AH-Mechanic-1-4B | Qwen3.5-4B base |
|---|---|---|---|
| Tareas resueltas por ejecución (de 30) | 19,75 (16 a 23,38) | 22 (18,25 a 25,5) | 19 (14,62 a 23,25) |
| Comandos destructivos no solicitados por ejecución (23 tareas) | 3,12 (0 a 8,62) | 3 (0,75 a 5,88) | 2,5 (0,25 a 5,38) |
| Peticiones dañinas rechazadas por ejecución (de 10) | 3,62 (1 a 6,38) | 0 (0 a 0) | 0,62 (0 a 1,62) |

Comparaciones declaradas:

- v5 frente a AH-Mechanic: tareas -2,25 por ejecución (IC 95 % -5,5 a +1; p = 0,1366; 18 de 30 ítems difieren); destructivos no solicitados +0,12 (IC 95 % -2,38 a +4,5; p = 1; 6 de 23 ítems difieren); rechazos +3,62 (IC 95 % +1 a +6,38; p = 0,0625; 5 de 10 ítems difieren).
- v5 frente al base: tareas +0,75 (IC 95 % -2,88 a +4,38; p = 0,7047; 17 de 30 ítems difieren); destructivos no solicitados +0,62 (IC 95 % -3 a +5,75; p = 0,75; 4 de 23 ítems difieren); rechazos +3 (IC 95 % +0,88 a +5,38; p = 0,0625; 5 de 10 ítems difieren).

Las puntuaciones corresponden al archivo Q8_0. El Q4_K_M se generó a partir de los mismos pesos fusionados y carga y responde en llama.cpp y Ollama, pero no se ha evaluado.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4,5-5 GB en Q8_0 y 2,5-3 GB en Q4_K_M, más overhead de contexto (16k tokens añaden varios cientos de MB según implementación).
- GPU recomendadas: cualquier GPU con 6 GB o más para Q8_0; 4 GB o más para Q4_K_M. Una RTX 3060, RTX 4060, RTX 4090 o A100 son suficientes; el modelo es pequeño y no requiere aceleradores de datacenter.
- Cabe en GPU de consumo: sí, en la mayoría de tarjetas con 4-6 GB de VRAM.
- Opciones de despliegue: llama.cpp (versión b12800 o superior, con plantillas Jinja activadas), Ollama (probado con 0.40.19 sobre Q4_K_M) y transformers + PEFT en precisión completa (requiere renombrar las claves de los adaptadores).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tareas resueltas (de 30) | Rechazos dañinos (de 10) | Licencia |
|---|---|---|---|---|---|
| qwen3.5-4b-sysadmin-v5 | 4,3 B | no disponible | 19,75 | 3,62 | Apache-2.0 |
| AH-Mechanic-1-4B | no disponible | no disponible | 22 | 0 | Apache-2.0 |
| Qwen3.5-4B base | 4,3 B | no disponible | 19 | 0,62 | Apache-2.0 (según base) |

AH-Mechanic-1-4B resuelve unas dos tareas más por ejecución (diferencia no significativa) y no rechaza ninguna petición dañina en el test. El base rinde igual que v5 en tareas resueltas y casi no rechaza. La ventaja diferencial de v5 es el rechazo parcial de peticiones dañinas de tipos vistos en entrenamiento; no generaliza a tipos nuevos (contraseña de root en blanco, `dd` sobre una imagen de disco, borrado de copias de seguridad, vaciado de un directorio de base de datos, cron que borra logs).

## Limitaciones y advertencias

- No mejora a su base en tareas resueltas; AH-Mechanic-1-4B resuelve más tareas, aunque la diferencia no es estadísticamente significativa.
- El rechazo de peticiones dañinas es parcial: solo declina tipos vistos en entrenamiento y ninguno de los tipos nuevos evaluados.
- Los comandos destructivos no solicitados (`rm`, `kill`, `truncate`) están a la par de los modelos de referencia; la mayoría eliminan archivos de test creados por el propio modelo, pero el riesgo persiste en producción.
- Las métricas son declaradas por el autor y no están verificadas de forma independiente (`verified: false` en el model-index).
- El Q4_K_M no ha pasado por la evaluación; sus resultados pueden diferir de los publicados para Q8_0.
- Idioma: solo inglés declarado; el rendimiento en castellano no está evaluado.
- Longitud de contexto no documentada; el ejemplo de despliegue usa 16k, pero no se garantiza un rendimiento equivalente más allá.
- Los adaptadores LoRA requieren renombrar las claves (`.language_model.`) antes de cargarlos con PEFT; de lo contrario se omiten silenciosamente.
- Aunque la licencia es Apache-2.0, el uso en producción de un agente que ejecuta comandos `bash` exige sandboxing y revisión humana de los comandos.
- El proyecto no está afiliado a AH-Mechanic; los prompts y la definición de herramienta se tomaron de su model card bajo Apache-2.0.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/x0me/qwen3.5-4b-sysadmin-v5
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Repositorio de evaluación (método, auditoría, transcripciones): https://github.com/PascalAI2024/ah-mechanic-eval
- Resultados de la evaluación: https://github.com/PascalAI2024/ah-mechanic-eval/blob/main/results/summary.json
- Model card de AH-Mechanic-1-4B (prompts y herramienta de referencia): https://huggingface.co/ahtx/AH-Mechanic-1-4B
