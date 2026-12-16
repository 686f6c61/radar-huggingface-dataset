# reaperdoesntknow/SharperSwarm

## Resumen

SharperSwarm es un modelo de lenguaje causal publicado por el usuario reaperdoesntknow bajo el identificador `reaperdoesntknow/SharperSwarm`. Se presenta como parte de la familia SAGI (Swarm AGI), una propuesta experimental que combina arquitectura transformer con mecanismos de "inteligencia de enjambre": varios agentes internos que colaboran mediante enrutamiento diferenciable, mecanismos de confianza y memoria compartida. El modelo se distribuye en formato safetensors con pesos en fp32 y esta pensado para ejecutarse en CPU.

Con 103.177.597 parametros totales (aproximadamente 103 millones) y un tamano de repositorio de 0,4 GB, se trata de un modelo de escala pequena, muy por debajo de los modelos frontera actuales. La model card lo describe como un prototipo de investigacion experimental, no apto para produccion, e incluye una capa de autoevaluacion y un generador de curriculo autonomo. Su relevancia es limitada fuera del ambito de la investigacion exploratoria sobre arquitecturas de enjambre; la model card remite ademas a una version posterior denominada `reaperdoesntknow/CasualSwarms`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con capa de "enjambre" (Swarm-8 V3.2), segun la model card |
| Parametros totales | 103.177.597 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en fp32) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La model card describe una arquitectura denominada Swarm-8 V3.2 estructurada en tres niveles: una capa de autoevaluacion (con predictor de rendimiento, analizador de brechas de habilidad, generador de curriculo automatico, detector de errores en tiempo real y detector de limites de capacidad), un nucleo AGI con siete subsistemas (memoria jerarquica, modelo causal del mundo, meta-aprendiz, biblioteca de conceptos, motor de reflexion, razonador de incertidumbre y autojuego adversarial) y un nucleo de enjambre con 20 agentes, enrutamiento diferenciable, gestion dinamica de recursos y activacion basada en confianza. No se proporcionan detalles verificables sobre el numero de capas, dimensiones de atencion ni mecanismos de atencion concretos.

Los datasets citados en los metadatos son `roneneldan/TinyStories`, `openai/gsm8k`, `MuskumPillerum/General-Knowledge`, `agentica-org/DeepCoder-Preview-Dataset` y `tangyuhang/KnowLogic`. No se indica el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF, DPO u otras. Tampoco se documentan innovaciones verificables como decodificacion especulativa o atencion lineal. La model card menciona una taxonomia de 24 habilidades y un flujo de decision en cinco fases (pre-evaluacion, ejecucion, monitorizacion en tiempo real, post-evaluacion y aprendizaje), pero no aporta evidencia empirica de su funcionamiento.

## Capacidades

- Generacion de texto en ingles, con pipeline `text-generation`.
- La model card declara razonamiento causal, formacion de conceptos, recuperacion de hechos y sentido comun, aunque sin datos que lo respalden.
- Capacidades de codigo declaradas: comprension de sintaxis, diseno de algoritmos, depuracion y optimizacion.
- Capacidades de planificacion: descomposicion de objetivos, analisis de dependencias y asignacion de recursos.
- Meta-cognicion declarada: automonitorizacion, deteccion de errores, seleccion de estrategia y cuantificacion de incertidumbre.
- La model card menciona capacidades de uso de herramientas (sandbox de Python), sin especificar el mecanismo de tool calling.
- Soporte multilingue limitado al ingles segun los metadatos.

## Casos de uso

