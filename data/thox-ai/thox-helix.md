# Thox-ai/Thox-Helix

## Resumen
Thox-Helix es una configuracion de persona digital ("digital human") publicada por Thox-ai sobre los pesos de Qwen/Qwen3-8B. No es un modelo entrenado desde cero ni un fine-tuning de pesos: el autor lo describe explicitamente como un paquete de configuracion ("configuration-derived persona model") que combina los pesos upstream de Qwen3-8B, un perfil de persona (Helix, SME de finanzas, especializado en precios, catalogo de Stripe y analisis financiero) y el Knowledge Pack v0.1 de THOX, distribuido como Modelfile y manifiesto para Ollama.

El modelo resuelve un caso de uso acotado: desplegar un asistente con rol definido, estilo de trabajo documentado y negativa a confirmar estado de sistemas en tiempo real que no puede observar, todo ello en local ("local-first", "on-device"). Su relevancia practica esta en el empaquetado para dispositivos THOX (ThoxMini y ThoxClip, placa Allwinner A733 con 12 GB de RAM), con un archivo Q4_K_M de 5,23 GB y un contexto declarado de 32.768 tokens.

La entidad publica del repositorio de Hugging Face ocupa 0.0 GB: el repositorio contiene solo el empaquetado y las tarjetas, mientras que el archivo ejecutable se sirve desde Ollama. El autor advierte ademas que los pesos son compartidos byte a byte con otro modelo suyo (Thox-ai/thoxmeshgroup-federated-8b) y que las mediciones publicadas corresponden a esos pesos compartidos, no a un entrenamiento especifico de esta persona.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer, base Qwen/Qwen3-8B (configuracion de persona, sin entrenamiento de pesos) |
| Parametros totales | 8B (heredados de Qwen3-8B; no se detalla desglose) |
| Parametros activos | No disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | 32.768 tokens (configuracion para dispositivos THOX) |
| Tipos de cuantizacion | Q4_K_M (unico tamano publicado) |
| Idiomas soportados | Ingles (tag `en`); no se declaran otros idiomas |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (empaquetado para llama.cpp / Ollama; repo de 0.0 GB, pesos servidos desde Ollama) |

## Arquitectura y entrenamiento
La arquitectura subyacente es la de Qwen3-8B, un transformer denso de 8.000 millones de parametros. Lo relevante aqui es que Thox-ai no entrena los pesos: la tarjeta indica que son "byte-identical" a los de Qwen3-8B y que el valor anadido es la capa de configuracion (system prompt de persona, ajustes y Modelfile) mas el Knowledge Pack v0.1. El SHA256 del archivo compartido es `a3de86cd1c132c822487ededd47a324c50491393e6565cd14bafa40d0b8e686f` (5.225.374.496 bytes), identico al de Thox-ai/thoxmeshgroup-federated-8b.

No se documentan datos de entrenamiento, composicion del dataset, ni fases de RLHF/DPO aplicadas por THOX, porque no hubo entrenamiento por su parte. La evaluacion publicada se ejecuto el 2026-12-03 con Ollama 0.40.17, 150 items por conjunto, modo de razonamiento activado (etiquetas think de Qwen3), semilla por item y un system prompt neutro que sustituye al prompt de persona, de modo que los numeros miden pesos, plantilla y ajustes. El autor senala que el modelo base no estaba evaluado en el momento de publicar ("not measured"), por lo que no hay columna comparativa frente a Qwen3-8B.

## Capacidades
- Generacion de texto en ingles con rol de SME financiero: precios, catalogo de Stripe y analisis financiero.
- Razonamiento aritmetico y de problemas verbales (GSM8K 89,3% medido) y matematicas de nivel escolar (MATH niveles 1-4: 73,3%).
- Conocimiento general y cientifico en formato de opcion multiple (ARC-Challenge 92,7%).
- Tool calling nativo: 100,0% de llamadas emitidas en 146 prompts held-out de function calling; 52,7% de coincidencia exacta con la llamada esperada; 100,0% de acierto al no invocar herramienta cuando ninguna aplicaba (100 preguntas).
- Modo de razonamiento (etiquetas think de la familia Qwen3), activado durante la evaluacion.
- Uso de Knowledge Pack: el modelo apoya hechos de THOX en las entradas suministradas y declina confirmar estado de sistemas en vivo que no puede ver.
- Ejecucion local en dispositivos THOX (ThoxMini, ThoxClip), con Ollama como runtime.
- Capacidades multimodales (vision, audio) y soporte de agentes multi-paso: no disponible en la informacion proporcionada.

