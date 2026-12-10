# reaperdoesntknow/Discovery

## Resumen

DiscoverLM-70M-Base es un modelo de lenguaje causal de 70 millones de parametros desarrollado por el usuario independiente reaperdoesntknow (bajo la etiqueta ConvergentIntel) y publicado en Hugging Face. Su propuesta central es sustituir la atencion por producto escalar estandar por una atencion basada en distancia: cada cabeza opera en un espacio metrico aprendido de tipo Mahalanobis diagonal, y la desigualdad triangular se impone mediante un regularizador sobre tripletas aleatorias muestreadas durante el entrenamiento. El modelo se presenta como una prueba de concepto de la arquitectura Mixture-of-Attentions (MoA).

Arquitectonicamente es un transformer causal de 4 bloques con cuatro rutas de atencion en paralelo (convolucion local, atencion metrica global con 64 cabezas, mezcla de canales con gating y atencion metrica multi-query), enrutadas por token con seleccion top-2. Incorpora tambien una codificacion posicional propia (BlackHoleRoPE) y un feedforward de tres ramas (HyperFFN). El presupuesto de parametros esta dominado por el embedding (24,6 M, 35,5 %) y los bloques MoA (28,9 M, 41,8 %).

Es relevante ahora como experimento abierto sobre geometria en atencion: plantea si forzar propiedades metricas en el espacio de atencion mejora la estructura interna del modelo, y lo hace con un tamano lo bastante pequeno (0,3 GB de repo) como para reproducirse en hardware de consumo. No obstante, se trata de un modelo base de investigacion, sin benchmarks publicados y sin ajuste de instrucciones verificado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con Mixture-of-Attentions (MoA): 4 bloques, 4 rutas de atencion enrutadas top-2, atencion metrica Mahalanobis diagonal, BlackHoleRoPE, HyperFFN de 3 ramas |
| Parametros totales | 70.569.408 (segun safetensors); la model card desglosa 69,1 M |
| Parametros activos | No es MoE denso clasico; el enrutado top-2 es a nivel de ruta de atencion y de rama FFN, no de expertos con parametros separados |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (solo pesos safetensors en el repo) |
| Idiomas soportados | Ingles (en) |
| Licencia | cc (Creative Commons, variante no especificada en la informacion disponible) |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo sigue un diseno de transformer causal con cuatro bloques MoA. Cada bloque combina cuatro rutas paralelas: una convolucion depthwise local, atencion metrica global con 64 cabezas (espacio de cabeza de 8 dimensiones, escalado diagonal aprendido, origen de bola aprendible y radio adaptativo para poda dispersa), mezcla de canales con gating y atencion metrica multi-query con 64 consultas. Un router aprendido selecciona las dos rutas principales por posicion de token y unas puertas de caracteristicas escalan la salida de cada ruta antes de la mezcla. La atencion metrica sustituye el producto escalar Q·Kᵀ por una distancia Mahalanobis negativa al cuadrado, con enmascaramiento de pares fuera de la bola antes del softmax y un regularizador de desigualdad triangular sobre tripletas aleatorias.

La codificacion posicional BlackHoleRoPE anade perturbaciones de fase aprendidas desde una base de Fourier compacta, manteniendo las rotaciones Q/K unitarias y aplicando un gating de energia acotado a [0,5, 2,0] sobre las amplitudes de V. El HyperFFN tiene tres ramas (SwiGLU, convolucion causal depthwise separable y cuello de botella low-rank con gating) enrutadas por token con seleccion top-2. La cabeza LM ejecuta su propia mezcla MoA (32 cabezas, head_dim=16) antes de proyectar a logits mediante una transformacion SwiGLU, con pesos atados al embedding de entrada (vocabulario de 48.000 tokens con tokenizer propio).

Los datos de entrenamiento declarados son tres datasets publicos: nohurry/Opus-4.6-Reasoning-3000x-filtered (razonamiento multi-paso), openbmb/UltraData-Math (matematicas) y yahma/alpaca-cleaned (seguimiento de instrucciones general). No se especifica el numero de tokens, la composicion exacta ni si hubo RLHF o DPO; las etiquetas incluyen trl y sft, lo que sugiere un ajuste supervisado con TRL. No se detalla la innovacion de decodificacion especulativa ni tecnicas de atencion lineal mas alla de la poda por bola.

## Capacidades

- Generacion de texto causal en ingles con vocabulario propio de 48.000 tokens.
- Razonamiento multi-paso, segun el dataset de entrenamiento orientado a cadenas de razonamiento.
- Resolucion de problemas matematicos, por el corpus UltraData-Math.
- Seguimiento de instrucciones generales, por alpaca-cleaned.
- Soporte de formato de chat con tokens especiales para system, user, assistant, think, reasoning, bos, eos y pad.
- Etiquetas think para razonamiento interno, segun la model card.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso autonomo: no disponible como capacidad verificada.
- Capacidades multilingues: solo ingles declarado.
- Vision, audio u otras modalidades: no disponible.

