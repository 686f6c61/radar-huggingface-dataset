# serion78/cieri-7b-salivo

## Resumen

Cieri-7B-Salivo es un paquete de inferencia local publicado por el usuario serion78 que combina una cuantizacion IQ4_XS del modelo base Qwen2.5-Coder-7B-Instruct con adaptadores LoRA especificos (denominados Salivo) entrenados para el harness Cieri-LLM. El objetivo declarado es ejecutar un asistente de programacion y razonamiento en un portatil con GPU de 8 GB (RTX 4060 Laptop) manteniendo una ventana de contexto completa de 32.768 tokens con cache KV cuantizada en q8_0, con un consumo aproximado de 5,2 GB de VRAM.

El componente diferencial no es el modelo base, sino el ajuste fino: los LoRA v1, v2 y v3 se entrenaron con QLoRA 4-bit NF4 sobre datos propios que mezclan problemas GSM8K, codigo Python delimitado, tareas de depuracion y algoritmos verificados del lenguaje Salivo. La version recomendada, v3 (r=16), reporta un 75,0% de precision p@1 y un 93,8% p@2 en el conjunto de evaluacion interno del autor, con mejoras notables en razonamiento y depuracion frente al modelo sin ajustar.

Es relevante ahora porque ilustra un patron creciente: modelos base abiertos de 7B cuantizados a 4 bits, combinados con adaptadores LoRA ligeros (80,7 MB) y un harness de verificacion y reparacion, que alcanzan prestaciones utiles en hardware de consumo. No obstante, se trata de un proyecto personal con evaluacion propia y sin validacion independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-Coder-7B-Instruct) con adaptadores LoRA |
| Parametros totales | 7B en el modelo base (recuento sin verificar segun Hugging Face); adaptadores LoRA v3 con rango r=16 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens (configuracion recomendada del harness) |
| Tipos de cuantizacion | IQ4_XS para el modelo base; LoRA en GGUF (v3: 80,7 MB; v1/v2: 40,4 MB); cache KV q8_0 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) para el modelo base y los adaptadores LoRA |

## Arquitectura y entrenamiento

El modelo base es Qwen2.5-Coder-7B-Instruct, un transformer decoder-only de 7.000 millones de parametros orientado a codigo. Sobre el se aplican adaptadores LoRA entrenados mediante QLoRA 4-bit NF4 con rango r=16, alpha=32, longitud maxima de secuencia 1280, batch size 1, acumulacion de gradiente 8, 2 epocas y tasa de aprendizaje 5e-5. El entrenamiento de la v3 se realizo en una RTX 4060 de 8 GB en aproximadamente 38 minutos, con una curva de perdida de validacion monotonicamente decreciente: 0,8121 (paso 35), 0,6397 (paso 70), 0,5898 (paso 105) y 0,5722 (paso 140).

El conjunto de datos de la v3 comprende 583 ejemplos de entrenamiento, 73 de validacion y 73 de prueba, con la siguiente composicion: 43,9% GSM8K, 22,0% Python delimitado, 13,7% anclas interactivas de depuracion y trampas de razonamiento, 12,9% algoritmos Salivo verificados con Kiln y 7,5% tutoriales multiturno de Salivo. Los adaptadores se entrenaron con el prompt exacto `COMPACT_CHAT_PROMPT` empleado por el servidor del harness. El modelo base cuantizado procede de `bartowski/Qwen2.5-Coder-7B-Instruct-GGUF`.

La innovacion tecnica principal reside en el harness Cieri-LLM, no en el modelo: verificacion con `sf check`, compilacion con Kiln, ejecucion en sandbox (AppContainer sin red ni acceso a ficheros de usuario, dentro de un Job Object), hasta 3 rondas de reparacion con pistas conscientes de la biblioteca estandar, autocorreccion determinista de Salivo (`let mut`, `++`/`--`, `;` tras declaraciones, brazos `->` en match), RAG en vivo sobre la biblioteca estandar de Salivo y muestreo adaptativo a la tarea (temperatura 0,0 para matematicas y logica, 0,25 para codigo, 0,5 para chat y docencia).

## Capacidades

