# vincespeed/llm-runner-aio

## Resumen

LLM Runner AIO es un paquete de distribución todo en uno (AIO) para ejecutar modelos de lenguaje en local sobre Windows, publicado por el usuario vincespeed en Hugging Face bajo licencia MIT. No se trata de un modelo entrenado desde cero, sino de un repositorio que agrupa pesos en formato GGUF de varios modelos base (Qwen3.6-35B-A3B, Qwen3.8-27B, Gemma 4 en variantes 26B, 31B y E4B, Ling-3.0-tiny, entre otros) junto con una aplicación de escritorio que automatiza su descarga, configuración e inferencia mediante llama.cpp.

El problema que resuelve es la fricción de despliegue: instalar y configurar llama.cpp, Open WebUI, SearXNG y un servidor de búsqueda privada requiere manejar dependencias de Python, CUDA, Vulkan y perfiles de memoria. LLM Runner AIO encapsula todo ello en un ejecutable de aproximadamente 2,3 GB que detecta la GPU, selecciona el perfil de VRAM adecuado y descarga únicamente los modelos compatibles.

Es relevante ahora porque combina modelos MoE de última generación (Qwen3.6-35B-A3B, con 35B parámetros totales y 3B activos) con infraestructura de agentes y búsqueda web local, orientada a desarrolladores que quieren un stack de IA privado sin depender de APIs externas. El repositorio ocupa 117,9 GB y agrupa pesos de múltiples modelos, no un único artefacto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Repositorio contenedor de pesos GGUF (modelos transformer MoE y dense subyacentes); aplicacion wrapper sobre llama.cpp |
| Parametros totales | Variable segun el modelo incluido: Qwen3.6-35B-A3B (35B), Qwen3.8-27B (27B), Gemma 4 31B, Gemma 4 26B, Gemma 4 E4B, Ling-3.0-tiny |
| Parametros activos | Qwen3.6-35B-A3B: 3B (MoE); Gemma 4 26B-A4B: 4B (MoE); resto dense |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | GGUF (incluye variantes QAT Q4_0 para Gemma 4 26B-A4B); resto de niveles no especificados |
| Idiomas soportados | Ingles, turco, frances, aleman, japones, chino, espanol, portugues |
| Licencia | MIT |
| Formato de pesos | GGUF (con soporte de MMProj para vision y modelos draft para decodificacion especulativa) |

## Arquitectura y entrenamiento

El repositorio no documenta un proceso de entrenamiento propio: es un agregador de pesos ya entrenados por terceros (Qwen, Google, inclusionAI) empaquetados en GGUF para inferencia con llama.cpp. Los modelos subyacentes son transformers, con mezcla de arquitecturas MoE (Qwen3.6-35B-A3B con 3B activos, Gemma 4 26B-A4B con 4B activos) y dense (Qwen3.8-27B, Gemma 4 31B, Gemma 4 E4B, Ling-3.0-tiny). Los detalles de dataset, número de tokens y alineación (RLHF/DPO) corresponden a las model cards originales de cada modelo base y no se reproducen en este repositorio.

La innovación técnica del paquete está en la capa de orquestación: detección automática de hardware por perfiles de VRAM (4, 6, 8, 10, 12, 16, 24 y 32 GB), descarga selectiva de modelos compatibles con la GPU detectada, decodificación especulativa con modelos draft (DFlash2 en el perfil de 16 GB para Qwen3.8-27B), binarios precompilados de llama.cpp para CUDA 13 y Vulkan, y perfiles de chat, visión y coding preajustados para Qwen y Gemma con el objetivo de maximizar la velocidad de tokens y evitar bucles de formato en herramientas de código.

## Capacidades

- Generación de texto y razonamiento con los modelos Qwen y Gemma incluidos.
- Generación de código, con perfiles específicos optimizados para agentes de coding (Pi Coding) y parámetros ajustados para evitar problemas de formato y bucles de contexto.
- Visión, mediante los perfiles con MMProj (Gemma 4 26B, entre otros).
- Tool calling y function calling, a través de la integración con Open WebUI y funciones precargadas (EasySearch, exportación a PDF/Excel/DOCX, toggle de thinking, métricas pp/tg).
- Búsqueda web privada local mediante SearXNG y Vane Search preconfigurados.
- Generación de imagen y vídeo local opcional con Wan2GP (servicio integrado, puerto 7860 por defecto).
- Capacidades multilingües en ocho idiomas (en, tr, fr, de, ja, zh, es, pt).
- Modo de razonamiento con etiquetas think, activable mediante toggle en la interfaz.
- Descarga remota de razonamiento a otra máquina de la red local (Remote LLM mode) para el asistente Deepy.

## Casos de uso

