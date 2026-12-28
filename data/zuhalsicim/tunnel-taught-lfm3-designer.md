# ZuhalSicim/tunnel-taught-lfm3-designer

## Resumen

tunnel-taught-lfm3-designer es un adaptador LoRA de dos etapas (SFT y GRPO) sobre el modelo LiquidAI/LFM3-1.7B, publicado por ZuhalSicim. Su proposito es generar contornos poligonales en JSON que, colocados alrededor de una carga cilindrica, minimizan la resistencia aerodinamica medida en un tunel de viento 2D de lattice Boltzmann. El modelo aprende exclusivamente a partir de senales de simulacion fisica verificables: no se empleo texto sobre aerodinamica ni formas dibujadas por humanos.

El adaptador se entrena en dos fases: primero con aprendizaje supervisado (TRL SFTTrainer) sobre las mejores formas halladas por un optimizador CMA-ES, y despues con GRPO usando como unica recompensa la reduccion de resistencia medida por el simulador. El repositorio contiene dos adaptadores (sft-adapter y grpo-adapter) que requieren cargar el modelo base LiquidAI/LFM3-1.7B y fusionarlos; no son pesos completos.

La relevancia actual del proyecto es metodologica: demuestra que un modelo de 1.7B parametros puede superar a modelos frontera no ajustados en una tarea concreta de diseno ingenieril cuando la recompensa es verificable y barata de simular. En el examen denominado Tunnel-Taught (42 disenadores), sus diez intentos obtienen una mediana de arrastre oficial de 1.103 frente a 1.509 del cuerpo desnudo y 1.105 del mejor modelo frontera sin ajustar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre LiquidAI/LFM3-1.7B (transformer del modelo base) |
| Parametros totales | No disponible para el adaptador; modelo base de 1.7B parametros. LoRA: rango 32, alpha 64, dropout 0 en todas las capas lineales |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base; no se especifica en la ficha) |
| Tipos de cuantizacion | No disponible (adaptadores en bf16; cuantizacion del modelo base no especificada) |
| Idiomas soportados | Ingles (segun la model card; idiomas no disponibles en metadatos) |
| Licencia | lfm1.0 (otra; enlace LICENSE en el repositorio) |
| Formato de pesos | safetensors (PEFT/LoRA), tamano del repo 0.3 GB |

## Arquitectura y entrenamiento

El modelo es un adaptador PEFT de tipo LoRA sobre LiquidAI/LFM3-1.7B (revision del base `f382538cba9c99c6706a608e91c567c7b530b751`). Se distribuyen dos carpetas: `sft-adapter`, resultado de un ajuste supervisado, y `grpo-adapter`, obtenido aplicando GRPO sobre el modelo con el adaptador SFT ya fusionado, por lo que solo funciona sobre la primera etapa. El LoRA emplea rango 32, alpha 64 y dropout 0 en todas las capas lineales, en bf16.

Los datos de entrenamiento provienen de un optimizador, no de corpus textuales. Se generaron 64 tareas con distribucion similar a la del examen (semilla 7), de las que se retuvieron 54 tras descartar 8 de validacion y 2 duplicados. CMA-ES optimizo los 12 parametros de la familia de formas del proyecto sobre el juez de practica (16 generaciones de 16 contornos), produciendo 16.384 simulaciones, 11.088 con arrastre valido. El mejor contorno por tarea reduce una mediana del 19 % del arrastre (rango 1.7 % a 37.6 %). La fase SFT utilizo 864 lecciones (best 8 contornos por tarea, presentados con el enunciado y con 1 a 3 intentos peores y retroalimentacion), 2 epocas, learning rate 2e-4, batch 8, en 24 minutos.

La fase GRPO uso 6 prompts por tarea, 8 respuestas por prompt, con recompensa unica igual a la fraccion de arrastre eliminada; respuestas ilegibles penalizadas con -1 y formas inestables con -0.5. Learning rate 2e-5, batch 8 con 8 pasos de acumulacion, hasta 512 tokens de generacion, temperatura 1. El entrenamiento se detuvo por limite de tiempo tras 202 de 300 pasos (212 minutos). Todo el proceso corrio en una NVIDIA A10 en Modal (4 h 32 min en total).

## Capacidades

- Generacion de texto en ingles especializada en redaccion de contornos poligonales en JSON con el formato `{"points": [[x, y], ...]}`.
- Diseno iterativo con retroalimentacion: el modelo acepta intentos previos con su arrastre medido y propone una forma mejorada.
- Razonamiento numerico acotado al dominio geometrico del tunel descrito en el enunciado (caja de construccion, limitaciones, Reynolds).
- Capacidad multilingue: solo se declara ingles.
- No dispone de tool calling, ni modo thinking, ni vision, ni audio segun la informacion disponible.
- No soporta agentes genericos ni razonamiento multi-paso fuera del flujo iterativo del examen.

## Casos de uso

- Diseno generativo de carenados y carrocerias en 2D: el modelo propone contornos que el simulador de lattice Boltzmann evalua, cerrando un bucle de optimizacion con senal fisica verificable.
- Optimizacion de formas iterativa: usar las predicciones del adaptador como inicializacion para optimizadores clasicos (por ejemplo CMA-ES) reduce el numero de evaluaciones necesarias.
- Automatizacion de cribado temprano en ingenieria: descartar rapidamente contornos de arrastre alto antes de simulaciones CFD mas costosas.
- Investigacion en IA para la ciencia: estudiar aprendizaje por refuerzo con recompensas verificables en un dominio fisico sin datos anotados por humanos.
- Educacion y demostracion: la demo interactiva con tunel de viento WebGPU permite visualizar la relacion entre forma y arrastre.
- Benchmarking de metodos de ajuste: evaluar tecnicas SFT y GRPO sobre modelos pequenos con tareas reproducibles y medibles.
- Generacion de datos sinteticos de geometrias: producir semillas poligonales para bases de datos de diseno aerodinamico.

