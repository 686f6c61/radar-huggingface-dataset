# Thox-ai/MeshOne-9M-role

## Resumen

MeshOne-9M-role es un modelo de lenguaje de 8.917.248 parametros desarrollado por Thox-ai, concebido como la "voz de nodo" del dispositivo MeshOne, un prototipo de hardware de THOX. Se trata de un fine-tune del modelo base ThoxMicro-1bit-9M, que emplea la arquitectura BitNet b1.58 con pesos ternarios, y esta disenado especificamente para funcionar en el propio dispositivo cuando no hay un ordenador THOX disponible en la red.

El modelo resuelve un problema muy concreto: dar identidad y capacidad de respuesta basica al dispositivo cuando opera de forma autonoma y desconectada. No es un modelo de proposito general ni de respuesta a preguntas; su funcion es presentarse, reconocer peticiones de accion por categoria y declarar de forma explicita que no puede ejecutarlas mientras esta offline. Por diseno no almacena hechos corporativos ni conocimiento factual.

Su relevancia reside en su extrema eficiencia: con menos de 9 millones de parametros y pesos ternarios, cabe en el flash de un dispositivo empotrado y se ejecuta en CPU sin GPU. Se distribuye en formato TERN1 para el runtime propio del nodo y como GGUF Q8_0 para llama.cpp y Ollama, con licencia Apache 2.0. Es un modelo de investigacion publicado, con validacion en host pero sin mediciones de rendimiento en placa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BitNet b1.58 (transformer con pesos ternarios, W1.58A8) |
| Parametros totales | 8.917.248 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Ternario nativo (b1.58); exportacion Q8_0 para GGUF |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | TERN1 (artefacto de dispositivo), GGUF Q8_0, safetensors (base) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del transformer BitNet b1.58 de ThoxMicro-1bit-9M, con pesos ternarios (tritios multiplicados por la escala del tensor) y activaciones de 8 bits (W1.58A8). El punto de partida fue el GGUF Q8_0 publicado del modelo base, reconvertido a forma de entrenamiento: se des-permutaron las matrices Q y K y se restauro la escala absmean de cada tensor. El entrenamiento se realizo con cuantizacion-aware training en todo momento.

El corpus de entrenamiento consta de 24 millones de tokens, con una composicion del 25 por ciento de corpus de rol de MeshOne y un 75 por ciento de TinyStories. El corpus de rol contiene 3.000 filas (1.083 unicas), generado mediante un script de construccion especifico. El schedule fue de 1.500 pasos con tasa de aprendizaje 3e-4, ejecutado en una unica NVIDIA A10G (EC2 g5.xlarge); el entrenamiento tardo 246 segundos y el trabajo completo unos 8 minutos. La exportacion a GGUF se realiza dequantizando los tensores TERN1, permutando q y k al orden rotary de llama.cpp y escribiendo Q8_0 con los metadatos y tokenizer del linaje ThoxMicro-1bit-9M (tokenizer byte-identico).

## Capacidades

- Generacion de texto breve y conversacional en ingles, con respuestas de una o dos frases.
- Autoidentificacion: el modelo se nombra a si mismo como MeshOne y describe su naturaleza de dispositivo THOX.
- Reconocimiento de peticiones de accion por categoria (temporizadores, llamadas, modo avion, consultas de informacion) y declaracion explicita de que no puede ejecutarlas mientras esta offline.
- Declinacion controlada: responde "I do not know that" ante preguntas factuales que no puede conocer.
- Afirmacion de privacidad local: declara que no envia datos fuera de la red.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No dispone de modo thinking, vision ni audio.
- Capacidad multilingue limitada al ingles exclusivamente.

## Casos de uso

- Voz de nodo en dispositivo empotrado: el modelo se instala en el flash de la placa MeshOne y responde en local cuando no hay ordenador THOX en la red, proporcionando una experiencia de interaccion coherente sin conectividad.
- Respuesta offline con degradacion controlada: ante peticiones que requieren el ordenador THOX (temporizadores, llamadas, consultas), el modelo reconoce la categoria de la peticion y comunica al usuario que la accion se completara cuando el ordenador vuelva a estar en linea, evitando fallos silenciosos.
- Identidad de producto en demos de hardware: en presentaciones del prototipo MeshOne, el modelo responde a "who are you" con una descripcion coherente del dispositivo y su red, sin necesidad de backend.
- Asistente de privacidad local-first: el modelo puede afirmar y demostrar que las respuestas se generan en el propio dispositivo, util en escenarios donde la soberania de datos es un requisito de producto.
- Pruebas de integracion de runtimes ternarios: sirve como banco de pruebas para validar la equivalencia entre el runtime de referencia TERN1 y el runtime del nodo, asi como la exportacion a GGUF Q8_0, con verificacion tensor a tensor.
- Prototipado de interfaces de voz en edge: desarrolladores que construyan interfaces conversacionales para microcontroladores o SBCs pueden usar el modelo como capa de dialogo minima con huella de memoria inferior a 10 MB.
- Educacion e investigacion en modelos ternarios: por su tamano y su receta de entrenamiento documentada, es util para estudiar cuantizacion-aware training y exportacion de formatos en modelos b1.58 de escala minima.

