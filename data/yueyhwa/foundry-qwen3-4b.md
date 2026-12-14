# yueyhwa/foundry-qwen3-4b

## Resumen

Foundry-qwen3-4b es un adaptador LoRA de rango 16 desarrollado por el usuario yueyhwa sobre el modelo base Qwen/Qwen3-4B-Instruct-2507. No se trata de un modelo de propósito general, sino de un ajuste fino muy especializado orientado a un entorno de simulación concreto: la competición White Circle Halo, en la que el modelo debe tomar decisiones anuales de construcción y fiscalidad en un juego de construcción de ciudades llamado Micropolis. El adaptador se entrenó con 3.840 decisiones de simulación y se seleccionó el checkpoint del paso 320 tras dos pasadas.

La relevancia de este artefacto es acotada y experimental: demuestra cómo un modelo de lenguaje de 4.000 millones de parámetros puede adaptarse mediante PEFT a tareas de decisión estructurada con un menú de acciones fijo y decodificación determinista. Los resultados reportados por el autor indican una mejora sustancial en la métrica de población simulada (de 182,71 a 21.240,10 habitantes medios tras 30 años en 192 mapas), aunque conviene interpretarlos estrictamente dentro del entorno de juego especificado.

El repositorio tiene un tamaño de 0,0 GB y registra cero descargas y cero likes en el momento de la consulta, lo que sugiere un artefacto recién publicado y de alcance muy limitado, más cercano a una entrega de competición que a un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rank 16) sobre transformer decoder-only (Qwen3-4B-Instruct-2507) |
| Parametros totales | No disponible (el adaptador LoRA no declara recuento; el modelo base tiene 4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base, no confirmada) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de rango 16 que se carga sobre Qwen/Qwen3-4B-Instruct-2507 mediante la librería PEFT, reutilizando el tokenizador original del modelo base. El entrenamiento se realizó con la herramienta Halo 1.3.1 sobre 3.840 decisiones de simulación, con un tamaño de batch de 24. Se hicieron dos pasadas completas y se seleccionó el checkpoint del paso 320. La elección entre tres checkpoints candidatos se hizo con un split de desarrollo separado de 16 mapas.

La tarea de evaluación consiste en puntuar elecciones de un solo token para un proyecto de construcción y un tipo impositivo por año, con decodificación determinista, un menú de acciones compartido y sin búsqueda de rollouts en el momento de la prueba. El autor indica que el checkpoint seleccionado no se reentrenó con los resultados de evaluación. No se especifican detalles sobre la composición del dataset de entrenamiento más allá del número de decisiones, ni se documentan fases de RLHF o DPO.

## Capacidades

- Toma de decisiones estructurada de un solo token dentro de un menú de acciones fijo (proyecto de construcción y tipo impositivo anual).
- Generación de texto heredada del modelo base Qwen3-4B-Instruct-2507, aunque no evaluada ni documentada por el autor del adaptador.
- Adaptación específica al dominio de simulación Micropolis mediante LoRA.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido.
- Capacidades multilingües no disponibles en la información proporcionada.

## Casos de uso

- Investigación sobre ajuste fino con PEFT: el adaptador sirve como ejemplo reproducible de cómo un LoRA de rango 16 puede especializar un modelo de 4B en una tarea de decisión acotada, útil para estudiar dinámicas de entrenamiento y selección de checkpoints.
- Simulación de agentes en entornos de juego: permite evaluar políticas de decisión anuales en Micropolis con un menú de acciones fijo, replicando el protocolo de evaluación del autor (decodificación determinista, sin búsqueda).
- Benchmark de comparación de políticas: el par modelo base frente a modelo ajustado ofrece una referencia para medir el impacto de un LoRA en métricas de simulación (población y puntuación de ciudad).
- Docencia y divulgación: útil para explicar el flujo completo de un ajuste LoRA (dataset, batch, pasadas, selección de checkpoint, evaluación emparejada) con cifras concretas.
- Reproducción de resultados de competición: permite verificar las métricas reportadas (192 mapas, evaluación emparejada) y auditar la coincidencia con prompts de entrenamiento.
- Estudio de sobreajuste y contaminación: el autor reporta 574 de 11.520 prompts de decisión idénticos a entradas de entrenamiento, lo que convierte al artefacto en un caso práctico para analizar solapamiento entre entrenamiento y evaluación.
- No es adecuado para planificación urbana real, atención al cliente, generación de código en producción ni tareas generales de texto.

## Benchmarks y rendimiento

Los únicos datos de rendimiento publicados corresponden a la evaluación específica del entorno Micropolis, no a benchmarks estándar (MMLU, HumanEval, GSM8K, etc.).

| Metrica | Modelo base | Adaptador entrenado |
|---|---|---|
| Poblacion media tras 30 anos (192 mapas) | 182,71 | 21.240,10 |
| Mapas con mas residentes | — | 192 de 192 |
| Mapas con mayor puntuacion de ciudad | — | 130 de 192 |
| Prompts de decision identicos a entrenamiento (de 11.520) | 572 | 574 |

No se han publicado resultados de benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; al tratarse de un adaptador LoRA sobre un modelo base de 4B, los requisitos son los del modelo base más una sobrecarga mínima del adaptador.
- GPU recomendadas: no especificadas por el autor. Por tamaño del modelo base, cabría esperar viabilidad en GPU de consumo con cuantización, pero este dato no está confirmado en la información proporcionada.
- Cabe en GPU de consumo: no confirmado en la información disponible.
- Opciones de despliegue: carga mediante PEFT con el tokenizador original del modelo base; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. El artefacto es un adaptador LoRA especializado y no un modelo base, por lo que la comparación directa con modelos de propósito general no resulta significativa con los datos disponibles.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| foundry-qwen3-4b | No disponible (base 4B) | No disponible | Métricas de simulación Micropolis | No disponible | Hugging Face |
| Qwen/Qwen3-4B-Instruct-2507 (base) | 4B | No disponible | 182,71 de población media en la evaluación del autor | No disponible | Hugging Face |

## Limitaciones y advertencias

- El propio autor advierte que no es una herramienta para planificación urbana real.
- Los resultados están acotados al juego, prompt y menú de acciones especificados; no son extrapolables a otros entornos.
- Ambos modelos tienden a repetir las mismas elecciones, lo que limita la diversidad de políticas aprendidas.
- Existe solapamiento entre entrenamiento y evaluación: 574 de 11.520 prompts de decisión del modelo entrenado coinciden exactamente con entradas de entrenamiento (572 en el caso del modelo base), lo que puede inflar las métricas reportadas.
- La licencia no está disponible, por lo que se desconoce si se permite uso comercial.
- No se documentan sesgos, idiomas soportados ni riesgos de alucinación más allá de los inherentes al modelo base.
- El repositorio registra cero descargas y cero likes, sin señales de validación externa.
- No hay información sobre cuantizaciones, contexto efectivo ni latencia, lo que dificulta planificar un despliegue en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yueyhwa/foundry-qwen3-4b
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Write-up y demo: https://huggingface.co/spaces/yueyhwa/foundry
- Datos de entrenamiento y evaluación: https://huggingface.co/datasets/yueyhwa/foundry-micropolis
