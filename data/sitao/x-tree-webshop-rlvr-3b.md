# sitao/X-Tree-WebShop-RLVR-3B

## Resumen

X-Tree-WebShop-RLVR-3B es un agente WebShop de 3.397.103.616 parametros derivado de Qwen/Qwen2.5-3B-Instruct y publicado por el autor sitao (Sitao Cheng y colaboradores) como material asociado al articulo de ICLR 2027 *X-Tree: Tokenizing Reusable Experience for Efficient Agent Generalization*. Su proposito es resolver tareas de compra en el entorno WebShop mediante interacciones de hasta 15 acciones por episodio, apoyandose en una representacion en arbol de rutinas reutilizables extraidas de trayectorias previas.

La contribucion tecnica principal no reside en el modelo base sino en el metodo de entrenamiento: X-Tree mina sin llamadas a LLM las rutinas que se repiten entre trayectorias de agente y las tokeniza en un arbol de habilidades reutilizables, que despues guia el aprendizaje por refuerzo con verificacion (RLVR). Sobre una base Qwen2.5-3B-Instruct se aplica un calentamiento SFT con 500 trayectorias seguido de GRPO (150 pasos, 16 tareas x 8 rollouts por paso) con una bonificacion por nodo del arbol ejecutado.

El modelo es relevante ahora porque demuestra que un modelo de solo 3.4B parametros puede especializarse en control de agente con RL a coste reducido y sin anotaciones humanas adicionales, mediante recompensas verificables. Es un artefacto de investigacion reciente (creado el 21 de diciembre de 2026, 68 descargas), con licencia qwen-research, no pensado como modelo generalista de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2, derivado de Qwen/Qwen2.5-3B-Instruct) |
| Parametros totales | 3.397.103.616 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (pesos en safetensors de precision completa; tamano del repo 6.8 GB) |
| Idiomas soportados | ingles (en) |
| Licencia | qwen-research (etiqueta `other`, `license_name: qwen-research`) |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-3B-Instruct, un transformer decoder-only de 3,4B parametros con cabezas de atencion por consulta y atencion de ventana deslizante en el base original; no se documentan modificaciones arquitectonicas sobre el base en la model card. El pipeline de adaptacion consta de dos fases: un calentamiento SFT sobre 500 trayectorias del entorno WebShop y, a continuacion, RLVR con GRPO mediante la libreria verl-agent.

La fase de RL introduce el termino X-Tree: antes del entrenamiento se minan sin intervencion de LLM las rutinas recurrentes en trayectorias de agente y se organizan en un arbol de nodos (habilidades). Durante GRPO la recompensa combina la recompensa de resultado con una bonificacion por cada nodo del arbol ejecutado, ponderada por la tasa de exito corpus del nodo y por el numero de sus pasos que contribuyen al objetivo, normalizada sobre la longitud del episodio. El peso de la bonificacion se fija por grupo GRPO y decrece a medida que el grupo gana mas a menudo (lambda0 = 0,75, w_ref = 0,85). El entrenamiento usa 150 pasos, 16 tareas x 8 rollouts por paso, maximo de 15 acciones por episodio, tasa de aprendizaje 1e-6 y coeficiente de perdida KL de 0,01. El script `webshop/scripts/run_rlvr.sh` del repositorio reproduce todos los valores con `SCALE=3b`.

## Capacidades

- Generacion de texto en ingles orientada a control de agente en entornos interactivos.
- Ejecucion de episodios de compra en WebShop con hasta 15 acciones por episodio y decision secuencial.
- Seguimiento de instrucciones de objetivo: la exito se define porque la compra cumpla todos los requisitos del objetivo.
- Aprovechamiento de rutinas reutilizables codificadas en el arbol X-Tree durante la politica.
- Salida en formato conversacional (pipeline `text-generation`, plantilla de chat heredada de Qwen2.5-Instruct).
- Compatible con text-generation-inference y endpoints compatibles (`endpoints_compatible` en los tags).
- No se documentan en la informacion disponible capacidades de vision, audio, codigo ni matematicas; al ser un finetune especializado de Qwen2.5-3B-Instruct, las capacidades generales del base no estan garantizadas tras el RL.

## Casos de uso

