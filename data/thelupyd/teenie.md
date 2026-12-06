# TheLupyd/teenie

## Resumen

Teenie es un modelo de aprendizaje en contexto (in-context learning) disenado especificamente para inferir reglas aritmeticas ocultas de la forma `c = f(a, b)` a partir de 999 ejemplos y responder preguntas nuevas en un unico paso hacia adelante. Lo desarrolla Sri Pranav Tene (TheLupyd) y se publica bajo licencia MIT. Su relevancia radica en que aborda un problema acotado pero dificil: la induccion de programas aritmeticos a partir de ejemplos, sin acceso a la formula y con pesos congelados durante la inferencia.

El modelo tiene 1.145.339 parametros y los mismos pesos funcionan tanto con numeros de 16 como de 32 bits. No es un modelo de lenguaje general: es un experimento de razonamiento algoritmico en contexto, con un diseno de un token por bit de respuesta y refinamiento iterativo en 12 rondas. Se distribuye en formato PyTorch y ONNX, lo que permite ejecutarlo en navegador mediante onnxruntime-web con backend WebGPU.

Es relevante ahora porque demuestra que un modelo muy pequeno (1,1 M de parametros) puede superar a arboles gradient-boosted y a una red neuronal pequena entrenados especificamente por tarea en varios grupos de reglas held-out, y porque publica todos los experimentos y el codigo de entrenamiento de forma abierta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atencion bit a bit y refinamiento iterativo en 12 rondas (un token por bit de respuesta) |
| Parametros totales | 1.145.339 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 999 ejemplos de entrada `(a, b, c)` y hasta 64 preguntas `(a, b)` por inferencia |
| Tipos de cuantizacion | no disponible (se distribuyen pesos en float32 para ONNX w32 y w16; no se documentan cuantizaciones adicionales) |
| Idiomas soportados | no disponible (modelo no linguistico, opera sobre enteros) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`teenie.pt`), ONNX (`teenie-w32.onnx`, `teenie-w16.onnx`) |

## Arquitectura y entrenamiento

Teenie emplea una arquitectura tipo transformer en la que cada bit de la respuesta se representa como un token. Cada bit de respuesta lee los ejemplos bit a bit mediante atencion, y la respuesta completa se refina a lo largo de 12 rondas con los mismos pesos compartidos. Cada pregunta mantiene dos registros scratch que escribe y relee en cada ronda, y 64 ejemplos resueltos se ejecutan en paralelo junto a las preguntas. Nada de la operacion a realizar esta incorporado de forma explicita en la arquitectura: el modelo debe inducir la regla a partir de los ejemplos.

El entrenamiento se realizo exclusivamente con reglas sinteticas: operaciones individuales, expresiones aleatorias de 1 a 5 operaciones, cadenas y bucles, tanto a 16 como a 32 bits, en una GPU de portatil de 4 GB. El modelo se entreno con una unica semilla y los resultados publicados provienen de un solo modelo. No se documenta el numero exacto de tokens de entrenamiento ni si hubo RLHF o DPO (no aplica en este dominio). La innovacion tecnica destacable es el esquema de refinamiento iterativo con pesos compartidos y la representacion bit a bit con salida de probabilidad por bit.

## Capacidades

- Inferencia de reglas aritmeticas ocultas de la forma `c = f(a, b)` a partir de 999 ejemplos, en un unico paso hacia adelante con pesos congelados.
- Soporte de numeros de 16 y 32 bits con los mismos pesos.
- Salida de probabilidad para cada bit de cada respuesta, lo que permite estimar confianza (la confianza se define como el bit menos seguro).
- Multiplicacion directa de entradas (`a*b` es 89% exacta a 32 bits).
- Generalizacion a tipos de operacion no vistos en entrenamiento (division, resto, rotaciones, condicionales) con un 73,1% de exactitud.
- Composiciones ocultas de operaciones y expresiones aleatorias de 2 a 7 operaciones.
- Bucles no vistos en entrenamiento y bucles mas largos que los de entrenamiento.
- Ejecucion en navegador (onnxruntime-web con WebGPU) y en CPU/GPU via onnxruntime.
- No soporta tool calling, function calling, agentes, vision, audio ni capacidades multilingues (no es un modelo de lenguaje general).

## Casos de uso

- Induccion de programas aritmeticos a partir de ejemplos: dado un conjunto de pares entrada-salida, el modelo infiere la regla subyacente y la aplica a nuevas entradas, util para sintesis de programas acotada a operaciones enteras.
- Deteccion de patrones en datos tabulares con estructura aritmetica oculta: el modelo puede usarse como referencia para comprobar si una relacion entre columnas sigue una regla de tipo `c = f(a, b)` antes de ajustar modelos estadisticos.
- Educacion y demostraciones interactivas: la demo en navegador permite explorar como un modelo pequeno induce reglas, adecuada para ensenar conceptos de in-context learning y razonamiento algoritmico.
- Investigacion en in-context learning: sirve como baseline reproducible (codigo y experimentos abiertos) para comparar con TabPFN y otros aprendices en contexto en tareas aritmeticas.
- Analisis de cajas negras aritmeticas: dado un dispositivo o funcion que aplica una regla entera desconocida, el modelo puede aproximar su comportamiento a partir de ejemplos observados.
- Pruebas de robustez de modelos pequenos: su naturaleza ligera (1,1 M de parametros) permite ejecutarlo en hardware modesto para experimentar con variantes de entrenamiento y semillas.
- Verificacion de outputs con confianza: la salida por bit con probabilidad permite filtrar respuestas poco fiables (cuando todos los bits superan el 99% de confianza, la respuesta fue correcta el 99-100% de las veces en todos los grupos evaluados).

