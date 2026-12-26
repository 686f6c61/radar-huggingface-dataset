# zephyr-m/saltic-coder

## Resumen

Saltic Coder es un ajuste fino (v0.7) del modelo Gemma 4 E2B de Google, desarrollado por el usuario zephyr-m y publicado en Hugging Face bajo licencia Apache 2.0. Su propósito es generar código en Saltic, un lenguaje de programación compilado a código nativo que el propio autor mantiene en un repositorio de GitHub. El modelo está pensado para escribir programas en un lenguaje de muy baja difusión, donde el conocimiento no puede adquirirse por prompting: la sintaxis vive en los pesos del modelo.

Técnicamente es un modelo de unos 2 000 millones de parámetros (según la model card, «unos 2 000 millones de parámetros de trabajo») obtenido mediante QLoRA con Unsloth (rango 64) sobre la base instruida `unsloth/gemma-4-E2B-it`. El entrenamiento se realizó en una GPU T4 gratuita de Kaggle y combinó aprendizaje supervisado con autoaprendizaje GRPO, usando el compilador real de Saltic como señal de recompensa. Solo se distribuyen pesos en BF16 (GGUF) y un adaptador LoRA; el autor advierte explícitamente de que las cuantizaciones agresivas degradan la sintaxis del lenguaje.

El modelo es relevante como caso práctico de ajuste fino de bajo coste para lenguajes de programación de nicho, con un marco de evaluación verificado por el propio compilador (pass@1 y tasa de compilación) en lugar de evaluaciones humanas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Gemma 4 E2B); ajuste fino mediante QLoRA y GRPO |
| Parametros totales | No disponible (el recuento de parametros del repo no esta verificado) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Solo BF16 (GGUF nativo); el autor desaconseja cuantizaciones agresivas. `llama-quantize` puede generar otros formatos a partir del BF16 |
| Idiomas soportados | Ruso (ru) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (BF16) y adaptador LoRA |
| Modelo base | unsloth/gemma-4-E2B-it |
| Ajuste | QLoRA con Unsloth, rango r = 64; GRPO con TRL; autoaprendizaje en 2,5 h |
| Tamano del repositorio | 104,0 GB |
| Descargas | 2 396 |
| Fecha de creacion | 21 de diciembre de 2026 |
| Ultima actualizacion | 23 de diciembre de 2026 |

## Arquitectura y entrenamiento

El modelo parte de Gemma 4 E2B en su variante instruida (aproximadamente 2 000 millones de parámetros según la model card) y añade un adaptador LoRA de rango 64. El rango se subió de 16 (versiones v0.1 a v0.4) a 64 en v0.4-r64-sft y posteriormente a v0.7, ya que un rango mayor capturaba mejor la sintaxis del lenguaje destino. El adaptador LoRA se distribuye por separado en la carpeta `saltic-coder-gemma4-e2b-v0.7-lora/` para poder aplicarlo sobre la base o continuar el entrenamiento.

El proceso de entrenamiento pasó por fases bien documentadas. La v0.1 se entrenó con unos 200 000 líneas de código Saltic (4 466 ejemplos de «archivo» y «habilidad»). La v0.2 añadió 205 programas canónicos con salida vía `io.show` repetidos tres veces. La v0.3 incorporó autoaprendizaje GRPO con el compilador real como señal: 205 tareas y 408 correcciones basadas en errores de compilación, con la recompensa media subiendo de 0,44 a 0,62. Las versiones posteriores v0.4 a v0.7 refinaron el proceso con rondas de GRPO sobre versiones previas de Kaggle, y la v0.5 usó una adaptación r = 64 combinada con repetición de ejemplos antiguos para mitigar el olvido catastrófico. Todos los entrenamientos se realizaron en una única GPU T4 gratuita de Kaggle.

## Capacidades

- Generación de código en Saltic, un lenguaje compilado a código nativo del procesador.
- Conocimiento del lenguaje embebido en los pesos: no necesita documentación ni ejemplos en el contexto.
- Generación de programas con funciones, bucles, estructuras tipo Box, enums, manejo de errores y `rescue`.
- Cumplimiento de la convención de salida por impresión (`io.show`) que exige el banco de pruebas.
- Comprensión de instrucciones conversacionales en ruso e inglés.
- Generación de código a nivel de archivo completo y de «habilidad» puntual, según los ejemplos de entrenamiento.
- No se dispone de información sobre soporte de *tool calling*, agentes, visión o modo de razonamiento explícito.

