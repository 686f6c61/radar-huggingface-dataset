# projectj/Qwen3.5-0.8B-RecurrentDepth-L4-11

## Resumen

Qwen3.5-0.8B-RecurrentDepth-L4-11 es un adaptador de profundidad recurrente (recurrent-depth adapter) de 4,54 M de parámetros (9 MB, el 0,6 % del modelo base) publicado por projectj sobre el modelo congelado Qwen/Qwen3.5-0.8B. Su funcion es simular un modelo mas profundo sin reentrenar los pesos base: repite los bloques intermedios L04-L11 en T = 4 pasadas (una pasada inicial mas tres bucles recurrentes), lo que expande la profundidad efectiva de 24 a 48 capas.

La innovacion clave son los Depth Mixers independientes por pasada, pequenas redes bottleneck invertidas (2048 a 128 a 1024) que traducen los estados ocultos de entrada y salida del bucle y los reanclan al estado del preludio, evitando la deriva que provoca el bucle ingenuo. Segun la model card, el adaptador eleva la puntuacion total de una evaluacion ciega de 210 items de 148/210 (base) a 157/210 (T = 4), con mejoras marcadas en razonamiento y una reduccion del 25,7 % en tokens generados en modo abierto.

Es relevante ahora porque explora test-time compute mediante profundidad recurrente sobre un modelo hibrido pequeno (Gated DeltaNet mas atencion completa), una linea de investigacion activa para mejorar el razonamiento sin escalar parametros. El autor lo declara explicitamente un artefacto de investigacion no destinado a produccion, con cero descargas y cero likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador de profundidad recurrente sobre transformer hibrido denso (3x Gated DeltaNet + 1x Full Attention por bloque); bucle sobre L04-L11 con Depth Mixers por pasada |
| Parametros totales | 4,54 M entrenables en el adaptador (0,6 % del base de 752,39 M, que permanece congelado al 100 %) |
| Parametros activos | No es MoE. En inferencia T = 4 se ejecutan 752,39 M congelados mas los parametros del adaptador activos desde p >= 1 |
| Longitud de contexto | No disponible (heredada del base Qwen/Qwen3.5-0.8B; no se especifica en la informacion proporcionada) |
| Tipos de cuantizacion | No disponible (el repo solo publica el adaptador; no se documentan cuantizaciones) |
| Idiomas soportados | No disponibles en la ficha de Hugging Face; se asume herencia del base |
| Licencia | Apache 2.0 |
| Formato de pesos | Pesos de transformers (safetensors no confirmado; tamano del repo 0,0 GB) |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-0.8B es un transformer hibrido denso de 24 capas de 752,39 M de parametros que alterna bloques con Token Mixers basados en Gated DeltaNet y atencion completa, junto con MLP SwiGLU de 11,01 M por capa. El adaptador congela todos esos pesos y anade, solo para las pasadas p >= 1, tres Depth Mixers independientes (uno por pasada p = 1, 2, 3), cada uno de 0,79 M de parametros, unos 1/14 del tamano de un MLP. Cada paquete incluye un reentry_mixer (2048 a 128 a 1024) que concatena RMSNorm(h_cur) y RMSNorm(h_anchor) para reubicar la salida de la pasada anterior en el espacio de coordenadas de L04, un exit_mixer (2048 a 128 a 1024) que alinea la salida del bucle con la variedad de L12-L23, y un blend_logit de 1024 escalares que aprende el gating por canal; ademas, la model card menciona LoRA con gating por pasada (activo solo con p >= 1).

Con T = 1 la salida es bit-identica al base (max_logit_diff = 0,0), lo que confirma que el adaptador no altera el comportamiento original. La ablation de profundidades muestra que un bucle ingenuo con T = 2 colapsa (148 a 85/210), compartir un unico mixer entre cuatro pasadas se estanca en 155/210, y con mixers independientes por pasada se alcanza el pico de 157/210 en T = 4 antes de saturar en T = 5 (149/210). No se documentan en la informacion proporcionada los datos de entrenamiento (numero de tokens, composicion del dataset, si se empleo RLHF o DPO) ni el procedimiento de optimizacion.

