# Tr4m0ryp/quantum-word-models

## Resumen

`Tr4m0ryp/quantum-word-models` es una coleccion de ocho modelos de lenguaje de juguete implementados como circuitos cuanticos simulados, publicados por el usuario Tr4m0ryp. Cada circuito recibe las ultimas seis palabras de un cuento infantil y devuelve una distribucion de probabilidad sobre el siguiente token, obtenida directamente de la regla de Born (modulo al cuadrado de las amplitudes) sin capa softmax clasica. Todo se ejecuta en hardware convencional mediante simulacion con NumPy: no se ha usado ningun ordenador cuantico real.

El interes del experimento es metodologico: comprobar hasta donde llega un circuito variacional de 10 o 12 qubits (vocabularios de 1.024 y 4.096 palabras) cuando debe emitir todas sus probabilidades de forma nativa, sin una cabeza de salida neuronal. Los circuitos se entrenaron por destilacion de conocimiento desde TinyStories-33M, guardando en cada posicion las 32 palabras mas probables del profesor.

El resultado es honesto y acotado: el mejor circuito de 10 qubits alcanza una perplejidad de 58,4 con 19.284 parametros entrenados en 53.048 posiciones de test, frente a 63,9 de un modelo neuronal de tamano comparable, pero muy lejos de los 26,1 que logra un modelo neuronal mejor construido con 18.960 parametros. Es un artefacto de investigacion, no un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Circuito cuantico variacional (ansatz hardware-efficient con rotaciones Rx, Ry, Rz y cadena de puertas CNOT), simulado |
| Parametros totales | 19.284 en el mejor circuito de 10 qubits (variantes de 10 y 12 qubits; el resto no disponible) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 6 palabras (ventana fija) |
| Tipos de cuantizacion | no disponible (pesos en precision de entrenamiento; simulacion en NumPy) |
| Idiomas soportados | ingles (`en`) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors |
| Numero de qubits | 10 (vocabulario 1.024) y 12 (vocabulario 4.096) |
| Capas del circuito | no disponible (se mencionan inyecciones de contexto antes de las capas 1, 5, 9 y 13 para R=4) |
| Tamano del repo | 0,0 GB (aproximado, repo muy pequeno) |
| Libreria | safetensors |

## Arquitectura y entrenamiento

Cada modelo es un circuito cuantico parametrizado. Los ultimos seis tokens se proyectan mediante una tabla de embeddings de 16 numeros por palabra (96 dimensiones en total) y una transformacion lineal que produce angulos de rotacion (dos por qubit). Esos angulos inicializan el estado cuantico mediante puertas Ry y Rz. A continuacion se aplican capas consistentes en rotaciones entrenables Rx, Ry y Rz sobre cada qubit seguidas de una cadena de puertas CNOT entre qubits vecinos. El estado final es un vector de 2^n amplitudes complejas; cada patron de bits corresponde a una palabra del vocabulario y su probabilidad es el modulo al cuadrado de la amplitud normalizada (regla de Born), sin softmax.

El entrenamiento es por destilacion de conocimiento desde TinyStories-33M: el profesor genero, para 3.000 cuentos, las 32 palabras mas probables en cada posicion (dataset `Tr4m0ryp/qlm-distill-p100`). La perdida es entropia cruzada contra esas 32 probabilidades renormalizadas. Se uso el optimizador Adam durante 8 epocas, con learning rate inicial 0,01 y decaimiento coseno hasta 0, y tamano de lote 2.048 para 10 qubits y 512 para 12 qubits. La inyeccion de contexto puede repetirse en varias capas (R=4 aplica los angulos de palabra antes de las capas 1, 5, 9 y 13).

## Capacidades

- Generacion de texto autoregresiva en ingles sobre cuentos infantiles simples, con ventana de contexto de solo seis palabras.
- Modelado de lenguaje a nivel de palabra con vocabulario cerrado de 1.024 o 4.096 entradas.
- Emision nativa de distribuciones de probabilidad mediante la regla de Born, sin capa softmax.
- Simulacion completa en CPU con NumPy, sin dependencia de hardware cuantico.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni modos de pensamiento (etiquetas think).
- No tiene capacidades multimodales (vision, audio) ni multilingues: solo ingles.
- No dispone de API de chat ni plantilla de instrucciones documentada.

## Casos de uso

