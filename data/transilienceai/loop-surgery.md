# transilienceai/loop-surgery

## Resumen

Loop Surgery es un artefacto de investigación publicado por transilienceai que no consiste en un modelo entrenado al uso, sino en un método reproducible para convertir un transformer preentrenado en un modelo de profundidad recurrente ("looped") con pesos atados, junto con una investigación empírica de cinco experimentos sobre si esa cirugía mejora el razonamiento. La técnica colapsa un bloque contiguo de capas decoder en un pseudo-módulo `LoopedMiddle` que se ejecuta K veces con los mismos pesos, combinando el resultado de una pasada con el de K pasadas mediante una compuerta escalar de interpolación inicializada a cero. La propiedad clave es que, con la compuerta a cero, el modelo modificado es bit a bit idéntico al base, lo que permite abrir la recurrencia de forma estable durante el entrenamiento sin perturbar el comportamiento original.

El trabajo se apoya en modelos base abiertos de la familia Qwen3 (0.6B para la prueba de invariante, 1.7B para los entrenamientos de "heal" y 8B como profesor de destilación), todos con licencia Apache-2.0. La relevancia actual reside en que aborda la línea de "cómputo latente en tiempo de test" (modelos recurrentes en profundidad como Inkling-2-Mini de Thinking Machines) desde una perspectiva poco habitual: en lugar de publicar un modelo grande, publica una receta verificable y un resultado nulo honesto. El hallazgo principal es que la cirugía ligera seguida de un reentrenamiento corto no supera a un control de una sola pasada emparejado, con una ventaja máxima de aproximadamente 0,0024 nats (en torno al 0,1 %) de NLL en datos retenidos.

El repositorio se describe explícitamente como una release de método, prueba y métricas, no de pesos de gran tamaño. Está pensado para investigadores que quieran reproducir el experimento o reutilizar la cirugía en sus propios modelos, no para despliegue en producción como generador de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder con bloque medio recurrente en profundidad y pesos atados (`LoopedMiddle`), compuerta escalar de interpolación con init a cero |
| Parametros totales | Depende del modelo base: 0.6B (Qwen3-0.6B), 1.7B (Qwen3-1.7B), 8B (Qwen3-8B, solo como profesor); el repositorio no distribuye pesos |
| Parametros activos | No aplica (no es MoE en esta release; la inspiración Inkling-2-Mini sí es MoE, pero no forma parte del artefacto) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen3; no se especifica en la información) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | No disponible (release de código y scripts; los pesos base se obtienen de los repositorios Qwen3 en Hugging Face) |

## Arquitectura y entrenamiento

La arquitectura parte de un transformer decoder estándar (Qwen3) al que se le aplica una transformación estructural: un bloque contiguo de capas del medio se reutiliza K veces con pesos compartidos literalmente (los objetos de capa se reutilizan, no se copian). La salida se calcula como `out = y1 + gate * (yK - y1)`, donde `y1` es la pasada simple equivalente al comportamiento base e `yK` la aplicación repetida del bloque. El único parámetro nuevo es el escalar `gate`, inicializado a cero, lo que garantiza identidad bit a bit con el modelo original en el arranque. La model card documenta dos trampas de integración: exponer `attention_type` en el pseudo-módulo para que el bucle forward estándar de `Qwen3Model` seleccione la máscara causal correcta, y restringir el atajo de "no-op con gate cero" a inferencia, ya que cortocircuitar en entrenamiento dejaría la compuerta fuera del grafo de autograd y nunca recibiría gradiente.

El entrenamiento se realizó mediante "heal runs" sobre datos de razonamiento de seguridad (razonamiento autorizado con etiquetas think visibles), con cuatro variantes documentadas (`main`, `strong`, `gate`, `deepsup`) y una quinta vía de destilación de trazas usando Qwen3-8B como profesor con trazas think y soft-KL. Se comparó siempre contra un control de una sola pasada emparejado. El framework es PyTorch con Transformers 4.56.2, versión contra la que se validó el pseudo-módulo. No se especifican en la información el número de tokens de entrenamiento ni la composición detallada del dataset más allá de la temática de seguridad.

## Capacidades

- Generación de texto condicionada al modelo base Qwen3 subyacente (0.6B o 1.7B), con la recurrencia latente activable mediante la compuerta.
- Razonamiento latente en tiempo de test: la profundidad efectiva se puede ajustar en inferencia (se documenta un dial funcional de 3 a 5 pasadas) sin emitir más tokens.
- Preservación de comportamiento del base: en la prueba de invariante, la generación greedy con gate a cero es idéntica a la del modelo original.
- Razonamiento de seguridad autorizado con etiquetas think visibles, comportamiento que se conserva tras la cirugía.
- Soporte de destilación de trazas desde un profesor mayor (Qwen3-8B) mediante soft-KL.
- No se documentan capacidades de tool calling, function calling, agentes multi-paso, visión ni audio en la información disponible.

## Casos de uso

