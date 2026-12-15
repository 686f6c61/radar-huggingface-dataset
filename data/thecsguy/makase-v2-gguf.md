# thecsguy/makase-v2-GGUF

## Resumen

Makase 135M v2 es un modelo de lenguaje especializado y extremadamente compacto, derivado de SmolLM2-135M de HuggingFaceTB, desarrollado por thecsguy como motor de traducción de lenguaje natural a acciones de escritorio para el entorno Linux Omarchy (basado en Hyprland). No es un modelo conversacional generalista: su única función es convertir una petición del usuario en una a tres instrucciones cortas de una lista cerrada de comandos, atajos de teclado, ajustes del sistema y acciones de menú.

El modelo parte de SmolLM2-135M (109,7 millones de parámetros en los pesos), reduce su vocabulario de 49.152 a 6.144 tokens y afina todos los pesos sobre aproximadamente 496.000 ejemplos. Se promedian cinco ejecuciones de entrenamiento en un único conjunto de pesos, que después se cuantiza a Q4_0, produciendo un archivo GGUF de 64 MB ejecutable en CPU.

Su relevancia radica en que demuestra que un modelo de 135 millones de parámetros, con vocabulario reducido y decodificación restringida por gramática, puede resolver una tarea de interfaz de usuario con precisión superior al 99 % en los conjuntos de evaluación publicados, ocupando 64 MB y funcionando sin GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de SmolLM2-135M) |
| Parametros totales | 109.742.400 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_0 (unico archivo publicado) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer decoder-only de SmolLM2-135M, pero con el vocabulario recortado de 49.152 a 6.144 tokens, lo que reduce el tamaño de la matriz de embeddings y acelera la generación. Todos los pesos se afinan sobre aproximadamente 496.000 ejemplos de pares petición-acción. Para reducir la varianza del ajuste, se promedian cinco ejecuciones de entrenamiento independientes en un único conjunto de pesos, que posteriormente se cuantiza a Q4_0.

El entrenamiento no emplea RLHF ni DPO según la información disponible. La innovación principal no está en la arquitectura sino en el sistema de decodificación: el binario Makase 0.4 decodifica bajo una gramática construida dinámicamente a partir de la lista de permitidos de comandos, los temas y fuentes instalados en la máquina y las palabras de la propia petición del usuario. Esta gramática restringe la salida a las formas válidas (comandos `C`, entradas de menú `M`, atajos `Bw`/`Bl`/`Bt`/`Bk`/`Bd`/`Br`, eliminación `U`, ajustes `S`, autostart `A`, preguntas `Q` y derivaciones `H`). Sin la gramática, el modelo puede escribir mal nombres que nunca ha visto. El formato de respuesta v2 reduce la longitud media de 13,0 a 6,7 tokens por respuesta respecto a la versión JSON anterior.

## Capacidades

- Traducción de lenguaje natural a comandos de escritorio: convierte peticiones como "move the bar to the bottom" en `C bar position bottom`.
- Cobertura de 62 reglas de comandos `omarchy`, 214 entradas del menú Omarchy y 61 ajustes de Hyprland y del escritorio.
- Generación de atajos de teclado con destino tipado: web app, programa, programa de terminal, lanzador de Omarchy, menú, panel, pulsación de tecla, acción de ventana (58 disponibles) o comando de la lista de permitidos.
- Gestión de ajustes: cambios a valor exacto, cambios relativos (por ejemplo "up 50%") o restablecimiento al valor por defecto.
- Entradas de autostart (inicio de programas al iniciar sesión).
- Preguntas de aclaración: 27 preguntas fijas cuando la petición omite un detalle.
- Derivaciones: 8 motivos fijos cuando la petición es legítima pero queda fuera del alcance de Makase.
- Límite de tres cambios por petición; cuatro o más devuelven la derivación "Makase makes up to three changes at a time."
- No soporta tool calling genérico, ni agentes multi-paso, ni visión, ni audio, ni modo de razonamiento explícito. No es un modelo de chat.

## Casos de uso

- Configuración del escritorio Omarchy mediante lenguaje natural: el usuario escribe "tokyo night" y el modelo devuelve `C theme set Tokyo Night`, que el binario Makase ejecuta. Es el caso de uso central para el que fue entrenado.
- Creación de atajos de teclado: "super shift y opens youtube" se traduce en `Bw SUPER+SHIFT+Y|youtube`, con el destino validado contra las palabras de la petición y la gramática.
- Ajuste de parámetros del sistema: "increase the mouse speed by 50%" produce `S input.sensitivity up 50%`, aplicando un cambio relativo sobre uno de los 61 ajustes cubiertos.
- Gestión de recordatorios: "remind me in 10 min to call mom" genera `C reminder 10 call mom`, con el texto del recordatorio restringido a una secuencia de palabras de la petición.
- Instalación y desinstalación de aplicaciones de la lista permitida: "install zed" devuelve `M install.editor.zed`, abriendo la entrada correspondiente del menú Omarchy.
- Fijado de aplicaciones en el dock: "pin gimp" devuelve `Bl SUPER+G|gimp`, validando que el nombre de la aplicación aparezca en la petición.
- Ejecución de comandos de la lista de permitidos desde un atajo: "ctrl-a go to beginning of line" produce `Bk CTRL+A|HOME`, enlazando una tecla con otra pulsación.
- Integración en plugins de escritorio: el comando `omarchy plugin add ... --enable` instala Makase y descarga el modelo automáticamente, sin que el usuario tenga que obtener el archivo GGUF por su cuenta.

