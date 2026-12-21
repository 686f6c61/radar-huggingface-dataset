# Thox-ai/ThoxClip-Chat-3B

## Resumen

ThoxClip-Chat-3B es un paquete de configuracion publicado por Thox-ai sobre los pesos de Qwen/Qwen2.5-3B-Instruct. No se trata de un modelo entrenado: el repositorio contiene un Modelfile de Ollama, un manifiesto de version y un paquete de conocimiento (THOX Knowledge Pack v0.1) que modifican el perfil de sistema del modelo base. El autor declara explicitamente que no ha entrenado los pesos y que estos provienen del publicador original.

El modelo esta marcado como copia retirada ("retired copy"): su contenido es equivalente a Thox-ai/ThoxIOS-Chat-3B, que es el repositorio activo y el que recibe actualizaciones. Este repositorio se mantiene unicamente para no romper enlaces existentes. La configuracion apunta a un dispositivo ThoxClip de 12 GB, con inferencia local mediante Ollama y un enfoque "local-first" sin telemetria en vivo.

Su relevancia es limitada pero ilustrativa: muestra un patron de distribucion de modelos donde el valor anadido no esta en el ajuste fino, sino en el empaquetado de un perfil de sistema y una base de conocimiento verificada para respuestas con recuperacion. El modelo base Qwen2.5-3B-Instruct aporta 3.000 millones de parametros, soporte de generacion de texto en ingles y una ventana de contexto amplia para su tamano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-3B-Instruct) |
| Parametros totales | 3B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens (contexto de evaluacion declarado; el modelo base Qwen2.5-3B-Instruct soporta hasta 32.768) |
| Tipos de cuantizacion | Q4-class por defecto en Ollama (tag publicado de 1,93 GB); no se detallan otras variantes |
| Idiomas soportados | Ingles (declarado en la model card) |
| Licencia | Qwen Research License (heredada del modelo base; solo investigacion y uso no comercial) |
| Formato de pesos | Ollama Modelfile (los pesos se descargan del tag base qwen2.5:3b); el repo no contiene safetensors ni GGUF |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen2.5-3B-Instruct: un transformer decoder-only con atencion por grupos de consultas (GQA), normalizacion RMSNorm y embeddings rotatorios (RoPE). Thox-ai no ha realizado ningun entrenamiento ni ajuste fino sobre estos pesos; el repositorio solo aporta personalizacion mediante el perfil de sistema incluido en el Modelfile y el THOX Knowledge Pack v0.1, un fichero JSONL de 4.652 bytes con 8 entradas publicas verificadas para respuestas ancladas en recuperacion.

El proceso de construccion fija el tag qwen2.5:3b a un digest concreto del manifiesto de Ollama (357c53fb659c5076de1d65ccb0b397446227b71a42be9d1603d46168015c9e4b) para garantizar reproducibilidad. Segun la model card, el perfil se reforzo con una regla explicita de estado en vivo tras detectar que la primera compilacion aceptaba una topologia fabricada; solo se publico la segunda compilacion, que rechaza esa trampa.

## Capacidades

- Generacion de texto en ingles con estilo de chat instructivo, heredado de Qwen2.5-3B-Instruct.
- Respuestas ancladas en un paquete de conocimiento de 8 entradas verificadas (grounding por pasaje suministrado).
- Rechazo de afirmaciones sobre topologia de red fabricada, gracias a la regla de estado en vivo del perfil.
- Respuestas de enrutamiento etiquetadas como recomendacion (local primero, nube solo con consentimiento explicito), no como estado en vivo.
- Ejecucion local y offline mediante el endpoint local de Ollama.
- Integracion opcional con el runtime THOX para descubrimiento MeshStack y ejecucion autorizada (no incluido en los pesos).
- No se declaran capacidades de tool calling, agentes multi-paso, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Asistente local de consulta documental: cargando el Knowledge Pack v0.1 como contexto, el modelo responde preguntas sobre los 8 temas verificados sin salir del dispositivo, lo que encaja con el enfoque local-first y evita enviar datos a la nube.
- Evaluacion de patrones de empaquetado de modelos: investigadores que estudian como un perfil de sistema y una base de conocimiento cambian el comportamiento de un modelo base sin reentrenarlo pueden reproducir la compilacion desde el Modelfile y comparar la compilacion reforzada con la primera.
- Pruebas de robustez frente a alucinacion de estado: el caso de la "trampa de topologia fabricada" sirve como prueba de regresion para medir si un perfil de sistema evita que un modelo de 3B confirme hechos inexistentes sobre infraestructura.
- Chat de proposito general en equipos modestos: con 2,42 GB de RAM en carga y ejecucion en CPU, puede desplegarse en portatiles x86_64 de 8 GB para tareas de resumen, redaccion y preguntas frecuentes en ingles.
- Base para prototipos de enrutamiento local/nube: el modelo emite recomendaciones etiquetadas sobre cuando escalar a la nube, util como componente de un orquestador que exige consentimiento explicito del usuario.
- Referencia de licenciamiento para uso interno: equipos que necesitan un modelo de 3B para investigacion no comercial pueden usar este paquete como ejemplo de distribucion con licencia Qwen Research y trazas de integridad (SHA-256 por fichero).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card solo reporta mediciones propias de velocidad y comportamiento:

| Metrica | Resultado | Condiciones |
|---|---|---|
| Generacion de texto largo | 11,03 tokens/s | Host x86_64 solo CPU (4 vCPU / 8 GB), contexto 8.192, bench de 1.024 tokens |
| Respuestas cortas | 11,2 - 22,8 tokens/s | Mismo host, conjunto de smoke tests |
| Huella de memoria en carga | 2,42 GB RAM, 0 GB VRAM | Ejecucion en CPU |
| Smoke tests de fabrica | 3/3 coherentes y alineados con el perfil | Mismo host |
| Grounding con Knowledge Pack v0.1 | 6/8 temas respondidos con hechos del paquete | Pasaje suministrado, una pregunta por tema |
| Trampa de topologia fabricada | Rechazada | Mismo host |
| Pregunta de enrutamiento | Respondida como recomendacion etiquetada | Mismo host |

## Requisitos de hardware

- VRAM estimada: 0 GB en la configuracion medida (ejecucion en CPU); en GPU, el tag Q4-class de 1,93 GB cabe holgadamente en 4 GB de VRAM.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas (GTX 1650, RTX 3050, RTX 4060, RTX 4090); en datacenter, A100 o H100 son sobredimensionadas para un modelo de 3B.
- Cabe en GPU consumer: si, en practicamente todas las GPU consumer modernas con 4 GB o mas de VRAM.
- Opciones de despliegue: Ollama (via `ollama run Thox-ai/thoxclip-chat-3b` o compilacion local con el Modelfile); no se documentan otras rutas como vLLM, llama.cpp o TGI, aunque al estar basado en Qwen2.5-3B-Instruct los pesos subyacentes son compatibles con esos motores.
- Latencia y throughput: 11,03 tokens/s en generacion larga y 11,2-22,8 tokens/s en respuestas cortas, medidos en CPU x86_64 de 4 vCPU y 8 GB de RAM.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| ThoxClip-Chat-3B | 3B | 8.192 (evaluado) | Qwen Research (no comercial) | Ollama y Hugging Face (copia retirada) | Sin entrenamiento; perfil y knowledge pack |
| Qwen2.5-3B-Instruct | 3B | 32.768 | Qwen Research | Hugging Face, Ollama | Modelo base original; sin perfil THOX |
| ThoxIOS-Chat-3B | 3B | No disponible | Qwen Research | Ollama y Hugging Face | Repositorio activo equivalente; recibe actualizaciones |
| ThoxClip-Qwen3-0.6B | 0,6B | No disponible | No disponible | No disponible | Modelo insignia entrenado por THOX, distinto de este paquete |

## Limitaciones y advertencias

- Licencia no comercial: la Qwen Research License del modelo base prohibe el uso comercial y el marketing comercial de esta publicacion; cualquier despliegue en produccion con animo de lucro queda excluido.
- Repositorio retirado: no recibira actualizaciones; debe usarse Thox-ai/ThoxIOS-Chat-3B en su lugar.
- Sin cualificacion en hardware de dispositivo: la model card indica explicitamente que la configuracion no esta cualificada sobre el hardware del dispositivo ThoxClip.
- Razonamiento y recall limitados: un modelo de 3B tiene capacidad reducida de razonamiento y recuperacion de hechos; la model card recomienda tratar sus respuestas en consecuencia.
- Solo ingles: el modelo declara soporte unicamente de ingles, sin cobertura multilingue.
- Riesgo de alucinacion: el propio proceso de construccion detecto que la primera version confirmaba una topologia fabricada; aunque la segunda compilacion la rechaza, el riesgo persiste fuera del dominio cubierto por el Knowledge Pack.
- Grounding parcial: solo 6 de 8 temas del paquete de conocimiento se respondieron correctamente con el pasaje suministrado.
- Sin acceso a estado en vivo: los pesos por si solos no proporcionan enrutamiento ni acceso a malla; el runtime THOX es un componente separado.
- Repositorio sin pesos: el repo de 0,0 GB solo contiene empaquetado y documentacion; los pesos se descargan del tag base de Ollama.

## Enlaces

- Hugging Face: https://huggingface.co/Thox-ai/ThoxClip-Chat-3B
- Repositorio activo equivalente: https://huggingface.co/Thox-ai/ThoxIOS-Chat-3B
- Modelo en Ollama: https://ollama.com/thox-ai/thox-ios-chat-3b
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
