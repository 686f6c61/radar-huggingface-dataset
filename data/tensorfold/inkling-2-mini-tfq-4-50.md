# TensorFold/Inkling-2-Mini-TFQ-4.50

## Resumen

Inkling-2-Mini-TFQ-4.50 es un checkpoint cuantizado del modelo thinkingmachines/Inkling-2-Mini, publicado por TensorFold bajo la licencia Apache 2.0. El modelo base es un Mixture-of-Experts (MoE) con núcleo en bucle ("looped transformer") de 26.400 millones de parámetros declarados, que ejecuta 24 capas físicas realizando 48 visitas lógicas al transformer (las capas L06..L17 se recorren tres veces por token), con 128 expertos enrutados por capa, dimensión oculta H=2304, dimensión intermedia I=1152 y un vocabulario activo de 200.058 tokens. Incluye torre de visión y una cabeza nativa de decodificación especulativa (MTP).

La aportación de esta ficha es la cuantización TFQ (TensorFold Quantization) en formato TFP6, un esquema nativo de int8 con signo, sin tablas de búsqueda (zero-LUT) y ejecución puramente ALU, a 4,50 bits por peso. El objetivo es reducir la huella de memoria del modelo hasta 16,49 GiB en su núcleo (17,08 GiB incluyendo la cabeza MTP opcional), de modo que quepa en una GPU de 24 GB (RTX 3090/4090) o en un Mac con memoria unificada de 24-32 GB, manteniendo una calidad prácticamente indistinguible del original según las métricas del autor (KL de 0,002631 sobre texto del modelo y 98,56% de coincidencia Top-1).