- Docencia e investigacion en computacion cuantica aplicada: sirve como ejemplo reproducible y autocontenido de circuito variacional entrenado sobre texto real, con formulas completas en la model card para replicar el pipeline en clase o en un TFG.
- Estudio de destilacion de conocimiento hacia modelos no neuronales: el dataset `qlm-distill-p100` y el codigo de entrenamiento permiten analizar como se transfieren las 32 probabilidades top de un transformer a un circuito de 10-12 qubits.
- Benchmark de simuladores cuanticos: al ser circuitos pequenos (10 y 12 qubits) con estado vectorial de 1.024 y 4.096 amplitudes, son utiles para medir rendimiento de simuladores en NumPy, JAX o Qiskit frente a una carga realista.
- Experimentos de calibracion y comparacion con modelos clasicos: la model card incluye baselines neuronales del mismo tamano (perplejidad 63,9 y 26,1) y un modelo de bigramas (27,9), lo que permite usarlo como referencia controlada en articulos sobre modelos generativos.
- Prototipado de modelos de lenguaje a nivel de palabra para dominios muy restringidos: con vocabulario de 1.024 palabras y contexto de seis tokens puede generar continuaciones de cuentos infantiles en entornos de demostracion sin GPU.
- Pruebas de conceptos sobre cuantizacion y despliegue ligero: al ocupar practicamente 0 GB en el repo y entrenarse con NumPy, es adecuado para validar pipelines de carga de safetensors y evaluacion de perplejidad en maquinas sin acelerador.

## Benchmarks y rendimiento

Datos publicados en la model card sobre 53.048 posiciones de test (perplejidad, menor es mejor):

| Modelo | Parametros entrenados | Perplejidad |
|---|---|---|
| Circuito cuantico, mejor de 10 qubits | 19.284 | 58,4 |
| Modelo neuronal de tamano similar | no disponible | 63,9 |
| Modelo neuronal de tamano similar (media de 5 entrenamientos) | no disponible | 75,4 |
| Modelo neuronal mejor construido (tabla de palabras reutilizada) | 18.960 | 26,1 |
| Modelo de bigramas (frecuencia palabra siguiente) | no disponible | 27,9 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: practicamente nula; los modelos ocupan menos de 1 MB en disco y la simulacion del estado de 10-12 qubits requiere solo 1.024 o 4.096 numeros complejos por paso.
- GPU recomendadas: ninguna en particular; el entrenamiento y la inferencia se describen como simulacion en NumPy sobre CPU.
- Cabe en cualquier GPU consumer (incluso integradas) y en CPU sin aceleracion.
- Opciones de despliegue: carga directa con la libreria `safetensors` y NumPy; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, ya que no es un transformer con pesos GGUF.
- Latencia y throughput estimados: no disponible (no se publican mediciones).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad en el mismo test | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Tr4m0ryp/quantum-word-models` (10 qubits) | 19.284 | 6 palabras | 58,4 | CC-BY-4.0 | Hugging Face |
| Baseline neuronal de tamano similar (autor) | ~19.000 | 6 palabras | 63,9 | no disponible | no disponible |
| Baseline neuronal con tabla reutilizada (autor) | 18.960 | 6 palabras | 26,1 | no disponible | no disponible |
| Modelo de bigramas (autor) | no disponible | 1 palabra | 27,9 | no disponible | no disponible |

No se conocen otros modelos publicados de lenguaje implementados como circuitos cuanticos simulados comparables en la informacion disponible.

## Limitaciones y advertencias

- Es un experimento de investigacion sin validacion en produccion; la perplejidad de 58,4 es muy superior a la de modelos neuronales triviales como bigramas (27,9) o a un transformer pequeno bien construido (26,1).
- Contexto extremadamente corto (seis palabras), lo que impide coherencia narrativa mas alla de una frase y descarta tareas de razonamiento o codigo.
- Vocabulario cerrado de 1.024 o 4.096 palabras: no maneja palabras fuera de vocabulario, puntuacion compleja ni subpalabras.
- Solo ingles y dominio TinyStories (cuentos infantiles); el rendimiento fuera de ese registro no esta evaluado.
- Todo se simula en hardware clasico; no se ha ejecutado en un ordenador cuantico, por lo que las ventajas practicas de la implementacion cuantica no estan demostradas.
- La licencia CC-BY-4.0 permite uso comercial con atribucion, pero no existe garantia de calidad ni soporte del autor (0 descargas y 0 likes en el momento de la ficha).
- Riesgo alto de alucinacion y generacion incoherente fuera del dominio de cuentos; no hay mitigaciones documentadas ni filtros de seguridad.
- El repositorio no incluye documentacion sobre cuantizacion, plantillas de prompt ni API de inferencia; la integracion requiere implementar el circuito a partir de las formulas de la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tr4m0ryp/quantum-word-models
- Dataset de destilacion: https://huggingface.co/datasets/Tr4m0ryp/qlm-distill-p100
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
- Modelo profesor TinyStories-33M: https://huggingface.co/roneneldan/TinyStories-33M
