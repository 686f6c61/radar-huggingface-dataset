# zerocopyeng/gemma-4-26b-a4b-mast-planning

## Resumen

`zerocopyeng/gemma-4-26b-a4b-mast-planning` es un adaptador LoRA de rango 192 (suma de tres adaptadores de rango 64) entrenado sobre el modelo base `google/gemma-4-26B-A4B-it`, un transformer de tipo mezcla de expertos (MoE) con 26.000 millones de parametros totales y 4.000 millones activos. Lo desarrolla el equipo liderado por @RaulMalik en el marco de la competicion White Circle Halo, en la pista `ft-gemma`, y su proposito es especializar al modelo en la planificacion de estaciones base 5G (mast planning) sobre un campus universitario simulado con trazado de rayos.

El adaptador ensena al modelo a leer un brief de planificacion, probar disenos mediante una herramienta `simulate` (hasta seis ejecuciones) y presentar una propuesta final con una herramienta `submit`. El resultado es un incremento sustancial en la puntuacion normalizada del plan: de 0,586 a 0,838 en el split held-out y de 0,579 a 0,828 en sitios nuevos, medido sobre 600 episodios por evaluacion y tres semillas.

Es relevante porque demuestra un flujo completo de especializacion con refuerzo (SFT sobre episodios de un profesor de busqueda seguido de GRPO asincrono) sobre un modelo MoE de gran tamano, con datos generados por un buscador y no por un LLM, y con un adaptador ligero (0,3 GB) que se puede servir junto al base en vLLM o fusionar en los pesos. La licencia declarada es Apache 2.0, aunque el modelo base remite a la licencia propia de Gemma 4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (modelo base Gemma 4 26B-A4B); adaptador LoRA sobre las proyecciones de atencion |
| Parametros totales | 26.000 millones (modelo base); adaptador LoRA de rango 192, ~0,3 GB en safetensors |
| Parametros activos | 4.000 millones (modelo base, MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el ejemplo de despliegue usa `--dtype auto`) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 (adaptador); el base remite a la licencia de Gemma 4 |
| Formato de pesos | safetensors (PEFT/LoRA); version fusionada disponible en repo aparte |

## Arquitectura y entrenamiento

El adaptador se entrena sobre `google/gemma-4-26B-A4B-it`, un modelo MoE con 26.000 millones de parametros totales y 4.000 millones activos por token. La especializacion se aplica exclusivamente sobre las proyecciones de atencion del modelo de lenguaje mediante LoRA. Se entrenaron tres adaptadores de rango 64 de forma secuencial, cada uno sobre el resultado fusionado del anterior, con Halo 1.3.0 y con el razonamiento desactivado. Al fusionar un LoRA su actualizacion se suma a los pesos, de modo que la suma de los tres da un unico adaptador de rango 192 con escala 1 (script `ranplan/combine_adapters.py`).

El entrenamiento consta de tres fases: (1) aprendizaje supervisado sobre las 16.000 filas de `zerocopyeng/mast-planning-teacher-episodes`, episodios generados por un profesor de busqueda (ningun LLM los escribio), durante una epoca; (2) GRPO asincrono sobre la recompensa del entorno, 24 pasos de 48 episodios, usando el split `train` de `zerocopyeng/mast-planning-scenarios`; y (3) otros 36 pasos de GRPO asincrono. La innovacion tecnica destacable es el uso de un profesor de busqueda determinista como fuente de datos de SFT y la optimizacion directa contra la recompensa del simulador con GRPO, lo que reduce las violaciones de restricciones del cliente de 72 a 5 en 3.600 episodios.

## Capacidades

- Planificacion de estaciones base 5G sobre un campus simulado con trazado de rayos: interpreta un brief, propone disenos y los evalua.
- Uso de herramientas (tool calling): invoca `simulate` hasta seis veces por episodio y `submit` para entregar el plan final.
- Razonamiento multi-paso dentro del bucle de herramientas: iteracion sobre resultados del simulador para mejorar el diseno.
- Generacion de texto conversacional y respuesta a instrucciones (20 de 20 en la prueba de instrucciones del autor).
- Razonamiento aritmetico basico: 97 de 100 en GSM8K con razonamiento desactivado.
- Conocimiento general: 162 de 200 en MMLU con razonamiento desactivado.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision o audio: no disponibles en la informacion proporcionada.

