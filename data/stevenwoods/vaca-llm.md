# StevenWoods/vaca-llm

## Resumen

Vaca OS LLM es un paquete de archivos GGUF publicado por el usuario StevenWoods para su uso dentro de Vaca OS, un escritorio Linux. No es un modelo entrenado desde cero: agrupa un modelo de chat Qwen2.5-Coder-7B-Instruct con un ajuste de tono propio ("Vaca tone5"), un adaptador LoRA para comandos y verbos ("next5") y un modelo de visión SmolVLM2-256M con su proyector multimodal. Todo el conjunto se distribuye en formato GGUF para ejecutarse con llama.cpp.

El propósito es dotar al escritorio Vaca OS de un asistente local capaz de conversar, interpretar comandos en lenguaje natural y procesar imágenes de cámara o archivos. El repositorio ocupa 5,1 GB y contiene cuatro archivos: el modelo de chat cuantizado en Q4_K_M (4,4 GB), el LoRA (154 MB), el modelo de visión cuantizado en Q8_0 (167 MB) y el proyector multimodal (99 MB).

Su relevancia es limitada fuera del proyecto: el repositorio tiene 0 descargas y 1 like, no incluye resultados de benchmarks ni documentación técnica detallada, y el autor no publica detalles sobre el entrenamiento de los adaptadores. La licencia Apache-2.0 de los componentes base facilita su reutilización, pero la información disponible para evaluar su calidad es escasa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen2.5-Coder-7B-Instruct como base) + LoRA + modelo de visión SmolVLM2-256M |
| Parametros totales | No disponible (el modelo base es de 7B; el tamaño de pesos no debe inferirse del recuento sin verificar) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | 16384 tokens (configurado en el ejemplo de llama-server; no se especifica si es el máximo del modelo) |
| Tipos de cuantizacion | Q4_K_M (modelo de chat), Q8_0 (visión y proyector); LoRA en GGUF |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El componente principal es Qwen2.5-Coder-7B-Instruct, un transformer decoder-only de 7B parámetros especializado en código e instrucciones, cuantizado a Q4_K_M. Sobre él se aplica un adaptador LoRA denominado "next5-lora" orientado a comandos y verbos, y el autor menciona un ajuste de tono "Vaca tone5". No se publican datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF o DPO.

La parte multimodal se resuelve con SmolVLM2-256M-Video-Instruct (167 MB en Q8_0) junto con su proyector mmproj (99 MB en Q8_0), lo que permite procesar imágenes y vídeo de forma ligera. No se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto y conversación en inglés mediante el modelo base Qwen2.5-Coder-7B-Instruct.
- Generación y asistencia de código, dado que la base es un modelo Coder.
- Interpretación de comandos y verbos mediante el adaptador LoRA "next5".
- Procesamiento de imágenes y vídeo mediante SmolVLM2-256M (cámara, archivos de imagen).
- Ejecución local con llama.cpp y llama-server, con soporte de alias y carga de LoRA.
- Capacidad de contexto configurable hasta 16384 tokens en el ejemplo de despliegue.
- No se documenta soporte explícito de tool calling, function calling, modo de razonamiento ni agentes multi-paso.

## Casos de uso

- Asistente de escritorio local: el modelo se integra en Vaca OS para responder preguntas y ejecutar comandos en lenguaje natural mediante el LoRA de comandos y verbos, sin depender de la nube.
- Control por voz o cámara en el escritorio: el componente SmolVLM2-256M permite describir o interpretar imágenes capturadas por la cámara del equipo, con un coste de 266 MB en disco.
- Generación de código en el escritorio: al estar basado en Qwen2.5-Coder-7B-Instruct, puede asistir en la escritura de scripts y comandos de shell dentro del entorno Vaca OS.
- Despliegue en modo servidor: el instalador de Vaca OS permite que los equipos cliente usen el modelo alojado en un servidor Vaca sin descargar los archivos localmente.
- Automatización de tareas de sistema: el LoRA "next5" está orientado a comandos y verbos, lo que lo hace adecuado para traducir instrucciones del usuario en acciones del escritorio.
- Evaluación de un stack multimodal ligero: la combinación de un 7B cuantizado con un modelo de visión de 256M sirve como referencia para prototipos de asistencia local con requisitos de VRAM moderados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para el modelo de chat en Q4_K_M: aproximadamente 4,4 GB de pesos, más overhead de contexto; con 16384 tokens de contexto se recomienda al menos 6-8 GB de VRAM.
- VRAM adicional para visión: unos 266 MB (SmolVLM2-256M Q8_0 + proyector).
- GPU recomendadas: cualquier GPU con 8 GB o más de VRAM; una RTX 3060/4060 de 8 GB o superior debería ser suficiente para el modelo de chat. No se dispone de datos específicos para A100, H100 o RTX 4090.
- Cabe en GPU de consumo: sí, en tarjetas de 8 GB o más en Q4_K_M.
- Opciones de despliegue: llama.cpp y llama-server (documentados por el autor); no se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Vaca OS LLM (Qwen2.5-Coder-7B + LoRA) | 7B base | 16384 (configurado) | Apache-2.0 | GGUF en Hugging Face |
| Qwen2.5-Coder-7B-Instruct | 7B | 32768 (según documentación del modelo base) | Apache-2.0 | Hugging Face, GGUF, Ollama |
| SmolVLM2-256M-Video-Instruct | 256M | No disponible | Apache-2.0 | Hugging Face, GGUF |

Vaca OS LLM es esencialmente una distribución empaquetada de Qwen2.5-Coder-7B-Instruct con adaptadores propios y un modelo de visión ligero. Frente al Qwen2.5-Coder-7B-Instruct original, añade el ajuste de tono y el LoRA de comandos, pero carece de benchmarks públicos que demuestren mejoras. No se dispone de datos de rendimiento comparativo.

## Limitaciones y advertencias

- Solo soporta inglés según la model card; no hay evidencia de capacidades multilingües.
- No se publican benchmarks, por lo que el rendimiento real del ajuste de tono y del LoRA es desconocido.
- El repositorio tiene 0 descargas y 1 like, lo que indica una adopción prácticamente nula y ausencia de validación comunitaria.
- No se documentan detalles del entrenamiento de los adaptadores (datos, método, evaluación), lo que dificulta evaluar sesgos y alucinaciones.
- La licencia Apache-2.0 permite uso comercial de los componentes base, pero conviene verificar la procedencia y los términos de los adaptadores entrenados por el proyecto Vaca OS.
- El contexto de 16384 tokens aparece solo en el ejemplo de despliegue; no se confirma que sea el máximo soportado.
- No se documenta soporte de tool calling ni de agentes, lo que limita su uso en pipelines complejos.
- El tamaño de pesos no debe inferirse del recuento de parámetros sin verificar; los datos de VRAM son estimaciones basadas en el tamaño de los archivos.

## Enlaces

- Hugging Face: https://huggingface.co/StevenWoods/vaca-llm
- Dataset de la imagen del sistema: https://huggingface.co/datasets/StevenWoods/vaca-os
- Instalador (GitHub): https://github.com/Demorolled/vaca-os
- Modelo base: Qwen2.5-Coder-7B-Instruct (Apache-2.0)
- Modelo de visión: SmolVLM2-256M-Video-Instruct (Apache-2.0)
