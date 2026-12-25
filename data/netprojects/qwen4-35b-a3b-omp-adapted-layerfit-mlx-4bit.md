# netprojects/Qwen4-35B-A3B-omp-adapted-LayerFit-MLX-4bit

## Resumen

Qwen4-35B-A3B-omp-adapted-LayerFit-MLX-4bit es una compilación en 4 bits para Apple Silicon (formato MLX) de Qwen4 35B A3B, el modelo MoE de Qwen/Qwen4-35B-A3B, con el adaptador omp de Harness Hub ya fusionado en los pesos. Lo publica NetProjects el 25 de diciembre de 2026 y ocupa 35,2 GB en el repositorio. No requiere cargar un adaptador aparte: los deltas del adaptador se han integrado en los pesos BF16 mediante la receta de cuantización LayerFit del autor.

El adaptador entrenado por Harness Hub ajusta el modelo para funcionar como motor del agente de programación oh-my-pi (`omp`) en los tres niveles de esfuerzo de razonamiento (low, high y xhigh). El objetivo del proyecto es reducir el número de tokens de salida por intento resuelto en tareas de ingeniería de software (entre un 21 % y un 42 % menos en SWE-bench Pro) a cambio de una pequeña pérdida de precisión en dos de los seis ajustes evaluados por Harness Hub. La ficha resulta relevante porque documenta una cuantización selectiva por capas (8 bits en rutas siempre activas y 4 bits en expertos enrutados), preserva la entrada de imagen, el tool calling y la cabeza MTP, y conserva una fidelidad medida del 90,1 % top-1 en texto y código frente al modelo BF16 fusionado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer con linear attention y hyper-connections (familia Qwen4) |
| Parametros totales | 35B (denominacion del modelo); recuento verificado no disponible |
| Parametros activos | A3B (aproximadamente 3B activos por token); recuento verificado no disponible |
| Longitud de contexto | 131.072 tokens (configuracion documentada para omp en la model card) |
| Tipos de cuantizacion | 4 bits en expertos enrutados y tabla n-gram (custom); 8 bits en rutas siempre activas; receta LayerFit sensible a capas |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX), repositorio de 35,2 GB |

## Arquitectura y entrenamiento

El modelo base es Qwen4-35B-A3B, un MoE con atención estándar y atención lineal, expertos compartidos y conexiones residuales de tipo hyper-connection. Sobre él se aplicó el adaptador `harness-hub/Qwen4-35B-A3B-omp-adapted` (revisión `7a7e860f`), que entrena 40 proyecciones de atención mediante LoRA (fusión W + (alpha/r)·B·A en float32) sobre los pesos BF16 de Qwen4 (revisión `e45bb952`, con los pesos MTP actualizados). No se detallan el número de tokens de entrenamiento del modelo base ni la composición exacta del dataset, ni se menciona RLHF o DPO.

La innovación técnica del repositorio es LayerFit, la receta de cuantización MLX de NetProjects, que asigna más bits a las capas con mayor sensibilidad medida (atención, atención lineal, expertos compartidos y hyper-connections en 8 bits) y 4 bits a los expertos enrutados. Además, la tabla n-gram de 12,8 GB se almacena en 4 bits y puede mapearse en memoria (memory-mapped). Frente al modelo BF16 fusionado, la cuantización conserva un 90,1 % de acuerdo top-1 en 7.488 posiciones de texto y código (KL medio top-64 de 0,043) y un 92,9 % en 451 posiciones de respuesta de chat (KL de 0,075).

## Capacidades

- Generación de texto y código en múltiples turnos de conversación.
- Entrada de imágenes (pipeline `image-text-to-text`): preguntas sobre imágenes y contexto visual.
- Tool calling y function calling, con formato estructurado (el ejemplo de ejecución valida `xgrammar`).
- Uso como agente de programación con oh-my-pi: bucle multi-paso con herramientas `read`, `bash`, `edit`, `write`, `grep` y `glob`.
- Modo de razonamiento configurable en tres niveles: low, high y xhigh, seleccionables por petición o como valor por defecto.
- Repetición de razonamiento entre turnos (replay of reasoning content), necesario para la dinámica de entrenamiento del adaptador.
- Cabeza MTP (multi-token prediction) incluida en la compilación.
- Multilingüismo: no disponible (no declarado).

## Casos de uso

