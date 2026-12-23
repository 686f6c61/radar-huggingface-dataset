# Tr4m0ryp/quantum-toy-grammar-4q

## Resumen

`quantum-toy-grammar-4q` es un modelo de lenguaje de juguete desarrollado por el usuario Tr4m0ryp que predice la siguiente palabra en un idioma artificial de 16 palabras. Lo relevante no es su capacidad, sino su transparencia: todo el circuito cuantico de cuatro qubits (224 parametros entrenados) se simula exactamente con NumPy en un unico archivo Python, sin necesidad de hardware cuantico ni de librerias pesadas. El modelo lee dos palabras de contexto y genera la tercera mediante la regla de Born, donde las probabilidades son directamente los cuadrados de las amplitudes.

Su proposito es didactico: permite inspeccionar cada numero entre la entrada y la salida, y como la gramatica subyacente es conocida, existe una cota teorica de rendimiento (0.6033 nats por palabra) contra la que medir el modelo. Alcanza 0.6127 nats con un arranque afortunado, aunque nueve ejecuciones adicionales se quedaron entre 0.648 y 0.693. Es, por tanto, una herramienta de ensenanza del machine learning cuantico, no un modelo competitivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Circuito cuantico variacional de 4 qubits simulados (Born-rule circuit) |
| Parametros totales | 224 numeros entrenados |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2 palabras (bigrama) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (vocabulario artificial de 16 palabras) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo implementa un circuito cuantico de 4 qubits con 16 amplitudes complejas que codifican las 16 palabras del vocabulario (de 0000 a 1111 en binario). La entrada son dos palabras de contexto `(u, v)`: cada una indexa una tabla de angulos de rotacion por qubit (tablas A y B, 16 filas x 4 angulos cada una) que se aplican como compuertas `R_z(B) · R_y(A)` sobre el estado inicial `|0000⟩`. A continuacion se aplican ocho capas identicas, cada una con tres rotaciones por qubit (`R_z · R_y · R_x`, parametros `θ_{l,q,1..3}`) seguidas de un anillo de cuatro compuertas CNOT (0→1, 1→2, 2→3, 3→0) que entrelazan los qubits. La probabilidad de cada palabra se obtiene por la regla de Born: `P(w|c) = |α_w(c)|²`, sin softmax.

El entrenamiento minimiza la entropia cruzada media sobre 2.000 frases muestreadas (N = 14.000 palabras) durante 1.500 pasos de optimizacion. La gramatica genera frases del tipo "the cat sat on a mat .", donde la ultima posicion depende de la palabra a dos pasos de distancia, lo que exige un modelo que mire al menos dos palabras de contexto. La simulacion completa reside en un unico archivo Python con NumPy, sin dependencias de frameworks cuanticos.

## Capacidades

- Generacion de texto restringida a un vocabulario artificial de 16 palabras en ingles.
- Prediccion de siguiente palabra condicionada a un contexto de dos palabras (bigrama).
- Modelado probabilistico exacto mediante amplitudes cuanticas y regla de Born.
- Inspeccion completa de estados intermedios: cada amplitud compleja del circuito es accesible.
- Simulacion exacta en CPU con NumPy, sin hardware cuantico.
- Valor didactico: ilustra rotaciones, entrelazamiento (CNOT) y medicion en un LM minimo.
- No soporta tool calling, agentes, vision, audio ni modos de razonamiento extendido.

## Casos de uso

- Docencia de machine learning cuantico: el modelo permite recorrer paso a paso como un circuito cuantico produce una distribucion de probabilidad sobre palabras, imprimiendo cada amplitud intermedia sin cajas negras.
- Ilustracion de la regla de Born en un LM: sirve para explicar por que `|α_w|²` actua como probabilidad normalizada sin necesidad de softmax, con un ejemplo trabajado ("the cat" → 0.66 para "sat", 0.32 para "ran").
- Estudio de entrelazamiento en modelos de lenguaje: las compuertas CNOT en anillo demuestran por que sin correlaciones entre qubits no se pueden representar la mayoria de distribuciones de palabras.
- Comparacion controlada frente a modelos clasicos: al conocerse la cota teorica (0.6033 nats), se puede medir la brecha de un circuito cuantico frente a un softmax lineal (0.6047) de forma objetiva.
- Analisis de sensibilidad al inicializacion: las nueve ejecuciones con resultados entre 0.648 y 0.693 permiten estudiar la varianza de entrenamiento en circuitos variacionales pequenos.
- Prototipado educativo de simuladores: el archivo Python unico sirve como base para experimentar con profundidad de capas, numero de qubits o topologias de CNOT en entornos de ensenanza.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Entropia cruzada (mejor ejecucion) | 0.6127 nats/palabra |
| Cota teorica de la gramatica | 0.6033 nats/palabra |
| Softmax lineal (272 parametros) | 0.6047 nats/palabra |
| Rango en 9 ejecuciones adicionales | 0.648 - 0.693 nats/palabra |
| Evaluacion | Exacta sobre los 33 pares de palabras posibles |

## Requisitos de hardware

- Inferencia en CPU: el simulador completo cabe en un archivo Python con NumPy; no requiere GPU.
- Memoria: estado cuantico de 16 amplitudes complejas (unos pocos cientos de bytes), mas las tablas de angulos.
- GPU recomendadas: no aplica; cualquier CPU moderna ejecuta la simulacion en milisegundos.
- Cabe en cualquier consumer GPU y en Raspberry Pi; tambien en CPU sin aceleracion.
- Despliegue: no hay integracion con vLLM, llama.cpp, Ollama ni TGI; se ejecuta directamente con el script Python del autor.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| quantum-toy-grammar-4q | 224 | 2 palabras | 0.6127 nats (mejor ejecucion) | CC-BY-4.0 | Hugging Face |
| Softmax lineal de referencia | 272 | 2 palabras | 0.6047 nats | No disponible | Referencia en la model card |
| Cota teorica de la gramatica | No aplica | 2 palabras | 0.6033 nats | No aplica | Referencia en la model card |

No se dispone de otros modelos comparables de la misma categoria (LM cuantico de juguete) en la informacion proporcionada.

## Limitaciones y advertencias

- Vocabulario artificial de 16 palabras y contexto de solo dos palabras: no es util para tareas reales de generacion de texto.
- No se ejecuto en hardware cuantico; todo es simulacion clasica exacta.
- Alta varianza de entrenamiento: nueve de diez ejecuciones quedaron entre 0.648 y 0.693 nats, lejos del 0.6127 reportado.
- Un softmax lineal mas simple (272 parametros) supera al circuito (0.6047 frente a 0.6127 nats).
- Riesgo de alucinacion no aplicable en sentido convencional, pero el modelo solo puede emitir palabras de su vocabulario artificial.
- Licencia CC-BY-4.0 permite uso comercial con atribucion; no obstante, su valor practico en produccion es nulo.
- Sin soporte de tool calling, agentes, vision ni modos de razonamiento.
- No hay resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) porque el modelo no opera sobre tareas generales.

## Enlaces

- Hugging Face: https://huggingface.co/Tr4m0ryp/quantum-toy-grammar-4q
