# rusting-studio/KazeT-10m-A7.6M

## Resumen

KazeT-10m-A7.6M es un modelo de lenguaje de muy pequeno tamano desarrollado por rusting-studio, implementado y entrenado en Rust, que combina atencion local, estado recurrente, atencion latente, mezcla de expertos (MoE) y memoria de n-gramas hasheados. La familia se etiqueta como 10m-A7.6M porque el transformer base tiene 10,01M de parametros con 7,64M activos por token, a los que se suman 16,79M de entradas n-gram aprendidas almacenadas en un fichero separado, lo que da un total de 26,80M en inferencia.

El modelo se distribuye como prerelease con dos checkpoints: Base (completado de ingles y codigo Rust) y Chat (dialogos cortos e instrucciones en ingles). Su relevancia radica en explorar arquitecturas hibridas de bajo coste computacional (reutilizacion de bloques, enrutado disperso de expertos y recuperacion de patrones de tokens) ejecutables en CPU x86-64 Linux sin necesidad de GPU, con una licencia permisiva Apache 2.0.

La ventana de entrenamiento fue de 512 tokens, aunque se ofrece un presupuesto experimental de contexto de 32.768 tokens que incluye marcadores de chat y salida, con un helper opcional de busqueda local para tareas de recall.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: atencion local + estado recurrente + atencion latente, con bloques compartidos reutilizables, capas MoE y memoria de n-gramas hasheados |
| Parametros totales | Base: 10,01M en transformer (26,80M incluyendo memoria n-gram); Chat: 9,21M en transformer (25,99M incluyendo memoria) |
| Parametros activos | Base: 7,64M por token; Chat: 6,84M por token (excluyen las 16,79M entradas n-gram) |
| Longitud de contexto | Entrenamiento: 512 tokens; presupuesto experimental: 32.768 tokens (incluye marcadores de chat y salida) |
| Tipos de cuantizacion | No disponible (formato propietario RustingBrain) |
| Idiomas soportados | Ingles (el modelo base tambien cubre codigo Rust) |
| Licencia | Apache 2.0 |
| Formato de pesos | RustingBrain (`.rbw` y `.rbw.ngram`); no compatible con loaders estandar de Transformers |

## Arquitectura y entrenamiento

La arquitectura consta de seis bloques distintos que combinan atencion local, estado recurrente y atencion latente. Dos bloques compartidos pueden ejecutarse hasta tres veces (mixture-of-recursions). Cada capa MoE utiliza un experto compartido y dos de ocho expertos enrutados por token. Ademas, el modelo consulta ocho tablas de n-gramas hasheados en dos profundidades, con un tokenizador de 8.192 entradas.

El entrenamiento del base inicial partio de cero sobre 500M de tokens de Rust e ingles. Esta prerelease continuo ese checkpoint durante 54.882.304 posiciones de token adicionales sobre una mezcla de texto web en ingles, escritura educativa y Rust de repeticion, deteniendose antes de completar el corpus. El entrenamiento de chat uso una pasada sobre 64.962 ejemplos con supervision solo en el asistente y memoria n-gram congelada. Los resultados de validacion muestran mejora en texto educativo ingles (BPB de 3,395 a 2,777) pero degradacion en ingles general (3,343 a 3,536), Rust (2,450 a 3,267) y chat (1,609 a 1,825).

## Capacidades

- Generacion de texto en ingles para completado y dialogos cortos.
- Completado de codigo Rust (checkpoint Base).
- Conversacion multi-turno breve e instrucciones simples (checkpoint Chat).
- Memoria de n-gramas para recuperacion de patrones cortos de tokens.
- Presupuesto experimental de contexto de 32.768 tokens con helper de busqueda local (`--recall`) para tareas de recall sobre documentos.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible; el autor indica explicitamente que no existe modo de razonamiento dedicado.
- Capacidades multilingues: limitadas al ingles (mas Rust en el base).
- Capacidades especiales: no dispone de vision, audio ni modo de pensamiento.

## Casos de uso

- Completado de codigo Rust en editor local: el checkpoint Base puede autocompletar fragmentos como `fn main() {` con `generate_mini` en CPU, util para entornos sin GPU o para pruebas de arquitecturas experimentales.
- Chat breve embebido en herramientas de linea de comandos: el checkpoint Chat gestiona dialogos cortos en ingles con `chat_mini` y temperatura 0, adecuado para asistentes ligeros en terminal Linux x86-64.
- Investigacion sobre arquitecturas hibridas de bajo coste: el modelo sirve como banco de pruebas reproducible para estudiar reutilizacion de bloques, MoE disperso y memoria n-gram en un presupuesto de ~10M de parametros.
- Experimentos de recuperacion de contexto largo: con `--context-len 32768` y `--recall`, se puede evaluar el comportamiento de un modelo diminuto sobre documentos extensos, aunque el propio autor advierte que el recall no es fiable.
- Educacion e investigacion en compresion de lenguaje: las metricas BPB sobre TinyStories permiten comparar tecnicas de compresion con modelos como SmolLM2 o GPT-2 en tareas controladas.
- Prototipado de pipelines de generacion en Rust: al estar implementado en Rust y distribuir binarios CPU, encaja en proyectos que quieran integrar generacion de texto sin dependencias Python ni CUDA.
- Evaluacion de sesgos y alucinacion en modelos pequenos: su tamano reducido facilita auditorias exhaustivas de salidas y analisis de errores en entornos academicos.

