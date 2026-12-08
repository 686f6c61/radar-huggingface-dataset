# nzgnzg73/llama_cpp_WebUI

## Resumen

`nzgnzg73/llama_cpp_WebUI` no es un modelo de lenguaje en sentido estricto, sino un repositorio que empaqueta una interfaz web (WebUI) construida sobre `llama.cpp` junto con binarios del servidor y referencias a distintos modelos GGUF multimodales. Lo publica el usuario independiente nzgnzg73 y su proposito es ofrecer un entorno llocal listo para ejecutar modelos de texto, imagen, audio y video a traves de `llama-server` y una interfaz Flask con un selector de modelos ("Llama Model Switcher").

El repositorio incluye binarios de `llama.cpp` para Windows (CPU x64 y CUDA 12.4), un script `model_switcher.py` basado en Flask que monitoriza CPU, RAM y GPU mediante `psutil` y `GPUtil`, y ejemplos de linea de comandos para lanzar modelos como Gemma-3-12B, Qwen3-VL-2B, Qwen2.5-Omni-7B, Llama-3.2-1B y Voxtral-Mini-3B. El tamano del repo es de 10,9 GB, lo que sugiere que incluye pesos o binarios pesados ademas de la propia interfaz.

Es relevante para desarrolladores que quieran montar un entorno local multimodal sin depender de frameworks Python pesados, usando directamente el ecosistema `llama.cpp` con soporte para proyecciones multimodales (mmproj). No obstante, conviene subrayar que no se trata de un modelo entrenado por el autor, sino de una coleccion de herramientas y configuraciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (contenedor de herramientas sobre llama.cpp; los modelos referenciados son transformers, VL y audio-texto) |
| Parametros totales | No disponible (depende del modelo cargado: 1B, 2B, 3B, 7B, 12B, 20B segun el ejemplo) |
| Parametros activos | No disponible |
| Longitud de contexto | Configurable via `--ctx-size`; ejemplos en la model card: 111192 y 8192 tokens |
| Tipos de cuantizacion | Q4_K_S, Q4_K_M, Q8_0, BF16, F16 (segun los GGUF referenciados) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (incluye mmproj en GGUF/F16/BF16 para proyecciones multimodales) |

## Arquitectura y entrenamiento

Este repositorio no entrena ningun modelo. Es un paquete de distribucion que agrupa: binarios de `llama.cpp` compilados para Windows (CPU x64 y CUDA 12.4), una WebUI en Flask (`model_switcher.py`) con monitorizacion de recursos via `psutil` y `GPUtil`, y scripts `.bat` de ejemplo para lanzar `llama-server` con distintos modelos y proyecciones multimodales.

Los modelos que aparecen en los ejemplos son de terceros y abarcan varias arquitecturas: Gemma-3 (vision-lenguaje), Qwen3-VL (vision-lenguaje), Qwen2.5-Omni (texto, audio y vision), Llama-3.2 combinado con Ultravox v0.5 (audio-texto) y Voxtral-Mini-3B (audio-texto). El uso de ficheros `mmproj` indica que la WebUI aprovecha la capacidad de `llama.cpp` para cargar un proyector multimodal separado del modelo base. No se documentan datos de entrenamiento, RLHF ni innovaciones propias del autor.

## Capacidades

- Servir modelos GGUF mediante `llama-server` con endpoint compatible con la API de OpenAI (por defecto en `127.0.0.1:8083` o `0.0.0.0:8005`).
- Interfaz web local para conversar con el modelo cargado.
- Selector de modelos (`model_switcher.py`) para cambiar entre GGUF sin reiniciar manualmente.
- Monitorizacion de CPU, RAM y GPU (via `GPUtil`) desde la propia interfaz.
- Soporte multimodal heredado de los modelos referenciados: imagen-texto (Gemma-3, Qwen3-VL), audio-texto (Qwen2.5-Omni, Llama-3.2 + Ultravox, Voxtral) y video-texto (segun los tags del repo).
- Configuracion de capas offload a GPU (`--n-gpu-layers`) y tamano de contexto (`--ctx-size`) por linea de comandos.
- Exposicion en red local (`--host 0.0.0.0`) para acceso desde otros dispositivos.
- No se documenta soporte explicito de tool calling, function calling ni agentes multi-paso; dependeria del modelo cargado y de la plantilla de chat configurada.

## Casos de uso