- Agente de programación local en Mac: usando omp contra un servidor oMLX local en Apple Silicon, el modelo ejecuta tareas de edición, lectura y ejecución de comandos de shell con el conjunto de herramientas recomendado por Harness Hub, sin enviar código a la nube.
- Automatización de tareas de repositorio en SWE-bench Pro: el adaptador reduce los tokens de salida por intento resuelto entre un 21 % y un 42 % en las 51 tareas más difíciles según las mediciones de Harness Hub, lo que abarata los reintentos de un agente que corrige parches.
- Asistente con contexto visual en local: al aceptar entrada de imagen, puede responder preguntas sobre capturas de pantalla o diagramas de arquitectura dentro de la misma sesión que el flujo de código, sin servidores externos.
- Flujos de CI con presupuesto de tokens ajustado: el formato 4-bit y la tabla n-gram mapeada reducen la huella de memoria, permitiendo ejecutar comprobaciones asistidas por modelo en máquinas con menos de 64 GB de RAM unificada usando las opciones de descarga a SSD de oMLX.
- Prototipado de agentes con tool calling estructurado: la inclusión de `xgrammar` en las dependencias permite funciones con esquema JSON estricto para llamadas a APIs internas.
- Despliegue en entornos aislados: la licencia Apache 2.0 y el diseño offline (`HF_HUB_OFFLINE=1` en el runner incluido) permiten instalar y ejecutar el modelo sin conexión a internet, útil en entornos con restricciones de red.
- Evaluación de inferencia comparada en Apple Silicon: los datos de fidelidad top-1 y KL frente a BF16 permiten calibrar otras cuantizaciones domésticas tomando esta compilación como referencia.

## Benchmarks y rendimiento

Resultados reportados por Harness Hub para el modelo sin cuantizar bajo omp 19.3.0 (no son mediciones de esta compilación MLX):

| Metrica | Adaptador omp | Base Qwen4-35B-A3B | Diferencia |
|---|---|---|---|
| Tokens de salida por intento resuelto, SWE-bench Pro (51 tareas más difíciles) | 21 a 42 % menos | referencia | reduccion |
| Tokens de salida, Terminal-Bench 2.1 (low) | 39 % menos | referencia | reduccion |
| Tokens de salida, Terminal-Bench 2.1 (high) | 49 % menos | referencia | reduccion |
| Tokens de salida, Terminal-Bench 2.1 (xhigh) | similar | referencia | ~0 |
| Precisión, Terminal-Bench 2.1 (high) | -5,7 puntos (IC 95 %: -11,0 a -0,2) | referencia | empeora |
| Precisión, SWE-bench Pro (xhigh) | -5,2 puntos (IC 95 %: -11,1 a 0,0) | referencia | empeora |
| Precisión en los otros cuatro ajustes | dentro de 3 puntos | referencia | equivalente |

Fidelidad de esta cuantizacion 4-bit frente al modelo BF16 con adaptador fusionado:

| Conjunto | Posiciones | Acuerdo top-1 | KL medio (top-64) |
|---|---|---|---|
| Texto plano y codigo (24 ventanas) | 7.488 | 90,1 % | 0,043 |
| Respuestas de chat (12 prompts) | 451 | 92,9 % | 0,075 |

No hay resultados de MMLU, HumanEval ni GSM8K en la información disponible.

## Requisitos de hardware

- Almacenamiento: 35,2 GB de pesos en formato MLX; la tabla n-gram de 12,8 GB puede mapearse en memoria, aunque sigue ocupando página en disco y caché.
- Entorno probado: Apple Silicon con oMLX 0.8.7 instalado por Homebrew (runtime Qwen4 de oMLX); dependencias fijadas en `transformers==5.25.1`, `xgrammar==0.2.9`, `torch==2.15.0` y `torchvision==0.29.2`.
- Memoria unificada: la model card no indica cifras exactas. Con 35,2 GB de pesos en 4 bits, se necesita al menos una máquina con memoria unificada claramente superior a ese tamaño; las opciones `qwen4_ple_ssd_offload` y `moe_expert_offload_enabled` de oMLX descargan a SSD y permiten usar Macs más pequeñas, según el autor.
- GPU recomendadas: Apple Silicon (familia M). El repositorio no soporta GPU NVIDIA ni CUDA al usar el formato y librería MLX. Para llama.cpp existe una compilación GGUF separada del mismo modelo.
- Despliegue: servidor oMLX (`omlx serve`, API compatible con OpenAI en `http://localhost:8000/v1`) o el script offline incluido `run_qwen4.py`. vLLM, TGI, Ollama y llama.cpp no son compatibles con este build MLX concreto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion / formato | Licencia | Calidad medida |
|---|---|---|---|---|---|
| netprojects/Qwen4-35B-A3B-omp-adapted-LayerFit-MLX-4bit | 35B totales, ~3B activos (denominacion) | 131.072 tokens (configuracion omp) | 4-bit LayerFit, MLX safetensors | Apache 2.0 | Acuerdo top-1 del 90,1 % con BF16 fusionado |
| netprojects/Qwen4-35B-A3B-LayerFit-MLX-4bit | 35B / ~3B activos | no disponible | 4-bit LayerFit, MLX | Apache 2.0 | Mismo esquema de cuantizacion, sin adaptador omp |
| netprojects/Qwen4-35B-A3B-omp-adapted-GGUF | 35B / ~3B activos | no disponible | GGUF para llama.cpp | Apache 2.0 | Adaptador omp, orientado a llama.cpp |
| harness-hub/Qwen4-35B-A3B-omp-adapted | 35B / ~3B activos | no disponible | BF16 sin cuantizar | no disponible | Medido sobre este modelo en los resultados de Harness Hub |