## Casos de uso

- Investigacion sobre geometria en atencion: el modelo sirve como banco de pruebas para estudiar si la atencion metrica con desigualdad triangular regularizada produce representaciones mas estructuradas que la atencion por producto escalar, comparando mapas de atencion y distancias internas.
- Prototipado de arquitecturas MoA: con 70 M de parametros y 0,3 GB de repo, permite iterar sobre el enrutado top-2 de rutas y el HyperFFN en una sola GPU de consumo antes de escalar el diseno.
- Experimentos de codificacion posicional: BlackHoleRoPE, con fases aprendidas y gating de energia en V, se puede evaluar frente a RoPE estandar en tareas de modelado de lenguaje de corto alcance.
- Generacion de texto de dominio acotado en ingles: el modelo puede completar prompts tecnicos o de razonamiento sencillo, aunque con calidad limitada por su tamano y su condicion de base.
- Educacion e investigacion docente: reproduce en clase el flujo completo de entrenamiento SFT con TRL sobre datasets publicos y permite inspeccionar el desglose de parametros por componente.
- Pruebas de formato conversacional: los tokens especiales de chat permiten validar pipelines de prompt estructurado y de etiquetas think en entornos de investigacion, sin coste de inferencia relevante.
- Base para fine-tuning ligero: al ser un modelo base de 70 M, es un punto de partida asequible para ajustes LoRA en tareas de ingles con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en fp32, unos 0,28 GB de pesos (70,6 M de parametros); en bf16/fp16, unos 0,14 GB. El coste real en memoria lo dominan las activaciones y la cache KV, cuyo tamano depende de la longitud de contexto, no disponible.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; RTX 3060, RTX 4060, RTX 4090, A100 y H100 lo ejecutan sin problema.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU dedicada moderna e incluso en iGPU con memoria compartida suficiente.
- Opciones de despliegue: transformers con el codigo custom del repositorio (requiere el modulo MoA y el tokenizer propio); no hay confirmacion de soporte en vLLM, llama.cpp, Ollama ni TGI, y la ausencia de pesos GGUF lo hace improbable sin conversion previa.
- Latencia y throughput estimados: no disponibles; el enrutado top-2 y las cuatro rutas por bloque anaden coste computacional respecto a un transformer denso del mismo tamano, pero a esta escala la latencia sera de milisegundos en GPU moderna.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DiscoverLM-70M-Base | 70,6 M | No disponible | MoA con atencion metrica | cc | Hugging Face, codigo custom |
| GPT-2 small | 124 M | 1.024 tokens | Transformer denso | MIT | Hugging Face, amplio ecosistema |
| Pythia-70M | 70 M | 2.048 tokens | Transformer denso | Apache 2.0 | Hugging Face, EleutherAI |
| SmolLM-135M | 135 M | 2.048 tokens | Transformer denso | Apache 2.0 | Hugging Face, HuggingFaceTB |

La comparacion es estructural: DiscoverLM-70M-Base compite en la misma franja de tamano que Pythia-70M, pero carece de contexto declarado, de benchmarks y de soporte en herramientas de inferencia estandar. Su interes es arquitectonico, no de rendimiento.

## Limitaciones y advertencias

- Modelo base de investigacion: no hay evidencia de ajuste de instrucciones robusto ni de evaluacion de calidad; las respuestas pueden ser incoherentes o truncadas.
- Riesgo alto de alucinacion: con 70 M de parametros y entrenamiento sobre corpus pequenos y filtrados, la fidelidad factual es muy limitada.
- Solo ingles: no se declara soporte de castellano ni de otros idiomas.
- Longitud de contexto no documentada: no se puede garantizar el comportamiento en conversaciones largas ni en documentos extensos.
- Licencia "cc" sin variante especificada: antes de uso comercial hay que verificar los terminos exactos en el repositorio; la informacion disponible no aclara si se permite uso comercial.
- Dependencia de codigo custom: la carga requiere el modulo MoA (MoAMetricLM, MoAMetricConfig) con auto_map o importacion manual; no funciona con AutoModelForCausalLM estandar sin ese codigo.
- Sin pesos GGUF ni cuantizaciones publicadas: el despliegue en llama.cpp u Ollama exigiria conversion y validacion propias.
- Sin benchmarks ni evaluacion independiente: las afirmaciones de la model card sobre la geometria metrica no estan contrastadas con resultados medibles.
- Fecha de creacion y actualizacion inusuales (2026) y cero likes con 1.455 descargas: senales de un proyecto muy reciente y poco validado por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/Discovery
- Dataset de razonamiento: https://huggingface.co/datasets/nohurry/Opus-4.6-Reasoning-3000x-filtered
- Dataset de matematicas: https://huggingface.co/datasets/openbmb/UltraData-Math
- Dataset de instrucciones: https://huggingface.co/datasets/yahma/alpaca-cleaned
- Paper, blog, repositorio o demo adicionales: no disponibles en la informacion proporcionada.