## Benchmarks y rendimiento

Resultados a 32 bits sobre reglas no vistas en entrenamiento. "Bits recuperados" se define como 32 + log2 de la probabilidad que el modelo asigna a la respuesta verdadera (0 es una adivinanza ciega, 32 es certeza y acierto).

| Grupo de test | Exacto | Bits recuperados | Mejor lookup |
|---|---|---|---|
| Operaciones individuales held-out | 100% | 32,0 | 21,8 |
| Nuevos tipos de operacion (division, resto, rotaciones, condicionales) | 73,1% | 27,2 | 12,0 |
| Un producto y luego un paso | 68,9% | 30,0 | 2,2 |
| Composiciones ocultas | 62,0% | 27,2 | 4,8 |
| Expresiones aleatorias de 2, 3-4 y 5-7 operaciones | 23-25% | 12,8-14,5 | 1,5-2,5 |
| Bucles no vistos en entrenamiento | 17,5% | 13,6 | 5,2 |
| Bucles mas largos que los de entrenamiento | 28,7% | 13,3 | 7,8 |

Comparacion con modelos ajustados por tarea (bits recuperados a 32 bits):

| Grupo held-out | Teenie | Arboles ajustados por tarea | Red pequena ajustada por tarea |
|---|---|---|---|
| Expresiones aleatorias de 6-10 pasos | 19,9 | 18,5 | 12,9 |
| Productos | 11,7 | 3,8 | 0,4 |
| Automatas celulares (reglas 30, 110) | 9,1 | 2,9 | 0,0 |
| Expresiones profundas con constantes | 8,7 | 2,0 | 0,0 |
| S-box aleatoria dentro de aritmetica | 7,8 | 1,2 | 0,0 |
| Pasos dependientes de datos | 6,4 | 1,5 | 0,1 |
| Bucles | 3,8 | 2,4 | 0,2 |
| Mezclas de rotaciones | 3,6 | 8,6 | 0,0 |
| Hashes (control) | 0,0 | 0,0 | 0,0 |

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; los ficheros ONNX ocupan 8,3 MB (w32) y 7,9 MB (w16), por lo que caben holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con soporte onnxruntime (CPU o GPU); el entrenamiento original se hizo en una GPU de portatil de 4 GB.
- Cabe en GPU consumer: si, en cualquier GPU moderna e incluso en CPU.
- Opciones de despliegue: onnxruntime (CPU/GPU), onnxruntime-web con backend WebGPU, PyTorch (cargando `teenie.pt` con el codigo del repositorio de GitHub).
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Teenie | 1.145.339 | 999 ejemplos + hasta 64 preguntas | In-context learning aritmetico bit a bit | MIT | Hugging Face, GitHub, demo web |
| TabPFN | no disponible | no disponible | In-context learning para datos tabulares | no disponible | no disponible |
| Arboles gradient-boosted ajustados por tarea | no disponible | no disponible | Aprendizaje supervisado por tarea | no disponible | no disponible |
| Red neuronal pequena ajustada por tarea | no disponible | no disponible | Aprendizaje supervisado por tarea | no disponible | no disponible |

El autor indica que Teenie aun no se ha comparado con TabPFN ni con otros aprendices en contexto publicados. Los arboles y la red pequena son baselines ajustados por tarea incluidos en la propia model card.

## Limitaciones y advertencias

- Multiplica sus entradas (`a*b` es 89% exacta a 32 bits) pero no valores que computa primero: `(a+b)*a` o `a*a - b*b` solo aciertan los seis bits mas bajos aproximadamente.
- Las rotaciones le son nuevas y las reglas disenadas para mezclar bits (hashes, cifrados, incluso una ronda add-rotate-xor) estan fuera de su alcance.
- Los numeros hacen wrap en el ancho tras cada paso, como registros de 32 bits.
- No se ha comparado con TabPFN ni con otros aprendices en contexto publicados.
- Entrenado con una unica semilla; los resultados provienen de un solo modelo.
- Es un modelo de dominio muy acotado (aritmetica entera); no es un modelo de lenguaje general ni soporta tool calling, agentes, vision o audio.
- No se documentan sesgos conocidos ni riesgos de alucinacion en el sentido linguistico, pero si existe riesgo de respuestas incorrectas en reglas fuera de distribucion (hashes, mezclas de rotaciones).
- Restricciones de licencia: MIT, permite uso comercial sin restricciones documentadas.
- Caveat para produccion: la fiabilidad depende del grupo de reglas; conviene usar la confianza por bit para filtrar respuestas, ya que cuando todos los bits superan el 99% de confianza la respuesta fue correcta el 99-100% de las veces en los grupos evaluados.

## Enlaces

- Hugging Face: https://huggingface.co/TheLupyd/teenie
- Demo en navegador: https://teenie.lupyd.com/try/
- Write-up: https://teenie.lupyd.com/writeup/
- Codigo, entrenamiento y experimentos: https://github.com/ash-hashtag/teenie
- Perfil del autor: https://www.linkedin.com/in/sri-pranav-tene
- Progreso del sucesor Mega: https://teenie.lupyd.com