## Benchmarks y rendimiento

| Metrica | Valor | Referencia |
|---|---|---|
| Perplejidad de validacion | 5,51 (paso 1.500) | Base micro-9m-ternary: 5,70 |
| Coincidencia de runtime TERN1 vs nodo | 10 de 10 prompts identicos | — |
| Coincidencia GGUF Q8_0 en Ollama | 4 de 4 prompts identicos | — |
| Tokens por segundo en placa | no medido | — |
| Memoria en placa | no medida | — |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La evaluacion se limita a perplejidad y a coincidencia de respuestas entre runtimes, no a generalizacion.

## Requisitos de hardware

- VRAM estimada: inferior a 10 MB para el artefacto TERN1 (4,4 MB) o el GGUF Q8_0 (9,8 MB); no requiere GPU.
- GPU recomendadas: ninguna; el modelo esta disenado para CPU y para el microcontrolador del dispositivo MeshOne.
- Cabe en cualquier GPU consumer y en practicamente cualquier SoC, incluidos microcontroladores con flash suficiente.
- Opciones de despliegue: runtime de referencia TERN1 (thoxtern.c compilado con gcc -O2), runtime del nodo MeshOne, llama.cpp y Ollama (via GGUF Q8_0 y Modelfile incluido).
- Latencia y throughput: no medidos en placa; en host, el entrenamiento completo tardo unos 8 minutos en una A10G, pero no se reportan cifras de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MeshOne-9M-role | 8,9 M | no disponible | Ternario b1.58 + Q8_0 | Apache 2.0 | Hugging Face, Ollama |
| ThoxMicro-1bit-9M (base) | 8,9 M | no disponible | Ternario b1.58 | no disponible en la informacion | Hugging Face |
| ThoxKey-9M-role (hermano) | 8,9 M | no disponible | Ternario b1.58 + Q8_0 | Apache 2.0 | Hugging Face |

La comparativa con modelos de proposito general de la misma categoria no esta disponible, ya que los modelos ternarios de escala inferior a 10 M de parametros son poco comunes y la informacion proporcionada solo cubre el linaje Thox. Frente al modelo base, MeshOne-9M-role anade el corpus de rol y reduce la perplejidad de validacion de 5,70 a 5,51.

## Limitaciones y advertencias

- Modelo de investigacion: publicado como research model, sin mediciones de rendimiento en el hardware objetivo (tokens por segundo y memoria en placa no medidas).
- Generalizacion no demostrada: la evaluacion de coincidencia de runtimes incluye 4 de 10 prompts que aparecen en el corpus de entrenamiento, por lo que la tabla muestra acuerdo entre runtimes y voz, no capacidad de generalizacion.
- Conocimiento factual nulo por diseno: no almacena hechos corporativos ni conocimiento del mundo; responde "I do not know that" ante preguntas factuales.
- Solo ingles: no soporta otros idiomas.
- Contexto no documentado: la longitud de contexto no se especifica en la informacion disponible.
- Sin tool calling ni agentes: no puede ejecutar acciones; su funcion es declarar que no puede hacerlo offline.
- Riesgo de alucinacion acotado pero presente: al ser un modelo TinyStories-fine-tuned, fuera de su dominio de rol puede generar texto incoherente o repetitivo.
- Licencia Apache 2.0 permite uso comercial, pero el modelo esta atado al ecosistema THOX (formato TERN1, tokenizer propio) y su utilidad fuera de ese contexto es muy limitada.
- Dependencia de runtime especifico: el artefacto TERN1 requiere el runtime de THOX o una conversion a GGUF para herramientas estandar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Thox-ai/MeshOne-9M-role
- Modelo base: https://huggingface.co/Thox-ai/ThoxMicro-1bit-9M
- Modelo hermano: https://huggingface.co/Thox-ai/ThoxKey-9M-role
- Grafico de la model card: https://www.thox.ai/models/graphics/meshone-9m-role-card.svg
- Sitio de THOX.ai: https://www.thox.ai
- Repositorio de entrenamiento (referenciado en la model card): ttracx/meshone
- Repositorio de factory (referenciado en la model card): ttracx/thoxllm-factory