Es relevante ahora porque permite desplegar un MoE multimodal de 26B con visión y decodificación especulativa en hardware de consumo, algo que el checkpoint original en precisión completa no permite. El pipeline declarado es image-text-to-text, por lo que el modelo acepta entradas de imagen y texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts con nucleo en bucle (looped transformer); 24 capas fisicas, 48 visitas logicas (L06..L17 en bucle 3x), 128 expertos enrutados por capa, torre de vision, cabeza MTP de decodificacion especulativa |
| Parametros totales | 1.927.460.352 segun safetensors del repo cuantizado; el modelo base se declara como 26,4B (26.400 millones) |
| Parametros activos | no disponible (MoE con 128 expertos enrutados por capa; no se especifica el numero de expertos activos por token) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | TFQ 4.50 bpw (TFP6 zero-LUT, int8 nativo con signo, rango 3,5-6,0 bpw); variantes de la familia: 2.00, 2.50, 3.00, 4.00 y 4.50 bpw; soporta ejecucion tfp6_a8 (activaciones int8 con Hadamard 128x128) y tfp6_a16 (activaciones BF16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (TFQ/TFP6), 24 shards MoE verificados con XXH64; repositorio de 18,3 GB |

## Arquitectura y entrenamiento

El modelo base Inkling-2-Mini es un transformer MoE con una innovacion estructural clave: un nucleo en bucle. Dispone de 24 capas fisicas pero ejecuta 48 visitas logicas al transformer por token, ya que las capas L06 a L17 se recorren tres veces. Cada capa contiene 128 expertos enrutados, con dimension oculta H=2304 y dimension intermedia I=1152. Incorpora ademas atencion con DeltaNet con compuertas ("gated DeltaNet"), un modulo attn_res, una torre de vision para entrada image-text-to-text y una cabeza MTP (multi-token prediction) que actua como decodificador especulativo nativo. El vocabulario activo es de 200.058 tokens y aplica un softcapping de logits finales de 30,0.

El proceso de cuantizacion de TensorFold es especifico para esta arquitectura en bucle. El pipeline ejecuta el forward pass completo de 48 visitas (con una diferencia maxima absoluta de 0,00000000 frente a la implementacion oficial Inkling2LoopForCausalLM) y acumula Hessianos aditivos ponderados por w² (H_up y H_down tras cuantizacion) junto con sensibilidades Jacobianas del SwiGLU con softcapping a lo largo de las tres pasadas de L06..L17. Esto hace que el nucleo en bucle reciba automaticamente una asignacion de bits superior (+0,10 a +0,24 bpw por encima del preambulo y la cola). Las 9.216 matrices MoE enrutadas (24 capas x 128 expertos x {gate, up, down}) se cuantizan directamente desde el checkpoint oficial (L00..L19 en NVFP4 nativo y L20..L23 en MXFP8 nativo) mediante LDLQ-H de dos etapas con pulido de coordenadas en dos pasadas. Las partes no MoE (atencion, DeltaNet con compuertas, attn_res, torre de vision, embeddings y lm_head, 3,59 GiB) y la cabeza MTP (0,59 GiB) se mantienen intactas respecto al original. No se dispone de informacion sobre el dataset de entrenamiento del modelo base (numero de tokens, composicion, uso de RLHF/DPO).

## Capacidades

- Generacion de texto y conversacion multi-turno (tag "conversational").
- Generacion de codigo (tag "coding").
- Razonamiento y matematicas (evaluado en dominios de chat, codigo, matematicas, prosa y tool calls).
- Vision: pipeline image-text-to-text con torre de vision incluida.
- Tool calling / function calling (dominio "tool calls" presente en la evaluacion del autor).
- Decodificacion especulativa nativa mediante cabeza MTP, que acelera la generacion.
- Capacidades multilingues: no disponible.
- Modo thinking explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente de codigo en local: el modelo puede generar y completar codigo en un equipo con GPU de 24 GB, lo que permite integrarlo en editores o pipelines de CI/CD sin depender de la nube, gracias a su cuantizacion a 4,50 bpw que reduce la huella a 16,49 GiB.
- Atencion al cliente automatizada: al ser un modelo conversacional con soporte de tool calling, puede gestionar dialogos multi-turno e invocar funciones de backend (consultas de pedidos, estado de cuenta) en un despliegue on-premise.
- Procesamiento de documentos con imagen: la torre de vision permite extraer informacion de capturas, formularios o diagramas y responder preguntas sobre ellos en el mismo pipeline image-text-to-text.
- Agentes multi-paso: la cabeza MTP de decodificacion especulativa y el soporte de tool calling facilitan bucles de razonamiento con llamadas a herramientas en tareas de automatizacion.
- Despliegue en Apple Silicon: con 24-32 GB de memoria unificada el checkpoint completo (17,08 GiB con MTP) reside al 100% en memoria, lo que permite prototipado y demos en portatiles Mac sin GPU dedicada.
- Evaluacion e investigacion de tecnicas de cuantizacion: el modelo sirve como caso de estudio de cuantizacion consciente del bucle (loop-aware), util para investigadores que comparan esquemas de cuantizacion sobre arquitecturas MoE no convencionales.
- Generacion de texto y analisis de datos en entornos con requisitos de privacidad: al ser Apache 2.0 y ejecutable en hardware de consumo, permite procesar datos sensibles sin salir de la infraestructura propia.

## Benchmarks y rendimiento

Los datos disponibles son metricas de fidelidad de la cuantizacion respecto al checkpoint original, no benchmarks de tareas estandar (MMLU, HumanEval, GSM8K). Se presentan a continuacion.

| Metrica (TFQ 4.50) | Valor |
|---|---|
| Model-Text KL (FP64, vocabulario 200.058) | 0,002631 |
| Top-1 (texto del modelo) | 98,56% |
| Top-5 | 99,998% |
| Delta de perplejidad (ΔPPL) | +0,009% |
| Paradas prematuras confirmadas | 0 (1 en bruto de 46.262 tokens model_text) |
| Integridad de shards | 24/24 verificados (XXH64) |
| Evaluacion | 50 x 2.048 = 102.350 predicciones next-token en 5 dominios retenidos |

Comparativa de la familia TFQ del mismo modelo:

| Tier | Nucleo / Total (con MTP) | KL | Top-1 | ΔPPL | Encaje |
|---|---:|---:|---:|---:|---|
| TFQ 2.00 | 9,37 / 9,96 GiB | 0,070282 | 92,62% | +4,686% | GPU 12 GB / Mac 16 GB |
| TFQ 2.50 | 10,79 / 11,38 GiB | 0,024393 | 95,44% | +1,205% | GPU 12-16 GB / Mac 16 GB |
| TFQ 3.00 | 12,21 / 12,80 GiB | 0,014582 | 96,49% | +0,497% | GPU 16 GB / Mac 24 GB |
| TFQ 4.00 | 15,06 / 15,65 GiB | 0,004024 | 98,18% | -0,079% | GPU 24 GB / Mac 24 GB |
| TFQ 4.50 (este) | 16,48 / 17,08 GiB | 0,002631 | 98,56% | +0,009% | GPU 24 GB / Mac 24-32 GB |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 16,49 GiB para el nucleo sin MTP; 17,08 GiB incluyendo la cabeza MTP opcional de 0,59 GiB.
- GPU de 24 GB: RTX 3090 y RTX 4090 encajan con aproximadamente 6,9-7,5 GiB de margen para KV cache.
- GPU de 32 GB: RTX 5090 encaja con unos 15 GiB de margen para KV cache.
- Apple Silicon: Mac con 24-32 GB de memoria unificada, con el checkpoint 100% residente en memoria.
- Cabe en GPU de consumo: si, en RTX 3090, RTX 4090 y RTX 5090; tambien en Mac de 24-32 GB.
- Opciones de despliegue: no se detallan en la informacion disponible; los tags mencionan soporte para CUDA, ROCm y Apple Silicon. No se confirma compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles. La cabeza MTP permite decodificacion especulativa, lo que previsiblemente mejora el throughput, pero no se aportan cifras.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos de rendimiento de tareas (MMLU, HumanEval, GSM8K) del modelo base ni de alternativas, por lo que una comparativa de rendimiento rigurosa no es posible. La comparativa disponible es interna a la familia de cuantizaciones del mismo modelo.

| Modelo | Parametros | Contexto | Licencia | Formato | Huella |
|---|---|---|---|---|---|
| Inkling-2-Mini-TFQ-4.50 (este) | 26,4B declarados (MoE) | no disponible | Apache 2.0 | safetensors TFQ/TFP6 | 16,48 GiB nucleo |
| Inkling-2-Mini-TFQ-3.00 | 26,4B declarados (MoE) | no disponible | Apache 2.0 | safetensors TFQ/TFP6 | 12,21 GiB nucleo |
| Inkling-2-Mini (base) | 26,4B declarados (MoE) | no disponible | Apache 2.0 | safetensors (precision original) | no disponible |
| Modelos comparables de otros autores | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El repositorio cuantizado declara `inference: false` en su model card: no se garantiza que el checkpoint funcione con runtimes de inferencia estandar; requiere el stack TFQ/TensorFold.
- El recuento de parametros de safetensors (1.927.460.352) no coincide con la cifra declarada de 26,4B del modelo base; conviene verificar la configuracion real antes de dimensionar despliegues.
- Las metricas de fidelidad (KL, Top-1, ΔPPL) son autoinformadas por el autor de la cuantizacion y no han sido verificadas de forma independiente.
- No hay informacion sobre sesgos, datos de entrenamiento ni evaluaciones de seguridad del modelo base; se desconoce el riesgo de alucinacion en dominios especializados.
- No se especifican los idiomas soportados; el soporte multilingue no esta confirmado.
- La longitud de contexto no esta disponible, lo que impide planificar casos de uso con ventanas largas.
- Aunque la licencia es Apache 2.0 y permite uso comercial, el modelo base debe verificarse por separado para confirmar que no impone restricciones adicionales.
- Al ser una cuantizacion a 4,50 bpw, existe una degradacion residual respecto al original (ΔPPL +0,009%), pequena pero no nula.
- La ejecucion depende de kernels especificos (int8 zero-LUT con Hadamard 128x128); la portabilidad a otros frameworks no esta documentada.
- El modelo se publico con 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/TensorFold/Inkling-2-Mini-TFQ-4.50
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Repositorio TensorFold en GitHub: https://github.com/ashhart/TensorFold
- Repositorio TFQ en GitHub: https://github.com/ashhart/TFQ
- Variante Inkling-2-Small (587B): https://huggingface.co/TensorFold/Inkling-2-Small-TFQ-2.32
- Variantes de la familia: https://huggingface.co/TensorFold/Inkling-2-Mini-TFQ-2.00, https://huggingface.co/TensorFold/Inkling-2-Mini-TFQ-2.50, https://huggingface.co/TensorFold/Inkling-2-Mini-TFQ-3.00, https://huggingface.co/TensorFold/Inkling-2-Mini-TFQ-4.00