Frente al modelo base sin adaptador, este build sacrifica precisión en dos ajustes (Terminal-Bench 2.1 en high y SWE-bench Pro en xhigh) y reduce tokens de salida en los otros cuatro, con un coste adicional de cuantización inferior al 10 % de discrepancia top-1.

## Limitaciones y advertencias

- Sesgos: no hay información sobre sesgos del modelo base ni del adaptador.
- Riesgo de alucinación: al ser un agregado orientado a edición de código y ejecución de comandos, una salida incorrecta puede traducirse en cambios de ficheros o comandos de shell erróneos; el bucle de agente debe validar las acciones con los tests y el control de versiones.
- Pérdida de precisión medida: el adaptador empeora la precisión respecto al base en dos ajustes (hasta -5,7 puntos en Terminal-Bench 2.1 high y -5,2 en SWE-bench Pro xhigh, con intervalos que tocan cero), por lo que no conviene usarlo como única referencia en esos escenarios.
- Cuantización: es un modelo 4-bit; los expertos enrutados y la tabla n-gram tienen precisión reducida, lo que produce un 9,9 % de discrepancias top-1 en texto y código frente a BF16, con mayor KL en chat (0,075).
- Compatibilidad: funciona solo con Apple Silicon y el runtime MLX de oMLX; no se puede cargar en vLLM, TGI ni llama.cpp.
- Requisitos de memoria: los 35,2 GB de pesos más la tabla n-gram de 12,8 GB obligan a Macs con mucha memoria unificada o a configurar la descarga a SSD; la model card no ofrece cifras exactas de memoria.
- Restricción de herramientas: el ejemplo recomienda ejecutar omp con `supportsReasoningEffort: false` y `--thinking off` para que el servidor controle el esfuerzo; si el cliente envía su propio valor, el modelo puede comportarse de forma distinta a la entrenada.
- El repositorio lleva sin descargas ni "me gusta" en el momento de la consulta y tiene menos de una hora desde su creación: los resultados adjuntos son los de Harness Hub para el modelo sin cuantizar, no pruebas independientes de este build.
- Idiomas: no declarados; no se puede asumir soporte multilingüe amplio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/netprojects/Qwen4-35B-A3B-omp-adapted-LayerFit-MLX-4bit
- Modelo base con adaptador: https://huggingface.co/harness-hub/Qwen4-35B-A3B-omp-adapted
- Modelo base original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Agente oh-my-pi: https://github.com/can1357/oh-my-pi
- Runtime oMLX: https://github.com/jundot/omlx
- Receta LayerFit: https://github.com/internet-projects/layerfit
- Compilacion GGUF equivalente: https://huggingface.co/netprojects/Qwen4-35B-A3B-omp-adapted-GGUF
- Compilacion LayerFit MLX sin adaptador: https://huggingface.co/netprojects/Qwen4-35B-A3B-LayerFit-MLX-4bit
- Variantes con otros adaptadores (GGUF): https://huggingface.co/netprojects/Qwen4-35B-A3B-pi-adapted-GGUF, https://huggingface.co/netprojects/Qwen4-35B-A3B-opencode-adapted-GGUF
- Guia de ejecucion Qwen4: https://huggingface.co/spaces/netprojects/README/blob/main/guides/qwen4.md
