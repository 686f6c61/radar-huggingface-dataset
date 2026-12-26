# ZuhalSicim/tunnel-taught-lfm3-fair-designer

## Resumen

tunnel-taught-lfm3-fair-designer es un conjunto de adaptadores LoRA de PEFT publicados por ZuhalSicim sobre el modelo base LiquidAI/LFM3-1.7B. El modelo aprende a disenar el contorno de carenados aerodinamicos alrededor de dos o tres cargas circulares, y recibe como unica senal de entrenamiento la medicion de resistencia aerodinamica (drag) obtenida en un tunel de viento 2D de lattice Boltzmann implementado en NVIDIA Warp. El proyecto se enmarca en Tunnel-Taught, una linea de trabajo de IA para ciencia con recompensas verificables.

Lo relevante de esta version es su caracter de control experimental: a diferencia del estudiante anterior (tunnel-taught-lfm3-designer), que aprendio con tareas que a menudo contenian la misma carga del examen (un circulo en el origen), aqui ninguna de las 64 tareas de entrenamiento incluye esa carga. El objetivo es medir cuanto del rendimiento previo se debia a esa ventaja. El resultado reportado es que la etapa supervisada no pierde apenas nada, mientras que la etapa de refuerzo si se degrada (de puesto 1 a puesto 6 de 38 en el tablero de 42 disenadores, con mediana de drag 1.118 frente a 1.103 del primer estudiante).

El repositorio contiene dos adaptadores: uno de ajuste supervisado (SFT) y otro de GRPO aplicado sobre el primero. El tamano del repo es de 0,3 GB y el entrenamiento se realizo en una NVIDIA T4 de Colab.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (LiquidAI LFM3-1.7B) con adaptadores LoRA (rango 32, alpha 64, dropout 0 en todas las capas lineales) |
| Parametros totales | 1.700 millones (modelo base LFM3-1.7B); sin datos del numero de parametros entrenables de los adaptadores |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (los adaptadores se publican en safetensors) |
| Idiomas soportados | Ingles (en) |
| Licencia | lfm1.0 (etiquetada como "other" en los metadatos) |
| Formato de pesos | safetensors (adaptadores LoRA de PEFT, carpetas sft-adapter y grpo-adapter) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de PEFT construido sobre LiquidAI/LFM3-1.7B en la revision `f382538cba9c99c6706a608e91c567c7b530b751`. Los adaptadores se aplican con rango 32, alpha 64 y dropout 0 en todas las capas lineales. La carpeta `grpo-adapter` se entreno sobre el modelo con `sft-adapter` ya fusionado, por lo que solo funciona por encima de ese primero.

El entrenamiento se realizo en una sola NVIDIA T4 de Colab. Como la T4 no soporta bfloat16, los pesos se mantuvieron en float16 y los adaptadores en float32 bajo precision mixta automatica. La fase supervisada uso 16 lecciones por paso y duro 22 minutos; partio de las mejores formas que un optimizador CMA-ES encontro en las tareas de entrenamiento. La fase de refuerzo aplico GRPO con 202 pasos, 64 respuestas por paso (8 prompts x 8 respuestas), y duro 7 horas y 16 minutos. Para ajustar en 15 GB de VRAM se usaron 2 lecciones y 4 respuestas por pasada, con recomputacion de activaciones.

La unica recompensa de la etapa GRPO es la resistencia aerodinamica medida por un juez de practica: un tunel de viento 2D de lattice Boltzmann. Las investigaciones asociadas reportan un piso de ruido de medicion de 4 a 5 veces aproximo al minimo cuando se usa diferenciacion automatica de NVIDIA Warp, una prueba pre-registrada de reward hacking sin hallazgos (gaming entre -0,23 y +0,04 puntos en el paso 100, con limite de 0,5 puntos) y un solucionador 3D D3Q19 en float64 con paredes curvas de Bouzidi que ejecuta a 401 MLUPS en una AMD RX 6950 XT via ZLUDA.

## Capacidades

