# prithivMLmods/Lumine2-GGUF

## Resumen

Lumine2 es un agente multimodal generalista de 10 000 millones de parametros (9 197 093 888 segun los pesos en safetensors) publicado por Lumine Research en diciembre de 2026, construido sobre Qwen3.5-9B y disenado especificamente para jugar a videojuegos 3D de mundo abierto y a titulos AAA modernos en tiempo real mediante control de teclado y raton a nivel de sistema operativo. El modelo observa capturas de pantalla a 720p a 5 Hz y emite movimientos relativos de raton (`dx dy wheel`) junto con seis bloques de teclas de 33 ms (actuacion a 30 Hz) sobre un vocabulario de 85 teclas, lo que lo convierte en un agente de bucle cerrado mas que en un simple generador de texto.

Esta ficha cubre la version GGUF cuantizada del modelo, publicada por prithivMLmods, que incluye variantes con Multi-Token Prediction (MTP) para decodificacion especulativa integrada en los propios pesos, sin necesidad de un modelo borrador separado. La arquitectura subyacente es un transformer hibrido de Qwen3.5 que combina Gated DeltaNet con atencion completa, y emplea un mecanismo de memoria propio denominado SASH (Sliding-And-Sawtooth Hybrid) para gestionar una ventana de contexto de 128K tokens a lo largo de hasta 15 pasos de razonamiento episodico y 120 fotogramas recientes (24 segundos).

Su relevancia radica en que es el primer agente abierto que completa de forma autonoma lineas argumentales principales de juegos AAA modernos, incluyendo Cyberpunk 2077 (23,7 horas), Marvel's Spider-Man 2 (unas 23 horas) y el arco de Mondstadt de Genshin Impact (14,3 horas), ademas de la expansion Phantom Liberty no vista durante el entrenamiento. Se distribuye bajo licencia Apache 2.0 junto con 8 788 horas de datos de juego abiertos y un servidor de inferencia FP8 SASH con cliente de captura e entrada para Windows.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido Qwen3.5 (Gated DeltaNet + atencion completa) con memoria SASH |
| Parametros totales | 9 197 093 888 (aproximadamente 10B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128K tokens (gestionados con SASH y compactacion de cache en tiempo constante) |
| Tipos de cuantizacion | BF16, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, IQ4_XS, IQ4_NL, Q3_K_S, Q3_K_M, Q3_K_L, Q4_0, Q4_1, Q4_K_S, Q4_K_M, Q4_K_XL, Q5_0 y superiores |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 165,3 GB con multiples cuantizaciones); pesos originales en safetensors en el modelo base |
| Modalidad de entrada | imagen + texto (capturas 720p a 5 Hz) |
| Modalidad de salida | texto y acciones de control (raton relativo + bloques de teclas) |
| Decodificacion especulativa | Si, via Multi-Token Prediction (MTP) integrado en los pesos GGUF |
| Frecuencia de actuacion | 5 Hz de observacion, 30 Hz de actuacion (bloques de 33 ms) |
| Vocabulario de teclas | 85 teclas |
| Pasos de razonamiento | Hasta 15 pasos episodicos |
| Ventana de fotogramas | 120 fotogramas recientes (24 s) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-9B, un transformer hibrido que intercala capas de Gated DeltaNet (un mecanismo de atencion lineal con estado recurrente) con capas de atencion completa. Sobre esa base, Lumine Research anade un codificador visual para capturas de pantalla a 720p y una cabeza de accion que traduce la representacion interna en movimientos relativos de raton (`dx dy wheel`) y bloques de seis teclas de 33 ms, permitiendo una actuacion a 30 Hz a partir de observaciones a 5 Hz. La memoria SASH (Sliding-And-Sawtooth Hybrid) gestiona la ventana de 128K tokens combinando un buffer deslizante de fotogramas recientes con una compactacion de cache en tiempo constante, de modo que el agente mantiene hasta 15 pasos de razonamiento episodico y 120 fotogramas (24 segundos) sin que el coste de atencion crezca de forma lineal.

El entrenamiento se realizo en dos etapas sobre 256 GPU H100. La primera consistio en preentrenamiento continuo sobre 399 200 millones de tokens, que incluyen mas de 10 000 horas de gameplay de 134 titulos. La segunda etapa fue un entrenamiento de razonamiento sobre 32 300 millones de tokens de pensamientos anotados por humanos. El resultado es un agente que combina modos de ejecucion Adaptive Thinking (razonamiento explicito por pasos) e Instant (actuacion directa). La version GGUF anade cabezas MTP para decodificacion especulativa, lo que acelera la inferencia local al predecir varios tokens futuros en un solo paso hacia delante, sin depender de un modelo borrador externo.

## Capacidades

- Control de videojuegos en tiempo real mediante teclado y raton a nivel de sistema operativo, con salida de movimientos relativos y bloques de teclas.
- Percepcion visual multimodal: interpreta capturas de pantalla a 720p y las procesa a 5 Hz.
- Razonamiento episodico multi-paso: hasta 15 pasos de razonamiento con memoria de 120 fotogramas recientes (24 s).
- Dos modos de ejecucion: Adaptive Thinking (razonamiento explicito) e Instant (respuesta directa de baja latencia).
- Agente generalista de mundo abierto: navegacion, interaccion con menus, resolucion de objetivos y progresion en juegos AAA.
- Soporte multilingue limitado a ingles y chino.
- Decodificacion especulativa MTP integrada para acelerar la generacion local.
- Capacidad de completar lineas argumentales principales de forma autonoma durante horas.
- No se documenta soporte explicito de tool calling o function calling en la informacion disponible.
- No se documenta soporte de audio en la informacion disponible.

## Casos de uso