## Benchmarks y rendimiento

| Tarea | Metrica | Valor |
|---|---|---|
| Tunnel-Taught exam (arrastre de un carenado alrededor de carga redonda, Re 100) | Mediana de arrastre oficial de 10 intentos (menor es mejor; cuerpo desnudo 1.509) | 1.103 (no verificado) |

Datos adicionales declarados en la model card: el modelo ajustado consiguio la mediana mas baja del tablero de 42 disenadores (38 filas puntuadas, 143 intentos) con 1.103 en 1.2 minutos por intento y 5,82 USD de computo, frente a 1.105 en 25,7 minutos del mejor modelo frontera sin ajustar (Claude Fable) y 1.509 del cuerpo desnudo. El modelo base sin ajustar acerto 3 de 10 intentos sin reducir arrastre (mediana 1.523). No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma especifica; el adaptador ocupa 0.3 GB y se fusiona sobre LiquidAI/LFM3-1.7B (aprox. 3,4 GB en bf16), por lo que cabe en GPUs consumer de 8 GB o mas.
- GPU recomendadas: consumer RTX 4090, RTX 3090 o RTX 4060 Ti 16 GB; para servidor, A10, A100 o H100. El entrenamiento se realizo en una A10 y las simulaciones en dos T4.
- Cabe en GPU consumer: si, con el modelo base en bf16 o cuantizado.
- Opciones de despliegue: biblioteca PEFT sobre Hugging Face Transformers; ejecucion en llama.cpp u Ollama no documentada para el modelo base; vLLM y TGI no documentados en la informacion disponible.
- Latencia: no disponible; el dato de 1.2 minutos por intento incluye diseno y evaluacion en el tunel, no solo inferencia. El entrenamiento completo supuso 4 h 32 min en la A10.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Rendimiento en la tarea |
|---|---|---|---|---|---|
| tunnel-taught-lfm3-designer | Adaptador LoRA sobre 1.7B | No disponible | lfm1.0 | Hugging Face (PEFT) | 1.103 de mediana (1.2 min/intento) |
| LiquidAI/LFM3-1.7B sin ajustar | 1.7B | No disponible | lfm1.0 | Hugging Face | 1.523 de mediana, sin reduccion de arrastre |
| Claude Fable (frontera sin ajustar) | No disponible | No disponible | Propietaria | API | 1.105 de mediana (25.7 min/intento) |
| Cuerpo desnudo (referencia del examen) | No aplica | No aplica | No aplica | No aplica | 1.509 |

La comparativa muestra una ventaja del adaptador sobre modelos frontera mucho mayores solo en esta tarea concreta, con la advertencia de que el adaptador fue entrenado en el mismo tunel que evalua.

## Limitaciones y advertencias

- Dominio muy restringido: el modelo solo genera contornos poligonales en el formato JSON del examen; no es un asistente generalista y sus capacidades de lenguaje fuera de contexto son las del modelo base ajustado de forma acotada.
- Fuga potencial del examen: 30 de las 64 tareas de entrenamiento compartian la carga del examen y 7 eran la propia tarea a un Reynolds inferior; la model card pide leer la ventaja junto a estas advertencias.
- Resultados no verificados: la metrica de 1.103 esta marcada como `verified: false`.
- Riesgo de alucinacion geometrica: el modelo puede emitir contornos que no contienen el cuerpo o que salen de la caja de construccion; los casos ilegibles reciben penalizacion -1 y las formas inestables -0.5 en entrenamiento.
- La evaluacion usa un juez de practica ruidoso (malla de 12 celdas por diametro con paredes en escalera); el juez oficial (24 celdas, paredes curvas Bouzidi, consenso con tolerancia del 5 %) es mas exigente.
- GRPO se detuvo por limite de tiempo tras 202 de 300 pasos, por lo que el ajuste por refuerzo pudo quedar sin converger.
- Licencia lfm1.0 (otra): consultar el archivo LICENSE del repositorio antes de uso comercial y del despliegue de modelos derivados.
- Requiere el modelo base LiquidAI/LFM3-1.7B en una revision concreta; no funciona como modelo autonomo.
- Entrenado solo en ingles; el soporte multilingue no esta garantizado.
- Descargas y likes nulos en el momento de la consulta: exponerlo en produccion exige validacion adicional.

## Enlaces

- Hugging Face: https://huggingface.co/ZuhalSicim/tunnel-taught-lfm3-designer
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Demo Space: https://huggingface.co/spaces/ZuhalSicim/tunnel-taught-designer-demo
- Tunel de viento WebGPU interactivo: https://zuhalsicimkaradavut.com/tunnel-taught/
- Space interactivo: https://huggingface.co/spaces/ZuhalSicim/tunnel-taught
- Codigo, datos y PDF: https://github.com/zuhalsicim/tunnel-taught
- Archivo Zenodo: https://doi.org/10.5281/zenodo.24893080
- Paper (preprint): https://arxiv.org/abs/2612.35076
