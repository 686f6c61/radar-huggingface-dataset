# sitao/X-Tree-WebShop-OPSD-1.5B

## Resumen

X-Tree-WebShop-OPSD-1.5B es un agente especializado en WebShop (navegacion y compra de productos en entornos web simulados) desarrollado por sitao y presentado en el articulo ICLR 2027 *X-Tree: Tokenizing Reusable Experience for Efficient Agent Generalization*. Se construye sobre Qwen/Qwen2.5-1.5B-Instruct (1.777 millones de parametros, transformer decoder-only) y se entrena mediante SFT sobre 500 trayectorias seguido de destilacion auto-supervisada on-policy (OPSD) combinada con GRPO, usando como profesor a la propia politica que consulta un banco de habilidades X-Tree en su prompt.

La contribucion principal es X-Tree, un metodo que mina rutinas recurrentes de las trayectorias del agente en un arbol de habilidades reutilizables sin llamadas a un LLM, y que guia el entrenamiento del agente. El modelo resultante es un checkpoint de 1.5B parametros, licencia Apache 2.0, orientado exclusivamente a ingles y a tareas de agente en WebShop, lo que lo hace relevante como caso de estudio de generalizacion eficiente de agentes con modelos pequenos y de bajo coste de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), fine-tuning de Qwen2.5-1.5B-Instruct |
| Parametros totales | 1.777.088.000 (~1.78B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones a GGUF/AWQ no publicadas) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (tamano del repo: 3.6 GB) |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de Qwen/Qwen2.5-1.5B-Instruct, un transformer decoder-only de ~1.78B parametros. El entrenamiento se estructura en dos fases: (1) un calentamiento SFT sobre 500 trayectorias de WebShop; y (2) destilacion auto-supervisada on-policy (OPSD) con el banco de habilidades X-Tree. En la fase OPSD se optimiza GRPO junto con un termino de destilacion `0.01 * mean_t g_t (log pi_teacher - log pi_student)`, donde `g_t = sigmoid(5 * delta_t)` y `delta_t` es el mismo log-ratio mantenido fijo. El profesor es la politica actual sin gradiente, que lee el banco de habilidades X-Tree en su prompt (configuracion AgentOPSD 0c478b2); el estudiante solo ve la tarea.

La fase OPSD se ejecuta durante 150 pasos de GRPO, con 16 tareas x 8 rollouts por paso, un maximo de 15 acciones por episodio, learning rate 1e-6 y perdida KL de 0.01, sobre el arnes verl-agent WebShop. La innovacion tecnica clave es X-Tree, que extrae rutinas recurrentes de las trayectorias del agente y las organiza en un arbol de habilidades reutilizables sin invocar a un LLM, y que se usa como guia de entrenamiento. El recipe completo esta en `webshop/scripts/run_opsd.sh` del repositorio de codigo (`SCALE=1.5b`).

## Capacidades

- Generacion de texto en ingles y razonamiento de agente en entornos WebShop.
- Ejecucion de acciones de compra/navegacion en el entorno WebShop con un maximo de 15 acciones por episodio.
- Razonamiento multi-paso orientado a tareas de agente (seleccion de producto, comparacion de atributos, finalizacion de compra).
- No se documenta soporte de tool calling / function calling generico.
- No se documenta soporte de agentes fuera del entorno WebShop.
- Capacidades multilingues limitadas a ingles (`language: en`).
- No se documenta modo thinking, vision ni audio.

## Casos de uso

- Agente de compra en entorno WebShop: el modelo esta entrenado especificamente para ejecutar hasta 15 acciones por episodio en el arnes WebShop, por lo que se usa para evaluar y desplegar agentes de compra simulada.
- Investigacion en generalizacion de agentes: sirve como checkpoint de referencia para reproducir los resultados de X-Tree con `SCALE=1.5b` y comparar recetas OPSD frente a GRPO puro.
- Destilacion de politicas de agente: el modelo puede actuar como estudiante en pipelines OPSD donde un profesor con acceso al banco de habilidades X-Tree guia el entrenamiento.
- Evaluacion de agentes con presupuesto de acciones: al estar entrenado con un limite de 15 acciones por episodio, es adecuado para escenarios donde la latencia o el coste de interaccion estan acotados.
- Baseline de bajo coste en benchmarks de agentes web: con ~1.78B parametros y licencia Apache 2.0, se puede desplegar en hardware modesto para comparar frente a agentes de mayor tamano.
- Prototipado de entornos WebShop personalizados: el codigo de evaluacion (`webshop/scripts/run_eval.sh`) permite integrar el modelo en harness propios de WebShop para pruebas de investigacion.