## Casos de uso

- Educación y evaluación de lenguajes de programación: el modelo permite generar ejercicios y soluciones de referencia en Saltic, un lenguaje con escaso material didáctico público, sin necesidad de alimentar el contexto con manuales.
- Auditoría de código generado: al estar entrenado con el compilador real, sus salidas tienden a compilar (hasta un 89,3 % en la escala 1 del banco), lo que reduce el tiempo de revisión manual en un entorno con recursos limitados.
- Prototipado de herramientas internas en Saltic: un equipo que mantenga código en este lenguaje puede pedir utilidades pequeñas (funciones de cadena, aritmética, gestión de errores) y validarlas con el compilador, aprovechando que el modelo es local y no depende de API externa.
- Investigación en ajuste fino de bajo coste: el modelo, su adaptador LoRA y la serie completa de versiones con experimentos documentados sirven como referencia reproducible para estudiar el efecto del rango LoRA (16 frente a 64) y delautoaprendizaje GRPO con recompensa del compilador.
- Generación de código asistida en pipelines de CI/CD: el modelo puede integrarse como generador de parches o fragmentos de código, validando cada salida con el compilador antes de aceptarla, de modo que únicamente los fragmentos compilados pasan al repositorio.
- Aplicaciones bilingües ruso-inglés: la combinación ru/en permite atender a usuarios que trabajan con documentación en ruso y código fuente en inglés, con un solo modelo.
- Experimentación en demos locales: el archivo GGUF BF16 (8,7 GB) se puede cargar con `llama.cpp` en una máquina de escritorio, facilitando talleres y pruebas sin infraestructura externa.

## Benchmarks y rendimiento

Resultados declarados por el autor en el *model-index* de la model card (no verificados por un tercero), sobre el banco «Saltic bench, escala 1» con 14 tareas:

| Metrica | Valor |
|---|---|
| pass@1, % | 73,2 |
| pass@4, % | 78,6 |
| Tasa de compilacion (собирается), % | 89,3 |

El banco completo consta de 50 tareas (escala 1: 14; escala 2: 36). La model card informa de los siguientes resultados históricos del autor:

| Version | Resueltas: escala 1 · 50 | pass@1: escala 1 · 50 | Compila: escala 1 · 50 |
|---|---|---|---|
| v0.7 | 11 / 14 · 26 / 50 | 73 % · 42 % | 85 % (escala 1) |
| v0.6 | 12 / 14 · 25 / 50 | 79 % · 40 % | 88 % (escala 1) |
| v0.5 | 12 / 14 · 28 / 50 | 79 % · 44 % | 95 % · 77 % |
| v0.4 | 11 / 14 · 29 / 50 | 64 % · 41 % | 82 % · 78 % |
| v0.3 | 11 / 14 | 57 % | 86 % |
| v0.2 | 11 / 14 | 50 % | 73 % |
| v0.1 | 0 / 14 | 0 % | 39 % |
| Gemma 4 E2B base | 0 / 14 | 0 % | 0 % |

## Requisitos de hardware

- El archivo BF16 GGUF ocupa 8,7 GB; en BF16 una GPU con 16 GB de VRAM (por ejemplo, RTX 4060 Ti 16 GB, RTX 4080, RTX 4090) permite cargarlo completo.
- En una GPU de 12 GB o menos, cargar el BF16 completo requeriría descarga parcial; el autor recomienda no bajar por debajo de BF16 porque las cuantizaciones agresivas degradan la sintaxis de Saltic.
- En una T4 (16 GB) de Kaggle, el entrenamiento base funcionó en modo QLoRA, aunque para inferencia de BF16 en 16 GB conviene supervisar el consumo total con el contexto.
- Despliegue con `llama.cpp` (el archivo GGUF es compatible), con Ollama o mediante la carpeta LoRA cargada sobre la base en frameworks como Transformers. El autor apunta que el repo declara compatibilidad con *endpoints*.
- No se dispone de mediciones de latencia ni de caudal publicadas.

## Comparativa con modelos similares

