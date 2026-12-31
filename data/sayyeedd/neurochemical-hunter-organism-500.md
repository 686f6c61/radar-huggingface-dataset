# SAyyeedd/NeuroChemical-Hunter-Organism-500

## Resumen

NeuroChemical-Hunter-Organism-500 es un experimento de vida artificial desarrollado por el usuario SAyyeedd. Consiste en un organismo simulado con 500 neuronas completamente conectadas (250.000 sinapsis) que aprende en un entorno bidimensional abierto sin utilizar retropropagación ni funciones de pérdida predefinidas. El aprendizaje se basa en plasticidad hebbiana modulada por tres señales químicas virtuales: dopamina (refuerzo), adrenalina (respuesta al riesgo) y una hormona de hambre que impulsa la exploración.

El modelo no es un modelo de lenguaje ni un transformer: es una red neuronal recurrente con integración con fuga (leaky integration) cuyas conexiones se actualizan en tiempo real según la experiencia del agente. Su relevancia actual reside en que explora vías alternativas de aprendizaje sin backpropagation, un área de interés creciente en investigación en vida artificial y neurociencia computacional.

El repositorio tiene un tamaño de 0,0 GB y no presenta descargas ni likes, lo que sugiere un proyecto experimental de nicho sin validación externa publicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal recurrente completamente conectada con integracion con fuga (leaky integration) y plasticidad hebbiana |
| Parametros totales | 500 neuronas, 250.000 sinapsis (segun la model card) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (estado recurrente de 500 neuronas; no hay ventana de contexto en el sentido de un LLM) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | No disponible |
| Formato de pesos | Checkpoint PyTorch (`hunter_organism_500.pth`, `model_state_dict`) |

## Arquitectura y entrenamiento

La arquitectura es una red recurrente de 500 neuronas con conectividad completa (250.000 sinapsis). Recibe 8 entradas sensoriales (proximidad y dirección del alimento y del peligro, nivel de energía y sensor de límites del entorno) y produce 2 salidas motoras (velocidad y ángulo de giro). Cada neurona tiene un coeficiente de fuga propio entre 0,1 y 0,9, lo que le confiere memoria espacial y temporal continua.

El entrenamiento no utiliza retropropagación ni funciones de pérdida explícitas. En su lugar, las conexiones se modifican en tiempo real mediante plasticidad hebbiana modulada por tres señales: dopamina (se libera al capturar energía y refuerza las conexiones que llevaron al éxito), adrenalina (se libera al acercarse a peligros, aumenta la ganancia neuronal y refleja las señales motoras para cambiar de rumbo) y una hormona de hambre que crece al bajar la energía interna y empuja al agente a explorar fuera de zonas seguras.

La model card describe un estudio de ablación con tres "gemelos" idénticos (semilla 42, 1600 pasos de vida): sin plasticidad, con plasticidad y con plasticidad más hambre. Los resultados reportados muestran que el gemelo con plasticidad más hambre capturó 7 unidades de energía frente a 2 de los otros dos, con una vitalidad final media de 138,6 frente a 37,5 y 65,0 respectivamente. No se han publicado detalles sobre el número exacto de pasos de entrenamiento, la composición del entorno ni hiperparámetros de la plasticidad.

## Capacidades

- Navegación y búsqueda de alimento en un entorno 2D simulado mediante señales sensoriales de proximidad y dirección.
- Aprendizaje en línea sin backpropagation: las conexiones se modifican durante la propia ejecución según la experiencia.
- Comportamiento emergente de evitación de riesgos y exploración activa condicionada por el nivel de energía interno.
- Memoria temporal y espacial gracias a la integración con fuga por neurona.
- Modulación adaptativa del comportamiento mediante tres señales químicas virtuales (dopamina, adrenalina, hambre).
- No dispone de generación de texto, razonamiento simbólico, código, matemáticas, visión, tool calling ni capacidades multilingües.

## Casos de uso