- Generacion de texto especializada en diseno de contornos de carenados alrededor de dos o tres cargas circulares.
- Generacion de descripciones estructurales (outlines) de geometria aerodinamica en 2D.
- Optimizacion de formas guiada por una funcion objetivo verificable (drag medido por lattice Boltzmann).
- Razonamiento de multiples pasos en el dominio del diseno de ingenieria: propuesta de forma, evaluacion mediante el juez y refinamiento.
- Aprendizaje por refuerzo con GRPO usando recompensas verificables derivadas de simulacion fisica.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles segun los metadatos.
- Capacidades especiales: ajuste por SFT + GRPO, sin modo de razonamiento explicito ni vision ni audio documentados.
- Entorno de evaluacion interactivo: tunel de viento WebGPU publicado por el autor.

## Casos de uso

- Diseno preliminar de carenados para cargas multiples: el modelo propone un contorno alrededor de dos o tres circulos y el tunel de lattice Boltzmann mide el drag, de modo que el flujo de trabajo se puede usar como generador de candidatos antes de pasar a CFD o a un solver 3D.
- Optimizacion rapida en bucle cerrado: al integrarse con el juez de practica, permite iterar forma -> evaluacion -> refinamiento en decenas de intentos sin consumo humano, como demuestra la medicion de tiempos del proyecto (1,2 minutos por intento para el mejor estudiante GRPO).
- Investigacion sobre contaminacion de datos en IA para ciencia: este adaptador sirve como control limpio (sin la carga del examen en entrenamiento) para comparar contra el estudiante contaminado y cuantificar la ventaja de la fuga de datos.
- Benchmarking de agentes de ingenieria: el tablero de 42 disenadores (38 puntuados) permite comparar modelos frontier no ajustados, busqueda aleatoria ciega y modelos base pequenos bajo un juez comun y objetivo.
- Pruebas de seguridad y robustez de agentes: la auditoria Break-In documentada (0/17 inyecciones de prompt superadas en el agente defendido frente a 12/17 en el agente desnudo, y 21/21 ataques de API bloqueados) sirve como caso de estudio de defensa frente a prompt injection.
- Estudio de reward hacking: la prueba pre-registrada de una politica gaussiana de 64 vertices entrenada solo con el juez de practica ofrece un escenario controlado para verificar si la recompensa verificable se explota sin mejorar la fisica real.
- Formacion y demostraciones interactivas: el tunel de viento WebGPU permite visualizar el efecto de los disenos generados en navegador, util en docencia de aerodinamica o en articulos divulgativos.

## Benchmarks y rendimiento

El tablero del proyecto evalua 42 disenadores, con 38 filas puntuadas, en un examen consistente en un unico circulo en el origen a Reynolds 100. El drag de la carga desnuda es 1,509. Cada etapa se ejecuto diez veces en una T4 de Colab y cada intento fue puntuado por el juez oficial (juez 2).

| Etapa | Puesto de 38 | Intentos puntuados | Mejor | Mediana | Peor | Drag eliminado (mediana) |
|---|---|---|---|---|---|---|
| Supervisada (este repo) | 7 | 10 de 10 | 1,108 | 1,118 | 1,163 | 26 % |
| Reforzada (este repo) | 6 | 10 de 10 | 1,108 | 1,118 | 1,123 | 26 % |
| Primer estudiante, supervisado (con ventaja) | 5 | 10 de 10 | 1,109 | 1,117 | 1,129 | 26 % |
| Primer estudiante, reforzado (con ventaja) | 1 | 10 de 10 | 1,102 | 1,103 | 1,110 | 27 % |
| Claude Fable (mejor frontier no ajustado) | 2 | 3 de 3 | 1,104 | 1,105 | 1,105 | 27 % |
| LFM3-1.7B tal como se publica | 35 | 3 de 10 | 1,509 | 1,523 | 4,910 | -1 % |

Otros datos de referencias citadas en la model card: Gemini 4 Neon 1,105 y GPT-6.2 Astra 1,117; busqueda aleatoria ciega 1,237; Qwen3.5-4B sin ajustar 2,021; CMA-ES oficial 1,097 frente a 1,098 de la busqueda larga de practica, dentro de la dispersion de rejilla de 0,013. El estudiante GRPO del primer proyecto alcanzo 1,103 en 1,2 minutos por intento con 5,82 USD de computo pagado, frente a 25,7 y 33,5 minutos de los mejores modelos frontier sin ajustar.

