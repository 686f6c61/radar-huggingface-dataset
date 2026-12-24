# Sui742950/Aether-638M-Instruct

## Resumen

Aether 638M Instruct es un modelo conversacional de la familia Aether, desarrollado por S.P Devs junto con el co-desarrollador S.K.S Devs. Se trata de un ajuste fino (LoRA fusionado) del backbone instruct de Qwen3-0.6B, que conserva 596.049.920 parametros en float16, y que forma parte de un sistema mayor denominado Aether v1 con un Transformer propio de 38,03 M de parametros entrenado desde cero, alcanzando 634.075.136 parametros combinados en el runtime local.

El modelo resuelve el problema de disponer de un asistente conversacional y de razonamiento muy ligero (por debajo de 1 GB de pesos en float16) que pueda ejecutarse en CPU o en GPU con 2 GB de VRAM, con enrutamiento determinista hacia herramientas externas (evaluador matematico con AST de Python, consultas a la API REST de Wikipedia y memoria JSON local) para tareas donde un modelo de 0,6 B resulta poco fiable.

Es relevante ahora por su enfoque de "runtime hibrido por capas": en lugar de promediar tensores de arquitecturas incompatibles, delega calculos exactos y busquedas factuales a capas deterministas y reserva la red neuronal para generacion de texto, codigo y razonamiento abierto. El repositorio de Hugging Face publica unicamente el backbone ajustado de 596,05 M, cargable con `transformers` estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3 Causal LM (Transformer decoder-only) con LoRA fusionado en float16; el sistema completo anade un Transformer GQA de 12 capas con SwiGLU, RoPE y RMSNorm |
| Parametros totales | 596.049.920 en el repositorio (596,05 M); 634.075.136 (634,08 M) en el sistema combinado Aether v1 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repositorio publica pesos en float16) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (float16, ~1,14 GB); el componente companion del runtime local usa float32 (~145 MB) |

## Arquitectura y entrenamiento

El backbone del repositorio es un Qwen3 Causal LM de 596,05 M de parametros, obtenido mediante LoRA con rango 8, `lora_alpha=16` y `lora_dropout=0,05`, aplicado unicamente a `q_proj` y `v_proj`, lo que supone 1.146.880 parametros entrenables (0,192 % del total). Tras el entrenamiento, los adaptadores se fusionaron en pesos float16. La curricula de destino combino trazas de razonamiento destiladas con etiquetas think, tareas de programacion en Python, Q&A factual y alineacion de identidad de Aether, sobre un conjunto curado de 200 muestras durante 2 epocas con `lr=2e-4`. La perdida de entrenamiento bajo de 4,233 (step 5) a 1,726 (epoca 1,0) y a 0,8014 (epoca 2,0), con una media final de 1,913.

En el runtime completo Aether v1, el backbone se combina con un Transformer propio de 38.025.216 parametros: 12 capas, dimension 512, 8 cabezas de consulta y 4 cabezas KV (Grouped Query Attention), activacion SwiGLU, RoPE, RMSNorm y tokenizador Byte-Level BPE de 32.000 tokens. Ese componente se entreno desde cero mediante destilacion de conocimiento y optimizacion de preferencias ORPO, y actua como especialista ultraligero y como respaldo redundante. Sobre ambos modelos se situa una capa de enrutamiento determinista en tres niveles: capa de herramientas (0 ms, con evaluador AST de Python, busqueda Wikipedia y notas JSON), backbone principal para razonamiento y generacion, y Transformer companion como motor secundario.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles.
- Razonamiento abierto con soporte de modo de pensamiento mediante etiquetas think (desactivable con `enable_thinking=False`).
- Generacion de codigo, especialmente Python.
- Formateo estructurado en Markdown.
- Enrutamiento a herramientas deterministas en el runtime Aether: evaluacion aritmetica mediante AST de Python, busqueda de entidades en la API REST de Wikipedia y memoria persistente en JSON local.
- Aprendizaje y coherencia de identidad: el modelo reconoce a S.P Devs y K.S.S Devs como creadores cuando se le consulta.
- Multilingue: no disponible; la model card declara unicamente ingles.
- Tool calling nativo de Qwen3: no confirmado en la documentacion disponible.
- Vision y audio: no soportados.

## Casos de uso