- Investigacion en aprendizaje por refuerzo de agentes: reutilizar el checkpoint para reproducir o extender el articulo X-Tree en WebShop, comparando contra baselines GRPO sin bonificacion de arbol. Es adecuado porque la configuracion exacta de RLVR esta documentada (`SCALE=3b`, 150 pasos, lambda0 y w_ref).
- Entrenamiento de modelos de agente economicos: partir de un backbone de 3,4B para barrido de hiperparametros y ablaciones de bonificacion por nodo antes de escalar a modelos mayores, con coste de GPU reducido.
- Evaluacion de generalizacion a tareas de compra: usar el checkpoint para medir exito en los 512 episodios de test reservados con temperatura 0,4 y maximo 15 acciones.
- Agentes de compra asistida en entornos simulados: probar politicas de seleccion de producto y cumplimiento de restricciones (precio, atributos, categoria) antes de trasladar la logica a un entorno real.
- Extraccion y reutilizacion de experiencia: el arbol X-Tree minado sin llamadas a LLM puede servir como base de conocimiento de habilidades para otros agentes o para auditar que rutinas han aprendido los modelos.
- Linea base de investigacion en RLVR con recompensas verificables: punto de comparacion para metodos de bonificacion de proceso o de descubrimiento de habilidades en entornos con exito verificable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card describe el protocolo de evaluacion (512 episodios de test reservados, temperatura 0,4, maximo 15 acciones, exito si la compra cumple todos los requisitos del objetivo) y el comando `CKPT=sitao/X-Tree-WebShop-RLVR-3B SCALE=3b bash webshop/scripts/run_eval.sh`, pero no incluye cifras numericas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia por tamano del checkpoint (3,397.103.616 parametros, repo de 6.8 GB en safetensors), los requisitos orientativos son: aproximadamente 7 GB en bf16/fp16 para pesos, alrededor de 4 GB en cuantizacion de 8 bits y en torno a 2-2,5 GB en cuantizacion de 4 bits, mas el overhead de contexto y de la libreria de inferencia.
- GPU recomendadas: no disponibles en la informacion proporcionada. El articulo no detalla hardware de despliegue; por tamano, encaja en GPUs con 8 GB o mas en precision reducida o cuantizacion.
- Cabe en GPU de consumo: previsiblemente si, en GPUs con 8 GB o mas de VRAM si se cuantiza, y en GPUs de 16 GB o mas en bf16; no hay datos confirmados en la informacion disponible.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference y endpoints compatibles (segun tags); el entorno de entrenamiento y evaluacion usa verl-agent. No se declaran artefactos GGUF ni integracion con llama.cpp u Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especialidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| X-Tree-WebShop-RLVR-3B | 3.397.103.616 | no disponible | Agente WebShop con RLVR y arbol X-Tree | qwen-research | Hugging Face (68 descargas) |
| Qwen/Qwen2.5-3B-Instruct (modelo base) | 3.1B aprox. (no verificado en la informacion) | no disponible | Instruccion general, multilingue amplio | qwen-research | Hugging Face |
| Agentes WebShop con GRPO estandar | no disponible | no disponible | Agente WebShop | no disponible | no disponible |

La comparacion con otros agentes WebShop del mismo tamano no puede completarse con la informacion disponible, ya que el articulo no incluye tabla de resultados en la model card.

## Limitaciones y advertencias

- Especializacion estrecha: el modelo esta ajustado para el entorno WebShop; fuera de ese dominio sus capacidades de instruccion general pueden haberse degradado respecto al base.
- Licencia qwen-research: restringe usos no investigacion y no garantiza uso comercial sin condiciones adicionales; consultar `LICENSE` de Qwen2.5-3B-Instruct. No apto para produccion comercial por defecto.
- Idioma: solo ingles declarado como idioma soportado.
- Alucinacion: al ser un modelo de agente que emite acciones y texto en un entorno simulado, puede seleccionar productos o interpretar restricciones erroneamente; el maximo de 15 acciones limita la recuperacion de errores.
- Longitud de contexto: no disponible en la informacion proporcionada; no deben asumirse ventanas largas de dialogo multiturno.
- Estado experimental: creado en diciembre de 2026 con 68 descargas y 0 likes; no hay evidencias de validacion independiente ni de resultados de benchmark publicados.
- Configuracion de entrenamiento fijada al entorno verl-agent y a scripts del repositorio (se requiere definir VERL_ROOT, DATA_DIR y OUTPUT_DIR); la repro duccion fuera de esa infraestructura no esta documentada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sitao/X-Tree-WebShop-RLVR-3B
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Licencia del base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct/blob/main/LICENSE
- Articulo: https://arxiv.org/abs/2609.32993
- Pagina del paper en Hugging Face: https://huggingface.co/papers/2609.32993
- Codigo: https://github.com/sitaocheng/X-Tree
- Pagina del proyecto: https://sitaocheng.github.io/xtree/
- Dataset X-Tree: https://huggingface.co/datasets/sitao/X-Tree
