# The-Metal-Gear-Is-Solid/MLLLM-70M-A7M

## Resumen

MLLLM-70M-A7M es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) desarrollado por el usuario The-Metal-Gear-Is-Solid y publicado en Hugging Face bajo licencia MIT. Se trata de un modelo pequeno, entrenado desde cero (from-scratch) en PyTorch, con 70.308.096 parametros totales y 7.000.320 parametros activos por token, lo que lo convierte en un MoE de ratio de activacion aproximadamente 10:1. Su contexto es de 1.024 tokens y emplea un vocabulario BPE de 8.192 tokens.

El modelo esta orientado a dos tareas muy concretas: generacion de historias infantiles sencillas (entrenado con TinyStories) y generacion de codigo y pequenos juegos HTML5 (entrenado con the-stack-smol en Python, JavaScript, HTML, CSS y PHP). No es un modelo de proposito general ni compite con modelos frontera: su autor lo describe explicitamente como un proyecto hecho por diversion, condicionado por el hardware disponible (una GTX 1050 Ti).

Su relevancia es principalmente educativa y experimental: sirve como ejemplo minimo y reproducible de una arquitectura MoE con enrutamiento Top-1, perdida auxiliar de balanceo de carga y router z-loss, todo implementado desde cero y con un tamano que permite ejecutarlo en GPU de gama baja.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con MoE en las capas FFN (8 capas, hidden size 256) |
| Parametros totales | 70.308.096 |
| Parametros activos | 7.000.320 por token |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan variantes GGUF ni cuantizadas) |
| Idiomas soportados | Ingles y codigo (Python, JavaScript, HTML, CSS, PHP) |
| Licencia | MIT |
| Formato de pesos | safetensors (repo de 0,3 GB) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 8 capas con `d_model = 256`, 4 cabezas de atencion (`head_dim = 64`), embeddings posicionales rotatorios (RoPE, `theta = 10000`) y normalizacion Pre-norm con RMSNorm. La innovacion principal esta en la capa FFN: en lugar de una MLP densa, cada capa contiene 24 expertos SwiGLU (`expert_hidden = 448`) con enrutamiento Top-1 escalado por la probabilidad del router. Para evitar el colapso de expertos, el entrenamiento incorpora una perdida auxiliar de balanceo de carga tipo Switch (`weight = 0.025`) y router z-loss (`weight = 1e-3`); segun la model card, se mantienen los 24 expertos activos con una cuota maxima por experto de entre el 4,4 % y el 5,4 %, frente al 4,17 % ideal uniforme. El vocabulario es un BPE ByteLevel personalizado de 8.192 tokens con embeddings de entrada y salida atados (tied).

Los datos de entrenamiento son TinyStories (historias infantiles sinteticas), the-stack-smol en cinco lenguajes (Python, JavaScript, HTML, CSS y PHP) y "15 juegos aleatorios de eleccion". No se documenta el numero total de tokens de entrenamiento, la composicion exacta del dataset ni si hubo fases de RLHF o DPO. El modelo se entrena desde cero, sin inicializacion desde otro checkpoint.

## Capacidades

- Generacion de texto en ingles, limitada a historias cortas de estilo TinyStories.
- Generacion de codigo en Python, JavaScript, HTML, CSS y PHP, con enfasis en fragmentos pequenos y juegos HTML5 Canvas autocontenidos.
- Soporte de etiquetas de prompt estructuradas: etiquetas de usuario y asistente, ademas de etiquetas de lenguaje (`<|lang:html|>`, `<|lang:css|>`, `<|lang:python|>`, `<|lang:javascript|>`, `<|lang:php|>`).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta modo de razonamiento (thinking), vision, audio ni otras modalidades.
- Capacidad multilingue muy limitada: solo ingles y codigo.

## Casos de uso

- Generacion de historias infantiles de relleno: el modelo produce cuentos cortos coherentes de pocos parrafos a partir de un prefijo narrativo, util para prototipos de aplicaciones educativas o demos de generacion de texto.
- Generacion de mini-juegos HTML5 de un solo archivo: con una etiqueta de lenguaje `html` y temperatura 0,3, el modelo emite un juego Canvas jugable (por ejemplo, Dodge) que funciona tras eliminar las lineas de cabecera del prompt.
- Experimentacion educativa con arquitecturas MoE: el codigo y los pesos permiten estudiar enrutamiento Top-1, balanceo de carga y z-loss en un modelo de 70M que cabe en una GPU consumer.
- Pruebas de pipeline de inferencia en PyTorch puro: sirve como banco de pruebas para validar scripts de generacion, tokenizacion BPE personalizada y carga de safetensors sin depender de llama.cpp.
- Generacion de fragmentos de codigo boilerplate en HTML, CSS o JavaScript para prototipos rapidos, siempre con revision manual posterior.
- Investigacion sobre modelos entrenados desde cero con presupuesto minimo: referencia reproducible para comparar curvas de entrenamiento y comportamiento de MoE a escala reducida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,3 GB en precision completa (el repo ocupa 0,3 GB en safetensors), por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; el autor indica que desarrollo el proyecto con una GTX 1050 Ti.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna, incluida gama de entrada.
- Opciones de despliegue: el autor indica que no se puede ejecutar con llama.cpp; el flujo previsto es ejecutar `generate.py` dentro del directorio del modelo con PyTorch, `tokenizers` y `safetensors` instalados. No se documentan integraciones con vLLM, TGI ni Ollama.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MLLLM-70M-A7M | 70.308.096 | 7.000.320 | 1.024 | MIT | Hugging Face (safetensors) |
| Modelos TinyStories tipicos (por ejemplo, GPT-Neo 125M afinado) | ~125M | denso | 2.048 | variable | Hugging Face |
| SmolLM-135M | ~135M | denso | 2.048 | Apache 2.0 | Hugging Face |

La comparativa detallada con alternativas concretas no esta disponible en la informacion proporcionada; los modelos de la tabla se incluyen como referencia de categoria por tamano, no como datos verificados en la model card.

## Limitaciones y advertencias

- Modelo de juguete: el propio autor lo describe como un proyecto hecho por diversion y sin intencion de competir con otros modelos.
- Riesgo alto de repeticion: sin `rep_penalty` de 1,15 el modelo tiende a repetir lineas indefinidamente.
- Alucinacion y errores logicos: en codigo puede sobrescribir variables dos veces o empalmar dos juegos a mitad de funcion; suelen requerirse entre 1 y 3 correcciones manuales para que el resultado funcione.
- Sesgo hacia un juego concreto: a temperatura 0,3, los prompts de juego sin semilla tienden a producir "Dodge" en lugar del juego solicitado; es necesario sembrar el titulo y las primeras variables.
- Contexto muy corto: 1.024 tokens, insuficiente para conversaciones largas o documentos extensos.
- Idioma: solo ingles y codigo; no hay soporte documentado de castellano.
- Etiquetas en la salida: `generate.py` imprime el prompt completo junto con la completion, por lo que hay que eliminar las lineas de cabecera antes de guardar el HTML generado.
- Licencia MIT: permite uso comercial, pero el modelo no esta pensado ni validado para produccion.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad mas alla de los ejemplos de la model card.
- Sin soporte en llama.cpp: el despliegue queda restringido a PyTorch y al script proporcionado.

## Enlaces

- Hugging Face: https://huggingface.co/The-Metal-Gear-Is-Solid/MLLLM-70M-A7M