- Investigación reproducible sobre profundidad recurrente: el script `prove_invariant.py` permite verificar en CPU (aproximadamente un minuto) que la cirugía es bit a bit idéntica al base con gate a cero, como punto de partida para experimentos propios.
- Estudio de cómputo latente en tiempo de test: el dial de profundidad (3 a 5 pasadas) permite medir el efecto de más cómputo por token sin generar más tokens, útil para comparar curvas de NLL frente a profundidad.
- Reutilización de la cirugía en modelos propios: `loopify.py` se puede aplicar a otros transformers decoder compatibles con el bucle forward de Qwen3 en Transformers 4.56.2, como técnica de investigación.
- Destilación de razonamiento desde profesores mayores: `modal_distill.py` sirve de plantilla para entrenar un modelo pequeño con trazas think y soft-KL de un profesor de 8B.
- Docencia y divulgación técnica: el Space interactivo y el blog permiten mostrar en vivo la prueba de invariante y los resultados de los cinco experimentos, útil en cursos de arquitecturas eficientes.
- Toma de decisiones de I+D: el memo de decisión incluido en `reports/` documenta cómo un estudio de aproximadamente 7,5 dólares evitó una inversión de miles en un "loopify" a gran escala, plantilla útil para evaluar apuestas de entrenamiento.
- Evaluación de resultados nulos en publicaciones: el repositorio sirve como ejemplo metodológico de cómo documentar y publicar un resultado negativo riguroso con métricas crudas en JSON.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card reporta métricas propias de los experimentos:

| Metrica | Resultado |
|---|---|
| Diferencia de NLL retenida (looped vs control de una pasada) | Máximo aproximado de 0,0024 nats (en torno al 0,1 %) |
| Sensibilidad a los ajustes probados | No sensible a ninguno; los dos ajustes dirigidos al bucle lo empeoraron |
| Invariante con gate a cero | `max|loop-base| = 0.000e+00` (bit a bit idéntico) |
| Dial de profundidad | Funcional (se documenta 3→5 pasadas) |
| Generación greedy con gate a cero | Idéntica al base |

## Requisitos de hardware

- La prueba de invariante (`prove_invariant.py`) se ejecuta en CPU en aproximadamente un minuto sobre Qwen3-0.6B, sin GPU.
- Los heal runs se ejecutaron sobre Qwen3-1.7B; la información no detalla el hardware exacto empleado.
- La destilación usa Qwen3-8B como profesor, lo que requiere memoria para el profesor y el estudiante de forma simultánea; no se especifica VRAM concreta.
- El repositorio no distribuye pesos, por lo que el despliegue en producción de un generador de texto no es su propósito; los pesos base se obtienen de los repositorios oficiales de Qwen3.
- Opciones de despliegue: al ser código de investigación sobre Transformers 4.56.2, el marco natural es PyTorch con esa versión; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- No se publican datos de latencia ni throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Loop Surgery (este artefacto) | Depende del base (0.6B / 1.7B / 8B profesor) | No disponible | Cirugía de profundidad recurrente sobre modelo preentrenado; release de método y métricas | Apache-2.0 | Código y scripts en Hugging Face; sin pesos propios |
| Inkling-2-Mini (Thinking Machines) | No disponible | No disponible | Modelo recurrente en profundidad con mezcla de expertos, entrenado desde cero para cómputo latente | No disponible | Pesos publicados en Hugging Face; citado como inspiración, no redistribuido aquí |
| Qwen3-1.7B (modelo base) | 1,7B | No disponible | Transformer decoder denso convencional | Apache-2.0 | Pesos en Hugging Face |

La comparación relevante es conceptual: Inkling-2-Mini entrena la recurrencia desde el inicio, mientras que Loop Surgery la añade a posteriori sobre un modelo existente y mide si esa vía barata compensa; el resultado reportado es que, a esta escala, no lo hace.

## Limitaciones y advertencias

- El resultado principal es un nulo: la cirugía ligera más heal no supera al control de una pasada en NLL retenida, con una ventaja máxima de aproximadamente 0,1 %.
- No es un modelo listo para producción: el repositorio no incluye pesos de gran tamaño ni artefactos de despliegue.
- Solo se validó contra Transformers 4.56.2; otras versiones pueden romper el bucle forward estándar que impulsa el pseudo-módulo.
- El atajo de gate cero debe restringirse a inferencia; usarlo en entrenamiento impide que la compuerta reciba gradiente, una trampa de corrupción silenciosa documentada.
- El pseudo-módulo debe exponer `attention_type` y todas las capas del bloque deben compartir el mismo tipo de atención; de lo contrario, la máscara causal puede seleccionarse de forma incorrecta.
- Los experimentos se limitaron a razonamiento de seguridad en inglés sobre modelos de 0.6B y 1.7B; la extrapolación a otras tareas, idiomas o escalas no está validada.
- Riesgo de alucinación y sesgos: heredados del modelo base Qwen3, no evaluados de forma específica en esta release.
- La licencia Apache-2.0 cubre el código y los scripts, pero el uso comercial de los pesos base queda sujeto a la licencia de cada modelo Qwen3.
- Inkling-2-Mini se cita como inspiración y no forma parte de la release ni se redistribuye.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/transilienceai/loop-surgery
- Demo interactiva (Space): https://huggingface.co/spaces/rkreddyp/loop-surgery
- Blog de análisis: https://huggingface.co/blog/rkreddyp/loop-surgery
- Modelo base Qwen3-0.6B: https://huggingface.co/Qwen/Qwen3-0.6B
- Modelo base Qwen3-1.7B: https://huggingface.co/Qwen/Qwen3-1.7B
- Modelo base Qwen3-8B (profesor de destilación): https://huggingface.co/Qwen/Qwen3-8B
- Inspiración, Inkling-2-Mini (Thinking Machines): https://huggingface.co/thinkingmachines/Inkling-2-Mini