- Investigacion academica sobre arquitecturas de enjambre: el modelo sirve como banco de pruebas para estudiar enrutamiento diferenciable y mecanismos de confianza entre agentes internos en un modelo de 103 millones de parametros.
- Experimentos de autoevaluacion y curriculo autonomo: la capa de autoevaluacion declarada permite probar hipotesis sobre prediccion de rendimiento y deteccion de errores en generacion, siempre en entorno controlado.
- Docencia y divulgacion: su tamano reducido (0,4 GB en fp32) y su ejecucion en CPU lo hacen util para ilustrar conceptos de transformers y sistemas multiagente en aulas o talleres.
- Pruebas de integracion con la libreria transformers: el modelo carga con `AutoModelForCausalLM` y `AutoTokenizer`, por lo que puede usarse para validar pipelines de generacion en entornos de desarrollo.
- Generacion de texto breve en ingles para prototipos: con prompts sencillos y `max_new_tokens` moderados, puede emplearse en demos internas de generacion condicionada.
- Evaluacion comparativa de prototipos: util como linea base en estudios que comparen modelos pequenos entrenados con datasets heterogeneos (TinyStories, GSM8K, DeepCoder) frente a modelos de escala similar.
- No se recomienda su uso en atencion al cliente, generacion de codigo en produccion, agentes autonomos reales ni tareas que requieran fiabilidad, dado que la propia model card lo califica como prototipo experimental.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,4 GB en fp32 (103 millones de parametros); en cuantizacion de 8 bits rondaria 0,1 GB y en 4 bits unos 0,05 GB, aunque no se ofrecen pesos cuantizados oficiales.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) es sobrada; el modelo esta disenado para CPU y fp32.
- Cabe en cualquier GPU consumer y en CPU sin requisitos especiales.
- Opciones de despliegue: transformers (libreria declarada); no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| SharperSwarm | 103 M | no disponible | Apache 2.0 | Hugging Face |
| GPT-2 (small) | 124 M | 1.024 tokens | MIT | Hugging Face |
| TinyLlama-1.1B | 1.100 M | 2.048 tokens | Apache 2.0 | Hugging Face |
| SmolLM-135M | 135 M | 2.048 tokens | Apache 2.0 | Hugging Face |

La comparativa se limita a escala y licencia, ya que no hay benchmarks publicados para SharperSwarm. Frente a GPT-2 small o SmolLM-135M, SharperSwarm tiene un tamano similar pero carece de documentacion sobre contexto, datos de entrenamiento y rendimiento medido, lo que dificulta una comparacion tecnica rigurosa.

## Limitaciones y advertencias

- La model card lo califica explicitamente como prototipo de investigacion experimental y no apto para produccion.
- Riesgo elevado de alucinacion y de generar texto incoherente, dado el tamano reducido y la ausencia de benchmarks.
- Solo soporta ingles; no hay soporte multilingue documentado.
- Longitud de contexto no disponible, lo que impide planificar tareas de contexto largo.
- La model card menciona capacidades de ejecucion de codigo en sandbox de Python; su uso conlleva riesgos de seguridad si se habilita en entornos no aislados.
- La model card advierte de "patrones de crecimiento impredecibles" en sistemas auto-mejorables, una afirmacion no verificada que debe tratarse con cautela.
- Licencia Apache 2.0: permite uso comercial, pero la falta de garantias y la naturaleza experimental del modelo desaconsejan su despliegue en produccion.
- Los metadatos indican una version posterior (`reaperdoesntknow/CasualSwarms`), por lo que SharperSwarm podria estar desactualizado.
- El numero de descargas (2.421) y likes (1) sugiere una adopcion muy limitada y poca validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/reaperdoesntknow/SharperSwarm
- Version posterior mencionada: https://huggingface.co/reaperdoesntknow/CasualSwarms
- Perfil del autor: https://huggingface.co/reaperdoesntknow
- Datasets citados:
  - https://huggingface.co/datasets/roneneldan/TinyStories
  - https://huggingface.co/datasets/openai/gsm8k
  - https://huggingface.co/datasets/MuskumPillerum/General-Knowledge
  - https://huggingface.co/datasets/agentica-org/DeepCoder-Preview-Dataset
  - https://huggingface.co/datasets/tangyuhang/KnowLogic
