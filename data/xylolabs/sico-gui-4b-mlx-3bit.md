# Xylolabs/Sico-GUI-4B-MLX-3bit

## Resumen
Sico-GUI-4B-MLX-3bit es una cuantizacion en 3 bits para el ecosistema MLX (Apple Silicon) del modelo multimodal microsoft/Sico-GUI-4B, desarrollado por Microsoft Sico. El modelo original es un agente GUI para Android que observa la pantalla mediante capturas de imagen y ejecuta acciones estructuradas (tap, type, scroll, navigate, answer) para completar tareas de extremo a extremo. La version cuantizada convierte los pesos a 3 bits mediante OBS para su uso con mlx-lm y mlx-vlm, manteniendo el codificador visual en BF16.

El modelo base parte de Qwen3.5-4B y esta entrenado mediante siete rondas de "Data-Model Co-Evolution", un bucle cerrado en el que las interacciones del agente generan los datos que refinan la siguiente iteracion del modelo. Con 4.000 millones de parametros y una ventana de contexto de 262.144 tokens, es relevante ahora porque permite ejecutar un agente GUI multimodal de calidad en portatiles Apple con 2,9 GB de pesos, algo impracticable en BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multimodal decoder-only LM (imagen + texto) |
| Parametros totales | 4B |
| Parametros activos | No es MoE |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | 3 bits (MLX, cuantizacion OBS; encoder visual en BF16) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento
El modelo base Sico-GUI-4B es un LM multimodal decoder-only derivado de Qwen3.5-4B, entrenado entre octubre y noviembre de 2026 sobre 8 NVIDIA H20 durante 3,4 dias repartidos en siete rondas. Su bucle de Data-Model Co-Evolution alterna dos fases: un modelo mas fuerte explora y genera trayectorias, y esas trayectorias se refinan para actualizar el modelo de la ronda siguiente. La entrada combina texto (tarea del usuario, resumen de pasos previos) e imagen (captura de pantalla); la salida es un bloque de razonamiento seguido de una llamada a herramienta con accion JSON etiquetada en XML.

La cuantizacion realizada por Xylolabs aplica OBS (Optimal Brain Scale) para comprimir los pesos del LM a 3 bits, dejando el codificador visual en BF16. El repositorio actualiza el 22 de diciembre de 2026 una correccion de nombres de tensores visuales en `model-00001-of-00001.safetensors`; las descargas previas deben repetirse.

## Capacidades
- Generacion de texto, razonamiento y ejecucion de tareas guiadas por instrucciones.
- Vision a traves de capturas de pantalla (image-text-to-text).
- Emision de acciones estructuradas JSON para control de interfaz de Android: tap, type, scroll, navigate, answer.
- Razonamiento de varios pasos con resumen de estado previo entre iteraciones.
- Llamada a herramientas mediante bloques XML-etiquetados.
- Modo conversacional con plantilla de chat y modo texto plano, este ultimo evaluado por el autor.
- Contexto de 262.144 tokens para mantener numerosas observaciones de pantalla en memoria.
- Capacidades multilingues: no disponible en la informacion.

## Casos de uso
- Automatizacion de tareas en Android: el agente recibe capturas de pantalla y ejecuta secuencias de acciones para completar tareas como reservas o formularios; su contexto de 262.144 tokens permite mantener todo el historial de pantallas durante operaciones largas.
- Testing de aplicaciones moviles: ejecucion de regresiones guiadas por lenguaje natural sobre emuladores Android, generando trayectorias reproducibles para deteccion de fallos de UI.
- Asistentes de soporte en dispositivo: interpretacion de errores mostrados en pantalla y ejecucion de remediaciones (navegar a ajustes, limpiar cache, activar permisos).
- Investigacion en agentes GUI: punto de partida ligero para experimentar con Data-Model Co-Evolution y trayectorias agente-entorno en portatiles Apple Silicon.
- Prototipado rapido en MLX: validacion de pipelines mlx-vlm con pesos de 2,9 GB sin depender de GPU dedicadas.
- Evaluacion comparativa de cuantizacion: el autor publica metricas KL y top-1 frente a las variantes 4/6/8 bits, lo que lo hace util como referencia para estudios de degradacion por cuantizacion.

## Benchmarks y rendimiento
Las metricas disponibles son de fidelidad frente al BF16, medidas en NVIDIA H200 descomprimiendo los pesos MLX al modelo PyTorch, sobre WikiText-2, chat en texto plano sin plantilla de chat y texto reservado.

