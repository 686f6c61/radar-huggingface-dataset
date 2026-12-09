# sophiamandryk/mamaylm-4b-ukr-math-pot

## Resumen

mamaylm-4b-ukr-math-pot es un ajuste fino mediante QLoRA del modelo INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0, desarrollado por sophiamandryk en el marco del curso de IA de la UCU (Homework 4, 2026). El modelo resuelve problemas de matematicas de quinto de primaria en ucraniano siguiendo un enfoque de program-of-thought: primero genera un plan breve y despues escribe un programa en Python que almacena el resultado en la variable `answer`, el cual se ejecuta fuera del modelo. No es un modelo de razonamiento aritmetico directo, sino un generador de codigo verificable para resolver problemas verbales.

La relevancia del modelo es acotada y muy especifica: demuestra una tecnica de destilacion de profesor (Qwen3-4B) hacia un modelo pequeno (4.300 millones de parametros) para una tarea de nicho, con validacion de las soluciones mediante ejecucion del codigo. No usa modelos propietarios para generar ni etiquetar datos y excluye el conjunto de test. El repositorio ocupa 8,6 GB e incluye pesos en safetensors compatibles con transformers.

Se trata de un adaptador LoRA fusionado sobre la base multimodal Gemma 3 4B (el pipeline declarado es image-text-to-text), aunque el entrenamiento congela la torre de vision y se centra exclusivamente en el modelo de lenguaje. La model card no incluye resultados de benchmarks ni de validacion completados (las celdas aparecen como TODO).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3 4B), adaptador LoRA fusionado |
| Parametros totales | 4.300.079.472 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (longitud maxima de entrenamiento 1536 tokens) |
| Tipos de cuantizacion | no disponible (entrenado sobre base 4-bit; pesos publicados en safetensors) |
| Idiomas soportados | ucraniano (uk) |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La base es Gemma 3 4B en su variante IT (MamayLM-Gemma-3-4B-IT-v1.0), un transformer decoder-only multimodal. El ajuste se realizo con Unsloth sobre la base cuantizada a 4 bits, aplicando LoRA con r=16, alpha=16, dropout 0, sobre todas las proyecciones de atencion y MLP del modelo de lenguaje; la torre de vision permanecio congelada. Se entrenaron 2 epocas con learning rate 0,0002, schedule coseno, warmup del 5 %, batch efectivo de 16, longitud maxima de 1536 tokens y perdida calculada solo sobre los tokens del asistente. El entrenamiento se ejecuto en una sola NVIDIA T4 (Kaggle).

Los datos de entrenamiento consisten en 2219 conversaciones: 2218 generadas por el profesor (Qwen3-4B con pensamiento desactivado) y 1 con pista. Para las 1144 problemas del `train.csv` de la competicion se generaron 4 muestras a temperatura 0,7, se ejecuto el codigo Python y solo se conservaron soluciones cuyo resultado coincidia con la respuesta dorada (maximo 2 por problema). Para problemas sin muestra correcta se uso la variante teacher_hint: se mostro la respuesta correcta al profesor y se le exigio escribir codigo que la calculara, rechazando respuestas codificadas de forma fija. Ademas se generaron problemas sinteticos con Qwen3-4B, conservados solo si al menos 3 de 4 programas coincidian y una cadena de pensamiento independiente del mismo profesor daba la misma respuesta; se eliminaron enunciados identicos a los de validacion o test. No se usaron modelos propietarios ni datos de test.

## Capacidades

- Generacion de planes breves en ucraniano para estructurar la resolucion de un problema matematico.
- Generacion de codigo Python que resuelve el problema y almacena el resultado en la variable `answer`.
- Resolucion de problemas verbales de matematicas de quinto de primaria en ucraniano mediante program-of-thought.
- Soporte de tool use implicito: el programa generado se ejecuta fuera del modelo.
- Capacidad conversacional heredada de la base IT (formato de chat).
- Capacidad multimodal potencial heredada de Gemma 3 4B (pipeline image-text-to-text), aunque la torre de vision no se entreno y no se documenta su uso.
- No se documenta soporte de function calling nativo, agentes multi-paso ni modo thinking.