## Casos de uso

- Planificacion de despliegue de red 5G en entornos controlados: el adaptador lee un brief de cobertura y restricciones, prueba hasta seis configuraciones con el simulador y entrega un plan con puntuacion normalizada cercana a 0,84, adecuado como punto de partida para un ingeniero de radio.
- Prototipado rapido de herramientas de planificacion asistida: sirve como referencia de como integrar un bucle agente con herramientas `simulate`/`submit` en un pipeline de evaluacion con vLLM y el parser de herramientas `gemma4`.
- Investigacion en RL aplicado a entornos con simulador: el adaptador y sus tres etapas intermedias (repositorio `-stages`) permiten reproducir el efecto de SFT con profesor de busqueda seguido de GRPO asincrono sobre un MoE grande.
- Generacion de candidatos iniciales para busqueda local: dado que una busqueda greedy con 60 ejecuciones alcanza 0,908 frente a 0,838 del modelo, el adaptador es util para producir un plan semilla que luego refine un optimizador.
- Evaluacion de robustez ante restricciones: con solo 5 violaciones de restricciones del cliente en 3.600 episodios frente a 72 del base, es adecuado para estudiar tecnicas de alineamiento con recompensas que penalizan incumplimientos.
- Docencia y demostraciones de fine-tuning con PEFT: el tamano del adaptador (0,3 GB) y la disponibilidad de la version fusionada y del codigo en `RaulMalik/halo` facilitan su uso en cursos y talleres sobre LoRA y GRPO.
- Despliegue en servidor con vLLM: el adaptador se sirve junto al base con `--enable-lora --max-lora-rank 256` y el parser `gemma4`, lo que permite comparar el modelo especializado y el base en el mismo endpoint.

## Benchmarks y rendimiento

Puntuacion normalizada del plan (0 = plan aleatorio, 1 = busqueda de referencia del autor). Cada evaluacion: 600 episodios (200 escenarios x 3), razonamiento desactivado, temperatura 1,0, seis ejecuciones del simulador, restricciones aplicadas. Tres semillas por modelo.

| Split | Modelo | Semilla 0 | Semilla 1 | Semilla 2 | Media |
|---|---|---|---|---|---|
| Held-out | `google/gemma-4-26B-A4B-it` | 0,597 | 0,588 | 0,574 | 0,586 |
| Held-out | Adaptador fusionado en el base | 0,837 | 0,840 | 0,836 | 0,838 |
| Sitios nuevos | `google/gemma-4-26B-A4B-it` | 0,578 | 0,584 | 0,573 | 0,579 |
| Sitios nuevos | Adaptador fusionado en el base | 0,831 | 0,826 | 0,825 | 0,828 |

Violaciones de restricciones del cliente en 3.600 episodios (tres evaluaciones): 5 con el modelo entrenado, 72 con el base.

Prueba general con razonamiento desactivado (modelo entrenado frente a base): GSM8K 97/100 frente a 98/100; MMLU 162/200 frente a 160/200; instrucciones 20/20 frente a 20/20; prompts de uso de herramientas 22/22 frente a 22/22.