## Benchmarks y rendimiento

No se han publicado resultados numericos de benchmarks en la informacion disponible. La model card describe la metodologia de evaluacion (sampling a temperatura 0.4, maximo 15 acciones, exito = puntuacion completa de la tarea, media de 3 ejecuciones de 512 episodios de test) y el comando para reproducirla, pero no incluye la tabla de resultados.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: ~3.6 GB de pesos mas overhead de activaciones y KV cache; en la practica, ~4-6 GB en funcion de la longitud de contexto.
- VRAM estimada en cuantizacion 8-bit: ~2 GB; en 4-bit: ~1-1.5 GB (cuantizaciones no publicadas oficialmente, requieren conversion).
- GPU recomendadas: cualquier GPU consumer con >=8 GB (RTX 3060, RTX 4060, RTX 4070, RTX 4090) para inferencia; A100/H100 no son necesarias para servir el modelo, aunque el entrenamiento GRPO/OPSD con 16 tareas x 8 rollouts y 15 acciones por episodio si requiere GPU de datacenter.
- Cabe en GPU consumer: si, en tarjetas con >=8 GB en fp16 y en tarjetas con >=4 GB en cuantizacion 4-bit.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag `text-generation-inference`), endpoints compatibles (`endpoints_compatible`); vLLM, llama.cpp y Ollama no estan documentados oficialmente para este checkpoint.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| X-Tree-WebShop-OPSD-1.5B | ~1.78B | no disponible | Agente WebShop (en) | Apache 2.0 | Hugging Face |
| Qwen/Qwen2.5-1.5B-Instruct (base) | ~1.78B | no disponible en la informacion | Proposito general (multilingue) | Apache 2.0 | Hugging Face |
| Otros agentes WebShop de ~1.5B | no disponible | no disponible | WebShop | no disponible | no disponible |

El modelo se diferencia de su base Qwen2.5-1.5B-Instruct por el entrenamiento especifico de agente (SFT + OPSD con X-Tree) y por estar restringido a ingles y a WebShop. No se dispone de datos de benchmarks para comparar rendimiento numerico frente a alternativas.

## Limitaciones y advertencias

- Entrenado exclusivamente para WebShop y en ingles; el rendimiento fuera de ese entorno o en otros idiomas no esta garantizado.
- La evaluacion se realiza con un maximo de 15 acciones por episodio; tareas que requieran mas pasos quedan fuera del regimen de entrenamiento.
- No se publican resultados de benchmarks en la informacion disponible, por lo que no se puede verificar el rendimiento frente a alternativas.
- Riesgo de alucinacion en acciones de agente no documentado; al ser un modelo de 1.5B, la fidelidad en entornos fuera de distribucion puede degradarse.
- La licencia Apache 2.0 permite uso comercial, pero el modelo esta disenado para investigacion en agentes WebShop y no se documentan garantias de produccion.
- El checkpoint depende de un arnes especifico (verl-agent WebShop) y de variables de entorno (`VERL_ROOT`, `DATA_DIR`, `OUTPUT_DIR`) para su evaluacion; no se documenta compatibilidad con otros harness.
- No se documentan cuantizaciones oficiales; el uso en GPU consumer requiere conversion manual a GGUF/AWQ/GPTQ.

## Enlaces

- Hugging Face: https://huggingface.co/sitao/X-Tree-WebShop-OPSD-1.5B
- Paper (arXiv): https://arxiv.org/abs/2609.32993
- Hugging Face paper page: https://huggingface.co/papers/2609.32993
- Codigo: https://github.com/sitaocheng/X-Tree
- Project page: https://sitaocheng.github.io/xtree/
- Dataset X-Tree: https://huggingface.co/datasets/sitao/X-Tree
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