## Casos de uso

- Evaluacion academica de program-of-thought: el modelo sirve como referencia para comparar la resolucion directa de problemas verbales frente a la generacion de codigo ejecutable en un corpus ucraniano de primaria.
- Generacion de ejercicios resueltos para docentes: dado un enunciado de matematicas en ucraniano, el modelo produce un plan y un programa verificable que el profesor puede ejecutar para obtener la solucion.
- Pipeline de tutoria automatica con verificacion: el codigo generado se ejecuta en un sandbox y la respuesta se valida antes de mostrarse al alumno, reduciendo errores aritmeticos frente a la generacion directa.
- Investigacion sobre destilacion de profesor a alumno: el modelo documenta una receta reproducible (Qwen3-4B como profesor, filtrado por ejecucion, QLoRA sobre Gemma 3 4B) aplicable a otras tareas de nicho.
- Prototipado de asistentes educativos en ucraniano: al estar basado en un modelo IT conversacional, puede integrarse en un chat que combine explicacion en lenguaje natural con codigo ejecutable.
- Banco de pruebas de evaluacion de modelos pequenos: con 4.300 millones de parametros y licencia Gemma, es adecuado para experimentos de ajuste fino en hardware modesto (una T4) y para estudiar el equilibrio entre destilacion y verificacion.

## Benchmarks y rendimiento

La model card incluye una tabla de exactitud de validacion (382 filas del `train.csv`, estratificadas por habilidad) con las tres filas marcadas como TODO: base MamayLM con el mejor prompting, este modelo en modo greedy y este modelo con self-consistency. No hay resultados numericos publicados.

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 4.300 millones de parametros, en FP16 requiere aproximadamente 8,6 GB de pesos mas overhead, y en cuantizacion de 4 bits alrededor de 2,5-3 GB.
- GPU recomendadas: NVIDIA T4 (usada en entrenamiento), A100, H100 para servir a mayor throughput; RTX 4090 y RTX 3090 para inferencia local.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en cuantizacion de 4 bits (por ejemplo RTX 3060 12 GB, RTX 4060 Ti 16 GB).
- Opciones de despliegue: transformers, text-generation-inference (el tag endpoints_compatible esta presente), vLLM; llama.cpp u Ollama solo si se generan pesos GGUF, que no se distribuyen en el repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mamaylm-4b-ukr-math-pot | 4.300 M | no disponible (entrenamiento 1536) | Program-of-thought en ucraniano sobre Gemma 3 4B | gemma | Hugging Face |
| INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0 | 4.300 M | no disponible | Modelo base IT en ucraniano | gemma | Hugging Face |
| Qwen3-4B (profesor) | 4.000 M aprox. | no disponible | LLM generalista con modo thinking | no disponible en la informacion | no disponible en la informacion |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Dominio muy restringido: solo problemas verbales de matematicas de quinto de primaria en ucraniano; no es un modelo generalista.
- Dependencia de ejecucion externa: el resultado solo es valido si el codigo Python generado se ejecuta en un entorno controlado; sin ese paso, la respuesta no es verificable.
- La model card no publica exactitud de validacion (celdas TODO), por lo que no hay evidencia cuantitativa del rendimiento final.
- Riesgo de alucinacion en el plan o en el codigo, especialmente en problemas fuera de la distribucion de entrenamiento.
- Sesgos heredados de la base Gemma 3 4B y del profesor Qwen3-4B, no evaluados en la model card.
- Idioma limitado al ucraniano; no se documenta soporte de castellano ni de otros idiomas.
- Licencia Gemma: el uso comercial esta sujeto a los terminos de Google, que incluyen restricciones de uso aceptable y obligaciones de atribucion.
- El modelo se entreno en una unica T4 con 2 epocas y 2219 conversaciones; el riesgo de sobreajuste y la cobertura limitada de habilidades no estan analizados.
- El repositorio tiene 0 descargas y 0 likes, sin validacion externa de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sophiamandryk/mamaylm-4b-ukr-math-pot
- Modelo base: https://huggingface.co/INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0
- Codigo: https://github.com/Sophiamandryk/hw4-ukr-math