| Cuantizacion | Tamano | WikiText-2 KL | Top-1 | Chat texto plano KL | Texto reservado KL | Top-1 |
|---|---:|---:|---:|---:|---:|---:|
| 3-bit (esta) | 2,93 GB | 0,114312 | 84,54 % | 0,137352 | 0,104636 | 85,06 % |
| 4-bit | 3,25 GB | 0,040179 | 90,58 % | 0,050589 | 0,036278 | 91,25 % |
| 6-bit | 4,08 GB | 0,004768 | 96,45 % | 0,005332 | 0,004465 | 96,33 % |
| 8-bit | 5,14 GB | 0,001266 | 98,14 % | 0,001242 | 0,001087 | 98,24 % |

No se han publicado benchmarks de tareas GUI como MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware
- Tamano del repositorio en disco: 2,9 GB; el modelo cabe en cualquier Mac con 8 GB de memoria unificada (dependiendo de la longitud de contexto).
- Encoder visual en BF16: anade unos cientos de MB adicionales durante la inferencia, no descontados del tamano indicado.
- GPU recomendadas: Apple Silicon (M1 o superior) es el entorno nativo para MLX. No aplica a CUDA como biblioteca, aunque los pesos se descomprimen validamente en H200 para evaluacion.
- Dependencias: `mlx-lm` y `mlx-vlm` (fork Neywa-Labs/mlx-vlm).
- Latencia y throughput: no disponibles en la informacion.
- Opciones de despliegue: solo MLX; no es compatible directamente con llama.cpp, vLLM ni Ollama salvo conversion previa.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Formato | Licencia | Tamano |
|---|---:|---:|---|---|---:|
| Xylolabs/Sico-GUI-4B-MLX-3bit | 4B | 262.144 | MLX safetensors 3-bit | MIT | 2,93 GB |
| Xylolabs/Sico-GUI-4B-MLX-4bit | 4B | 262.144 | MLX safetensors 4-bit | MIT | 3,25 GB |
| Xylolabs/Sico-GUI-4B-MLX-6bit | 4B | 262.144 | MLX safetensors 6-bit | MIT | 4,08 GB |
| microsoft/Sico-GUI-4B (original) | 4B | 262.144 | safetensors BF16 | MIT | No disponible |

No se dispone de datos de modelos de terceros comparables en la informacion proporcionada.

## Limitaciones y advertencias
- La cuantizacion 3-bit degrada la coincidencia top-1 al 84-85 %, frente al 90-98 % de las variantes 4/6/8 bits; puede no ser adecuada para agentes GUI con baja tolerancia a errores.
- El modelo esta entrenado especificamente para Android; no hay informacion sobre generalizacion a iOS u otras interfaces.
- Riesgo de alucinacion en acciones GUI cuando la captura de pantalla no es clara; conviene validar acciones antes de ejecutarlas.
- Idiomas soportados no documentados; no se especifica el idioma del dataset de entrenamiento.
- Requiere `mlx-lm` y un fork específico de `mlx-vlm`; la integracion en pipelines productivos fuera de Apple Silicon es inusual.
- Cualquier descarga previa al 22 de diciembre de 2026 tiene un error en nombres de tensores visuales y debe renovarse.
- Licencia MIT, por lo que el uso comercial esta permitido, pero el autor no ofrece avales de seguridad para despliegues que manipulen la interfaz de usuario.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/Sico-GUI-4B-MLX-3bit
- Modelo base original: https://huggingface.co/microsoft/Sico-GUI-4B
- Modelo base Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Variante 4-bit: https://huggingface.co/Xylolabs/Sico-GUI-4B-MLX-4bit
- Variante 6-bit: https://huggingface.co/Xylolabs/Sico-GUI-4B-MLX-6bit
- Variante 8-bit: https://huggingface.co/Xylolabs/Sico-GUI-4B-MLX-8bit
- Guia de ejecucion Model Zoo: https://modelzoo.xylolabs.com/m/sico-gui-4b-mlx-3bit/
- Fork mlx-vlm: https://github.com/Neywa-Labs/mlx-vlm
- Repositorio del proyecto Sico: https://github.com/microsoft/Sico
- Paper: https://github.com/microsoft/Sico/blob/main/docs/papers/sico-gui.pdf
- Harness sico-gui: https://github.com/microsoft/Sico/tree/main/evolution/model-evolver/sico-gui
- Repositorio tensix-bfp-gptq (autoria): https://github.com/XylolabsInc/tensix-bfp-gptq
