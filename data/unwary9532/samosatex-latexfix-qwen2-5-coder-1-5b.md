# unwary9532/samosatex-latexfix-qwen2.5-coder-1.5b

## Resumen

SamosaTex LaTeX fixer es un ajuste fino mediante LoRA del modelo Qwen2.5-Coder-1.5B-Instruct, desarrollado por el usuario unwary9532 y publicado bajo licencia Apache 2.0. Su proposito es corregir documentos LaTeX que no compilan aplicando el minimo numero de ediciones posible, sin reescribir el texto original. El modelo alimenta la funcion de autocorreccion en segundo plano del editor SamosaTex.

La arquitectura subyacente es un transformer decoder-only de la familia Qwen2 (no se especifica en la informacion disponible si emplea atencion completa o variantes hibridas). Cuenta con 1.543.714.304 parametros totales en formato safetensors, lo que lo situa en la gama de 1,5B. El ajuste se realizo con LoRA de rango 32 sobre todas las capas lineales usando Unsloth y TRL, durante una epoca sobre 50.000 pares sinteticos generados a partir de cuerpos LaTeX de arXiv.

Su relevancia practica radica en la tarea concreta que resuelve: la reparacion de errores de compilacion LaTeX con ediciones quirurgicas. Frente al modelo base en zero-shot, que solo reproduce exactamente el original en el 5,0% de los casos, este modelo alcanza el 90,5% de correcciones exactas y el 100% de salidas parseables, con un 97,3% de acierto al dejar intactas ventanas sin errores. Existe una version en GGUF para llama.cpp y Ollama.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2); detalles internos no disponibles |
| Parametros totales | 1.543.714.304 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen2.5-Coder-1.5B-Instruct, no confirmada) |
| Tipos de cuantizacion | No disponible en la informacion; existe version GGUF con cuantizaciones no especificadas |
| Idiomas soportados | Ingles (segun model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 3,1 GB); GGUF en repo separado |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-Coder-1.5B-Instruct, un transformer decoder-only de 1,5B parametros orientado a codigo. Sobre el se aplico un adaptador LoRA de rango 32 sobre todas las capas lineales, entrenado con Unsloth y TRL durante una epoca sobre 50.000 pares sinteticos, en una unica GPU T4. Los pares se generaron a partir de cuerpos LaTeX de articulos de arXiv extraidos de EleutherAI/proof-pile-2, a los que se inyectaron entre uno y tres errores: comandos y entornos mal escritos, llaves faltantes o sobrantes, `$` desbalanceados, `\end{}` ausentes o no coincidentes, caracteres `& _ # %` sin escapar y `\right` ausente. Aproximadamente el 8% de las ventanas estan limpias y la respuesta esperada es `NO_CHANGES`. El generador de datos es `data.py`, incluido en el repositorio.

La innovacion principal no es arquitectonica sino de formato de salida: el modelo no reemite el documento completo, sino cabeceras `@@ <linea>` o `@@ <primera>-<ultima>` seguidas de las lineas de reemplazo. Este protocolo de edicion minima reduce el coste de inferencia y evita reescrituras no deseadas del texto. El prompt de sistema instruye explicitamente a no reformular el contenido. Se recomienda enviar una ventana de 20 a 60 lineas alrededor del error, numerada con los numeros de linea reales del fichero.

## Capacidades

- Reparacion de LaTeX que no compila mediante ediciones minimas linea a linea.
- Deteccion de ventanas limpias y respuesta `NO_CHANGES` cuando no hay errores.
- Correccion de errores tipicos: comandos y entornos mal escritos, llaves desbalanceadas, `$` sin pareja, `\end{}` ausente o no coincidente, caracteres especiales sin escapar y `\right` faltante.
- Salida estructurada con cabeceras de linea (`@@ A` o `@@ A-B`) y lineas de reemplazo, facilmente parseable por herramientas.
- Generacion de texto conversacional (heredada del modelo base).
- Soporte de tool calling y function calling: no documentado en la informacion disponible.
- Capacidades de agente y razonamiento multi-paso: no documentadas.
- Capacidades multilingues: solo ingles declarado; el contenido LaTeX es inherentemente multilingue pero el modelo no declara otros idiomas.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Autocorreccion en editores LaTeX: integrado como paso previo a la compilacion, el modelo recibe la ventana con errores y devuelve las lineas corregidas, evitando que el usuario tenga que localizar manualmente cada fallo. Es el caso de uso original de SamosaTex.
- Integracion en pipelines de CI/CD para documentacion cientifica: un paso de precompilacion puede invocar el modelo sobre las lineas reportadas por el log de LaTeX y aplicar los parches automaticamente antes de fallar el build.
- Preprocesado de corpus arXiv: al preparar articulos para entrenamiento o indexacion, el modelo normaliza fragmentos con errores de sintaxis y preserva el contenido semantico sin reescribirlo.
- Asistencia a autores en revisiones: permite corregir borradores con errores de escape (`&`, `_`, `#`, `%`) o de entorno sin alterar la redaccion, algo critico cuando el texto esta revisado por pares.
- Herramientas de migracion y conversion: al importar LaTeX desde otras fuentes (Markdown, Word, OCR), el modelo repara los errores sistematicos de conversion con ediciones acotadas.
- Despliegue local en portatil o estacion de trabajo: con 1,5B parametros y version GGUF, cabe en GPU de consumo y permite correccion offline sin enviar documentos a servicios externos, relevante para material confidencial.
- Generacion de parches verificables: el formato de salida por lineas permite construir diffs auditables y aplicar solo los cambios aprobados por el usuario.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre articulos de arXiv reservados (held-out):