- Generacion de codigo Python y del lenguaje Salivo, con formato de bloque delimitado.
- Razonamiento matematico y resolucion de problemas estilo GSM8K.
- Depuracion interactiva y correccion de errores en conversaciones multiturno.
- Razonamiento en varios pasos con manejo de trampas de razonamiento (segun la evaluacion del autor).
- Soporte de adaptadores LoRA en tiempo de ejecucion con llama.cpp (`lora_scale` configurable).
- Integracion con el harness Cieri-LLM para verificacion, compilacion, ejecucion en sandbox y reparacion automatica.
- Resumen de conversacion mediante `/compact [focus]` y continuidad multiturno interactiva.
- Expansion de abreviaturas (`wap`/`n`) y supresion de busqueda web falsa en terminos de ciencias de la computacion.
- Saneamiento de enlaces en streaming (`StreamLinkFilter`) contra dominios falsos.
- Niveles de permisos (`readonly`, `safe`, `full`) con restriccion de shell y acceso a credenciales o `.git`.
- Capacidades multilingues: no disponible (no se especifican idiomas soportados).

## Casos de uso

- Asistente de programacion local en portatil con GPU de 8 GB: el paquete ocupa unos 5,2 GB de VRAM con contexto de 32.768 tokens y cache KV q8_0, lo que permite mantener conversaciones largas sobre un repositorio sin depender de la nube.
- Generacion y compilacion de codigo Salivo con verificacion automatica: el harness ejecuta `sf check`, compila con Kiln y ejecuta en sandbox, devolviendo al modelo hasta 3 rondas de reparacion ante fallos de compilacion, backend o tiempo de ejecucion.
- Depuracion interactiva de programas: los datos de entrenamiento incluyen un 13,7% de anclas de depuracion y el LoRA v3 reporta un 75,0% p@1 y un 100% p@2 en esta categoria, lo que lo hace adecuado para ciclos de correccion conversacionales.
- Resolucion de problemas matematicos y de logica: con temperatura 0,0 el modelo aborda problemas tipo GSM8K, que representan el 43,9% del conjunto de entrenamiento v3.
- Integracion en un IDE o pipeline de CI/CD con permisos restringidos: el nivel `readonly` o `safe` elimina el acceso a shell y el harness rechaza peticiones HTTP y origenes no permitidos, lo que reduce el riesgo en entornos automatizados.
- Ensenanza de un lenguaje de programacion nuevo: el 7,5% del dataset son tutoriales multiturno con seguimiento, y el harness incluye RAG sobre la biblioteca estandar de Salivo para responder con referencias correctas.
- Prototipado rapido de agentes de codigo con adaptadores intercambiables: los LoRA v1, v2 y v3 son ficheros GGUF de 40 a 81 MB que pueden cargarse o descartarse sin recargar el modelo base.

## Benchmarks y rendimiento

Evaluacion interna del autor con `eval_reasoning.py`, `samples=2`, `k=2`, `SALIVO_BACKEND=kiln`:

| Modelo | reasoning (p@1 / p@2) | debugging (p@1 / p@2) | salivo_compile (p@1 / p@2) | Overall (p@1 / p@2) |
|---|---:|---:|---:|---:|
| 1.5B v1 BARE (sin harness) | 28,6% / 28,6% | 25,0% / — | 60,0% / 60,0% | 37,5% / 37,5% |
| 1.5B v1 + Cieri Harness | 35,7% / 42,9% | 25,0% / — | 100,0% / 100,0% | 53,1% / 56,2% |
| 7B IQ4_XS (sin ajuste + harness) | 71,4% / 85,7% | 50,0% / — | 30,0% / 40,0% | 53,1% / 68,8% |
| 7B IQ4_XS + LoRA v1 (scale=1.0) | 85,7% / 100,0% | 50,0% / — | 40,0% / 40,0% | 62,5% / 56,2% |
| 7B IQ4_XS + LoRA v2 (scale=1.0) | 64,3% / 71,4% | 50,0% / — | 60,0% / 80,0% | 59,4% / 68,8% |
| 7B IQ4_XS + LoRA v3 (scale=1.0) | 85,7% / 100,0% | 75,0% / 100,0% | 60,0% / 80,0% | 75,0% / 93,8% |
| 7B IQ4_XS + LoRA v3 + verify-and-run harness | 78,6% / 100,0% | 75,0% / 100,0% | 80,0% / 100,0% | 78,1% / 100,0% |

