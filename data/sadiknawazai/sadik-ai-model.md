# SadikNawazAI/sadik-ai-model

## Resumen

SADIK AI 4B es un paquete listo para ejecutar en local construido por Sadik Nawaz a partir de Qwen3.5-4B-Base, el modelo de Qwen (Alibaba). No se trata de un modelo entrenado desde cero: los pesos son una cuantizacion GGUF Q4_K_M sin modificar del modelo base Apache-2.0 de Qwen, empaquetada junto con un system prompt propio, un Modelfile de Ollama, scripts de arranque, un Dockerfile, un docker-compose con Open WebUI y un notebook de Colab. El valor anadido es la ergonomia: un unico fichero de 2,6 GB y un comando para los runtimes locales mas habituales, sin necesidad de clave de API ni entorno Python.

El modelo subyacente tiene 4.205.751.296 parametros (aproximadamente 4,2 mil millones) y es un transformer denso con capacidades de razonamiento: Qwen3.5 genera una traza de pensamiento oculta que el paquete desactiva por defecto mediante `--think=false` o `--reasoning off`, de modo que las respuestas llegan directas. La ventana de contexto practica que documenta el autor es de 4096 tokens, valor con el que se configuran llama.cpp, LM Studio y vLLM en los ejemplos.

Es relevante ahora porque demuestra un patron de distribucion cada vez mas comun: tomar un modelo abierto de referencia, cuantizarlo a Q4_K_M y publicar un paquete reproducible para Ollama, LM Studio, llama.cpp, Docker y vLLM. La ficha siguiente describe tanto el modelo base como el paquete resultante, distinguiendo lo que es ingenieria de Qwen de lo que es empaquetado de Sadik Nawaz.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen3.5-4B-Base); el paquete incluye solo el decodificador de texto |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 4096 tokens en la configuracion documentada del paquete (contexto nativo del base no disponible) |
| Tipos de cuantizacion | Q4_K_M (unico fichero publicado, 2,6 GB) |
| Idiomas soportados | en, hi, zh, ja, de (segun la model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (`sadik-ai-q4_k_m.gguf`); el base original en safetensors |
| Modelo base | Qwen/Qwen3.5-4B-Base |
| Tamano del repositorio | 2,6 GB |
| Libreria | gguf |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3.5-4B-Base, un transformer denso de unos 4,2 mil millones de parametros desarrollado por Qwen. La model card del paquete no detalla la composicion del dataset de entrenamiento, el numero de tokens vistos ni si hubo fases de RLHF o DPO; esos datos corresponden al modelo base y no se reproducen aqui. Lo que si se sabe por la propia model card es que Qwen3.5 es un modelo de razonamiento: puede emitir una traza de pensamiento antes de la respuesta final, controlable mediante el flag `think` en Ollama, `--reasoning off` en llama.cpp o `enable_thinking` en vLLM.

La contribucion del paquete es puramente de empaquetado: cuantizacion Q4_K_M del base (sin modificacion de pesos), system prompt propio en el Modelfile, y scripts para Ollama, LM Studio, llama.cpp, Docker con Open WebUI, Colab y un wrapper FastAPI compatible con la API de OpenAI. La model card advierte explicitamente de que el encoder de vision del modelo multimodal original no esta incluido, por lo que el paquete es solo texto. Tambien advierte de que la ruta GGUF de Qwen3.5 en vLLM es experimental y de que este fichero concreto no se ha probado en GPU con vLLM; las rutas probadas son Ollama y llama.cpp.

## Capacidades

- Generacion de texto conversacional multi-turno, con historial mantenido por el propio runtime o por `inference.py`.
- Razonamiento con traza de pensamiento opcional (etiquetas think), desactivable para respuestas directas.
- Capacidades multilingues declaradas en ingles, hindi, chino, japones y aleman.
- Servido a traves de API compatible con OpenAI (llama-server, wrapper FastAPI sobre Ollama, vLLM experimental).
- Integracion con Open WebUI mediante el docker-compose incluido.
- Ejecucion en CPU o GPU; el notebook de Colab funciona en runtime gratuito de CPU y es mas rapido en T4.
- No incluye vision, audio ni tool calling documentado en la informacion disponible.

## Casos de uso

- Asistente local sin conexion: el paquete arranca con `ollama run` y no requiere clave de API ni cuenta en la nube, adecuado para entornos con requisitos de privacidad o sin conectividad.
- Prototipado rapido de chatbots: el wrapper FastAPI expone `http://localhost:8000/v1` como base URL compatible con OpenAI, lo que permite conectar clientes existentes sin cambiar codigo.
- Despliegue en estaciones de trabajo con GPU de consumo: el GGUF Q4_K_M de 2,6 GB cabe en GPUs consumer y se sirve con llama.cpp o LM Studio a contexto 4096.
- Demostraciones educativas: el notebook de Colab instala Ollama, descarga el GGUF y ofrece celdas de chat, util para talleres y clases sin infraestructura propia.
- Entornos dockerizados: el docker-compose levanta llama.cpp y Open WebUI en `localhost:3000` con el modelo descargado en un volumen, apropiado para equipos que ya usan contenedores.
- Evaluacion de modelos de razonamiento pequenos: activando la traza de pensamiento se puede comparar el comportamiento del modelo con y sin razonamiento sobre las mismas preguntas.
- Generacion de texto multilingue en ingles, hindi, chino, japones y aleman para tareas de redaccion o traduccion asistida de baja criticidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el fichero Q4_K_M ocupa 2,6 GB; con overhead de contexto a 4096 tokens se puede asumir un uso en torno a 3-4 GB en GPU, aunque no se han publicado mediciones oficiales.
- GPU recomendadas: no hay recomendaciones oficiales en la model card. Por tamano, cualquier GPU consumer con 6 GB o mas de VRAM deberia poder cargarlo; el notebook menciona una T4 como opcion mas rapida que CPU.
- CPU: funciona en CPU segun la model card (Docker y Colab con runtime de CPU), con latencia mayor que en GPU.
- Opciones de despliegue: Ollama (ruta recomendada y probada), LM Studio, llama.cpp (`llama-cli` y `llama-server`), Docker con llama.cpp y Open WebUI, Google Colab, vLLM con `vllm-gguf-plugin` (experimental, no probado en GPU para este fichero) y wrapper FastAPI sobre Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| SADIK AI 4B (este) | 4,2 B | 4096 (configurado) | GGUF Q4_K_M | Apache-2.0 | Paquete listo para ejecutar sobre Qwen3.5-4B-Base |
| Qwen3.5-4B-Base | 4,2 B | no disponible | safetensors | Apache-2.0 | Modelo original de Qwen, multimodal; el paquete omite el encoder de vision |
| Alternativas de ~4B en GGUF | no disponible | no disponible | GGUF | variable | No se dispone de datos verificados en la informacion proporcionada |

## Limitaciones y advertencias

- No es un modelo entrenado por Sadik Nawaz: son pesos de Qwen3.5-4B-Base cuantizados sin modificar. Cualquier merito o defecto del modelo base aplica integramente.
- Solo texto: el encoder de vision del modelo original no esta incluido, por lo que no hay capacidades multimodales.
- Sin `--think=false` o `--reasoning off`, el modelo puede consumir toda la respuesta en la traza de pensamiento y devolver una respuesta vacia; es el fallo mas probable en integraciones nuevas.
- Contexto practico limitado a 4096 tokens en la configuracion documentada; no se indica el contexto nativo del base.
- La ruta vLLM es experimental y no se ha probado con este fichero concreto en GPU; para produccion se recomienda Ollama o llama.cpp.
- No hay datos publicados de benchmarks, sesgos, tasas de alucinacion ni evaluaciones de seguridad en la informacion disponible.
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar los terminos del modelo base de Qwen por si anaden condiciones adicionales.
- El modelo tiene 4,2 B de parametros: no es adecuado para tareas que requieran razonamiento profundo o conocimiento factual extenso sin verificacion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/SadikNawazAI/sadik-ai-model
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Demo en Spaces: https://huggingface.co/spaces/SadikNawazAI/sadik-ai
- Coleccion de modelos SADIK AI: https://huggingface.co/collections/SadikNawazAI/sadik-ai-portable-local-models-6b1a5e75bf53a610288ea1ad
- Notebook de Colab: https://huggingface.co/SadikNawazAI/sadik-ai-model/blob/main/SADIK_AI_Colab.ipynb
- Google Colab: https://colab.research.google.com