- Despliegue de un stack de IA privado en estación de trabajo Windows: un desarrollador descarga el ejecutable, ejecuta `run.bat` y obtiene Open WebUI, llama.cpp y SearXNG configurados sin tocar ficheros INI, con el modelo elegido automáticamente según su VRAM.
- Asistencia de código en local con agentes: Pi Coding, un arnés de agente mínimo, se instala preconfigurado y usa los perfiles de Qwen y Gemma ajustados para velocidad de tokens y estabilidad de formato, adecuado para tareas de edición multi-archivo sin enviar código a la nube.
- Búsqueda web con privacidad: SearXNG y Vane Search permiten consultar la web desde el chat sin exponer las consultas a motores comerciales, útil en entornos con requisitos de confidencialidad.
- Prototipado con múltiples modelos en una sola GPU: el gestor de modelos de la GUI permite añadir, editar o eliminar modelos y comprobar la salud de las URLs de descarga, lo que facilita comparar Qwen3.6-35B-A3B, Qwen3.8-27B y Gemma 4 26B sobre el mismo hardware.
- Generación de vídeo e imagen local: el servicio Wan2GP se instala desde la pestaña System, detecta la generación de GPU (NVIDIA GTX 10xx-RTX 50xx, AMD RX 6xxx/7xxx/9xxx/APU, Intel Arc) e instala el paquete correspondiente, útil para creadores que quieren inferencia de difusión sin cloud.
- Evaluación de modelos MoE con presupuesto de VRAM limitado: con 4-6 GB de VRAM y 32 GB de RAM se puede ejecutar Qwen3.6-35B-A3B o Gemma 4 26B, lo que permite probar arquitecturas MoE grandes en portátiles o GPUs de gama de entrada.
- Aceleración mediante decodificación especulativa: en el perfil de 16 GB, Qwen3.8-27B se ejecuta con un draft DFlash2 para aumentar la velocidad de generación, útil en tareas interactivas de chat o coding donde la latencia importa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: desde 4 GB para los perfiles mínimos (Gemma 4 E4B, Qwen3.5-4B, Ling-3.0-tiny, MiniCPM5-2B, Spark-X2.5-4B con 16 GB de RAM) hasta 32 GB para Qwen3.8-27B y Gemma 4 31B.
- Perfiles documentados por el autor: 4/6 GB VRAM con 32 GB RAM (Qwen3.6-35B-A3B, Gemma 4 26B, Gemma 4 E4B); 8-12 GB (añade Qwen3.8-27B); 16 GB (Qwen3.8-27B con draft DFlash2); 24 GB (Qwen3.8-27B, Gemma 4 26B); 32 GB (Qwen3.8-27B, Gemma 4 31B).
- GPU compatibles: binarios precompilados para CUDA 13 y Vulkan; Wan2GP soporta NVIDIA GTX 10xx a RTX 50xx, AMD RX 6xxx/7xxx/9xxx/APU e Intel Arc.
- Cabe en GPU de consumo: sí, desde 4 GB de VRAM para los modelos pequeños y desde 8-12 GB para Qwen3.8-27B en cuantización GGUF.
- Opciones de despliegue: llama.cpp (incluido y preconfigurado), Open WebUI como frontend, SearXNG para búsqueda, Pi Coding como arnés de agente, Wan2GP para difusión, Vane Search.
- Latencia y throughput: no disponibles de forma numérica; el autor menciona optimización de velocidad de tokens mediante perfiles ajustados y decodificación especulativa, sin cifras publicadas.
- Requisitos de software: Node.js y Python 3.11 instalados; el ejecutable gestiona el resto en un entorno virtual local.

## Comparativa con modelos similares

| Aspecto | LLM Runner AIO | Ollama | LM Studio | text-generation-webui |
|---|---|---|---|---|
| Naturaleza | Paquete AIO con pesos GGUF y app Windows | Runtime de inferencia con catálogo de modelos | App de escritorio con catálogo de modelos | Interfaz web para múltiples backends |
| Modelos incluidos | Qwen3.6-35B-A3B, Qwen3.8-27B, Gemma 4 26B/31B/E4B, Ling-3.0-tiny | Descarga bajo demanda | Descarga bajo demanda | Descarga bajo demanda |
| Búsqueda web integrada | Sí (SearXNG, Vane Search) | No | No | No |
| Generación de vídeo | Sí (Wan2GP opcional) | No | No | No |
| Decodificación especulativa | Sí (draft DFlash2 en perfil 16 GB) | Parcial | Parcial | Parcial |
| Licencia | MIT | MIT | Propietaria | AGPL-3.0 |
| Plataforma | Windows | Multiplataforma | Multiplataforma | Multiplataforma |

## Limitaciones y advertencias

- No es un modelo entrenado: los benchmarks y capacidades reales dependen de cada modelo base incluido, no del repositorio contenedor.
- Sesgos conocidos: no documentados en la información disponible; heredados de los modelos base de Qwen, Google e inclusionAI.
- Riesgo de alucinación: presente como en cualquier LLM; el autor menciona ajustes para evitar bucles de contexto en herramientas de coding, pero no cuantifica la tasa de error.
- Limitaciones de contexto e idioma: la longitud de contexto no se especifica en la información disponible; los idiomas listados son ocho, sin garantía de calidad homogénea en todos ellos.
- Restricciones de licencia: el repositorio es MIT, pero los pesos de los modelos base pueden tener licencias propias (Qwen, Gemma) que conviene revisar antes de uso comercial.
- Dependencia de Windows: la aplicación está diseñada para Windows con `run.bat` y ejecutable `.exe`; no se documenta soporte para Linux o macOS.
- Requisitos de software externos: Node.js y Python 3.11 deben estar instalados previamente.
- Tamaño del repositorio: 117,9 GB, lo que implica requisitos de disco y ancho de banda considerables si se descarga completo.
- Estado del proyecto: 0 descargas y 1 like en el momento de la consulta, lo que sugiere adopción muy limitada y ausencia de validación comunitaria independiente.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/vincespeed/llm-runner-aio
- Página de descarga de la aplicación: https://aihublocal.com/llm-runner-aio
- Configuraciones comunitarias de LLM: https://aihublocal.com/llm/configs
- Sitio web principal: https://aihublocal.com
- Open WebUI: https://github.com/open-webui/open-webui
- llama.cpp: https://github.com/ggml-org/llama.cpp
- SearXNG: https://github.com/searxng/searxng
- Pi Coding: https://github.com/earendil-works/pi
- Vane Search: https://github.com/ItzCrazyKns/Vane
- Wan2GP: https://github.com/deepbeepmeep/Wan2GP
