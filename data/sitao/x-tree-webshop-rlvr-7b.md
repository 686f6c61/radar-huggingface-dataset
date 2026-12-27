# sitao/X-Tree-WebShop-RLVR-7B

## Resumen

X-Tree-WebShop-RLVR-7B es un modelo de lenguaje ajustado para actuar como agente en el entorno WebShop (compra online simulada), desarrollado por Sitao Cheng y colaboradores a partir de Qwen/Qwen2.5-7B-Instruct. Se trata del modelo presentado en el articulo ICLR 2027 titulado "X-Tree: Tokenizing Reusable Experience for Efficient Agent Generalization", cuya idea central es minar las rutinas que se repiten en trayectorias de agente y organizarlas en un arbol de habilidades reutilizables ("X-Tree") sin necesidad de llamar a un LLM durante la construccion del arbol. Ese arbol se emplea despues para guiar el entrenamiento por refuerzo.

El modelo combina un ajuste supervisado (SFT) sobre 500 trayectorias con un entrenamiento RLVR (reinforcement learning con recompensa verificable) mediante GRPO, al que se le anade un bonus por nodo del X-Tree ejecutado en cada episodio. Su relevancia actual reside en que propone una via alternativa para mejorar la generalizacion de agentes: en lugar de escalar solo con rollouts, reutiliza experiencia estructurada como señal de recompensa. El modelo tiene 7.615.616.512 parametros, se distribuye en safetensors con licencia Apache 2.0 y esta orientado exclusivamente al idioma ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen2, decodificador causal), ajustado sobre Qwen/Qwen2.5-7B-Instruct |
| Parametros totales | 7.615.616.512 (7,6 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-7B-Instruct, un transformer causal de tipo Qwen2 con 7,6 mil millones de parametros. Sobre esa base se aplica un arranque en frio por SFT con 500 trayectorias del entorno WebShop. A continuacion se entrena con RLVR mediante GRPO: la recompensa combina el exito final del episodio (que la compra cumpla todos los requisitos del objetivo) con un bonus por cada nodo de X-Tree ejecutado durante el episodio.

El bonus del nodo depende de la tasa de exito del nodo en el corpus y del numero de sus pasos que contribuyen al objetivo, normalizado por la longitud del episodio. El peso del bonus se fija por grupo de GRPO y decrece a medida que el grupo gana con mas frecuencia (lambda0 = 0.75, w_ref = 0.85). El entrenamiento realiza 150 pasos de GRPO, con 16 tareas x 8 rollouts por paso, un maximo de 15 acciones por episodio, tasa de aprendizaje 1e-6, perdida KL de 0.01 y el framework verl-agent. La receta completa esta en `webshop/scripts/run_rlvr.sh` del repositorio de codigo (SCALE=7b).

## Capacidades

- Generacion de texto conversacional con etiquetas de chat, heredadas de Qwen2.5-7B-Instruct (pipeline text-generation, conversational).
- Razonamiento de agente multi-paso: ejecucion de hasta 15 acciones por episodio en el entorno WebShop.
- Planificacion y toma de decisiones secuenciales guiadas por una politica entrenada con refuerzo (GRPO) y un bonus basado en rutinas reutilizables.
- Ejecucion de skills o rutinas estructuradas en forma de nodos de X-Tree dentro de las trayectorias.
- Capacidad de evaluacion especifica sobre el benchmark WebShop (512 episodios de test retenidos).
- Soporte de tool calling / function calling: no disponible de forma explicita en la informacion proporcionada; su uso como agente se orienta al entorno WebShop.
- Capacidad multilingue: no disponible (solo ingles declarado).
- Modos especiales (thinking, vision, audio): no disponibles.

## Casos de uso

- Investigacion en aprendizaje por refuerzo para agentes: el modelo sirve como punto de partida para reproducir el setup de X-Tree y comparar el efecto del bonus por nodo sobre GRPO puro.
- Evaluacion de agentes en WebShop: permite ejecutar `webshop/scripts/run_eval.sh` sobre los 512 episodios de test y medir la tasa de exito con la metrica exacta del autor.
- Estudio de generalizacion por reutilizacion de experiencia: se puede analizar como la ejecucion de nodos del X-Tree correlaciona con el exito de la compra, aislando el efecto del bonus.
- Desarrollo de politicas de compra automatizada en entornos simulados: el modelo actua como agente que interpreta el objetivo y emite acciones dentro de un entorno de comercio electronico sintetico, sin exponer datos reales.
- Linea base para investigacion de agentes sobre Qwen2.5: al derivar de Qwen2.5-7B-Instruct, permite comparar directamente el ajuste RLVR con el modelo base Instruct.
- Reentrenamiento con nuevas tasas de exito de nodo: el script de entrenamiento permite recalibrar lambda0 y w_ref para estudiar como variaciones del bonus afectan a la politica final.
- Prototipado de agentes con razonamiento de horizonte corto (<=15 acciones): util para validar pipelines de decision secuencial en dominios con pasos acotados.

## Benchmarks y rendimiento

No se han publicado resultados numericos de benchmarks en la informacion disponible. La model card menciona una evaluacion sobre 512 episodios de test retenidos (muestreo a temperatura 0.4, maximo 15 acciones), pero no incluye cifras de tasa de exito ni comparaciones publicadas en los metadatos disponibles.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. A modo orientativo, por el tamano de 7,6 B y el repo de 15,2 GB, cabria esperar requisitos en el orden de 15-16 GB en BF16 y menos en cuantizaciones de 8 o 4 bits, pero estos valores no estan declarados por el autor.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Compatibilidad con GPU consumer: no disponible (no declarado).
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag mentions text-generation-inference) y endpoints compatibles (tag endpoints_compatible). El script de evaluacion usa verl-agent y requiere definir VERL_ROOT, DATA_DIR y OUTPUT_DIR.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio / tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| X-Tree-WebShop-RLVR-7B | 7,6 B | no disponible | Agente WebShop, RLVR con GRPO | apache-2.0 | Hugging Face (sitao) |
| Qwen/Qwen2.5-7B-Instruct | 7,6 B | no disponible en la informacion | Modelo base Instruct generalista | no disponible en la informacion | Hugging Face |
| Otros agentes WebShop de tamano similar | no disponible | no disponible | Agentes de compra simulada | no disponible | no disponible |

