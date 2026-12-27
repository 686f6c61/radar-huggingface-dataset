# Pranav-fscty/stripped-binary-name-recovery-0.5b

## Resumen
`stripped-binary-name-recovery-0.5b` es un ajuste fino mediante LoRA de Qwen2.5-Coder-0.5B-Instruct, publicado por Pranav-fscty, cuyo único cometido es proponer un nombre en `snake_case` para una función extraída del pseudocódigo de un binario sin símbolos. El modelo recibe la pseudocódigo de Ghidra de una función, junto con las importaciones que invoca y las cadenas de texto a las que hace referencia, y devuelve un nombre descriptivo. Está pensado para asistir en ingeniería inversa de programas C compilados para x86-64 Linux: triaje, análisis de malware, investigación de vulnerabilidades y auditoría de firmware.

Se trata de un modelo de 0.5B parámetros derivado de una base instruct de código, con un contexto de 1024 tokens para el pseudocódigo (el resto se trunca). Su relevancia práctica radica en que puede ejecutarse en CPU de portátil y se integra directamente en Ghidra mediante un plugin que renombra funciones cuando la confianza supera un umbral. El autor es explícito sobre una limitación estructural: buena parte de su acierto consiste en copiar nombres que aún aparecen en cadenas de `assert` o de log; cuando esa pista no existe, la fiabilidad cae drásticamente.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only; ajuste fino LoRA sobre Qwen2.5-Coder-0.5B-Instruct |
| Parametros totales | 0.5B (según modelo base; dato no verificado en el repositorio) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | Pseudocódigo limitado a 1024 tokens; límites completos del prompt en `export_config.yaml` |
| Tipos de cuantizacion | Q8_0 (GGUF, 506 MiB); variantes GGUF adicionales no detalladas en la información disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adapter LoRA PEFT en `adapter/`) y GGUF (`namerec-large_full-q8_0.gguf`) |

## Arquitectura y entrenamiento
Arquitectura transformer decoder-only propia de la familia Qwen2.5-Coder-0.5B-Instruct, adaptada con un ajuste fino LoRA (PEFT) sobre el modelo base. Las etiquetas (el nombre real de cada función) proceden de los binarios no strippeados de los proyectos de origen. El corpus de entrenamiento consta de 44 022 funciones extraídas de 140 proyectos C de código abierto con licencias permisivas o dominio público, compilados con gcc y clang en los niveles O0 y O2, eliminados los símbolos y decompilados con Ghidra 12.2.

No se detalla en la información disponible el número de tokens de entrenamiento, la composición completa del dataset más allá de lo anterior, ni si se empleó RLHF o DPO; el propio modelo base sí incorpora fases de alineación, pero no se especifica cómo afectan al ajuste fino. La innovación técnica relevante no está en la arquitectura sino en el flujo de evaluación y despliegue: se define un esquema de prompting fijo (mensaje de sistema y de usuario) con decodificación greedy y `repetition_penalty` de 1.05, y se ha calibrado un umbral de confianza (media del log-probabilidad de los tokens del nombre) fijado en -0.778 para Q8_0 en llama.cpp.

## Capacidades
- Generación de nombres en `snake_case` para funciones a partir de pseudocódigo de Ghidra.
- Incorporación de contexto auxiliar: importaciones llamadas y cadenas referenciadas por la función.
- Detección implícita de nombres presentes en cadenas de texto del binario (asserts, logs), donde precision alcanza el 95,7 % en validación.
- Inferencia en CPU de portátil con llama.cpp.
- Integración con Ghidra mediante el script `RenameFunctions.java`, que renombra funciones por encima del umbral y conserva el nombre original en un comentario de tipo plate.
- Soporte de cuantización GGUF y de carga del adapter LoRA sobre el modelo base mediante PEFT.
- No es un asistente de código general: no documenta, no refactoriza ni responde a preguntas abiertas de programación fuera de la tarea de nombrado.