- Laboratorio local de modelos multimodales: un desarrollador puede probar rapidamente distintos modelos GGUF (Gemma-3, Qwen3-VL, Voxtral) desde una unica interfaz sin instalar frameworks Python pesados, cambiando de modelo con el selector integrado.
- Prototipado de asistentes de voz: cargando Voxtral-Mini-3B o Qwen2.5-Omni con su `mmproj`, se puede construir un asistente que transcriba y responda a audio en local, util para demos de transcripcion o dictado.
- Analisis de imagenes en local: con Gemma-3-12B-it o Qwen3-VL-2B y su proyector, se pueden hacer preguntas sobre capturas, diagramas o fotos sin enviar datos a la nube, apropiado para entornos con requisitos de privacidad.
- Despliegue en hardware modesto: los ejemplos indican configuraciones con 4 GB de VRAM (Gemma-3-12B Q4_K_S, Qwen3-VL-2B Q8_0) o incluso solo CPU con 10-25 GB de RAM, lo que permite probar modelos en portatiles o equipos sin GPU dedicada.
- Servidor domestico multiusuario: lanzando `llama-server` con `--host 0.0.0.0` se puede acceder desde otros equipos de la red local, util para un pequeño equipo que quiera compartir un unico modelo.
- Educacion y experimentacion: el `model_switcher.py` y los scripts `.bat` sirven como material didactico para entender como funciona `llama.cpp`, la carga de proyectores multimodales y la monitorizacion de recursos.
- Benchmark casero de cuantizaciones: al incluir variantes Q4_K_M, Q8_0, BF16 y F16 de varios modelos, permite comparar calidad y velocidad segun cuantizacion en el mismo equipo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada (segun los ejemplos de la model card):
  - Gemma-3-12B-it Q4_K_S: 4 GB de VRAM o 20 GB de RAM en CPU.
  - Qwen3-VL-2B-Instruct Q8_0: 4 GB de VRAM o 25 GB de RAM en CPU.
  - Qwen2.5-Omni-7B BF16 + mmproj F16 (2 GB): 8 GB de VRAM o 40 GB de RAM en CPU.
  - Llama-3.2-1B-Instruct Q4_K_M / Q8_0 + Ultravox mmproj: 10 GB de RAM en CPU.
- GPUs recomendadas: no se especifican modelos concretos; la build incluida es `llama-b7243-bin-win-cuda-12.4-x64`, por lo que se requiere una GPU NVIDIA con drivers compatibles con CUDA 12.4. Cualquier GPU consumer moderna (RTX 3060 en adelante) deberia bastar para los modelos pequeños en cuantizaciones Q4/Q8.
- Cabe en GPU consumer: si, segun los ejemplos (4-8 GB de VRAM para los modelos listados).
- Opciones de despliegue: `llama-server` (incluido), `llama.cpp` compilado, WebUI Flask propia. Compatible con cualquier cliente que hable la API de `llama.cpp`/OpenAI. No se mencionan vLLM, TGI ni Ollama, aunque los GGUF son compatibles con Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Herramienta | Tipo | Licencia | Modelos soportados | Interfaz | Notas |
|---|---|---|---|---|---|
| nzgnzg73/llama_cpp_WebUI | WebUI + binarios llama.cpp | Apache 2.0 | GGUF (texto, vision, audio) | Flask local | Enfoque Windows, selector de modelos y monitorizacion |
| Ollama | Runtime + CLI/API | MIT | GGUF | CLI y API | Ecosistema mas amplio, multiplataforma, sin WebUI propia |
| LM Studio | Aplicacion de escritorio | Propietaria (freeware) | GGUF | GUI | Mas pulido, pero cerrado |
| text-generation-webui (oobabooga) | WebUI | AGPL-3.0 | GGUF, transformers, ExLlama | Gradio | Mas funciones, pero mas pesado y con otra licencia |

No se dispone de datos de rendimiento para comparar numericamente; la comparacion es funcional.

## Limitaciones y advertencias

- No es un modelo entrenado: cualquier evaluacion de calidad depende del modelo GGUF que se cargue, no del repositorio en si.
- La model card esta escrita en un tono informal, con emojis e instrucciones mezcladas; no hay documentacion tecnica formal ni changelog.
- Solo se ofrecen binarios para Windows (CPU x64 y CUDA 12.4); usuarios de Linux o macOS tendran que compilar `llama.cpp` por su cuenta.
- El repositorio incluye binarios ejecutables de terceros: conviene verificar su procedencia antes de ejecutarlos en produccion.
- El servidor de ejemplo se expone en `0.0.0.0` sin autenticacion mencionada; no es apto para exponer directamente a Internet.
- Riesgo de alucinacion y sesgos: heredado del modelo cargado; no hay evaluaciones propias.
- Idiomas soportados: no documentados; dependera del modelo subyacente.
- Licencia Apache 2.0 permite uso comercial del repositorio, pero cada modelo GGUF cargado tiene su propia licencia (Gemma, Qwen, Llama, Mistral) que hay que respetar por separado; Llama y Gemma, por ejemplo, tienen terminos adicionales.
- No se documentan actualizaciones de seguridad ni soporte del autor.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/nzgnzg73/llama_cpp_WebUI
- GitHub del proyecto: https://github.com/nzgnzg73/llama_cpp_WebUI
- Canal de YouTube del autor: https://youtube.com/@NZG73
- Contacto del autor: nzgnzg73@gmail.com
- `llama.cpp` (dependencia principal): https://github.com/ggml-org/llama.cpp
