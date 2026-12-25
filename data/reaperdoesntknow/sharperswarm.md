# reaperdoesntknow/SharperSwarm

## Resumen

SharperSwarm (publicado tambien bajo la denominacion SAGI V3.2 - Self-Aware AGI) es un modelo de lenguaje causal de ~103 millones de parametros desarrollado por el usuario reaperdoesntknow, asociado a Convergent Intelligence LLC. Propone una arquitectura denominada Swarm-8 V3.2 que combina un transformer con lo que el autor describe como dinamicas de inteligencia de enjambre: 20 agentes internos vectorizados, enrutamiento diferenciable, mecanismos de confianza y memoria compartida, mas una capa de autoevaluacion que predice el rendimiento propio.

El modelo esta orientado a generacion de texto en ingles y se distribuye en safetensors (fp32, pensado para CPU), con licencia Apache 2.0 y un tamano de repositorio de 0,4 GB. Su relevancia actual es limitada desde el punto de vista de rendimiento: se trata de un prototipo de investigacion experimental, no de un modelo de produccion, y la propia model card lo advierte explicitamente. Resulta interesante como ejercicio de diseno arquitectonico (enrutamiento de agentes, taxonomia de habilidades, auto-curriculo) pero no como alternativa competitiva a modelos de su misma escala.

La ficha se elabora a partir de los metadatos del Hub y de la model card; no hay informacion publica sobre benchmarks, contexto ni datos de entrenamiento detallados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con capa de enjambre (Swarm-8 V3.2): 20 agentes vectorizados, enrutamiento diferenciable y capa de autoevaluacion |
| Parametros totales | 103.177.597 (~103 M) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp32 (el autor menciona ejecucion en CPU en fp32); no se publican pesos cuantizados |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

Segun la model card, el modelo integra tres bloques: una capa de autoevaluacion (predictor de rendimiento, analizador de brechas de habilidad, generador de auto-curriculo, detector de errores en tiempo real y detector de limites de capacidad), un nucleo AGI con siete subsistemas (memoria jerarquica, modelo causal del mundo, meta-aprendiz, biblioteca de conceptos, motor de reflexion, razonador de incertidumbre y auto-juego adversarial) y un nucleo de enjambre con 20 agentes vectorizados, enrutamiento diferenciable, gestion dinamica de recursos y activacion basada en confianza. El flujo de decision descrito pasa por preevaluacion, ejecucion, monitorizacion en tiempo real, postevaluacion y aprendizaje.

Los conjuntos de datos declarados en los metadatos son roneneldan/TinyStories, openai/gsm8k, MuskumPillerum/General-Knowledge, agentica-org/DeepCoder-Preview-Dataset y tangyuhang/KnowLogic. No se indica el numero de tokens, la composicion porcentual del dataset, ni si hubo RLHF o DPO. Tampoco se documentan detalles tecnicos verificables sobre el enrutamiento, el mecanismo de atencion o el proceso de entrenamiento. Conviene tratar las denominaciones "AGI", "self-aware" y "causal world model" como afirmaciones de marketing del autor, no como propiedades demostradas.

## Capacidades

- Generacion de texto en ingles mediante la API estandar de transformers (`AutoModelForCausalLM`).
- El autor declara una taxonomia de 24 habilidades en cinco areas: cognicion, conocimiento, codigo, creatividad y planificacion, mas metacognicion.
- Capacidades de tool use: la model card menciona un sandbox de Python, aunque no se detalla el mecanismo de llamada a herramientas.
- Razonamiento en varios pasos segun el diseno declarado (preevaluacion, ejecucion, monitorizacion, postevaluacion).
- Deteccion y correccion de errores durante la generacion, segun la descripcion del autor.
- No se documentan capacidades de vision, audio ni modo de pensamiento explicito con etiquetas think.

## Casos de uso

- Experimentacion academica con arquitecturas de enrutamiento diferenciable: el modelo sirve como base para estudiar si el enrutamiento entre agentes internos aporta algo frente a un transformer denso del mismo tamano.
- Pruebas de pipelines de transformers en entornos sin GPU: con ~103 M de parametros en fp32 y 0,4 GB de repo, cabe en RAM de CPU y permite validar flujos de inferencia y tokenizacion.
- Investigacion sobre auto-curriculo y metacognicion: los modulos de predictor de rendimiento y analizador de brechas de habilidad son utiles como implementacion de referencia, con la cautela de que no hay evaluacion publica de su eficacia.
- Generacion de texto corto y prototipado de prompts en ingles: el modelo y los datasets tipo TinyStories sugieren uso en narrativa sencilla, no en tareas de conocimiento factual.
- Pruebas de robustez y seguridad en entornos controlados: la mencion de un sandbox de Python y de auto-mejora lo hace interesante para auditar riesgos de sistemas con ejecucion de codigo, siempre en aislamiento.
- Demostraciones educativas sobre diseccion de modelos: la estructura de subsistemas descrita facilita explicar conceptos de enrutamiento, confianza y memoria en charlas o talleres.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye cifras de MMLU, HumanEval, GSM8K ni de ningun otro conjunto, pese a declarar gsm8k, DeepCoder y KnowLogic entre los datasets de entrenamiento.

