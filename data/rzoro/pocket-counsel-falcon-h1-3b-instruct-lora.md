# Rzoro/pocket-counsel-falcon-h1-3b-instruct-lora

## Resumen

Pocket Counsel LoRA es un adaptador de bajo rango (LoRA) publicado por Rzoro que especializa el modelo base tiiuae/Falcon-H1-3B-Instruct para ejecutar un bucle de recuperacion aumentada (agentic RAG) sobre el Codigo de los Estados Unidos. El adaptador no es un modelo independiente: se carga sobre Falcon-H1-3B-Instruct y le ensena a invocar cuatro herramientas concretas (search, read_section, answer_with_citations y abstain) para localizar secciones legales, leerlas y responder citando exactamente las secciones consultadas, o abstenerse cuando no encuentra respaldo.

El trabajo forma parte del estudio "Pocket Counsel: How Small Can a Statute-Citing Agent Be?" de Mandar Narendra Parab, cuyo objetivo es medir hasta que punto un modelo de 3.000 millones de parametros puede comportarse como un agente legal fiable con citas verificables. El adaptador se distribuye en tres carpetas (s0, s1, s2), una por semilla de entrenamiento, con el mismo recetario e hiperparametros, lo que permite evaluar la varianza entre ejecuciones.

Es relevante ahora porque demuestra que un modelo pequeno, con un adaptador LoRA de rango 16 y datos generados programaticamente, puede alcanzar una puntuacion media de 0,874 en tareas de recuperacion y citacion sobre el US Code, con soporte de citas perfecto (1,00) en el conjunto de test. No obstante, es un artefacto de investigacion, no una herramienta de asesoramiento juridico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rank 16, alpha 32) sobre Falcon-H1-3B-Instruct (transformer hibrido Mamba-2/attention, segun el modelo base) |
| Parametros totales | Adaptador LoRA sobre un base de 3.000 millones de parametros (el repo del adaptador ocupa 0,3 GB) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (heredada del modelo base Falcon-H1-3B-Instruct) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | Falcon-LLM License (con Acceptable Use Policy de TII) |
| Formato de pesos | safetensors (adaptadores PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 y alpha 32 aplicado sobre las proyecciones de atencion y MLP del modelo base Falcon-H1-3B-Instruct. Los modulos exactos modificados se detallan en cada `adapter_config.json`. El modelo base es un transformer hibrido de la familia Falcon-H1 de TII, de 3.000 millones de parametros, y el adaptador se entreno contra la revision `01087ec4c132d7f186908716b3530ea187f062a1` del mismo.

El entrenamiento uso exclusivamente trayectorias doradas generadas de forma programatica (sin salidas de modelos propietarios) sobre el dataset Rzoro/legal-rag-suite, restringido a los titulos 15, 18 y 29 del US Code (release point 119-136 de OLRC). Se eligio la tasa de aprendizaje por modelo sobre el conjunto de desarrollo (1e-04 en las tres semillas) y se aplico parada temprana por perdida de validacion, quedando la mejor epoca en la 1. Las tres carpetas comparten datos, receta y tasa de aprendizaje; solo difieren en la semilla aleatoria. La innovacion principal no esta en la arquitectura sino en el entorno de agente: un bucle de recuperacion con cuatro herramientas y una metrica de exito determinista (`success_recovered`) sin juez LLM.

## Capacidades

- Generacion de texto con citas verificables a secciones concretas del US Code.
- Uso de herramientas (tool calling) mediante cuatro funciones: `search`, `read_section`, `answer_with_citations` y `abstain`.
- Razonamiento multi-paso dentro de un bucle agentico de recuperacion (buscar, leer, responder).
- Abtencion explicita cuando no hay respaldo documental suficiente (tarea T5).
- Manejo de preguntas de un solo salto (T2) y multi-salto (T3) sobre el corpus.
- Formato y enrutamiento de tareas (T1).
- Capacidad limitada en preguntas con excepciones normativas (T4) y en preguntas parafraseadas.
- Solo ingles; no se declara soporte multilingue.

## Casos de uso

- Asistencia legal interna con trazabilidad: el adaptador permite construir un asistente que responde preguntas sobre los titulos 15, 18 y 29 del US Code citando las secciones leidas, lo que facilita la revision humana de cada respuesta.
- Investigacion academica sobre agentes pequenos: sirve como linea base reproducible (tres semillas, metrica determinista) para estudiar el efecto del tamano del modelo en tareas de citacion legal.
- Evaluacion de pipelines RAG agenticos: el entorno de cuatro herramientas y el script `scripts/eval_lora.py` permiten comparar estrategias de recuperacion sin depender de un juez LLM.
- Prototipos de abtencion controlada: el buen resultado en T5 (0,98) lo hace util para demostrar como un modelo pequeno puede negarse a responder cuando no encuentra respaldo.
- Docencia y formacion en ingenieria de agentes: el recetario completo (LoRA rank 16, datos programaticos, parada temprana) es un ejemplo didactico de ajuste fino eficiente.
- Filtrado y enrutamiento de consultas legales: la tarea T1 (0,89) sugiere su uso como primer paso para clasificar y dirigir consultas hacia herramientas especializadas.
- No debe usarse como sustituto de asesoramiento juridico real ni en produccion legal sin supervision experta.

## Benchmarks y rendimiento

Resultados del test principal, media sobre las tres semillas, metrica `success_recovered` con intervalos de confianza al 95 % (bootstrap por clusters). La puntuacion global es la media de T2 a T5.

| Metrica | Puntuacion [IC 95 %] | T1 | T2 | T3 | T4 | T5 | Soporte de citas |
|---|---|---|---|---|---|---|---|
| success_recovered | 0,874 [0,826, 0,918] | 0,89 | 0,94 | 0,97 | 0,61 | 0,98 | 1,00 |

T1: formato y enrutamiento; T2: un solo salto; T3: multi-salto; T4: excepciones; T5: abtencion. No se han publicado resultados comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- El adaptador pesa aproximadamente 0,3 GB; el modelo base de 3.000 millones de parametros requiere memoria adicional segun la precision.
- VRAM estimada para inferencia: no disponible de forma explicita; para un modelo de 3B en FP16 se situa en torno a 6-8 GB, y en cuantizacion de 4 bits alrededor de 2-3 GB (estimacion orientativa, no confirmada por el autor).
- GPU recomendadas: no disponible; por tamano, cabe en GPUs de consumo como RTX 3060/4060/4090 con cuantizacion, y en A100/H100 para despliegues de mayor throughput.
- Opciones de despliegue: el autor documenta carga con transformers y peft (`PeftModel.from_pretrained`); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos en la informacion disponible. Como referencia estructural, el adaptador se apoya en Falcon-H1-3B-Instruct (3.000 millones de parametros, licencia Falcon-LLM) y su evaluacion se limita al corpus del estudio, por lo que no hay datos para contrastarlo con otros adaptadores legales o agentes RAG de tamano similar.

## Limitaciones y advertencias

- Es un artefacto de investigacion, no asesoramiento juridico; el autor lo advierte explicitamente.
- Un solo corpus: tres titulos del US Code (15, 18 y 29), release point 119-136.
- Solo ingles.
- Los items de evaluacion se construyeron a partir de plantillas, lo que puede inflar el rendimiento respecto a preguntas reales.
- Las preguntas con excepciones (T4, 0,61) y las parafraseadas siguen siendo dificiles para todos los tamanos.
- El adaptador espera un entorno concreto (system prompt, cuatro herramientas, tabla de secciones e indice de busqueda); fuera de ese entorno su comportamiento no esta garantizado.
- Licencia Falcon-LLM con Acceptable Use Policy de TII; el uso comercial esta sujeto a dichos terminos.
- Riesgo de alucinacion no cuantificado fuera del corpus de evaluacion; la metrica de soporte de citas (1,00) solo aplica al test del estudio.

## Enlaces

- Hugging Face: https://huggingface.co/Rzoro/pocket-counsel-falcon-h1-3b-instruct-lora
- Modelo base: https://huggingface.co/tiiuae/Falcon-H1-3B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/Rzoro/legal-rag-suite
- Repositorio de codigo y evaluacion: https://github.com/m-np/pocket-counsel-release
- Licencia Falcon-LLM: https://falconllm.tii.ae/falcon-terms-and-conditions.html
- Acceptable Use Policy: https://falconllm.tii.ae
- Paper: Mandar Narendra Parab, "Pocket Counsel: How Small Can a Statute-Citing Agent Be?" (enlace arXiv pendiente de publicacion segun la model card)