- Automatizacion de pruebas de videojuegos: el agente puede ejecutar partidas completas de forma autonoma para detectar bugs de progresion, bloqueos o problemas de navegacion en titulos AAA, aprovechando su capacidad de mantener coherencia durante horas y su ventana de 128K tokens.
- Investigacion en agentes embodied: sirve como banco de pruebas reproducible para estudiar razonamiento de largo horizonte, ya que expone modos Adaptive Thinking e Instant y una memoria episodica medible de 15 pasos.
- Generacion de datos de gameplay: con 8 788 horas de datos abiertos y un agente capaz de jugar de forma autonoma, se pueden generar trayectorias etiquetadas para entrenar otros agentes o modelos de vision.
- Asistencia a speedrunners y jugadores: el modo Instant permite sugerir acciones de bajo nivel en tiempo real, mientras que Adaptive Thinking puede explicar estrategias paso a paso.
- Benchmarking de modelos de agentes: al haber sido evaluado en 35 juegos (14 no vistos), sirve como referencia para comparar nuevos agentes multimodales en tareas de control de videojuegos.
- Despliegue local en estaciones de trabajo: con cuantizaciones de 4 a 6 GB (Q4_K_M, 5,83 GB), puede ejecutarse en una GPU de consumo junto al propio juego, segun el autor en una RTX 5090 D v2 con un pico de 14,1 GB de VRAM.
- Prototipado de automatizacion de escritorio: la interfaz de captura e entrada a nivel de sistema operativo puede reutilizarse para tareas de automatizacion de GUI mas alla de los videojuegos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente reporta metricas de rendimiento operativo: una media de 136 ms por paso, un pico de 14,1 GB de VRAM junto al juego en una RTX 5090 D v2, y la finalizacion autonoma de las tramas principales de Cyberpunk 2077 (23,7 horas), Marvel's Spider-Man 2 (unas 23 horas) y el arco de Mondstadt de Genshin Impact (14,3 horas), ademas de la expansion Phantom Liberty no vista. No se proporcionan cifras de MMLU, HumanEval, GSM8K ni de benchmarks especificos de agentes.

## Requisitos de hardware

- VRAM estimada: el autor reporta un pico de 14,1 GB de VRAM ejecutando el modelo junto al juego en una RTX 5090 D v2, presumiblemente con una cuantizacion de 4 bits.
- Cuantizaciones y tamanos: BF16 18,4 GB; Q4_K_M 5,83 GB; Q4_K_XL 7,11 GB; IQ4_XS 5,4 GB; IQ4_NL 5,61 GB; IQ3_M 4,61 GB; IQ3_XXS 4,15 GB; Q3_K_S 4,36 GB.
- GPU recomendadas: RTX 5090 D v2 segun el autor; por tamano de pesos, cualquier GPU con 8 GB o mas puede alojar las cuantizaciones de 3 a 4 bits, y 24 GB o mas para BF16.
- Cabe en GPU de consumo: si, con cuantizaciones de 3 a 5 bits (4 a 6 GB) en tarjetas de 8 GB o superiores.
- Opciones de despliegue: llama.cpp (llama-cli), llama-cpp, text-generation-inference, endpoints compatibles y el servidor FP8 SASH propietario de LumineResearch con cliente de captura/entrada para Windows.
- Latencia y throughput: 136 ms de media por paso segun el autor; la actuacion se emite a 30 Hz y la observacion a 5 Hz.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Enfoque |
|---|---|---|---|---|---|
| Lumine2 | 9,2B | 128K | imagen + texto, salida de acciones | Apache 2.0 | Agente de videojuegos generalista |
| Qwen3.5-9B (base) | 9B | no disponible | texto (y vision segun variante) | no disponible | LLM generalista |
| Alternativas de agentes de juego | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de otros agentes de videojuegos comparables en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Idiomas: solo se documentan ingles y chino; no hay soporte declarado de castellano.
- Dominio restringido: el modelo esta especializado en control de videojuegos; su utilidad como LLM generalista no esta documentada.
- Riesgo de alucinacion y acciones erroneas: al operar sobre un bucle cerrado de control, un error de percepcion puede traducirse en acciones fisicas sobre el sistema operativo; se recomienda sandboxing.
- Dependencia de plataforma: el cliente de captura e entrada es para Windows, lo que limita el despliegue en otros sistemas.
- Latencia: 136 ms por paso implica una actuacion efectiva menor que la nominal de 30 Hz en entornos con hardware inferior.
- Datos de benchmarks ausentes: no hay resultados publicados de MMLU, HumanEval u otros, lo que dificulta evaluar su calidad fuera del dominio de juego.
- Licencia Apache 2.0: permite uso comercial, pero los datos de entrenamiento (gameplay de titulos AAA) pueden estar sujetos a derechos de terceros; conviene revisar el uso de datos derivados.
- Fecha de publicacion futura (diciembre de 2026) y cero descargas en el momento de la consulta: ecosistema y validacion externa aun incipientes.

## Enlaces

- Repositorio GGUF: https://huggingface.co/prithivMLmods/Lumine2-GGUF
- Modelo base: https://huggingface.co/LumineResearch/Lumine2
- Dataset de entrenamiento: https://huggingface.co/datasets/LumineResearch/Lumine2-data
- Archivo BF16: https://huggingface.co/prithivMLmods/Lumine2-GGUF/blob/main/Lumine2.BF16.gguf
- Archivo Q4_K_M: https://huggingface.co/prithivMLmods/Lumine2-GGUF/blob/main/Lumine2.Q4_K_M.gguf
- Archivo IQ4_XS: https://huggingface.co/prithivMLmods/Lumine2-GGUF/blob/main/Lumine2.IQ4_XS.gguf
