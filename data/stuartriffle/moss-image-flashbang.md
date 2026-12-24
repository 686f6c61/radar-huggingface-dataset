# StuartRiffle/MOSS-Image-Flashbang

## Resumen

MOSS-Image-Flashbang es un paquete de pesos redistribuido por StuartRiffle del modelo de generacion texto-a-imagen OpenMOSS-Team/MOSS-Image-SFT, empaquetado especificamente para el motor de inferencia Flashbang, un servidor local compatible con la API de OpenAI para GPU NVIDIA. No se trata de un fine-tune ni de una variante entrenada por el autor del repo, sino de una reempaquetado de las cuantizaciones GGUF publicadas por Unsloth, junto con el codificador de texto, el autoencoder de imagenes y el tokenizador, todo dentro de un unico archivo ZIP sin compresion.

El modelo base MOSS-Image es un modelo de difusion texto-a-imagen desarrollado por OpenMOSS (Universidad de Fudan, Shanghai Innovation Institute y MOSI Intelligence), publicado bajo licencia Apache 2.0. El paquete incluye ademas una LoRA de destilacion opcional (rank 8, 36 MB) que reduce la generacion de 28 pasos con guidance a 4 pasos sin guidance, derivada del trabajo de akhaliq MOSS-Image-SFT-4-steps v2.0.

Su relevancia radica en que ofrece una via de despliegue local y autocontenida en GPUs NVIDIA, con dos niveles de cuantizacion (Q4 y Q8) y una arquitectura de inferencia acelerada por destilacion, aunque con la restriccion importante de que solo funciona con el motor Flashbang.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion texto-a-imagen (transformer de difusion + codificador de texto Qwen3.5 9B + VAE FLUX.2) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4 (Q4_K_XL) y Q8 (Q8_0) del transformer; codificador de texto Qwen3.5-9B cuantizado a GGUF |
| Idiomas soportados | no disponible (prompts en lenguaje natural, probablemente multilingue por el codificador Qwen3.5) |
| Licencia | Apache 2.0 |
| Formato de pesos | Paquetes ZIP `.flashbang.zip` con tensores GGUF del transformer, codificador de texto, VAE y tokenizador; LoRA en safetensors |

## Arquitectura y entrenamiento

El modelo base MOSS-Image-SFT sigue una arquitectura de difusion texto-a-imagen compuesta por tres componentes: un transformer de difusion que genera las imagenes, un codificador de texto basado en Qwen3.5 9B que procesa los prompts, y un autoencoder de imagenes (VAE) tomado de FLUX.2 (Black Forest Labs). Los pesos del transformer fueron cuantizados a GGUF por Unsloth AI, y Flashbang los empaqueta tal cual junto con el codificador de texto y el VAE en un unico archivo ZIP.

El paquete incorpora una LoRA de destilacion (rank 8, 36 MB) derivada de akhaliq/MOSS-Image-SFT-4-steps v2.0, recortada por la herramienta `tool/lora_cut.py` de Flashbang. Esta LoRA permite generar imagenes en 4 pasos sin guidance en lugar de los 28 pasos con guidance del modelo original, manteniendo una nitidez comparable segun el autor. No se dispone de informacion sobre el numero de tokens, composicion del dataset ni si hubo RLHF/DPO en el entrenamiento del modelo base.

## Capacidades

- Generacion de imagenes a partir de prompts de texto (text-to-image).
- Inferencia acelerada mediante LoRA de destilacion: 4 pasos sin guidance frente a 28 pasos con guidance.
- Dos niveles de cuantizacion (Q4 y Q8) para ajustar el uso de VRAM.
- Compatibilidad con la API de OpenAI a traves del servidor Flashbang.
- Capacidad experimental de "Residual view": visualizacion del estado interno del codificador de texto Qwen3.5 9B mientras genera, con mapas lineales (bf16) para proyectar estados de otros modelos (Qwen3.8 27B, Qwen3.8 Flash Next, Qwen4 35B A3B, Mistral 5 Nano, Inkling 2 Mini, GLM 5.3 Flash, DeepSeek V4.1 Flash, Muse Glimmer 1.5) sobre el espacio del 9B.
- Soporte multilingue probable a traves del codificador Qwen3.5, aunque no se detalla en la informacion disponible.
- No se mencionan capacidades de tool calling, agentes, vision de entrada ni audio.

## Casos de uso