- Asistente conversacional en local para equipos con hardware modesto: el backbone de 596,05 M cabe en 2 GB de VRAM o en CPU con 4 GB de RAM, lo que permite desplegar un chatbot en portatiles o en nodos de borde sin acceso a la nube.
- Generacion asistida de codigo Python en entornos de desarrollo: el modelo ha sido ajustado sobre tareas de codigo en Python y produce Markdown estructurado, adecuado para autocompletado, explicacion de funciones o generacion de scripts de utilidad en IDE locales.
- Calculo aritmetico y de expresiones controladas: cuando se ejecuta con el runtime Aether, las expresiones matematicas se delegan al evaluador AST de Python en 0 ms, evitando los errores de calculo tipicos de un modelo de 0,6 B en operaciones de varios pasos.
- Consulta factual con citacion: el enrutador llama a la API REST/Search de Wikipedia para entidades y hechos, de modo que el modelo solo redacta la respuesta; util en asistentes de documentacion interna o en busqueda aumentada.
- Clasificacion y resumen de textos breves en ingles: con 596 M de parametros, el coste por inferencia es bajo y el despliegue puede realizarse en CPU, util para pipelines de etiquetado o resumen sobre volumen alto.
- Memoria persistente de usuario: la capa de notas JSON permite almacenar preferencias o datos recurrentes entre sesiones, lo que sirve para prototipos de asistente personal con estado.
- Prototipado de investigacion sobre enrutamiento hibrido determinista mas neuronal: el repositorio y el runtime separan claramente las capas, y sirven como base reproducible para estudiar fusion de modelos de arquitecturas distintas y destilacion en modelos sub-1B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Inferencia en CPU: cualquier CPU x86_64 o ARM64 moderna con 4 GB o mas de RAM libre; el modelo en float16 ocupa aproximadamente 1,2 GB en memoria.
- Inferencia en GPU: cualquier GPU CUDA, ROCm o MPS con 2 GB o mas de VRAM para el backbone de 596,05 M en float16.
- Cabe en GPU de consumo: si, en tarjetas con 2 GB o mas de VRAM (por ejemplo, GTX 1650, RTX 3050, RTX 4060 o superiores); tambien en Apple Silicon mediante MPS.
- El Transformer companion de 38,03 M en float32 anade unos 145 MB, por lo que el runtime completo sigue cabiendo en configuraciones de consumo.
- Opciones de despliegue confirmadas: `transformers` con `AutoModelForCausalLM` y `device_map="auto"` (ejemplo en la model card). No se mencionan vLLM, llama.cpp, Ollama ni TGI en la documentacion disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Aether 638M Instruct | 596,05 M en repo / 634,08 M en sistema | no disponible | Apache 2.0 | Hugging Face (`Sui742950/Aether-638M-Instruct`) | Ajuste LoRA de Qwen3-0.6B con runtime deterministico asociado |
| Qwen/Qwen3-0.6B | ~0,6 B | no disponible en esta ficha | Apache 2.0 | Hugging Face | Modelo base sobre el que se construye Aether |
| Gemma 2 2B Instruct | no disponible en esta ficha | no disponible en esta ficha | no disponible en esta ficha | no disponible en esta ficha | Referencia de tamano superior; datos no verificados aqui |
| Llama 3.2 1B Instruct | no disponible en esta ficha | no disponible en esta ficha | no disponible en esta ficha | no disponible en esta ficha | Referencia de tamano superior; datos no verificados aqui |

Solo se dispone de datos confirmados de Aether y de su base Qwen3-0.6B; el resto de filas se incluyen como referencia de categoria sin cifras verificadas.

## Limitaciones y advertencias

- Al ser un modelo de clase 0,6 B, el razonamiento matematico de varios pasos, el conocimiento enciclopedico especializado y la sintesis de contextos largos pueden contener imprecisiones; la propia model card recomienda usar las herramientas deterministas (AST y Wikipedia) para precision factual estricta.
- Idioma: la model card declara unicamente ingles; el rendimiento en castellano u otros idiomas no esta verificado y previsiblemente sera inferior.
- Longitud de contexto: no disponible en la informacion proporcionada; no debe asumirse una ventana equivalente a la de Qwen3 completo.
- Riesgo de alucinacion: no se han publicado tasas de alucinacion ni evaluaciones de veracidad; en tareas factuales exigentes, conviene activar el enrutamiento a Wikipedia.
- Navegacion web en tiempo real y generacion de imagenes no estan soportadas por el modelo y requieren hooks externos en el runtime anfitrion.
- Licencia Apache 2.0 permite uso comercial, modificacion y distribucion, siempre que se mantenga la atribucion a S.P Devs, S.K.S Devs y a la contribucion open source de Qwen (`Qwen/Qwen3-0.6B`).
- Restricciones de uso aceptable: prohibido usar el modelo para actividades ilegales, acoso, generacion de malware o contenido enganoso, segun la model card.
- Sin garantia: el modelo se entrega "as-is" y los creadores declinan responsabilidad por danos derivados de su uso.
- El repositorio publica solo el backbone de 596,05 M; el Transformer companion de 38,03 M y los routers deterministas forman parte del runtime local Aether v1 y no estan disponibles como pesos en el Hub.
- El modelo tiene 0 descargas y 0 likes en el momento de esta ficha, sin evaluaciones de terceros ni resultados de benchmarks publicados.

## Enlaces

- Hugging Face: https://huggingface.co/Sui742950/Aether-638M-Instruct
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
