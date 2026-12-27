# Xylolabs/Sico-GUI-2B-MLX-4bit

## Resumen

Sico-GUI-2B-MLX-4bit es una cuantizacion en 4 bits, en formato MLX, del modelo multimodal microsoft/Sico-GUI-2B, publicada por Xylolabs para su uso en Apple Silicon con las librerias `mlx-lm` y `mlx-vlm`. El modelo original es un agente GUI multimodal de 2.000 millones de parametros desarrollado por Microsoft dentro del proyecto Sico, disenado para operar telefonos Android observando capturas de pantalla y emitiendo acciones estructuradas (tap, type, scroll, navigate, answer) en formato JSON etiquetado en XML. Derivado de Qwen3.5-2B mediante siete rondas de co-evolucion datos-modelo, es relevante porque permite ejecutar un agente GUI de extremo a extremo en hardware de consumo Apple con un peso de 1,88 GB.

La cuantizacion ha sido realizada con el metodo OBS por Xylolabs, manteniendo el codificador visual en BF16, y publicada bajo licencia MIT. Esta ficha documenta la variante cuantizada, no el modelo base de Microsoft.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder-only multimodal (imagen + texto -> texto), familia Qwen3.5 |
| Parametros totales | 2B (segun model card del modelo base) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | 262.144 tokens (modelo base) |
| Tipos de cuantizacion | 4-bit (OBS) disponible; la familia Xylolabs publica tambien 3-bit, 6-bit y 8-bit |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX), repo de 1,9 GB |

## Arquitectura y entrenamiento

El modelo base Sico-GUI-2B es un decoder-only multimodal de 2B parametros derivado de Qwen/Qwen3.5-2B, con un codificador visual que acepta capturas de pantalla y un decoder de lenguaje que produce un bloque de razonamiento y un resumen de paso seguidos de un bloque de tool-call con una accion JSON etiquetada en XML. Fue entrenado entre octubre y diciembre de 2026 en 8 x NVIDIA H20 durante 3,2 dias repartidos en siete rondas de co-evolucion datos-modelo, donde las trayectorias generadas por un modelo mas fuerte alimentan los grafos de maquina de estados (SMG) de cada aplicacion y generan nuevas tareas de entrenamiento. Se desconoce el numero exacto de tokens de entrenamiento y la composicion del dataset.

La variante cuantizada aplica cuantizacion 4-bit por el metodo OBS (Xylolabs Tensix/BFP-GPTQ) sobre los pesos lineales y deja el codificador visual en BF16. Segun la model card, la evaluacion se realizo sobre NVIDIA H200 des-cuantizando los pesos MLX al modelo PyTorch y comparandolo con BF16 en WikiText-2, chat de texto plano y texto reservado: la cuantizacion 4-bit obtiene KL de 0,044413 en WikiText-2 con un 88,77 % de acuerdo top-1 y KL de 0,045332 con 89,16 % top-1 en texto reservado.

## Capacidades

- Generacion de acciones GUI estructuradas a partir de capturas de pantalla de Android (tap, type, scroll, navigate, answer).
- Entrada conversacional multimodal texto + imagen (pipeline image-text-to-text).
- Emision de un bloque de razonamiento y resumen de paso antes de la accion, con el bloque de tool-call etiquetado en XML.
- Soporte de tool calling / function calling mediante el esquema JSON de acciones.
- Razonamiento multi-paso orientado a agentes, con resumen de pasos previos como contexto de entrada.
- Ventana de contexto de hasta 262.144 tokens en el modelo base, util para historiales largos de interaccion.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Automatizacion de pruebas de apps Android: el modelo actua como agente que, dada una captura de pantalla, emite la accion siguiente (tap, type, scroll) y puede encadenarse como oraculo en un harness de pruebas end-to-end.
- Asistentes de accesibilidad por voz: convertido en un agente que traduce instrucciones de usuario en acciones sobre la interfaz para personas con dificultades motoras, usando la captura de pantalla como unica observacion.
- Ejecucion local de agentes moviles en macOS: al ser pesos MLX 4-bit de 1,88 GB, permite desarrollo y depuracion de agentes Android en un MacBook sin GPU dedicada.
- Investigacion en co-evolucion datos-modelo: permite reproducir y extender el bucle SMG + trayectorias usando un modelo base cuantizado y ligero.
- Prototipado de agentes GUI en pipelines `mlx-lm`/`mlx-vlm`: carga en una sola llamada `mlx_lm.generate` o en `mlx-vlm` para evaluar prompt y esquema de acciones.
- Rellenado de formularios y extraccion de informacion desde pantallas Android: el agente lee el texto renderizado en la captura y emite acciones `type` con los valores extraidos.

## Benchmarks y rendimiento

Resultados publicados por Xylolabs sobre NVIDIA H200, des-cuantizando los pesos MLX al modelo PyTorch y comparando con BF16:

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat texto plano KL | Texto reservado KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs 4-bit | 1,88 GB | 0,044413 | 88,77 % | 0,064657 | 0,045332 | 89,16 % |
| Xylolabs MLX 3-bit | 1,75 GB | 0,135475 | 81,45 % | 0,194375 | 0,135396 | 81,19 % |
| Xylolabs MLX 6-bit | 2,19 GB | 0,005921 | 95,31 % | 0,006376 | 0,006089 | 95,29 % |
| Xylolabs MLX 8-bit | 2,66 GB | 0,001369 | 97,77 % | 0,001343 | 0,001313 | 97,94 % |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni de evaluaciones especificas de tareas GUI (tasa de exito Android) en la informacion disponible.