La ultima fila puntua el ultimo programa completo de la respuesta (autocorregido o reparado por el harness) y lo ejecuta en sandbox. Segun el autor, a temperatura 0,5 con 2 muestras por caso, razonamiento y depuracion varian aproximadamente un caso entre ejecuciones. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 5,2 GB con contexto completo de 32.768 tokens y cache KV en q8_0, segun el autor.
- GPU recomendadas: RTX 4060 Laptop de 8 GB es el hardware de referencia del proyecto; cualquier GPU con 8 GB o mas de VRAM deberia ser suficiente.
- Cabe en GPU de consumo: si, en tarjetas de 8 GB o superiores (RTX 3060 Ti, 4060, 4070, etc.). No se indica soporte en GPUs de 6 GB o menos.
- Opciones de despliegue: llama.cpp (libreria declarada), con soporte de adaptadores LoRA en tiempo de ejecucion; el proyecto usa un servidor propio (`cieri/engine_server.py`). No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput estimados: no disponible. El entrenamiento de la v3 en una RTX 4060 de 8 GB tardo aproximadamente 38 minutos, pero no se reportan metricas de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cieri-7B-Salivo (Qwen2.5-Coder-7B + LoRA v3) | 7B | 32.768 | 75,0% p@1 / 93,8% p@2 en eval interna del autor | Apache-2.0 | Hugging Face + GitHub |
| Qwen2.5-Coder-7B-Instruct (base sin ajuste) | 7B | 32.768 | 53,1% p@1 / 68,8% p@2 en la misma eval con harness | Apache-2.0 | Hugging Face |
| Qwen2.5-Coder-7B-Instruct GGUF de bartowski | 7B | 32.768 | No disponible en la informacion proporcionada | Apache-2.0 | Hugging Face |

La comparativa se limita al modelo base y a su cuantizacion, ya que no se proporcionan datos de otros modelos de la misma categoria. Los resultados no son directamente comparables con benchmarks publicos de terceros porque la evaluacion es propia del autor.

## Limitaciones y advertencias

- Evaluacion interna y no independiente: los benchmarks provienen de un conjunto de 73 casos de prueba del propio autor, con 2 muestras por caso, y presentan variacion entre ejecuciones a temperatura 0,5.
- El recuento de parametros de 7B esta marcado como no verificado por Hugging Face; no debe inferirse tamano de pesos ni VRAM a partir de el.
- El ajuste esta muy especializado en Salivo y en el prompt exacto `COMPACT_CHAT_PROMPT`; fuera de ese contexto el rendimiento puede degradarse.
- El LoRA v1 muestra un p@2 inferior al p@1 (56,2% frente a 62,5%), lo que sugiere inconsistencia entre muestras; la v3 corrige esta tendencia.
- No se especifican idiomas soportados; el modelo base es multilingue, pero el ajuste se realizo presumiblemente en ingles y no hay datos al respecto.
- Riesgo de alucinacion en APIs y bibliotecas: el harness mitiga parcialmente este problema con RAG sobre la biblioteca estandar y con reparacion automatica, pero el modelo puede generar codigo incorrecto que pase `sf check`.
- El proyecto es un trabajo personal con 0 likes y 827 descargas en el momento de la consulta; no hay evidencia de mantenimiento a largo plazo ni de comunidad.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el modelo base y los datos de entrenamiento tienen sus propias condiciones que conviene revisar.
- La seguridad del harness depende de la configuracion de permisos; por debajo de `full` no hay shell, pero el autor advierte que las herramientas nunca leen credenciales ni `.git`, lo que implica que en otros modos podrian hacerlo.
- No se publican metricas de latencia ni throughput, por lo que no se puede garantizar un rendimiento de produccion.

## Enlaces

- Hugging Face: https://huggingface.co/serion78/cieri-7b-salivo
- Repositorio GitHub: https://github.com/Serion89/cieri-llm
- Release v0.2.0-7b (adaptadores LoRA v1/v2): https://github.com/Serion89/cieri-llm/releases/tag/v0.2.0-7b
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct
- Cuantizacion GGUF de referencia: https://huggingface.co/bartowski/Qwen2.5-Coder-7B-Instruct-GGUF
- Perfil del mantenedor Ciel: https://github.com/Ciel-441
- Perfil del creador Serion: https://github.com/Serion89
