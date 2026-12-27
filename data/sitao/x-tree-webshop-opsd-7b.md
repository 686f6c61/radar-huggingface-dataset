# sitao/X-Tree-WebShop-OPSD-7B

## Resumen

X-Tree-WebShop-OPSD-7B es un modelo de lenguaje de 7.615.616.512 parametros, ajustado a partir de Qwen/Qwen2.5-7B-Instruct, especializado en actuacion como agente de compras web (WebShop). Lo publica el usuario sitao como artefacto de acompanamiento del articulo ICLR 2027 titulado *X-Tree: Tokenizing Reusable Experience for Efficient Agent Generalization*, que propone extraer rutinas recurrentes de trayectorias de agente en un arbol de habilidades reutilizables sin invocar llamadas a un LLM.

El modelo emplea un esquema de destilacion autogenerada en politica (OPSD, on-policy self-distillation): un profesor que lee el banco de habilidades X-Tree en su prompt guia la politica del estudiante, que solo ve la tarea, combinando recompensa por resultado con GRPO y un termino de destilacion por token condicionado. El resultado es un agente que planifica y ejecuta secuencias de hasta 15 acciones sobre entornos WebShop.

Su interes practico es doble: por un lado, es un punto de partida reproducible para investigacion en agentes basados en RL; por otro, la combinacion de GRPO, destilacion con banco de habilidades y un pipeline concreto (500 trayectorias de SFT, 150 pasos de GRPO) ofrece una receta abierta y de bajo coste en una ventana de contexto de 32.768 tokens, licencia Apache-2.0 y pesos en safetensors compatibles con transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen2.5-7B-Instruct), ajustado con SFT y RL (GRPO + OPSD) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la model card (heredada de la base Qwen2.5-7B-Instruct: 32.768 tokens; no confirmado en la ficha) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repo de 15,2 GB en transformers); no se menciona GGUF |
| Modelo base | Qwen/Qwen2.5-7B-Instruct |
| Dataset asociado | sitao/X-Tree |
| Repositorio y papers | github.com/sitaocheng/X-Tree, arxiv.org/abs/2609.32993 |
| Descargas y likes | 61 descargas, 0 likes |
| Fecha de creacion / ultima actualizacion | 2026-12-21 / 2026-12-27 |

## Arquitectura y entrenamiento

Arquitectura Qwen2.5-7B-Instruct (transformer decoder-only con atencion de tipo GQA y RoPE, segun la base). Sobre ella se aplica un ajuste especifico para tareas de agente WebShop: primero un calentamiento de SFT sobre 500 trayectorias y despues 150 pasos de GRPO con 16 tareas y 8 rollouts por paso (esto es, 128 rollouts por paso), un maximo de 15 acciones por episodio, learning rate 1e-6 y perdida KL de 0,01.

La contribucion principal es la destilacion autogenerada en politica con banco de habilidades X-Tree: un profesor, cuyo prompt incluye el árbol de habilidades minado de trayectorias existentes, distila por token en el estudiante; el termino de destilacion se condiciona con una puerta de sharpness beta = 5 y coeficiente c = 0,01, y se suma a la recompensa por resultado que optimiza GRPO. El estudiante ve solo la tarea, no el árbol. Segun la descripcion del autor, el minado de rutinas recurrentes se realiza sin llamadas a LLM. Los scripts de reproduccion estan en `webshop/scripts/run_opsd.sh` del repositorio de codigo y el articulo detalla la configuracion completa en la seccion 4 y apendices.

## Capacidades

- Generacion de texto y razonamiento paso a paso orientado a tareas de agente (decision de accion en cada turno de entorno).
- Interaccion con entornos tipo WebShop: recibir observaciones textuales, seleccionar acciones y emitir respuestas en conversaciones de multiples turnos.
- Planificacion multi-paso con un maximo de 15 acciones por episodio en la configuracion de entrenamiento y evaluacion.
- Cierre de episodios con verificacion de requisitos de compra en el entorno WebShop (la metrica `success` exige que la compra cumpla todos los requisitos del goal).
- Capacidad de generalizacion a tareas de compra no vistas: la evaluacion se realiza sobre 512 episodios de test retenidos.
- No hay evidencia en la informacion disponible de vision, audio, tool calling declarativo ni function calling estructurado.
- Modelo solo en ingles.