## Casos de uso
- Triaje de binarios sin símbolos: al abrir un ELF eliminado de símbolos en Ghidra, el plugin propone nombres para las funciones cuyo pseudocódigo contiene pistas (cadenas de error, asserts) y marca el resto para revisión manual.
- Análisis de malware: renombrando funciones de forma semiautomática con bajo coste en CPU, el analista acelera la lectura de rutinas que aún conservan cadenas de diagnóstico del compilador causal.
- Auditoría de firmware: en binarios de dispositivos de terceros donde falta la tabla de símbolos, el modelo ayuda a identificar funciones de inicialización o de gestión de errores a partir de sus imports y strings.
- Investigación de vulnerabilidades: al comparar funciones candidatas a contener una vulnerabilidad (por ejemplo, comprobaciones de límites con cadenas de log), el modelo ofrece nombres orientativos que sirven para filtrar y priorizar el análisis.
- Mejora de bases de datos internas de funciones: procesar proyectos C compilados sin símbolos para reconstruir mapas aproximados de nombres y compararlos con versiones no strippeadas cuando estén disponibles.
- Integración en pipelines de análisis estático: llamando al servidor local expuesto por `make serve-cpu` (http://127.0.0.1:8000), se puede añadir un paso de anotación automática sobre binarios extraídos de firmas o actualizaciones.
- Investigación sobre modelos pequeños aplicados a ingeniería inversa: el repositorio incluye código, plugin y mediciones completas, lo que permite reproducir y extender el experimento con otros conjuntos de datos.

## Benchmarks y rendimiento
Evaluación sobre 9176 funciones de 27 proyectos no usados en entrenamiento (métricas en porcentaje; F1 es el solapamiento solapamiento entre palabras del nombre predicho y el real, promediado por funciones; los intervalos al 95 % remuestrean proyectos completos):

| Método | raw F1 | masked F1 | raw exact match | masked exact match |
|---|---|---|---|---|
| Nombre más frecuente (`main`) | 0.3 [0.1, 0.4] | 0.3 [0.1, 0.4] | 0.1 [0.1, 0.3] | 0.1 [0.1, 0.3] |
| Vecino más cercano BM25 | 1.6 [1.2, 2.4] | 1.5 [1.2, 2.1] | 0.2 [0.1, 0.4] | 0.2 [0.0, 0.3] |
| Fine-tuned 0.5B (`large_full`) | 21.5 [9.8, 33.3] | 5.2 [3.4, 6.9] | 13.5 [4.3, 23.0] | 0.2 [0.0, 0.5] |

Comparación en un subconjunto de 815 funciones de 4 proyectos (intervalos sobre funciones):

| Configuración | raw F1 | masked F1 |
|---|---|---|
| Adapter sobre base en 4 bits, GPU | 27.5 [24.8, 30.1] | 8.8 [7.5, 10.1] |
| GGUF Q8_0, CPU | 27.5 [24.8, 30.1] | 9.2 [7.8, 10.6] |

La métrica «masked» sustituye por `<masked>` toda cadena que contenga una palabra del nombre real de la función, eliminando la ventaja de copiar. Un 39,6 % del F1 masked procede de las 20 palabras más frecuentes que predice el modelo, casi todas verbos genéricos (`is`, `get`, `init`), y el modelo tiende a emitir prefijos de proyectos de entrenamiento (`brotli`, `b2`, `lua`) cuando son incorrectos.

Precisión del umbral de confianza -0.778 (Q8_0 en llama.cpp), que renombró el 11,9 % de las funciones de validación:

| Caso renombrado a -0.778 | Precisión en validación [95 % CI] | Precisión en subconjunto pequeño [95 % CI] |
|---|---|---|
| Todas las funciones renombradas | 50.0 % [46.3, 53.7] | 89.5 % [85.0, 93.7] |
| Nombre visible en el pseudocódigo | 95.7 % [93.7, 97.5] | 97.8 % [95.7, 99.4] |
| Nombre no visible (predicción) | 16.2 % [13.3, 19.5] | 34.8 % [18.9, 51.5] |

## Requisitos de hardware
- VRAM estimada: no disponible de forma explícita; el artefacto GGUF Q8_0 ocupa 506 MiB y está pensado para ejecutarse en CPU, por lo que no requiere GPU.
- GPU recomendadas: no se especifican; el modelo cabe con holgura en cualquier GPU consumer, incluso integradas, aunque las mediciones publicadas corresponden a CPU.
- Ejecución en CPU: en 4 hilos de un AMD Ryzen 7 7735HS el GGUF tarda 2,68 s por función de media (percentil 95: 5,92 s).
- Opciones de despliegue: llama.cpp (GGUF Q8_0) con el servidor local del repositorio (`make serve-cpu`, http://127.0.0.1:8000) y el plugin de Ghidra; también es posible cargar el adapter LoRA PEFT sobre Qwen2.5-Coder-0.5B-Instruct en 4 bits (se reporta una configuración equivalente en GPU).
- Latencia y throughput: las cifras anteriores (2,68 s/función de media en CPU) son los únicos datos publicados; no se reportan métricas de throughput.
- El umbral de confianza -0.778 solo es válido para el GGUF Q8_0 ejecutado en llama.cpp; otras cuantizaciones o backends requieren recalibración.

## Comparativa con modelos similares
No hay en la información proporcionada modelos comparables de la misma categoría (nombrado de funciones a partir de pseudocódigo de binarios). El autor compara contra dos líneas base triviales (nombre más frecuente y vecino más cercano BM25), cuyos resultados figuran en la tabla de benchmarks. Como referencia del modelo base: Qwen2.5-Coder-0.5B-Instruct está disponible bajo Apache 2.0 en Hugging Face, pero no tiene una capacidad equivalente de recuperación de nombres en pseudocódigo. No disponible para el resto de comparaciones.

## Limitaciones y advertencias
- Con nombres enmascarados, el exact match en proyectos no vistos es del 0,2 %: fuera del caso de copiar un nombre visible, la fiabilidad es muy baja.
- Solo C, x86-64 Linux ELF, gcc y clang en O0 y O2. No probado en C++, otras arquitecturas, O1/O3, código ofuscado, enlazado estático ni otros decompiladores.
- Gran varianza entre proyectos, reflejada en los intervalos amplios de F1 (9,8 a 33,3 en raw).
- Las cadenas del binario pueden dirigir la salida: el modelo copia nombres desde texto, incluidas cadenas colocadas de forma deliberada para engañar al analista.
- Pseudocódigo de más de 1024 tokens se trunca.
- Un 39,6 % del F1 enmascarado proviene de verbos genéricos; el modelo puede emitir prefijos de proyectos de entrenamiento (`brotli`, `b2`, `lua`) erróneos.
- Los nombres generados no son evidencia de lo que hace la función: deben tratarse como sugerencias a verificar.
- El umbral de confianza depende de la cuantización y del backend (calibrado para Q8_0 en llama.cpp).
- No es un asistente de código general.
- Licencia Apache 2.0, que permite uso comercial; el modelo base también es Apache 2.0.

## Enlaces
- Hugging Face: https://huggingface.co/Pranav-fscty/stripped-binary-name-recovery-0.5b
- Repositorio de código, plugin de Ghidra y mediciones: https://github.com/Pranav-fscty/stripped-binary-name-recovery
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-0.5B-Instruct