El modelo base Qwen2.5-7B-Instruct es la referencia directa mas comparable: comparte parametros y arquitectura, mientras que X-Tree-WebShop-RLVR-7B anade SFT sobre 500 trayectorias y 150 pasos de GRPO con bonus por nodo. No se dispone de otros modelos comparables en los datos proporcionados.

## Limitaciones y advertencias

- Sesgos: al derivar de Qwen2.5-7B-Instruct, hereda los sesgos del modelo base, que no estan documentados en la informacion disponible.
- Riesgo de alucinacion: no cuantificado en la informacion; se trata de un agente que opera en entornos simulados, por lo que no debe desplegarse en sistemas reales de compra sin validacion adicional.
- Limitaciones de contexto y idioma: solo se declara ingles; la longitud de contexto no esta disponible en los metadatos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base Qwen2.5-7B-Instruct, no incluida en esta ficha.
- Caveat de produccion: el modelo ha sido entrenado y evaluado exclusivamente en WebShop, con horizonte maximo de 15 acciones; no hay evidencia de transferencia a otros dominios.
- Entrenamiento con 500 trayectorias de SFT y 150 pasos de GRPO: el volumen de datos y pasos es modesto, lo que puede limitar la robustez fuera del benchmark.
- Advertencia sobre etiquetas: la model card no detalla el formato de prompt para WebShop; es necesario consultar el codigo (`webshop/scripts/`) para reproducir el formato de entrada.

## Enlaces

- Hugging Face: https://huggingface.co/sitao/X-Tree-WebShop-RLVR-7B
- Paper (arXiv): https://arxiv.org/abs/2609.32993
- Hugging Face paper page: https://huggingface.co/papers/2609.32993
- Repositorio de codigo (GitHub): https://github.com/sitaocheng/X-Tree
- Project page: https://sitaocheng.github.io/xtree/
- Dataset X-Tree: https://huggingface.co/datasets/sitao/X-Tree
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