| Modelo | Base | Tamano | Contexto | Licencia | Enfoque | Resultado en el banco Saltic |
|---|---|---|---|---|---|---|
| Saltic Coder v0.7 | unsloth/gemma-4-E2B-it | ~2 000 M (segun model card) | No disponible | Apache 2.0 | Ajuste fino para Saltic | pass@1 73,2 % (escala 1) |
| Gemma 4 E2B-it (base) | Google | ~2 000 M | No disponible | No disponible | Instrucciones generales | 0 % en el banco Saltic |
| Saltic Coder v0.5 | igual | igual | igual | Apache 2.0 | Igual | pass@1 79 % (escala 1), 44 % (50 tareas) |
| Saltic Coder v0.3 | igual | igual | igual | Apache 2.0 | Igual, r = 16 | pass@1 57 % (escala 1) |

No se dispone de información sobre modelos comparables de otras familias especializados en Saltic, dado que el lenguaje tiene una comunidad muy reducida y no existen otros modelos publicados para él en la información disponible. Las comparaciones entre versiones del propio modelo deben tomarse con cautela porque, como advierte la model card, las versiones v0.5, v0.6 y v0.7 se evaluaron sobre conjuntos distintos de tareas en el banco.

## Limitaciones y advertencias

- El modelo solo genera código en Saltic, un lenguaje muy poco extendido; no sirve como asistente general de programación.
- El autor advierte de que las cuantizaciones agresivas (por ejemplo, 4 bits) hacen que el modelo confunda la sintaxis: la versión oficial es BF16 y cualquier compresión debería validarse con el compilador.
- Riesgo de olvido catastrófico entre versiones: la model card documenta tareas que se pierden al subir de versión (`reverse`, `primes`, `tribonacci`, `battery`, entre otras).
- Los resultados del banco son autoinformados y no han sido verificados de forma independiente (`verified: false`); el banco consta de 14 a 50 tareas y puede no ser representativo de programas más complejos.
- El tamaño real de los pesos no está verificado y no debe inferirse del recuento de parámetros; el repositorio ocupa 104 GB e incluye múltiples versiones y gráficos.
- El entrenamiento se realizó en una T4 de Kaggle con ajustes manuales e incidentes documentados (por ejemplo, la v0.4 se entrenó sin querer sobre r = 16), lo que complica la reproducción exacta de las versiones intermedias.
- No hay datos sobre contexto máximo, idiomas de razonamiento fuera de ruso e inglés ni evaluación de sesgos; conviene limitar su uso a dominios acotados.
- Licencia Apache 2.0: el uso comercial está permitido siempre que se respeten las condiciones de la licencia; no obstante, no consta una revisión legal de la base Gemma 4.
- El modelo se publicó en diciembre de 2026 y no tiene «likes» ni evaluaciones de terceros, por lo que su madurez para producción no está contrastada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zephyr-m/saltic-coder
- Repositorio de Saltic: https://github.com/zephyr-m/saltic
- Versión v0.6: https://huggingface.co/Zephyr-M/saltic-coder/tree/v0.6
- Versión v0.5: https://huggingface.co/Zephyr-M/saltic-coder/tree/v0.5
- Versión v0.4: https://huggingface.co/Zephyr-M/saltic-coder/tree/v0.4
- Versión v0.4-r64-sft: https://huggingface.co/Zephyr-M/saltic-coder/tree/v0.4-r64-sft
- Versión v0.3: https://huggingface.co/Zephyr-M/saltic-coder/tree/v0.3
- Versión v0.2: https://huggingface.co/Zephyr-M/saltic-coder/tree/v0.2
- Grafico v0.7: https://huggingface.co/Zephyr-M/saltic-coder/resolve/main/charts/saltic-coder-gemma4-e2b-v0.7.png
- Grafico v0.4: https://huggingface.co/Zephyr-M/saltic-coder/resolve/main/charts/saltic-coder-gemma4-e2b-v0.4.png
- Grafico v0.3: https://huggingface.co/Zephyr-M/saltic-coder/resolve/main/charts/saltic-coder-gemma4-e2b-v0.3.png
- Grafico v0.2: https://huggingface.co/Zephyr-M/saltic-coder/resolve/main/charts/saltic-coder-gemma4-e2b-v0.2.png
- Modelo base: https://huggingface.co/unsloth/gemma-4-E2B-it