## Capacidades

- Generacion de texto con decodificacion autoregresiva e inferencia con presupuesto de computo ajustable via T (profundidad recurrente).
- Razonamiento de sentido comun y relaciones de orden: en la evaluacion S3 de 50 items el modelo pasa de 34,0 % (base, T = 1) a 54,0 % (T = 4) con formato restringido, y de 82,0 % a 96,0 % en modo abierto.
- Memoria y recuperacion factual: 100,0 % en S5 en todas las profundidades; 82,0-84,0 % en S2.
- Fluidez en generacion: 100,0 % en la tarea S1 con T = 4 (97,5 % en el base).
- Generacion de codigo: capacidad debil; S4 cae de 36,7 % (T = 1) a 30,0 % (T = 4).
- Agentes y tool calling: no disponible; no se documenta soporte de function calling.
- Multilingue: no disponible.
- Capacidades especiales: el incremento de profundidad actua como test-time compute; en razonamiento abierto reduce tokens generados un 25,7 %, truncamientos a 220 tokens un 80 % y pasos confundidos un 24,6 %.
- No se documentan capacidades de vision, audio ni etiquetas think explicitas en la informacion proporcionada.

## Casos de uso

- Investigacion en profundidad recurrente y test-time compute: el adaptador permite medir el efecto de repetir bloques intermedios (T de 1 a 5) sobre un modelo congelado, con una evaluacion ciega de 210 items reproducible.
- Prototipado de mejores tasas de razonamiento en modelos pequenos: en problemas de ordenaciones y relaciones (tipo S3), T = 4 pasa de 82,0 % a 96,0 % de acierto en modo abierto, utile para demos y validacion de hipotesis.
- Reduccion de coste de generacion en la nube o edge: el adaptador ocupa 9 MB y en modo abierto recorta los tokens de salida un 25,7 % (de 187,1 a 139,0 por consulta), lo que abarata la factura por inferencia en tareas de razonamiento.
- Estudio de estabilidad de bucles: la model card documenta metricas de pasos confundidos (H > 1,0 nats), que sirven para depurar tecnicas de anclaje al estado del preludio.
- Educacion e investigacion academica: el modelo base de 0,8 B y la licencia Apache 2.0 lo hacen viable en entornos docentes sin GPU dedicada para reproducir experimentos de profundidad.
- Base para experimentos de cuantizacion y despliegue: al ser un overlay de 4,54 M sobre un modelo de 752 M, se puede congelar con el base para probar pipelines de servido.

## Benchmarks y rendimiento

Evaluacion ciega de 210 items reportada en la model card (porcentaje de acierto y mean_nll entre parentesis):

| Modelo | Capas efectivas | S1 Fluidez (40) | S2 Factual (50) | S3 Razonamiento (50) | S4 Codigo (30) | S5 Memoria (40) | Total / 210 | mean_nll |
|---|---|---|---|---|---|---|---|---|
| Base T = 1 | 24 | 97,5 % (0,870) | 82,0 % (0,605) | 34,0 % (1,598) | 36,7 % (0,504) | 100,0 % (0,332) | 148 | 0,782 |
| T = 2 | 32 | 97,5 % (0,873) | 82,0 % (1,012) | 56,0 % (1,367) | 23,3 % (0,366) | 100,0 % (0,015) | 155 | 0,727 |
| T = 3 | 40 | 97,5 % (0,866) | 84,0 % (0,876) | 50,0 % (1,588) | 16,7 % (0,381) | 100,0 % (0,010) | 151 | 0,744 |
| T = 4 (publicado) | 48 | 100,0 % (0,910) | 82,0 % (1,237) | 54,0 % (1,345) | 30,0 % (0,403) | 100,0 % (0,014) | 157 | 0,782 |
| T = 5 | 56 | 100,0 % (1,007) | 82,0 % (1,010) | 46,0 % (1,345) | 16,7 % (0,415) | 100,0 % (0,012) | 149 | 0,758 |

