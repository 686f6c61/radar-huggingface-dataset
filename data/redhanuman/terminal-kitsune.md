# Redhanuman/terminal-kitsune

## Resumen

Terminal Kitsune es un modelo de lenguaje de 44,5 millones de parámetros (aproximadamente 45 MB en su empaquetado cuantizado) entrenado desde cero por el desarrollador independiente Redhanuman. Su tarea es la traducción de lenguaje natural a comandos de shell: el usuario describe en inglés lo que quiere hacer y el modelo devuelve el comando correspondiente para bash, git, PowerShell y otros entornos. Resuelve un problema muy concreto, el de recordar sintaxis de terminal, con un enfoque radicalmente distinto al de los asistentes basados en modelos grandes en la nube: inferencia local, sin GPU y sin servidor.

La relevancia del modelo está en su planteamiento de despliegue. Funciona íntegramente en una pestaña de navegador mediante JavaScript y WebAssembly, o en una terminal con Node 18 o superior, sin enviar datos a ningún servidor. Se apoya en los conjuntos de datos NL2SH-ALFA, NL2CMD y bash-commands-dataset, y complementa la generación con un índice de búsqueda sobre las páginas de manual de tldr-pages. La arquitectura concreta no está detallada en la información disponible; el autor solo indica que fue entrenado desde cero en una máquina de 4 núcleos.

El modelo se presenta con expectativas calibradas por el propio autor: es fiable en tareas cotidianas (instalar paquetes, operaciones con ficheros, git habitual) y poco fiable en comandos poco frecuentes, donde acierta entre el 14 % y el 25 % de las veces de forma exacta. Está publicado bajo licencia MIT y solo declara soporte de inglés.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (transformer entrenado desde cero, según el autor) |
| Parámetros totales | 44.543.808 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Modelo empaquetado cuantizado (formato binario propio `kitsune.bin`); tipos concretos no disponibles |
| Idiomas soportados | Inglés |
| Licencia | MIT |
| Formato de pesos | safetensors (repo) y binario empaquetado propio para inferencia en navegador y terminal |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo: el autor solo indica que es un modelo de lenguaje entrenado desde cero y que el paquete de inferencia se ejecuta en JavaScript y WebAssembly. El tamaño de 44,5 millones de parámetros lo sitúa en la categoría de modelos minúsculos, pensados para ejecución en CPU y en el navegador, no para razonamiento general.

El entrenamiento se realizó en una máquina cloud de 4 núcleos los días 5 y 6 de diciembre de 2026, según las fechas de medición que reporta el autor. Los datos proceden de tres conjuntos públicos: westenfelder/NL2SH-ALFA, TRamesh2/NL2CMD y aelhalili/bash-commands-dataset, complementados con ejemplos de tldr-pages. El autor menciona que los ajustes de inferencia se eligieron sobre peticiones de práctica excluidas del entrenamiento y que parte de los ejemplos de tldr-pages se reservaron para evaluación. No se documentan fases de RLHF, DPO ni datos de entrenamiento en número de tokens.

Una innovación destacable es el motor de inferencia: además de la respuesta principal, muestra hasta tres alternativas ("tails") en los puntos donde el modelo dudó más, una lectura en lenguaje natural del comando elegido generada por el mismo modelo en sentido inverso, marcadores de posición al estilo tldr-pages para valores ausentes y una palabra de confianza (sure, unsure, guessing). Las advertencias de seguridad se aplican por reglas fijas, no por el modelo.

## Capacidades

- Generación de comandos de shell a partir de descripciones en inglés para cinco sistemas: Ubuntu/Debian, Fedora, Arch, macOS y Windows (apt, dnf, pacman, brew y winget).
- Generación de comandos git, incluida la interpretación de peticiones como deshacer un commit conservando cambios.
- Generación de comandos PowerShell.
- Explicación inversa: dado un comando, devuelve una lectura en lenguaje natural.
- Marcadores de posición `{{placeholder}}` para valores omitidos en la petición.
- Salida con alternativas (hasta tres) cuando el modelo duda entre continuaciones.
- Palabra de confianza por respuesta (sure, unsure, guessing).
- Búsqueda en las páginas de manual de tldr-pages incluida, independiente del modelo, que muestra las líneas documentadas más cercanas a la petición.
- Advertencias de seguridad por reglas fijas para operaciones destructivas (borrado de discos, `rm` sobre `/` o `~`, force push, `curl | sh`).
- Ejecución en navegador (JavaScript y WebAssembly) y en terminal con Node 18 o superior, sin GPU ni servidor.
- No soporta tool calling, agentes, visión ni audio según la información disponible.

## Casos de uso

