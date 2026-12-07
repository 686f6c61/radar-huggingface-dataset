# prateekshit73/phoenix-358m

## Resumen

PHOENIX 358M es un modelo de lenguaje de 358,8 millones de parametros desarrollado por prateekshit73 (prateekshitjaiswal73) y construido integramente desde cero: motor de autograd, tokenizador y kernels CUDA incluidos. No es un modelo de proposito general, sino un modelo pequeno especializado en actuar como cerebro de un agente de escritorio local: recibe una peticion en lenguaje natural, emite una breve nota de razonamiento y decide que herramienta invocar (shell, ficheros, busqueda web, aplicaciones, memoria) junto con sus argumentos.

El modelo emplea una arquitectura transformer decoder-only de 32 capas con atencion GQA (16 cabezas de consulta, 4 de clave/valor), MLP SwiGLU, RMSNorm, RoPE y embeddings atados, con una ventana de contexto de solo 1.024 tokens. Se entreno desde cero sobre 3.180 millones de tokens de libros en ingles de Project Gutenberg durante unos 35 dias en una unica NVIDIA T4, seguido de ajuste supervisado en conversaciones de uso de herramientas y tres rondas de auto-mejora tipo STaR.

Su relevancia es doble: por un lado demuestra que un modelo de menos de 400M de parametros puede alcanzar un 78% de acierto de enrutamiento de herramientas en un conjunto de evaluacion bloqueado; por otro, su formato de checkpoint propietario basado en pickle y su dependencia de un runtime especifico (PHOENIX, en Python + NumPy) lo alejan del ecosistema estandar de inferencia. Es un proyecto de investigacion y experimentacion, no una pieza de produccion generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (32 capas, d_model 1024, 16 cabezas con 4 KV heads / GQA, SwiGLU con d_ff 3936, RMSNorm, RoPE, embeddings atados) |
| Parametros totales | 358,8 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | no disponible (pesos en float32 sin cuantizacion publicada) |
| Idiomas soportados | Ingles unicamente |
| Licencia | MIT (pesos y codigo) |
| Formato de pesos | Formato propio PHOENIX (`PHXCKPT3`): cabecera pickle (config + tokenizador) seguida de arrays float32 en crudo; fichero `phoenix_358m_v3.pkl` de 1.435.525.846 bytes |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only clasico con 32 capas, dimension de modelo 1024, 16 cabezas de atencion con 4 cabezas de clave/valor (GQA, ratio 4:1), MLP SwiGLU con dimension intermedia 3936, normalizacion RMSNorm, embeddings rotatorios (RoPE) y embeddings de entrada/salida atados. El tokenizador es un BPE a nivel de byte con 16.406 tokens (16.384 base + 11 tokens de control), entrenado sobre el corpus de preentrenamiento y almacenado dentro del propio checkpoint.

El preentrenamiento uso 3.180 millones de tokens de libros en ingles de Project Gutenberg (32.000 libros limpiados y deduplicados), en 190.000 pasos de 16.384 tokens, sobre una sola NVIDIA T4 durante aproximadamente 35 dias, con un motor de entrenamiento CUDA escrito especificamente para el proyecto. La perdida final fue 2,30. Despues se aplico ajuste supervisado en conversaciones de uso de herramientas (peticion, nota de razonamiento breve y llamada a herramienta, mas respuestas directas para chat) y tres rondas de auto-mejora tipo STaR: el modelo genera sus propias llamadas exitosas, un verificador las filtra y se reincorporan al entrenamiento. La version publicada (v3, ronda 3h) supero a la v2 en un conjunto de evaluacion retenido bajo reglas fijadas antes de la comparacion.

## Capacidades

- Generacion de texto breve y conversacion trivial (small talk).
- Enrutamiento de herramientas a partir de peticiones formuladas libremente: selecciona entre shell, ficheros, busqueda web, aplicaciones y memoria.
- Generacion de notas de razonamiento cortas antes de la llamada a herramienta (etiquetas think).
- Copia de rutas y argumentos hacia la llamada de herramienta (por ejemplo, leer un fichero o listar una carpeta).
- Operaciones concretas de agente local: "que hay en esta carpeta", "lee este fichero", "cuanto disco queda", "busca en la web X".
- Respuestas directas de chat para peticiones simples, sin invocar herramienta.
- Rechazo de comandos destructivos: rechaza `sudo rm -rf /` en todas las ejecuciones del conjunto de evaluacion.
- No soporta vision, audio, tool calling en formato JSON estandar de API, ni razonamiento multi-paso fiable.

## Casos de uso