## Benchmarks y rendimiento

Los resultados publicados se midieron a través del binario Makase 0.4 con la gramática activada y comparan el modelo de 64 MB (v2) con el modelo de 105 MB de Makase 0.3.2. Una fila solo cuenta si la respuesta completa coincide.

| Test | Filas | 64 MB (v2) | 105 MB (v0.3.2) |
|---|---|---|---|
| Quinto conjunto manuscrito | 140 | 139 | 140 |
| Cuarto conjunto manuscrito | 131 | 129 | 128 |
| Tercer conjunto manuscrito | 114 | 111 | 111 |
| Segundo conjunto manuscrito | 176 | 175 | 174 |
| Primer conjunto manuscrito | 191 | 190 | 186 |
| Todos los cinco conjuntos | 752 | 744 | 739 |
| Nombres no vistos | 420 | 420 | 420 |
| Filas generadas retenidas | 600 | 599 | 597 |
| Nombres no vistos, segundo conjunto | 420 | 420 | 420 |
| Recordatorios con tareas no vistas | 120 | 120 | 120 |
| Filas generadas retenidas, segundo conjunto | 1.200 | 1.191 | 1.190 |

Advertencia del autor: la columna de 64 MB incluye el binario y el modelo juntos; el binario 0.4 aplica tres reglas que modifican la respuesta después de que el modelo la escriba o responden en su lugar (por ejemplo, convertir en web app una tecla asociada a un sitio conocido o considerar programa de terminal solo cuando la petición lo indica o el programa está en una lista de 128 conocidos).

## Requisitos de hardware

- VRAM estimada: no requiere GPU. El archivo GGUF Q4_0 ocupa 64 MB y está pensado para ejecutarse en CPU.
- GPU recomendadas: no aplica; cualquier GPU capaz de ejecutar llama.cpp puede usarlo, pero no es necesario.
- Cabe en cualquier equipo, incluidos sistemas embebidos y máquinas sin GPU dedicada.
- Opciones de despliegue: llama.cpp y el binario Makase 0.4 (que construye el prompt, la gramática y el parser de respuesta). No se documentan despliegues con vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles como cifras absolutas. El autor indica que la respuesta media pasó de 13,0 a 6,7 tokens, lo que reduce el tiempo de respuesta aproximadamente a un tercio respecto a la versión anterior.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Makase 135M v2 | 109,7 M | No disponible | Traducción NL a acciones de escritorio Omarchy | Apache 2.0 | GGUF Q4_0, 64 MB |
| Makase 135M v1 (0.3.2) | No disponible | No disponible | Igual, salida en JSON | Apache 2.0 | GGUF, 105 MB, repo thecsguy/makase-GGUF |
| SmolLM2-135M | 135 M | No disponible | Generación de texto general en inglés | Apache 2.0 | Hugging Face, safetensors y GGUF |

Makase v2 es una especialización de SmolLM2-135M: frente al modelo base, reduce el vocabulario, afina todos los pesos y añade decodificación restringida por gramática, a costa de perder cualquier capacidad conversacional general. Frente a Makase v1, reduce el tamaño de 105 MB a 64 MB, acorta las respuestas de 13,0 a 6,7 tokens y mejora ligeramente la precisión agregada (744/752 frente a 739/752 en los cinco conjuntos manuscritos).

## Limitaciones y advertencias

- No es un modelo de chat: responde a cualquier entrada con una a tres líneas de acción y solo fue entrenado para eso. No debe usarse para generación de texto libre, razonamiento, código ni matemáticas.
- Solo soporta inglés. Las peticiones en otros idiomas no están cubiertas.
- Depende críticamente de la gramática del binario Makase 0.4: sin ella puede escribir mal nombres que nunca ha visto. Los benchmarks publicados se midieron con la gramática activada.
- La columna de 64 MB en los benchmarks incluye reglas post-procesado del binario, por lo que la precisión no es atribuible únicamente al modelo.
- El formato de respuesta v2 no es compatible con binarios Makase anteriores a 0.4, que esperan JSON.
- Límite duro de tres cambios por petición; cuatro o más devuelven una derivación fija.
- El alcance está acotado a 62 comandos `omarchy`, 214 entradas de menú y 61 ajustes de Hyprland/escritorio; cualquier petición fuera de ese ámbito recibe una de las 8 derivaciones fijas.
- Riesgo de alucinación en nombres no vistos mitigado por la gramática, pero no eliminado en ausencia de ella.
- Licencia Apache 2.0, sin restricciones conocidas para uso comercial.
- El repositorio tiene 452 descargas y 0 likes en el momento de la consulta; es un proyecto de nicho con mantenimiento dependiente de un único autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thecsguy/makase-v2-GGUF
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-135M
- Repositorio Makase: https://github.com/itsthecsguy/makase
- Plugin Omarchy: https://github.com/itsthecsguy/omarchy-makase
- Versión anterior del modelo: https://huggingface.co/thecsguy/makase-GGUF