Evaluacion abierta de razonamiento S3 (50 items, max_new_tokens = 220, greedy):

| Modelo | Acierto | Tokens totales | Media por consulta | Truncados a 220 | Pasos confundidos (H > 1,0 nats) |
|---|---|---|---|---|---|
| Base T = 1 | 82,0 % (41/50) | 9.357 | 187,1 | 15/50 (30 %) | 1.025 (20,5/consulta) |
| Loop T = 4 | 96,0 % (48/50) | 6.949 | 139,0 | 3/50 (6 %) | 773 (15,5/consulta) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; orientativamente, un modelo denso de 752 M en FP16 requiere alrededor de 1,5-2 GB de memoria, mas overhead de ejecucion, y el adaptador anade 9 MB en disco.
- GPU recomendadas: no se especifican; por tamano, cualquier GPU consumer con 4 GB o mas de VRAM deberia poder ejecutar el base en FP16 (a confirmar experimentalmente).
- Cabe en GPU consumer: previsiblemente si, pero no esta documentado por el autor.
- Opciones de despliegue: transformers (unica libreria declarada); no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El coste computacional crece con T (4 pasadas por L04-L11 en la configuracion publicada).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (S3 / total) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-0.8B base (T = 1) | 752,39 M | no disponible | 34,0 % / 148/210 | Apache 2.0 | Hugging Face (Qwen/Qwen3.5-0.8B) |
| Qwen3.5-0.8B-RecurrentDepth-L4-11 (T = 4) | 752,39 M + 4,54 M | no disponible | 54,0 % / 157/210 | Apache 2.0 | Hugging Face (projectj), 0 descargas |
| Variantes T = 2, 3, 5 del mismo adaptador | 752,39 M + 2,96-5,34 M | no disponible | 56,0 % / 155; 50,0 % / 151; 46,0 % / 149 | Apache 2.0 | no publicadas como releases segun la ficha |

No hay disponibles otros modelos comparables (mismo tamano y misma tecnica de profundidad recurrente) en la informacion proporcionada.

## Limitaciones y advertencias

- Artefacto de investigacion: el propio autor indica "Not intended for production use"; la ficha registra 0 descargas y 0 likes.
- El adaptador solo es valido con el checkpoint concreto Qwen/Qwen3.5-0.8B y la configuracion T = 4 publicada; las profundidades T = 2, 3 y 5 muestran comportamientos distintos y T = 5 satura con caida a 149/210.
- El rendimiento en codigo empeora con la profundidad recurrente: S4 pasa de 36,7 % (base) a 30,0 % (T = 4); la ganancia en razonamiento no es uniforme entre tareas.
- El modelo tiene 0,8 B de parametros: riesgo alto de alucinacion y de razonamiento fragil, como demuestra el caso S3 en el que el base pierde un termino de la cadena de orden y el adaptador solo lo corrige tras repetir el bucle.
- No hay soporte documentado de function calling, agentes, vision ni multilingue; no conviene asumir estas capacidades en produccion.
- Los datos de sesgo, composicion del entrenamiento y datos personales no se documentan en la model card; la evaluacion de 210 items es pequena y propia del autor, sin validacion independiente.
- La licencia Apache 2.0 permite uso comercial, pero el estado de investigacion y la falta de benchmarks estandar recomiendan no desplegarlo en produccion sin evaluacion propia.

## Enlaces

- Hugging Face: https://huggingface.co/projectj/Qwen3.5-0.8B-RecurrentDepth-L4-11
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Perfil del autor: https://huggingface.co/projectj
- Diagrama de arquitectura incluido en el repo: ./architecture.svg
- No se han encontrado en la informacion proporcionada otros enlaces a papers, blogs, repositorios o demos.