## Benchmarks y rendimiento

El autor publica resultados sobre 3.256 ejemplos con prompts zero-shot, comparando con SmolLM2, GPT-2 y Qwen2.5 Instruct. Los graficos y ficheros de resultados estan en la model card (`base-scores.png`, `chat-scores.png`, `PUBLIC_EVAL.md`, `public_results.json`), pero los valores numericos concretos por tarea no aparecen transcritos en la informacion disponible.

Datos cualitativos reportados por el autor:

| Aspecto | Resultado |
|---|---|
| Base vs SmolLM2 / GPT-2 | SmolLM2 lidera cinco tareas de precision y compresion de historias; GPT-2 lidera WinoGrande; tres modelos empatan en GSM8K |
| Chat vs Qwen2.5 Instruct | Qwen2.5 Instruct lidera las ocho metricas evaluadas |
| Mejora respecto a checkpoint anterior (chat) | +1,2 puntos en PIQA y OpenBookQA; -9,2 en BoolQ; -5,2 en WinoGrande |
| Precision matematica | Dos coincidencias numericas en el scorer, ninguna demuestra razonamiento fiable |
| Intervalo de confianza | ~±4,4 puntos porcentuales al 95% cerca del 50% de precision |

El autor advierte que estos son resultados de desarrollo, con muestras ya inspeccionadas y posible solapamiento con datos de entrenamiento.

## Requisitos de hardware

- VRAM estimada: no aplica para el flujo principal; los binarios distribuidos son programas CPU para Linux x86-64.
- GPU recomendadas: no disponible; el modelo no requiere GPU y no se documenta soporte CUDA.
- Compatibilidad con GPU consumer: no disponible; el formato RustingBrain no es compatible con loaders estandar de Transformers, por lo que no se puede ejecutar directamente en llama.cpp, vLLM u Ollama.
- Opciones de despliegue: binarios `chat_mini`, `generate_mini` y `score_mini` incluidos en el repositorio (0,2 GB); proximamente en RustingRunner.
- Latencia y throughput: no disponible; el autor no publica cifras de latencia ni tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento relativo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KazeT-10m-A7.6M | 10,01M transformer / 26,80M con memoria (base) | 512 entrenamiento; 32.768 experimental | No lidera ninguna tarea frente a SmolLM2, GPT-2 y Qwen2.5 Instruct | Apache 2.0 | Hugging Face, formato propietario `.rbw` |
| SmolLM2 | No disponible en la informacion | No disponible | Lidera cinco tareas de precision y compresion de historias en la evaluacion del autor | No disponible | No disponible |
| GPT-2 | No disponible en la informacion | No disponible | Lidera WinoGrande en la evaluacion del autor | No disponible | No disponible |
| Qwen2.5 Instruct | No disponible en la informacion | No disponible | Lidera las ocho metricas de chat en la evaluacion del autor | No disponible | No disponible |

## Limitaciones y advertencias

- Riesgo alto de alucinacion: el autor recomienda verificar afirmaciones factuales y revisar el codigo generado antes de ejecutarlo.
- Cambios de tema frecuentes e imprecision en aritmetica; no existe modo de razonamiento dedicado.
- Contexto de entrenamiento de solo 512 tokens; el presupuesto de 32.768 tokens es experimental y el recall puede fallar aunque la entrada quepa.
- El helper `--recall` puede seleccionar el pasaje equivocado; un unico ejemplo de prueba no establece comprension fiable a 32K.
- Idiomas: solo ingles (y Rust en el base); no hay soporte multilingue.
- Formato propietario `.rbw`/`.rbw.ngram`: no es compatible con Transformers, llama.cpp, vLLM, TGI ni Ollama, lo que limita su integracion en stacks estandar.
- Licencia Apache 2.0 permite uso comercial, pero el modelo es un prerelease sin garantias de calidad en produccion.
- Los benchmarks son de desarrollo, con posible solapamiento de datos y muestras ya inspeccionadas; las diferencias pequenas pueden ser ruido de muestreo.
- El entrenamiento adicional degrada el rendimiento en ingles general, Rust y chat respecto al checkpoint previo.

## Enlaces

- Hugging Face: https://huggingface.co/rusting-studio/KazeT-10m-A7.6M
- Data provenance (referenciado en la model card): DATA_PROVENANCE.md
- Protocolo de evaluacion publica: PUBLIC_EVAL.md
- Resultados publicos: public_results.json
- Predicciones publicas: public_predictions.csv
- Comprobaciones internas de chat: BENCHMARKS.md
- Resultados de experimentos anteriores: previous_results.json
- Graficos de arquitectura y benchmarks: architecture.png, base-scores.png, chat-scores.png, checkpoint-scores.png