## Casos de uso

- Investigacion en aprendizaje por refuerzo para agentes: el modelo sirve como reproducibilidad de la receta GRPO + OPSD en tareas de compras, con scripts `run_opsd.sh` y `run_eval.sh` del repositorio X-Tree; util para iterar sobre el uso de bancos de habilidades.
- Benchmark de agentes en entornos de comercio electronico: evaluar la tasa de exito sobre los 512 episodios de test retenidos, con sampling a temperatura 0,4 y maximo de 15 acciones, para comparar tecnicas de SFT y RL.
- Automatizacion de asistentes de compra acotados: un asistente que recibe una descripcion de producto con atributos y debe navegar un catalogo, filtrar resultados y cerrar una compra que satisfaga requisitos verificables; el modelo esta entrenado especificamente para ese bucle accion-observacion.
- Prototipado de agentes web con bucle corto: casos donde la tarea se resuelve en menos de 15 acciones y el entorno devuelve observaciones textuales, como seleccion de variantes, filtrado por talla o color y confirmacion de carrito.
- Generacion de trayectorias de entrenamiento y datos sinteticos: usar el modelo como politica para recolectar rollouts y despues pedirle a los scripts de X-Tree que minen habilidades reutilizables, cerrando el bucle de destilacion.
- Estudio del efecto del termino de destilacion por token en la generalizacion hacia tareas fuera de distribucion: comparar OPSD-7B frente al base Qwen2.5-7B-Instruct con el mismo presupuesto de rollouts.
- Evaluacion comparativa de agentes de compras en entornos simulados antes de migrar a entornos web reales: el modelo es adecuado por su alto numero de interacciones cortas y la metrica de exito verificable, que permite medir regresiones de forma objetiva.

## Benchmarks y rendimiento

| Modelo | Conjunto de evaluacion | Configuracion | Metrica | Resultado |
|---|---|---|---|---|
| X-Tree-WebShop-OPSD-7B | 512 episodios de test retenidos de WebShop | Temperatura 0,4, max. 15 acciones | `success` (compra que cumple el objetivo) | No disponible (la model card describe el protocolo, no publica cifras) |

No se han publicado resultados numericos de benchmarks en la informacion disponible. La model card indica unicamente el procedimiento de evaluacion, la recomendacion de temperatura 0,4 y el limite de 15 acciones, pero no reporta tasas de exito ni comparaciones cuantitativas.

## Requisitos de hardware

- Pesos en safetensors (formato FP16/BF16): 7.615.616.512 parametros, lo que implica aproximadamente 15,2 GB solo de pesos, mas overhead de activaciones y cache KV.
- Inferencia en BF16/FP16: unos 16-18 GB de VRAM como minimo. Cabe en una RTX 4090 (24 GB) con margen para contextos moderados; con contexto de 32.768 tokens conviene vigilar el coste de cache KV.
- Inferencia en consumer GPU: cabe en RTX 4090, RTX 3090 (24 GB) y en A10G (24 GB). Una RTX 4080 (16 GB) puede funcionar solo con cuantizacion o con contexto reducido; una RTX 4060 Ti (16 GB) en el mismo limite.
- Datacenter: A100 (40/80 GB), H100 (80 GB), L40S (48 GB) son opciones sobradas para servir en BF16; en los casos de un solo modelo por GPU con alto throughput.
- El repositorio no publica cuantizaciones GGUF ni formatos de menor precision; la cuantizacion a 8 bits o 4 bits requeriria generarla a partir de los safetensors (por ejemplo con llama.cpp o AWQ/GPTQ) y no esta validada por el autor.
- Opciones de despliegue: la model card menciona `text-generation-inference` y `endpoints_compatible` entre sus tags, por lo que TGI y endpoints compatibles con la API OpenAI son los caminos soportados. vLLM y llama.cpp no estan declarados; vLLM es compatible con la arquitectura Qwen2.5-7B pero el uso con este checkpoint no esta documentado.
- Latencia y throughput: no disponible. No hay mediciones publicadas. Con 15 acciones por episodio como maximo, cada episodio requiere como minimo 15 llamadas al modelo, lo que hace que la latencia por episodio dependa directamente del throughput de generacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| X-Tree-WebShop-OPSD-7B | 7.615.616.512 | No disponible (base Qwen2.5-7B) | Apache-2.0 | Agente WebShop con GRPO y OPSD | Hugging Face, 61 descargas |
| Qwen2.5-7B-Instruct (base) | 7.615.616.512 | 32.768 tokens | Apache-2.0 | Instrucciones generales | Hugging Face, disponibilidad amplia |
| Agentes WebShop de 7B publicados | No disponible | No disponible | No disponible | Agente WebShop con RL | No disponible en la informacion recogida |