- Investigación en vida artificial: el modelo sirve como banco de pruebas para estudiar cómo emerge comportamiento adaptativo sin gradientes, comparando gemelos con y sin plasticidad.
- Estudio de mecanismos de aprendizaje hebbiano modulado: los tres canales químicos virtuales permiten aislar el efecto de cada señal sobre la estrategia resultante.
- Simulaciones de agentes autónomos en entornos 2D: puede integrarse en simuladores tipo grid-world para probar políticas de exploración y explotación sin entrenamiento supervisado.
- Educación en neurociencia computacional: la implementación en PyTorch es autocontenida y permite visualizar estados neuronales y pesos sin infraestructura de entrenamiento pesada.
- Prototipado de control reactivo: las 2 salidas motoras (velocidad y giro) permiten usarlo como controlador de bajo nivel en agentes simulados con requisitos de cómputo mínimos.
- Experimentos de ablación reproducibles: la semilla fija y la arquitectura compacta facilitan la replicación de resultados y la comparación entre configuraciones.

## Benchmarks y rendimiento

Los únicos datos de rendimiento disponibles provienen del estudio de ablación descrito en la model card (semilla 42, 1600 pasos de vida):

| Modelo (500 neuronas) | Energia capturada | Exposicion al riesgo | Distancia recorrida | Vitalidad final media | Estrategia emergente |
|---|---|---|---|---|---|
| Gemelo congelado (Plasticity OFF) | 02 | 23 | 18.4 | 37.5 | Movimiento aleatorio y desgaste continuo en zonas de riesgo |
| Gemelo aprendiz (Plasticity ON) | 02 | 10 | 19.9 | 65.0 | Estrategia de seguridad pasiva: reduce el riesgo a menos de la mitad permaneciendo en zonas tranquilas |
| Gemelo cazador (Plasticity + Hunger) | 07 | 25 | 20.7 | 138.6 | Estrategia de caza activa: multiplica por 3,5 la captura de energia y mantiene vitalidad casi completa |

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que el modelo no es un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: mínima; el modelo tiene 500 neuronas y 250.000 sinapsis, por lo que cabe holgadamente en CPU y en cualquier GPU con unos pocos cientos de MB.
- GPU recomendadas: no requiere GPU; funciona en CPU. Cualquier GPU consumer (GTX 1050, RTX 3060, RTX 4090) es más que suficiente.
- Cabe en consumer GPU: sí, en cualquier GPU consumer e incluso en CPU sin GPU dedicada.
- Opciones de despliegue: PyTorch directamente (carga mediante `torch.load` y `hf_hub_download`); no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NeuroChemical-Hunter-Organism-500 | 500 neuronas, 250.000 sinapsis | No aplica (estado recurrente) | Estudio de ablación propio (ver tabla anterior) | No disponible | Hugging Face (0 descargas, 0 likes) |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de información sobre modelos comparables de vida artificial o aprendizaje hebbiano sin backpropagation en el material proporcionado.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona de forma simbólica y no soporta tool calling ni agentes multi-paso.
- Los resultados de rendimiento provienen de un único estudio de ablación con semilla fija (42) y 1600 pasos; no hay validación externa ni replicaciones publicadas.
- El repositorio no tiene descargas ni likes, lo que indica ausencia de uso o revisión por parte de la comunidad.
- La licencia no está especificada, por lo que no se puede confirmar si el uso comercial está permitido.
- El código de carga utiliza `strict=False` al cargar el `state_dict`, lo que puede ocultar discrepancias entre el checkpoint y la definición del modelo.
- El modelo depende de un entorno simulado específico (8 sensores, 2 actuadores, señales químicas virtuales); su comportamiento fuera de ese entorno no está caracterizado.
- No se han documentado sesgos, riesgos de alucinación ni limitaciones idiomáticas porque el modelo no opera sobre texto ni datos lingüísticos.

## Enlaces

- Hugging Face: https://huggingface.co/SAyyeedd/NeuroChemical-Hunter-Organism-500
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información proporcionada.