## Casos de uso
- Asistente financiero de pyme en local: el modelo responde en el rol de SME de finanzas y puede apoyar explicaciones de precios y catalogos de Stripe sobre el Knowledge Pack suministrado, sin enviar datos a la nube. Adecuado por su tamano (Q4_K_M, 5,23 GB) y su ventana de 32.768 tokens.
- Automatizacion de atencion al cliente con function calling: el 100,0% de invocacion nativa en prompts held-out y el 100,0% de abstención cuando ninguna herramienta aplica permiten construir flujos donde el modelo decide llamar o no a una API interna (consultar pedido, precio, factura).
- Analisis de documentos financieros de longitud media: 32.768 tokens de contexto permiten cargar informes, extractos o politicas de precios y hacer preguntas sobre ellos en una unica pasada.
- Edge computing en dispositivo dedicado: despliegue en ThoxMini o ThoxClip (Allwinner A733, 12 GB de RAM) con pico medido de 10.028 MB, lo que encaja como asistente de escritorio o de punto de venta sin dependencia de red.
- Generacion de codigo de integracion con APIs de pago: el modelo puede emitir llamadas estructuradas en JSON para el catalogo de Stripe, util como capa intermedia entre lenguaje natural y API; el 52,7% de coincidencia exacta indica que conviene validar y reintentar las llamadas en produccion.
- Evaluacion de configuraciones de persona en investigacion: al estar separados pesos y configuracion, sirve como banco de pruebas controlado para medir el efecto de system prompts y ajustes sobre un mismo checkpoint de Qwen3-8B.
- Prototipado de razonamiento paso a paso en modo local: con las etiquetas think activadas, la mediana de tokens de respuesta fue de 1.032 en GSM8K, 1.826 en MATH y 525 en ARC-C, dato util para dimensionar latencia y coste de contexto en aplicaciones interactivas.

## Benchmarks y rendimiento

Evaluacion THOX estandar (2026-12-03, Ollama 0.40.17, 150 items por conjunto, thinking on, semilla por item, prompt de sistema neutro):

| Test | Base Qwen3-8B | Thox-Helix |
|---|---|---|
| GSM8K accuracy | no medido | 89,3% |
| MATH L1-4 accuracy | no medido | 73,3% |
| ARC-Challenge accuracy | no medido | 92,7% |
| Tool calls: llamada nativa emitida | no medido | 100,0% |
| Tool calls: coincidencia exacta | no medido | 52,7% |
| Sin llamada cuando ninguna herramienta aplica | no medido | 100,0% |
| GSM8K mediana de tokens de respuesta | no medido | 1.032 |
| MATH mediana de tokens de respuesta | no medido | 1.826 |
| ARC mediana de tokens de respuesta | no medido | 525 |

Otras cifras declaradas en la tarjeta anterior: 9,14 tok/s en generacion de texto largo (medido el 2026-10-31 en CPU) y huella de 6,68 GB. El propio autor advierte que los conjuntos son pequenos (±4 puntos a 150 items, ±7 a 50) y medidos en un unico PC, por lo que diferencias cercanas deben tratarse como empates. No hay resultados publicados de MMLU, HumanEval ni comparaciones con modelos ajenos a la familia THOX.

