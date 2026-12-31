# qaz1029/PicoMathCalculator-1M

## Resumen

PicoMath Calculator es un modelo transformer decoder-only de menos de un millón de parámetros (844.048 en su variante estándar) desarrollado por el usuario de Hugging Face qaz1029, con código asociado en el repositorio GitHub de Sharar12. Su tarea no es resolver matemáticas, sino traducir peticiones matemáticas en lenguaje natural (en inglés) a comandos fijos de una calculadora determinista construida sobre SymPy, mpmath, SciPy, NetworkX y Matplotlib. El modelo actúa como capa de interpretación de lenguaje; la exactitud numérica la garantiza la herramienta simbólica.

La relevancia del proyecto es metodológica: demuestra que con 844.048 parámetros, un vocabulario de caracteres más 20 tokens numéricos (`N1`…`N20`) y contexto máximo de 512 tokens se puede cubrir un conjunto de 99 comandos si se delega el cálculo en herramientas deterministas y se ocultan los números antes de traducir. El pipeline esboza una arquitectura text-to-command, un patrón cada vez más habitual para reducir el tamaño del modelo y eliminar errores de transcripción de cifras.

El modelo se distribuye con licencia MIT, en formato de checkpoints PyTorch, con seis etapas de entrenamiento incluidas (`checkpoint_stage1.pt` a `checkpoint_stage6.pt`, siendo la sexta el modelo completo). El repo tiene 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (request + `<sep>` + command en una sola secuencia, pérdida solo en tokens de comando) |
| Parametros totales | 844.048 (variante estándar); 817.616 en variante looped |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (longitud máxima) |
| Tipos de cuantizacion | No disponible (solo se documenta entrenamiento e inferencia en bf16) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | Checkpoints PyTorch (`.pt`), un archivo por etapa |

## Arquitectura y entrenamiento

Decoder-only transformer con tokenización a nivel de carácter más 20 tokens numéricos reservados (`N1`…`N20`) y símbolos de control. Configuración estándar: anchura 128, 5 capas, 4 cabezas de atención y feed-forward de 336 neuronas. Variante opcional`--looped`: anchura 160, 3 bloques reutilizados 3 veces, 5 cabezas y feed-forward de 432, con 817.616 parámetros. En código se impone un tope duro de 1.000.000 de parámetros.

Los datos son 100.000 muestras sintéticas generadas desde 104 plantillas que cubren los 99 comandos, con un 10% aproximado de casos `unsupported`/`ask`, y ruido de erratas, mayúsculas y operadores. El reparto queda en 88.799 ejemplos de entrenamiento, 11.183 de validación y 288 de test humano bloqueado y nunca visto en entrenamiento. La validación retiene plantillas completas. Cada comando generado se verifica ejecutándolo contra la calculadora. Las palabras numéricas se convierten a dígitos por reglas antes de ocultar los números.

El entrenamiento es solo en GPU con autocast bf16, AdamW (lr 1e-3 con 500 pasos de warmup y decaimiento coseno), weight decay 0.1 y grad-clip 1.0, con parada temprana al alcanzar `val_acc` de 1.0000. El currículo es por etapas: stage1 cubre cálculo, porcentaje, raíz, cambio, divmod, redondeo y dígitos; stage2 teoría de números; stage3 álgebra y ecuaciones; stage4 trigonometría y cálculo; stage5 sumas, transformadas, matrices y vectores; stage6 geometría, estadística, probabilidad, optimización, lógica, unidades, dinero y gráficas. No se documenta uso de RLHF ni DPO.

Un componente clave es la ocultación de números: la petición "what is 25% of 840" se convierte en "what is N1% of N2", el modelo emite `percent N1, N2` y luego se restauran las cifras, de modo que un modelo diminuto no puede transcribir mal un número largo.

## Capacidades

- Traducción de peticiones matemáticas en inglés a comandos de calculadora en formato `verbo arg1, arg2`, con 99 comandos disponibles.
- Generación de texto autoregresiva greedy orientada a comandos, con tokens numéricos reservados y tokens de control.
- Tres rutas de entrada: comando fijo directo a la herramienta, matemática plana (`2x+5=15`, `√50`) resuelta por lector basado en reglas, y texto en inglés resuelto por el modelo.
- Cobertura de dominios matemáticos: cálculo, porcentajes, raíces, redondeo, teoría de números, álgebra y sistemas de ecuaciones, cálculo diferencial e integral, EDO, gradiente y rotacional, sumas, transformadas, matrices, vectores, geometría, estadística, probabilidad, optimización, lógica, unidades, dinero y gráficas.
- Detección de entradas no soportadas mediante las etiquetas `unsupported` y `ask`.
- Manejo de erratas, variaciones de mayúsculas y ruido de operadores en la petición.
- Conversión de números escritos en palabras a dígitos mediante reglas previas a la ocultación.
- No dispone de tool calling generalista, capacidades de agente, visión, audio ni modo de razonamiento extendido; su única salida útil es un comando de calculadora.

## Casos de uso