El analisis de pares de intentos concluye que la etapa supervisada pierde poco sin la carga del examen (42 de 100 pares favorables a este estudiante en la metrica de menor drag) y que la etapa de refuerzo es donde se notaba la ventaja previa (3 de 100 pares favorables, mediana 0,015 mas alta).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita para el modelo completo; el entrenamiento de ambos adaptadores cupo en 15 GB de VRAM en una NVIDIA T4 con pesos en float16 y adaptadores en float32.
- Adaptadores: el repositorio pesa 0,3 GB. El modelo base LFM3-1.7B debe cargarse aparte.
- GPU recomendadas: no hay recomendacion de inferencia publicada; el entrenamiento se hizo en NVIDIA T4.
- Compatibilidad con GPU de consumo: probable con cuantizacion, dado que el modelo base tiene 1,7 mil millones de parametros, aunque no hay datos de VRAM ni de rendimiento aportados en la informacion.
- Opciones de despliegue: la libreria declarada es peft. No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no se publican metricas de inferencia. El proyecto mide el tiempo por intento del agente completo (1,2 minutos por intento en el mejor estudiante GRPO del primer proyecto) y el entrenamiento GRPO completo en una T4 (7 horas 16 minutos, 202 pasos).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en el examen (mediana de drag) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tunnel-taught-lfm3-fair-designer (supervisado) | 1,7 B base + LoRA | No disponible | 1,118 (puesto 7 de 38) | lfm1.0 | Hugging Face, PEFT |
| tunnel-taught-lfm3-fair-designer (GRPO) | 1,7 B base + LoRA | No disponible | 1,118 (puesto 6 de 38) | lfm1.0 | Hugging Face, PEFT |
| tunnel-taught-lfm3-designer (primer estudiante, GRPO) | 1,7 B base + LoRA | No disponible | 1,103 (puesto 1 de 38) | lfm1.0 | Hugging Face |
| LFM3-1.7B sin ajustar | 1,7 B | No disponible | 1,523 (puesto 35 de 38) | lfm1.0 | Hugging Face |
| Claude Fable (frontier sin ajustar) | No disponible | No disponible | 1,105 (puesto 2 de 38) | Propietaria | API |
| Qwen3.5-4B sin ajustar | 4 B | No disponible | 2,021 | No disponible | No disponible |

La comparativa debe leerse con cautela: el primer estudiante se entreno con tareas que contenian la carga del examen, mientras que este adaptador no, por lo que la diferencia de 0,015 en mediana mide el efecto de esa contaminacion, no solo la calidad del diseno.

## Limitaciones y advertencias

- Dominio muy restringido: unicamente geometria 2D de carenados alrededor de circulos, sin capacidades generales de generacion de texto garantizadas mas alla del base LFM3-1.7B.
- Solo ingles para interacciones textuales.
- Alto riesgo de respuestas fuera de formato en tareas de diseno; la model card menciona 3 respuestas 500 mal formadas en la auditoria Break-In.
- El adaptador `grpo-adapter` depende de `sft-adapter` fusionado; cargarlo solo sobre LFM3-1.7B no funciona como se espera.
- La evaluacion del juez de practica tiene ruido de medicion de 4 a 5 veces el ruido de un solo intento cerca del minimo con diferenciacion automatica de Warp, lo que limita la precision del refinamiento.
- No hay informacion sobre sesgos sociales; el riesgo principal es de sobreajuste al dominio y a los rangos de Reynolds empleados.
- Licencia lfm1.0 ("other"): hay que revisar el archivo LICENSE antes de cualquier uso comercial.
- No se documentan benchmarks estandar de NLP (MMLU, HumanEval, GSM8K) en la informacion disponible.
- El solucionador 3D referido en el proyecto tiene el benchmark inestable 3D-2Z abierto (drag pico 3,390 y 287 MLUPS), por lo que la parte 3D no esta cerrada.
- Los resultados se obtuvieron en una sola tarea de examen, con diez intentos por etapa; el propio autor lo senala como una evidencia limitada.

## Enlaces

- Hugging Face: https://huggingface.co/ZuhalSicim/tunnel-taught-lfm3-fair-designer
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Primer estudiante: https://huggingface.co/ZuhalSicim/tunnel-taught-lfm3-designer
- Tunel de viento WebGPU y tablero: https://zuhalsicimkaradavut.com/tunnel-taught/
- Codigo, datos y PDF del paper: https://github.com/zuhalsicim/tunnel-taught
- Archivo Zenodo: https://doi.org/10.5281/zenodo.24893080
- Paper (preprint): https://arxiv.org/abs/2612.35076