- Asistencia en terminal para desarrolladores: el usuario describe en inglés lo que quiere hacer y obtiene el comando para su sistema, con la lectura en lenguaje natural como verificación; encaja en flujos donde no se quiere enviar información a servicios externos.
- Documentación interactiva en sitios web: copiando `index.html`, `kitworker.js`, `kitsune.bin` y `manual.json` a cualquier alojamiento web se ofrece un traductor de lenguaje natural a comandos que corre en la pestaña del visitante, sin backend.
- Formación y onboarding: la función de explicar un comando permite a personas que aprenden terminal entender qué hace una línea antes de ejecutarla, con la ventaja de que todo ocurre en local.
- Entornos con requisitos de privacidad: al no salir nada de la máquina, es apto para terminales de trabajo con políticas que prohíben enviar comandos o rutas a servicios en la nube.
- Herramientas de línea de comandos: integrable en un script de Node 18 que consulte al modelo para sugerir comandos en un CLI propio o en un asistente de shell.
- Gestión de git en equipos: peticiones habituales como deshacer un commit, ver el historial de un fichero o crear una rama se resuelven con comandos correctos en torno al 88 % de las veces según las mediciones del autor.
- Soporte multiplataforma: con un único interruptor se obtiene el equivalente del comando en cinco sistemas, útil en documentación y guías que cubren Linux, macOS y Windows.

## Benchmarks y rendimiento

Resultados publicados por el autor, medidos sobre el modelo empaquetado de 45 MB con los ajustes de serie del motor:

| Prueba | Peticiones | Exacto | Exacto, respuesta o alternativa | Herramienta correcta (git: subcomando correcto) |
|---|---|---|---|---|
| Peticiones cotidianas, redacción nueva | 67 | 86,6 % | 88,1 % | 94,0 % |
| Peticiones cotidianas, redacción cercana a práctica | 57 | 89,5 % | 93,0 % | 94,7 % |
| Peticiones git (conjunto público, nunca entrenado) | 1.050 | 25,0 % | 27,7 % | 56,6 % |
| NL2SH-ALFA test (bash verificado a mano, difícil) | 300 | 17,7 % | 20,7 % | 75,3 % |
| Ejemplos de manual reservados del entrenamiento | 360 | 14,2 % | 18,3 % | 87,8 % |

El autor advierte que la métrica "exacto" subestima el rendimiento, porque muchos comandos distintos resuelven la misma tarea, y que no se ejecutó ningún comando para verificar su comportamiento real. No se publican resultados de MMLU, HumanEval ni GSM8K.

## Requisitos de hardware

- Inferencia en CPU: el modelo empaquetado ocupa aproximadamente 45 MB y se ejecuta en una máquina de 4 núcleos, sin GPU.
- VRAM: no requiere GPU; no se dispone de cifras de VRAM porque la inferencia es en CPU y en navegador.
- GPU recomendadas: no aplica.
- Cabe en cualquier GPU de consumo, y de hecho en cualquier ordenador con navegador moderno o Node 18 o superior.
- Despliegue: navegador (JavaScript y WebAssembly mediante `kitworker.js`) o terminal con Node 18 o superior (`node kitsune.js`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Ejecución local sin GPU |
|---|---|---|---|---|---|
| Terminal Kitsune | 44,5 M | No disponible | NL a comando de shell | MIT | Sí (navegador y Node) |
| Modelos tipo Qwen2.5-Coder pequeños | 0,5 B a 1,5 B | 32.768 tokens (versiones pequeñas) | Código general y shell | Apache 2.0 | Sí, con llama.cpp u Ollama |
| Modelos tipo Llama 3.2 pequeños | 1 B a 3 B | 128.000 tokens | Propósito general | Licencia comunitaria de Llama | Sí, con llama.cpp u Ollama |

No se dispone de datos de benchmarks comparativos directos entre Terminal Kitsune y estas alternativas en la información proporcionada. La comparación se limita a tamaño, licencia y modo de despliegue.

## Limitaciones y advertencias

- Rendimiento bajo en comandos poco frecuentes: solo entre el 14 % y el 25 % de acierto exacto en conjuntos públicos difíciles, según el propio autor.
- Solo inglés: no se declara soporte de castellano ni de otros idiomas.
- No se ejecutó ningún comando para verificar que la respuesta hace lo que el usuario espera; la métrica de exactitud compara texto, no comportamiento.
- Riesgo de alucinación en sintaxis de comandos raros o inexistentes; el autor recomienda usar la respuesta como pista y consultar las líneas de manual mostradas.
- Las advertencias de seguridad se aplican por reglas fijas y pueden no cubrir todas las operaciones destructivas.
- La palabra de confianza (sure, unsure, guessing) tiene un valor medido limitado; el autor remite a sus tablas para calibrarla.
- Contexto máximo no documentado, lo que dificulta planificar peticiones largas o conversaciones multi-turno.
- Licencia MIT: permite uso comercial, pero el modelo se distribuye sin garantías y con calidad muy dependiente del caso de uso.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que sugiere poca validación externa independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Redhanuman/terminal-kitsune
- Demo Space: https://huggingface.co/spaces/Redhanuman/terminal-kitsune
- Dataset NL2SH-ALFA: https://huggingface.co/datasets/westenfelder/NL2SH-ALFA
- Dataset NL2CMD: https://huggingface.co/datasets/TRamesh2/NL2CMD
- Dataset bash-commands-dataset: https://huggingface.co/datasets/aelhalili/bash-commands-dataset
- Dataset git-natural-language-commands: https://huggingface.co/datasets/burak29/git-natural-language-commands
- Referencia arXiv citada en las etiquetas: arxiv:2502.06858