| Modelo | Corregido exactamente | Salida parseable | Entrada limpia respetada |
|---|---|---|---|
| Qwen2.5-Coder-1.5B-Instruct, zero-shot (n=100) | 5,0% | 92,0% | 55,6% |
| SamosaTex LaTeX fixer (n=400) | 90,5% | 100,0% | 97,3% |

"Corregido exactamente" significa que las ediciones reproducen linea a linea el fuente original de arXiv. Los resultados por tipo de error estan en `eval.json`, no incluido en la informacion proporcionada. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3,1 GB en precision completa (fp16/bf16, coherente con el tamano del repo); en cuantizacion de 4 bits se reduce a alrededor de 1 GB, aunque las cuantizaciones concretas de la version GGUF no estan detalladas.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para fp16; una T4, RTX 3060, RTX 4060 o superiores son suficientes. Para mayor throughput, A10G, L4 o A100.
- Cabe en GPU de consumo: si, en practicamente todas las GPU dedicadas modernas y en muchas integradas con suficiente memoria compartida.
- Opciones de despliegue: llama.cpp y Ollama mediante el repo GGUF `unwary9532/samosatex-latexfix-qwen2.5-coder-1.5b-GGUF`; vLLM y TGI para el repo safetensors (compatibles con arquitectura Qwen2, aunque no verificados en la informacion); Transformers con PEFT si se usa el adaptador.
- Latencia y throughput estimados: no disponibles. El entrenamiento se realizo en una unica T4, lo que sugiere inferencia viable en hardware modesto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SamosaTex LaTeX fixer (este) | 1,54B | No disponible | Reparacion LaTeX con ediciones minimas | Apache 2.0 | HF (safetensors + GGUF) |
| Qwen2.5-Coder-1.5B-Instruct | 1,54B | No disponible en la informacion | Generacion de codigo general | Apache 2.0 | HF |
| Qwen2.5-Coder-7B-Instruct | 7,6B (aproximado, no confirmado) | No disponible en la informacion | Generacion de codigo general | Apache 2.0 | HF |

El modelo base es el competidor directo en la tarea de reparacion: en zero-shot solo acierta el 5,0% de las correcciones exactas y respeta el 55,6% de las entradas limpias. No se dispone de datos de otros correctores LaTeX especializados en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado exclusivamente con errores sinteticos: puede no generalizar a errores reales poco representados en el generador de datos.
- No corrige errores de preambulo ni de paquetes: la model card indica que estos deben resolverse anadiendo el paquete correspondiente.
- Los parrafos largos en una sola linea se reemiten completos, lo que puede generar salidas mas largas de lo esperado y aumentar el coste de inferencia.
- Solo declara ingles como idioma; el rendimiento con texto LaTeX en otros idiomas no esta evaluado.
- Riesgo de alucinacion: aunque el formato de salida es parseable en el 100% de los casos, el 9,5% de las correcciones no reproducen exactamente el original; conviene validar el parche antes de aplicarlo.
- Sesgos: no documentados; al derivar de Qwen2.5-Coder hereda los sesgos del modelo base, no evaluados en esta ficha.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen2.5-Coder-1.5B-Instruct tambien es Apache 2.0, por lo que no hay restricciones adicionales conocidas.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que implica escasa validacion externa.
- No hay informacion sobre la longitud de contexto efectiva ni sobre el comportamiento con ventanas mayores de 60 lineas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/unwary9532/samosatex-latexfix-qwen2.5-coder-1.5b
- Version GGUF: https://huggingface.co/unwary9532/samosatex-latexfix-qwen2.5-coder-1.5b-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct
- Dataset de referencia (proof-pile-2): https://huggingface.co/datasets/EleutherAI/proof-pile-2
- Unsloth: https://github.com/unslothai/unsloth
- TRL: https://github.com/huggingface/trl