Servido con vLLM en H200 (semilla 0): 0,838 en held-out y 0,834 en sitios nuevos, frente a 0,837 y 0,831 de los pesos fusionados.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo base tiene 26.000 millones de parametros totales y 4.000 millones activos, por lo que en precision bf16 requiere del orden de 50 GB o mas solo para pesos, sin contar cache KV.
- GPU recomendadas: H200 (validada por el autor); H100 de 80 GB no es suficiente para servir el adaptador junto al base en vLLM, ya que el servidor se detiene al arrancar porque el base y los buffers LoRA dejan 0,4 GiB para la cache.
- Cabe en GPU de consumo: no disponible en la informacion proporcionada; por tamano del base, no es esperable que quepa en GPUs consumer de 24 GB sin cuantizacion agresiva, dato no confirmado.
- Opciones de despliegue: vLLM (imagen `halo:vllm-0.32.0-1.3.0`) con `--enable-lora --max-lora-rank 256 --moe-backend triton --enable-auto-tool-choice --tool-call-parser gemma4 --reasoning-parser gemma4`; la version fusionada `zerocopyeng/gemma-4-26b-a4b-mast-planning-merged` se carga sin flags de LoRA. Otros motores (llama.cpp, Ollama, TGI) no estan documentados.
- Latencia y throughput: no disponibles; el autor solo reporta puntuaciones de plan, no metricas de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (gemma-4-26b-a4b-mast-planning) | 26B totales / 4B activos + LoRA rango 192 | no disponible | 0,838 held-out / 0,828 sitios nuevos | apache-2.0 (adaptador) | Hugging Face, repo de 0,3 GB |
| `google/gemma-4-26B-A4B-it` (base) | 26B totales / 4B activos | no disponible | 0,586 held-out / 0,579 sitios nuevos | licencia Gemma 4 | Hugging Face |
| Busqueda greedy del autor (60 ejecuciones del simulador) | no aplica (no es un LLM) | no aplica | 0,908 | no disponible | codigo en `RaulMalik/halo` |

No se dispone de datos de otros adaptadores o modelos comparables de la misma competicion en la informacion proporcionada.

## Limitaciones y advertencias

- Un solo campus y un unico formato de brief: el split de sitios nuevos cambia las ubicaciones, no los edificios; la generalizacion a otros entornos no esta demostrada.
- Una busqueda greedy con 60 ejecuciones del simulador (0,908) supera al modelo (0,838); el plan del modelo debe tratarse como punto de partida para un optimizador, no como solucion final.
- La recompensa es la puntuacion de un simulador; ningun plan se construyo ni se midio en campo, por lo que el rendimiento real de despliegue es desconocido.
- Con el razonamiento activado y un limite de 2.048 tokens, tanto el modelo como el base suelen razonar hasta el limite y no devolver respuesta; debe usarse con razonamiento desactivado, como se entreno.
- El adaptador se entrena sobre las proyecciones de atencion del modelo de lenguaje; no se documentan mejoras en vision u otras modalidades del base.
- Riesgo de alucinacion y sesgos: no se reportan evaluaciones especificas de sesgo ni de tasa de alucinacion en la informacion disponible.
- Restricciones de licencia: el adaptador declara apache-2.0, pero el modelo base remite a la licencia de Gemma 4 (`https://ai.google.dev/gemma/docs/gemma_4_license`), cuyos terminos pueden imponer condiciones adicionales al uso comercial; conviene revisarlos antes de produccion.
- El despliegue con vLLM del adaptador junto al base no cabe en una H100 de 80 GB; requiere GPUs con mas memoria, como H200.
- Idiomas soportados no documentados; el adaptador esta orientado a briefs en el formato de la competicion.

## Enlaces

- Adaptador en Hugging Face: https://huggingface.co/zerocopyeng/gemma-4-26b-a4b-mast-planning
- Version fusionada: https://huggingface.co/zerocopyeng/gemma-4-26b-a4b-mast-planning-merged
- Adaptadores por etapas: https://huggingface.co/zerocopyeng/gemma-4-26b-a4b-mast-planning-stages
- Dataset de episodios del profesor: https://huggingface.co/datasets/zerocopyeng/mast-planning-teacher-episodes
- Dataset de escenarios: https://huggingface.co/datasets/zerocopyeng/mast-planning-scenarios
- Writeup de la competicion: https://huggingface.co/spaces/zerocopyeng/mast-planning
- Codigo (rama `work`, directorio `ranplan/`): https://github.com/RaulMalik/halo
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