- Generacion local de imagenes en estaciones de trabajo con GPU NVIDIA: el paquete Q4 o Q8 se carga en Flashbang y permite generar imagenes desde prompts sin depender de servicios en la nube, con la LoRA de 4 pasos reduciendo la latencia por imagen.
- Prototipado rapido de conceptos visuales: con la LoRA de destilacion (4 pasos sin guidance) se pueden iterar prompts en segundos, adecuado para exploracion creativa y diseno de conceptos.
- Integracion en pipelines con API compatible OpenAI: al exponer Flashbang una API compatible con OpenAI, el modelo se puede integrar en aplicaciones existentes que ya consuman ese formato, sin reescribir el cliente.
- Investigacion sobre representaciones internas de modelos: la "Residual view" experimental permite visualizar el estado interno del codificador Qwen3.5 9B mientras responde, util para estudiar como el modelo interpreta prompts.
- Generacion de imagenes en entornos con requisitos de privacidad: al ejecutarse localmente, los prompts y las imagenes no salen de la maquina, adecuado para contenido sensible.
- Evaluacion comparativa de cuantizaciones: al ofrecer Q4 y Q8 del mismo modelo base, permite medir el impacto de la cuantizacion en calidad y velocidad en un entorno controlado.
- Despliegue en servidores con GPU de gama alta para generacion de imagenes por lotes: el rendimiento y la capacidad de paralelizacion dependen de Flashbang y de la GPU disponible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El repo ocupa 25.7 GB en total (incluye ambos paquetes Q4 y Q8, el codificador de texto, el VAE y la LoRA), por lo que la VRAM necesaria depende del paquete cargado (Q4 o Q8) y del codificador Qwen3.5 9B.
- GPU recomendadas: no disponible. El autor indica que Flashbang es un servidor para GPU NVIDIA, sin especificar modelos concretos.
- Cabe en GPU consumer: no disponible; no se confirma ni descarta.
- Opciones de despliegue: exclusivamente Flashbang (version posterior a 0.14.1; en Windows, instalador desde la pagina de releases). No son GGUFs estandar y otros motores (llama.cpp, vLLM, Ollama, TGI) no pueden cargarlos.
- Latencia y throughput estimados: no disponible. La LoRA de destilacion reduce de 28 pasos con guidance a 4 pasos sin guidance, lo que implica una aceleracion significativa, pero no se aportan cifras de latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| MOSS-Image-Flashbang (este) | no disponible | no disponible | Apache 2.0 | Solo Flashbang | Reempaquetado de MOSS-Image-SFT en Q4/Q8 con LoRA de 4 pasos |
| OpenMOSS-Team/MOSS-Image-SFT | no disponible | no disponible | Apache 2.0 | Hugging Face (modelo base) | Modelo original sin empaquetar para Flashbang |
| unsloth/MOSS-Image-SFT-GGUF | no disponible | no disponible | Apache 2.0 | Hugging Face | Cuantizaciones GGUF estandar (UD-Q4_K_XL, Q8_0) del mismo modelo base |
| akhaliq/MOSS-Image-SFT-4-steps | no disponible | no disponible | Apache 2.0 | Hugging Face | LoRA de destilacion a 4 pasos (v2.0) |

## Limitaciones y advertencias

- Los paquetes solo son cargables por el motor Flashbang; no son GGUFs estandar y otros motores no pueden usarlos.
- No es un producto oficial de OpenMOSS: es un reempaquetado de terceros.
- La LoRA de destilacion se aplica por defecto hasta que se desactiva; puede afectar al estilo o fidelidad respecto al modelo original de 28 pasos.
- El modelo base es un modelo de difusion texto-a-imagen; no se documentan capacidades de razonamiento, codigo, tool calling ni agentes.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion visual, limitaciones de idioma ni composicion del dataset de entrenamiento.
- La "Residual view" es una funcionalidad experimental y los mapas lineales solo estan disponibles para un conjunto limitado de modelos.
- Requiere GPU NVIDIA y una version de Flashbang posterior a 0.14.1; en Windows, el instalador esta en la pagina de releases.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/StuartRiffle/MOSS-Image-Flashbang
- Modelo base: https://huggingface.co/OpenMOSS-Team/MOSS-Image-SFT
- Cuantizaciones GGUF de Unsloth: https://huggingface.co/unsloth/MOSS-Image-SFT-GGUF
- LoRA de 4 pasos de akhaliq: https://huggingface.co/akhaliq/MOSS-Image-SFT-4-steps
- Motor Flashbang (GitHub): https://github.com/StuartRiffle/Flashbang
- Pagina de releases de Flashbang: https://github.com/StuartRiffle/Flashbang/releases