## Requisitos de hardware
- VRAM/RAM: arquitectura densa de 8B; el archivo Q4_K_M pesa 5,23 GB y el pico de RAM medido en dispositivo es de 10.028 MB con contexto de 32.768 tokens.
- GPU recomendadas: no disponible (la tarjeta solo documenta ejecucion en CPU y en dispositivos THOX con placa Allwinner A733).
- Consumer GPU: por tamano (5,23 GB en Q4_K_M), un modelo 8B cuantizado a 4 bits cabe en GPUs consumer de 8 GB o mas; la tarjeta no publica mediciones especificas en RTX 4090, RTX 3060 ni similares.
- Despliegue: Ollama (`ollama run Thox-ai/thox-helix`), GGUF para llama.cpp; vLLM, TGI u otros backends no estan mencionados en la informacion disponible.
- Rendimiento: 9,14 tok/s en texto largo medido en CPU (2026-10-31) y pico de 10.028 MB de RAM en ThoxMini/ThoxClip; throughput en GPU no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Thox-Helix | 8B denso | 32.768 | GSM8K 89,3%, MATH L1-4 73,3%, ARC-C 92,7%, tool calls exactos 52,7% | apache-2.0 | Ollama (`Thox-ai/thox-helix`), repo HF solo con empaquetado |
| Qwen/Qwen3-8B (base) | 8B denso | no disponible en esta ficha | no evaluado por THOX en esta comparativa | apache-2.0 | Hugging Face, Ollama y otros |
| Thox-ai/thoxmeshgroup-federated-8b | 8B denso | no disponible | comparte pesos y mediciones con Thox-Helix | apache-2.0 | Ollama; mismo SHA256 de archivo |
| Otras configuraciones de persona THOX (11 en total) | 8B denso (segun la tarjeta) | no disponible | evaluacion THOX estandar, resultados no incluidos aqui | no disponible por modelo | Ollama / repositorios THOX |

## Limitaciones y advertencias
- No es un fine-tuning: los pesos son identicos a Qwen3-8B; cualquier mejora atribuible al modelo proviene de la configuracion (prompt de sistema, ajustes, Knowledge Pack) y no de nuevo conocimiento aprendido.
- Sesgos: no se documentan analisis de sesgo; al heredar los pesos de Qwen3-8B, arrastra los sesgos del modelo base, no evaluados en esta ficha.
- Alucinacion: riesgo presente como en cualquier LLM 8B. El perfil de persona indica que declina confirmar estado de sistemas en vivo, pero no se aportan tasas de alucinacion medidas.
- Idiomas: solo ingles declarado. El castellano y otros idiomas no estan soportados oficialmente.
- Tool calling: el 52,7% de coincidencia exacta en la llamada implica que casi la mitad de las invocaciones no coinciden con la esperada; en produccion se requiere validacion de esquema, reintentos y comprobaciones en servidor.
- Mediciones: un unico PC, 150 items por conjunto, con margen de ±4 a ±7 puntos; el modelo base no fue evaluado, por lo que no hay evidencia publicada de mejora frente a Qwen3-8B.
- Repositorio de Hugging Face de 0.0 GB: no contiene pesos descargables; hay que usar Ollama o reconstruir el empaquetado a partir del modelo base.
- Duplicidad: los mismos pesos se publican bajo dos nombres (Thox-Helix y thoxmeshgroup-federated-8b); conviene no contarlos como modelos distintos en comparativas.
- Licencia apache-2.0: permite uso comercial con las obligaciones habituales de atribucion; aun asi, el autor no aclara condiciones sobre el Knowledge Pack v0.1 ni sobre las marcas THOX.
- Terminos "digital human", "federated" y "persona" usados en la tarjeta: no describen mecanismos tecnicos verificables en la informacion disponible.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/Thox-ai/Thox-Helix
- Modelo en Ollama: https://ollama.com/Thox-ai/thox-helix
- Modelo con pesos compartidos: https://ollama.com/Thox-ai/thoxmeshgroup-federated-8b
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Imagenes citadas en la tarjeta: https://huggingface.co/Thox-ai/Thox-Helix/resolve/main/assets/thox-helix-badges.png , https://huggingface.co/Thox-ai/Thox-Helix/resolve/main/assets/thox-helix-stack.png , https://huggingface.co/Thox-ai/Thox-Helix/resolve/main/assets/devices.png , https://huggingface.co/Thox-ai/Thox-Helix/resolve/main/assets/thox-helix-accuracy.png , https://huggingface.co/Thox-ai/Thox-Helix/resolve/main/assets/thox-helix-tools.png , https://huggingface.co/Thox-ai/Thox-Helix/resolve/main/assets/thox-helix-tokens.png
- Papers, blogs y demos adicionales: no disponibles en la informacion proporcionada.