## Requisitos de hardware

- VRAM estimada para inferencia: entorno a 0,4-0,5 GB en fp32 para pesos; menos de 0,3 GB en fp16, aunque no se publican pesos en ese formato.
- GPU recomendadas: cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superior) es mas que suficiente; tambien ejecuta en CPU.
- Cabe en GPU consumer: si, con margen amplio, y en portatiles sin GPU dedicada.
- Opciones de despliegue: transformers en Python es la via documentada. Al ser un modelo de transformers con safetensors, deberia poder convertirse a GGUF para llama.cpp u Ollama, pero el autor no lo ha publicado ni validado. vLLM y TGI no estan confirmados, y la arquitectura personalizada podria requerir codigo propio (`sagi-swarm` segun la model card).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No hay datos de rendimiento del modelo, por lo que la comparativa se limita a parametros, contexto y disponibilidad.

| Modelo | Parametros | Contexto | Licencia | Rendimiento publicado | Notas |
|---|---|---|---|---|---|
| SharperSwarm (SAGI V3.2) | ~103 M | no disponible | Apache 2.0 | no disponible | Prototipo experimental, arquitectura de enjambre no estandar |
| SmolLM2-135M (HuggingFace) | 135 M | 8K (segun documentacion del modelo) | Apache 2.0 | Benchmarks publicados | Alternativa estandar, ampliamente soportada |
| GPT-2 small (OpenAI) | 124 M | 1024 | MIT | Benchmarks publicados | Referencia historica, ecosistema maduro |
| distilgpt2 | 82 M | 1024 | Apache 2.0 | Benchmarks publicados | Modelo compacto, soporte completo en frameworks |

La comparativa de contexto y rendimiento para las alternativas se incluye como referencia general de categoria; los datos concretos de SharperSwarm no estan disponibles.

## Limitaciones y advertencias

- La model card lo califica explicitamente como prototipo experimental de investigacion no apto para produccion.
- La denominacion "AGI" y las afirmaciones sobre auto-conciencia no estan respaldadas por evaluaciones publicadas.
- Solo soporta ingles; no hay informacion sobre multilingueismo.
- Riesgo alto de alucinacion: el modelo es pequeno (~103 M) y no hay evaluacion factual; los datasets tipo TinyStories apuntan a texto sintetico y narrativa simple.
- La mencion a ejecucion de codigo en sandbox y a	auto-mejora introducen riesgos operativos que exigen aislamiento estricto.
- La arquitectura personalizada puede no ser compatible con frameworks estandar fuera de transformers; no hay garantia de soporte en vLLM, TGI o llama.cpp.
- La model card apunta a una nueva version (`reaperdoesntknow/CasualSwarms`) y la propia ficha de ejemplo carga `reaperdoesntknow/SAGI`, por lo que conviene verificar el identificador correcto antes de usar.
- La licencia Apache 2.0 permite uso comercial, pero sin garantias ni evaluacion de calidad; el descargo de responsabilidad habitual de Apache aplica plenamente.
- No hay informacion sobre sesgos conocidos ni sobre la procedencia y filtrado de los datos de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/SharperSwarm
- Perfil del autor / Convergent Intelligence: https://huggingface.co/reaperdoesntknow
- Nueva version declarada (CasualSwarms): https://huggingface.co/reaperdoesntknow/CasualSwarms
- Referencia en la model card a SAGI: https://huggingface.co/reaperdoesntknow/SAGI
- Datasets declarados:
  - https://huggingface.co/datasets/roneneldan/TinyStories
  - https://huggingface.co/datasets/openai/gsm8k
  - https://huggingface.co/datasets/MuskumPillerum/General-Knowledge
  - https://huggingface.co/datasets/agentica-org/DeepCoder-Preview-Dataset
  - https://huggingface.co/datasets/tangyuhang/KnowLogic
- Paper o blog tecnicos: no disponibles.
