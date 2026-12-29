# netprojects/Qwen4-35B-A3B-dsh-adapted-LayerFit-MLX-4bit

## Resumen

Qwen4-35B-A3B-dsh-adapted-LayerFit-MLX-4bit es una cuantización de 4 bits en formato MLX del modelo Qwen4-35B-A3B con el adaptador `dsh` de Harness Hub ya fusionado en los pesos, distribuida por NetProjects el 29 de diciembre de 2026. El adaptador ajusta el modelo base de Qwen para funcionar como motor de DeepSeek Harness (`dsh`) en todos los niveles de esfuerzo de razonamiento (`low`, `high` y `xhigh`), reduciendo según el autor los tokens de salida por intento resuelto entre un 33 % y un 41 % en los niveles `low` y `high`.

El build está pensado para Apple Silicon y se sirve con oMLX, el runtime que implementa el soporte de Qwen4 en MLX. La cuantización utiliza la receta propia LayerFit: las rutas siempre activas (atención, atención lineal, expertos compartidos y hyper-connections) permanecen en 8 bits, mientras que los expertos enrutados y la tabla de n-gramas de 12,8 GB pasan a 4 bits. El repositorio ocupa 35,2 GB e incluye entrada de imagen, tool calling y la cabeza MTP, sin necesidad de cargar un adaptador aparte.

Su relevancia práctica es acotada: se trata de un modelo derivado de terceros con cero descargas y cero likes en el momento del registro, y las cifras de mejora declaradas provienen del modelo completo sin cuantizar, no de este build.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (qwen4_moe) con atención lineal y hyper-connections; runtime MLX |
| Parametros totales | 35B indicados en el nombre del modelo (recuento sin verificar) |
| Parametros activos | A3B, aproximadamente 3B activos por token según el nombre del modelo |
| Longitud de contexto | 262144 tokens (valor configurado en el ejemplo de perfil para dsh) |
| Tipos de cuantizacion | 4 bits en expertos enrutados y tabla n-gramas; 8 bits en rutas siempre activas |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX, 4-bit) |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B, un transformer de mezcla de expertos con atención lineal, expertos compartidos y hyper-connections, según los nombres de las rutas que la model card describe como siempre activas. Sobre los pesos BF16 (revisión `e45bb952`, con los pesos MTP actualizados) se fusionó el adaptador `harness-hub/Qwen4-35B-A3B-dsh-adapted` (revisión `fba17da0`) mediante una combinación del tipo W + (alpha/...) que aparece truncada en la documentación disponible. El adaptador de Harness Hub entrena al modelo para operar bajo DeepSeek Harness con búsqueda y fetch web desactivados, tal como se refleja en el perfil de ejemplo.

La cuantización LayerFit asigna más bits donde la sensibilidad medida es mayor: atención, atención lineal, expertos compartidos y hyper-connections se mantienen en 8 bits, y los expertos enrutados y la tabla de n-gramas de 12,8 GB bajan a 4 bits, con posibilidad de mapear la tabla en memoria. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO, ni sobre innovaciones de decodificación especulativa más allá de la cabeza MTP incluida.

## Capacidades

- Generación de texto y código, con modo de razonamiento configurable en `low`, `high` y `xhigh` mediante el parámetro `reasoning_effort` de la plantilla de chat.
- Entrada de imagen (pipeline `image-text-to-text`): la build ha superado una prueba de pregunta sobre imagen según el autor.
- Tool calling y uso del resultado de la herramienta, verificado en el servidor oMLX.
- Operación como agente bajo DeepSeek Harness (`dsh`) con razonamiento multi-paso y niveles de esfuerzo mapeados (`off`, `low`, `medium`, `high`, `xhigh`, `max`).
- Cabeza MTP (multi-token prediction) incluida en los pesos.
- Contexto largo de hasta 262144 tokens en la configuración de ejemplo, con límite de 65536 tokens de salida.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Agentes de programación en local sobre Mac: el modelo puede ejecutarse bajo `dsh headless` contra un servidor oMLX en `localhost:8000`, resolviendo tareas de edición de código con tool calling y uso de resultados, sin salida a la nube.
- Asistentes de terminal y automatización de tareas de desarrollo: la fusión del adaptador `dsh` reduce, según Harness Hub, entre 11 y 24 % las llamadas a herramientas por intento resuelto, lo que abarata bucles agénticos largos.
- Procesamiento de documentos con imagen en escritorio: al aceptar entrada de imagen junto con texto, sirve para extraer información de capturas o diagramas en flujos locales de Apple Silicon.
- Razonamiento matemático de ámbito acotado: en la prueba interna del build con GSM8K y razonamiento desactivado acertó 48 de 50 preguntas, suficiente para asistencia aritmética en herramientas internas, no para evaluación de producción.
- Prototipado de aplicaciones conversacionales con contexto largo: los 262144 tokens de ventana permiten mantener conversaciones multi-turno sobre repositorios o documentos extensos, siempre que la memoria del Mac lo permita (el autor recomienda reducir `contextWindow` en equipos pequeños).
- Evaluación comparativa de cuantizaciones: el propio autor publica métricas de fidelidad frente a BF16 (90,4 % de coincidencia de siguiente token en texto y código, 92,7 % en respuestas de chat), útil como referencia para decidir entre builds de 4 y 8 bits.
- Servidor multimodal local con API compatible OpenAI: oMLX expone `openai-completions` en `/v1`, de modo que el modelo puede conectarse a clientes que ya hablan ese protocolo.

## Benchmarks y rendimiento

Los datos de la model card corresponden al modelo completo sin cuantizar medido por Harness Hub bajo dsh 0.2.2-rc.1, no a este build:

| Metrica | Resultado | Nota |
|---|---|---|
| Tokens de salida por intento resuelto (Terminal-Bench 2.1 y SWE-bench Pro, 51 tareas más duras) | −33 % a −41 % en `low` y `high`; ~−10 % en `xhigh` | Frente al modelo base |
| Llamadas a herramienta por intento resuelto | −11 % a −24 % | Frente al modelo base |
| SWE-bench Pro, `low` | −7,3 puntos (IC 95 %: −14,7 a −0,7) | Precisión inferior al base |
| Terminal-Bench 2.1, `xhigh` | −6,1 puntos (IC 95 %: −11,3 a −0,8) | Precisión inferior al base |
| Otros cuatro ajustes de precisión | Intervalos que incluyen cero | Sin diferencia significativa |

Pruebas propias del build frente a los pesos BF16 fusionados con el adaptador, con los mismos token ids:

| Prueba | Tamano | Resultado | KL media (top-64) |
|---|---|---|---|
| Texto plano y código (24 ventanas) | 7.488 posiciones | 90,4 % mismo siguiente token | 0,044 |
| Respuestas de chat (12 prompts) | 451 posiciones | 92,7 % mismo siguiente token | 0,075 |
| Matemáticas (GSM8K, razonamiento desactivado) | 50 preguntas | 48 correctas | no disponible |

La KL está medida sobre los 64 tokens más probables del modelo de referencia y no es comparable con la publicada en la página GGUF.

## Requisitos de hardware

- Almacenamiento: 35,2 GB de pesos; la tabla de n-gramas de 12,8 GB puede mapearse en memoria.
- Plataforma: Apple Silicon exclusivamente (runtime MLX vía oMLX, probado con oMLX 0.8.7 y el runtime Qwen4 de oMLX instalado por Homebrew).
- VRAM/memoria unificada: no disponible como cifra oficial; el autor indica que en Mac pequeños funcionan las opciones `qwen4_ple_ssd_offload` y `moe_expert_offload_enabled`, y recomienda reducir `contextWindow` si falta memoria.
- Cabe en GPU de consumo: no en GPU NVIDIA/AMD; el formato es MLX, no GGUF ni safetensors estándar de PyTorch.
- Despliegue: servidor oMLX (`omlx serve`) o el runner offline incluido `run_qwen4.py`, con dependencias `transformers==5.25.1`, `xgrammar==0.2.9`, `torch==2.15.0` y `torchvision==0.29.2`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este build (netprojects, dsh-adapted, MLX 4-bit) | 35B totales / A3B activos (sin verificar) | 262144 tokens (config. ejemplo) | LayerFit 4-bit (8-bit en rutas activas) | Apache 2.0 | HF, 0 descargas, 0 likes |
| Qwen4-35B-A3B-LayerFit-MLX-4bit (netprojects) | 35B totales / A3B activos | no disponible | LayerFit 4-bit con los mismos ajustes | Apache 2.0 | HF; misma receta sin adaptador dsh |
| harness-hub/Qwen4-35B-A3B-dsh-adapted | 35B totales / A3B activos | no disponible | BF16 (modelo base del adaptador) | Apache 2.0 (según metadatos) | HF; referencia de las métricas declaradas |
| Qwen/Qwen4-35B-A3B (modelo original) | 35B totales / A3B activos | no disponible | BF16 | Apache 2.0 (según metadatos del derivado) | HF; modelo upstream |

No se dispone de resultados de benchmarks comparativos con otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Las mejoras de eficiencia y las pérdidas de precisión citadas (hasta −7,3 puntos en SWE-bench Pro a `low`) corresponden al modelo completo sin cuantizar; la build de 4 bits puede degradar esos resultados y no se han publicado evaluaciones de precisión agéntica sobre ella.
- La prueba de matemáticas es de solo 50 preguntas, de modo que una diferencia de una o dos respuestas no es significativa.
- El recuento de parámetros está sin verificar y no debe usarse para inferir el tamaño de los pesos ni la memoria necesaria.
- La licencia Apache 2.0 se declara en los metadatos del derivado; el modelo upstream y el adaptador figuran con la misma licencia según los datos disponibles, pero no se ha verificado el cumplimiento de obligaciones de atribución de capas intermedias.
- El uso está restringido en la práctica a Apple Silicon con oMLX: no hay versiones GGUF ni de otros runtimes de esta build concreta.
- El adaptador se entrenó con búsqueda y fetch web desactivados; el perfil de dsh de ejemplo los mantiene desactivados, por lo que activarlos puede degradar el comportamiento esperado.
- No hay información sobre sesgos, idiomas soportados ni tasas de alucinación.
- Modelo recién publicado (29 de diciembre de 2026), sin descargas ni validación de la comunidad; adecuado para evaluación, no para producción sin pruebas propias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/netprojects/Qwen4-35B-A3B-dsh-adapted-LayerFit-MLX-4bit
- Modelo base con adaptador: https://huggingface.co/harness-hub/Qwen4-35B-A3B-dsh-adapted
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Build LayerFit MLX 4-bit sin adaptador: https://huggingface.co/netprojects/Qwen4-35B-A3B-LayerFit-MLX-4bit
- Guía de ejecución de Qwen4: https://huggingface.co/spaces/netprojects/README/blob/main/guides/qwen4.md
- Repositorio de LayerFit: https://github.com/internet-projects/layerfit
- oMLX: https://github.com/jundot/omlx
- DeepSeek Harness (dsh): https://www.npmjs.com/package/@deepseek-ai/dsh
- NetProjects: https://netprojects.com