Los modelos mas comparables del mismo rango (LLaMA-3.1-8B-Instruct, Mistral-7B-Instruct, Gemma-2-9B) no aparecen en la informacion proporcionada con datos de rendimiento de WebShop; no se puede establecer comparacion cuantitativa. Frente a su base Qwen2.5-7B-Instruct, la diferencia funcional es un ajuste especializado en un entorno concreto (WebShop) y un esquema de aprendizaje por refuerzo mas destilacion, a costa de una generalizacion presumiblemente menor fuera de ese dominio.

## Limitaciones y advertencias

- Dominio muy restringido: el modelo esta ajustado para WebShop. No hay evidencia de rendimiento en tareas abiertas de codigo, matematicas, conversacion general o agentes sobre web real.
- Solo ingles: la model card declara `language: en`. No hay garantias de comportamiento en castellano ni en otras lenguas.
- Metrica de evaluacion limitada: el exito se define de forma estrecha (compra que cumple todos los requisitos del goal), y no se reportan cifras de acierto; no se puede estimar su calidad real sin ejecutar la evaluacion.
- Recompensa por resultado y cardinalidad de acciones: episodios con maximo de 15 acciones implican tareas fuera de ese presupuesto no cubiertas; tareas mas largas pueden fallar sin informar adecuadamente.
- Riesgo de alucinacion en observaciones del entorno: el modelo puede generar acciones o respuestas que no corresponden al estado del entorno; depende del entorno para verificar el resultado.
- Sesgos heredados del modelo base Qwen2.5-7B-Instruct, incluido el sesgo de distribucion de datos de entrenamiento del LLM base.
- Licencia Apache-2.0: permite uso comercial y modificaciones, pero las condiciones de atribucion deberian revisarse antes de redistribuir; el codigo del repositorio X-Tree puede tener condiciones distintas de la licencia del modelo.
- No hay cuantizaciones oficiales ni cartas de cuantizacion: cualquier despliegue en memoria reducida exige cuantizar y validar por cuenta propia.
- No se publica temperatura, top-p ni longitud de generacion recomendada fuera del protocolo de evaluacion (temperatura 0,4, max. 15 acciones), ni la ventana de contexto efectiva del checkpoint; asumir la del base sin confirmacion es una precaucion recomendable.
- Advertencia de versionado: el modelo se crea y actualiza muy cerca de la fecha de publicacion del articulo (ICLR 2027), por lo que resultados comparativos o del articulo pueden no coincidir con el checkpoint actual.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sitao/X-Tree-WebShop-OPSD-7B
- Articulo: https://arxiv.org/abs/2609.32993
- Pagina del articulo en Hugging Face: https://huggingface.co/papers/2609.32993
- Codigo: https://github.com/sitaocheng/X-Tree
- Pagina del proyecto: https://sitaocheng.github.io/xtree/
- Dataset X-Tree: https://huggingface.co/datasets/sitao/X-Tree
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