- Calculadora educativa en inglés: un asistente de aula recibe "what is 25% of 840" y devuelve la respuesta exacta delegando en SymPy. El modelo de 844.048 parámetros se ejecuta en CPU o en cualquier GPU modesta, lo que permite desplegarlo en entornos escolares sin infraestructura dedicada.
- Resolución simbólica exacta de ecuaciones y sistemas: peticiones como "solve x^2-5x+6=0" se traducen al comando `solve` y se resuelven con SymPy, evitando alucinaciones numéricas típicas de modelos generativos.
- Preprocesado de lenguaje natural en pipelines de datos científicos: normalizar consultas matemáticas heterogéneas (porcentajes, raíces, factoriales) a un formato canónico de comando antes de alimentar una herramienta de cálculo o un sistema de evaluación.
- Capa de interpretación para asistentes de voz o chat con transcripción imperfecta: la tolerancia a erratas, mayúsculas y ruido de operadores está diseñada para absorber texto de ASR, y la ocultación de cifras evita errores de transcripción de números largos.
- Análisis simbólico en notebooks o scripts de exploración: derivadas, integrales, límites, EDO, gradientes, rotacionales o transformadas se invocan desde una frase en inglés y se ejecutan en un subproceso con límite de 10 segundos y tope de memoria de aproximadamente 1 GB.
- Generación de gráficas desde lenguaje: los comandos de plot de la etapa 6 permiten convertir instrucciones textuales en llamadas a Matplotlib, útil para prototipos de visualización rápida o herramientas internas de informes.
- Motor de evaluación para investigaciones sobre modelos ultrapequeños: el proyecto incluye 288 casos de test humano bloqueado y validación por plantillas, lo que lo convierte en un banco reproducible para estudiar currículos por etapas y ocultación de números en modelos text-to-command.
- Seguridad en plataformas de cálculo: al no ejecutar texto del usuario y construir las expresiones desde una lista blanca, el conjunto es adecuado para servicios públicos o educativos donde se recibe entrada no confiable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente menciona un umbral de parada temprana por exact-match (`val_acc` = 1.0000) sobre su propio conjunto de validación, sin cifras finales reproducidas en la información proporcionada.

## Requisitos de hardware

- Parámetros: 844.048 (estándar) o 817.616 (looped), es decir, menos de un millón de pesos; en float32 ocupan unos 3,4 MB.
- VRAM estimada para inferencia: muy reducida, del orden de decenas de megabytes incluyendo activaciones y grafo de cómputo; el propio entrenamiento se desarrolló en una RTX 5070 Ti Laptop con 12 GB, pero ese requisito corresponde al entorno de desarrollo (torch cu128), no a la inferencia del modelo.
- GPUs recomendadas: cualquier GPU NVIDIA con CUDA, desde una RTX con pocos GB; el script `scripts/verify_gpu.py` comprueba CUDA y bf16. Al ser un modelo de menos de 1M de parámetros, también es viable en CPU para inferencia puntual.
- CPU y consumer GPU: cabe holgadamente en cualquier GPU de consumo y en Raspberry Pi o portátiles sin GPU; el cuello de botella real es el subproceso de cálculo (SymPy/mpmath/Matplotlib), no el modelo.
- Opciones de despliegue: el proyecto documenta un subproceso worker con límite de 10 segundos y JobObject de memoria de aproximadamente 1 GB; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, y los pesos se distribuyen solo como checkpoints `.pt` de PyTorch.
- Latencia y throughput: no se han publicado cifras medidas, pero el coste dominante será el arranque del subproceso y la evaluación simbólica, no la generación del transformer.
- Entorno declarado: Python 3.11, scripts PowerShell (`setup.ps1` y `env.ps1`), directorio de cachés y virtualenv dentro del proyecto.

## Comparativa con modelos similares

No se dispone de modelos comparables documentados en la información proporcionada: el proyecto no cita alternativas en su categoría de text-to-command con 99 comandos y menos de un millón de parámetros.

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PicoMath Calculator 1M | 844.048 (817.616 looped) | 512 tokens | Text-to-command en inglés con backend SymPy/mpmath/SciPy/NetworkX/Matplotlib | MIT | Hugging Face + GitHub |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Solo entiende inglés (`en`); peticiones en otros idiomas no están cubiertas por el entrenamiento ni por el tokenizador.
- El modelo no calcula: si el comando emitido es incorrecto o cae fuera de los 99 comandos, la respuesta falla; las cifras dependen por completo de la herramienta determinista.
- Contexto máximo de 512 tokens, suficiente para peticiones cortas pero insuficiente para enunciados de problemas extensos.
- Se apoya en la ocultación de números y en la conversión de palabras numéricas por reglas; cualquier cifra no detectada por esas reglas podría no ocultarse y quedar expuesta a errores de transcripción.
- La model card lista "Known limits" justo al final del apartado "Status & limitations", pero ese listado está cortado en la información disponible, por lo que no se puede detallar su contenido.
- Que el umbral de parada sea `val_acc` de 1.0000 sobre plantillas y casos sintéticos no implica rendimiento equivalente en texto real de usuario; el conjunto de test humano bloqueado cuenta con 288 ejemplos y no se reporta su rendimiento.
- Licencia MIT, que permite uso comercial sin restricciones, siempre que se conserve el aviso de copyright y permisos.
- La ejecución de cálculos se aísla en un subproceso con timeout de 10 segundos y tope de memoria de aproximadamente 1 GB; trabajos grandes (factorial de mil millones, potencias gigantes) se bloquean y devolverán error o etiqueta `unsupported`.
- Dependencias pesadas en el backend (SymPy, mpmath, SciPy, NetworkX, Matplotlib) y configuración mediante PowerShell, lo que dificulta su uso directo en Linux sin adaptar los scripts.
- Repositorio sin descargas ni likes en el momento de la consulta; no hay señales de adopción comunitaria ni de mantenimiento continuado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/qaz1029/PicoMathCalculator-1M
- Código fuente en GitHub: https://github.com/Sharar12/PicoMathCalculator-1M