## Requisitos de hardware

- VRAM/unified memory estimada: 1,88 GB de pesos en memoria, mas overhead de activaciones y KV-cache; con contexto largo de hasta 262.144 tokens el KV-cache puede crecer considerablemente. No se detalla en la informacion disponible.
- GPU recomendadas: Apple Silicon (M-series) es el objetivo por ser formato MLX. Para la evaluacion de precision se uso NVIDIA H200; el modelo base se entreno con NVIDIA H20.
- En GPU de consumo: no hay datos para NVIDIA consumer; en Apple Silicon cabe en cualquier Mac con memoria unificada de 8 GB o superior, aunque para contexto muy largo conviene 16 GB o mas.
- Opciones de despliegue: `mlx-lm` (ejemplo `mlx_lm.generate --model Xylolabs/Sico-GUI-2B-MLX-4bit --prompt "Hello"`) y `mlx-vlm` (repositorio Neywa-Labs/mlx-vlm). No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

Comparacion entre las cuantizaciones de este mismo modelo:

| Modelo | Tamano | WikiText-2 KL | top-1 | Disponibilidad |
|---|---:|---:|---:|---|
| Sico-GUI-2B-MLX-4bit (este) | 1,88 GB | 0,044413 | 88,77 % | MLX, MIT |
| Sico-GUI-2B-MLX-3bit | 1,75 GB | 0,135475 | 81,45 % | MLX, MIT |
| Sico-GUI-2B-MLX-6bit | 2,19 GB | 0,005921 | 95,31 % | MLX, MIT |
| Sico-GUI-2B-MLX-8bit | 2,66 GB | 0,001369 | 97,77 % | MLX, MIT |

Alternativas de la misma categoria (agentes GUI moviles) no estan documentadas en la informacion proporcionada. Se mencionan como companeros de familia, sin datos comparativos, Sico-GUI-0.8B, 4B y 9B de Microsoft.

## Limitaciones y advertencias

- La cuantizacion 4-bit introduce una degradacion medible frente a BF16 (KL de 0,044413 en WikiText-2 y 0,064657 en chat de texto plano); si se necesita maxima fidelidad en tareas GUI conviene usar 6-bit o 8-bit.
- El modelo esta orientado a Android: no hay evidencia en la informacion disponible de generalizacion a otras plataformas o a aplicaciones no presentes durante la co-evolucion.
- Es un modelo de 2B; la fiabilidad en tareas multi-paso largas y la incidencia de alucinacion no estan cuantificadas en la informacion disponible.
- Los idiomas soportados no estan documentados; se desconoce el rendimiento fuera del idioma de entrenamiento.
- La model card indica una correccion el 2026-12-22 de los nombres de tensores de vision en `model-00001-of-00001.safetensors`: conviene descargar de nuevo si se obtuvo antes de esa fecha.
- La licencia MIT permite uso comercial sin restricciones adicionales declaradas.
- El aviso de alcance del recuento de parametros indica que no debe inferirse tamano de pesos ni VRAM a partir de el.
- El uso del modelo como agente real sobre un dispositivo requiere un harness que ejecute las acciones y gestione errores; el modelo solo emite la accion propuesta.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Sico-GUI-2B-MLX-4bit
- Modelo base: https://huggingface.co/microsoft/Sico-GUI-2B
- Modelo base Qwen3.5-2B: https://huggingface.co/Qwen/Qwen3.5-2B
- Variantes de cuantizacion 3-bit: https://huggingface.co/Xylolabs/Sico-GUI-2B-MLX-3bit
- Variantes de cuantizacion 6-bit: https://huggingface.co/Xylolabs/Sico-GUI-2B-MLX-6bit
- Variantes de cuantizacion 8-bit: https://huggingface.co/Xylolabs/Sico-GUI-2B-MLX-8bit
- Coleccion Sico-GUI: https://huggingface.co/collections/microsoft/sico-gui-6b1266389a3bc20e7a9c1de4
- Paper Sico-GUI: https://github.com/microsoft/Sico/blob/main/docs/papers/sico-gui.pdf
- Codigo del harness: https://github.com/microsoft/Sico/tree/main/evolution/model-evolver/sico-gui
- Repositorio Sico: https://github.com/microsoft/Sico
- Guia de ejecucion Model Zoo: https://modelzoo.xylolabs.com/m/sico-gui-2b-mlx-4bit/
- Libreria mlx-vlm: https://github.com/Neywa-Labs/mlx-vlm
- Paper Agentic Evolution: https://www.microsoft.com/en-us/research/publication/agentic-evolution-from-self-improving-agents-to-co-evolving-human-ai-systems/
- Benchmarks detallados: https://huggingface.co/Xylolabs/Sico-GUI-2B-MLX-4bit/blob/main/BENCHMARKS.md