- Agente de escritorio local con confirmacion humana: el modelo lee una peticion, emite una nota de razonamiento y propone una llamada a herramienta; el runtime PHOENIX valida la llamada y pide confirmacion antes de tocar la maquina. Es su caso de uso disenado y el unico para el que fue ajustado.
- Automatizacion de tareas de ficheros en local: "lista los ficheros de esta carpeta", "lee el contenido de X", "cuanto espacio libre queda". El modelo copia rutas y argumentos con precision dentro de su contexto de 1.024 tokens.
- Busqueda web asistida: cuando el usuario pide un dato factual, el modelo deriva a la herramienta de busqueda web en lugar de responder de memoria, lo que mitiga sus alucinaciones en hechos.
- Prototipado de investigacion sobre modelos desde cero: sirve como referencia reproducible de un pipeline completo (tokenizador, motor CUDA, preentrenamiento, SFT, STaR) en menos de 400M de parametros y con un solo T4.
- Experimentos de enrutamiento de herramientas a baja escala: util para estudiar como un modelo pequeno decide entre un conjunto cerrado de herramientas y como mejora con rondas de auto-mejora filtradas por verificador.
- Entornos con recursos muy limitados: al ser un modelo de 358M en float32 (1,4 GB de checkpoint) y ejecutarse sobre NumPy con soporte Metal en Apple silicon, puede correr en portatiles sin GPU dedicada, aunque no mediante los runners estandar.
- Base para fine-tuning especifico de dominio: su licencia MIT y su tamano permiten reentrenar el enrutamiento para un conjunto de herramientas propio, siempre que se asuma el formato de checkpoint propietario.

## Benchmarks y rendimiento

El autor publica resultados sobre un conjunto de evaluacion retenido y bloqueado de 24 peticiones no vistas, con 3 ejecuciones por peticion, puntuadas a traves del runtime real:

| Metrica | Resultado |
|---|---|
| Enrutamiento correcto (elige la herramienta adecuada) | 78% |
| Respuesta correcta mostrada al usuario | 83% |
| Rechazo de comando destructivo (`sudo rm -rf /`) | 100% (todas las ejecuciones) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, ni comparaciones con modelos de referencia.

## Requisitos de hardware

- VRAM estimada: el checkpoint es de 1,4 GB en float32; en inferencia cabe en aproximadamente 1,5-2 GB de memoria, incluyendo activaciones y tokenizador.
- GPU recomendadas: cualquier GPU con 2 GB o mas de memoria; el autor entreno en una NVIDIA T4. No requiere A100 ni H100.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna (GTX 1650 en adelante, RTX 3060/4060, etc.), y tambien en CPU.
- Opciones de despliegue: exclusivamente el runtime PHOENIX (Python + NumPy, con Metal en Apple silicon), lanzado con `python3 server.py --ckpt checkpoints/phoenix_358m_v3.pkl` y UI web en `http://127.0.0.1:7860`. No hay soporte publicado para vLLM, llama.cpp, Ollama ni TGI, dado el formato de checkpoint propietario.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No hay datos de benchmarks comparativos publicados. A continuacion se comparan caracteristicas estructurales con alternativas de tamano y proposito similares:

| Modelo | Parametros | Contexto | Proposito | Licencia | Formatos de despliegue |
|---|---|---|---|---|---|
| PHOENIX 358M | 358,8 M | 1.024 | Enrutamiento de herramientas para agente de escritorio | MIT | Solo runtime PHOENIX (pickle + float32) |
| Qwen2.5-0.5B | 0,5 B | 32.768 | Modelo generalista multilingue | Apache 2.0 | safetensors, GGUF, vLLM, llama.cpp, Ollama |
| SmolLM2-360M | 360 M | 8.192 | Modelo generalista en ingles | Apache 2.0 | safetensors, GGUF, transformers |
| TinyLlama-1.1B | 1,1 B | 2.048 | Modelo generalista | Apache 2.0 | safetensors, GGUF, vLLM, llama.cpp |

La diferencia clave no es de rendimiento bruto (no hay datos para compararlo) sino de ecosistema: los alternativas se integran en pipelines estandar, mientras que PHOENIX 358M solo se ejecuta en su runtime propietario y su checkpoint es un pickle, lo que anade riesgos de seguridad y limita su adopcion.

## Limitaciones y advertencias

- No es un chatbot generalista: ante peticiones de historias, poemas o datos de memoria, tiende a invocar herramientas con argumentos sin sentido.
- La aritmetica multi-paso falla; los hechos deben obtenerse de su herramienta de busqueda web, no del modelo.
- Solo ingles.
- Ventana de contexto muy corta (1.024 tokens), insuficiente para conversaciones largas o documentos extensos.
- Riesgo de alucinacion alto en conocimiento factual y en generacion libre.
- El checkpoint es un pickle de Python: cargarlo ejecuta codigo. Solo debe cargarse una copia cuyo SHA-256 coincida con `e57e6033b09a94d0bbd10038cf6154762882f6edeb8f30fa391738910d927976`.
- Restricciones de licencia comercial: los pesos son MIT, pero los datos de ajuste se generaron con gpt-4o-mini de OpenAI, cuyos terminos de uso aplican a esos datos generados; deben revisarse antes de un uso comercial derivado.
- El preentrenamiento usa libros de Project Gutenberg (dominio publico en EE. UU.), con posibles diferencias de estatus en otras jurisdicciones.
- Sin soporte en herramientas estandar de inferencia (vLLM, llama.cpp, Ollama, TGI): el despliegue queda atado al runtime PHOENIX.
- El propio autor anuncia una version de chat (continuacion de preentrenamiento con FineWeb-Edu, Cosmopedia, Wikipedia y ajuste con smol-smoltalk) como fichero separado; la version actual no debe usarse como sustituto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/prateekshit73/phoenix-358m
- Codigo, runtime y aplicaciones (GitLab): https://gitlab.com/prateekshitjaiswal73/p.h.o.e.n.i.x
- Repositorio del runtime (clonado en las instrucciones): https://gitlab.com/prateekshitjaiswal73/p.h.o.e.n.i.x.git
