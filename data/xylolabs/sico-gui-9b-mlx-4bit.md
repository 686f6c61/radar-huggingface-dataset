# Xylolabs/Sico-GUI-9B-MLX-4bit

## Resumen

Sico-GUI-9B-MLX-4bit es una cuantizacion en 4 bits para el framework MLX de Apple del modelo Sico-GUI-9B, desarrollado por Microsoft Sico. Se trata de un agente GUI multimodal para Android: recibe una captura de pantalla y la tarea del usuario en texto, y emite un bloque de razonamiento seguido de una llamada a herramienta con una accion JSON etiquetada en XML (tap, type, scroll, navigate, answer) para completar tareas de extremo a extremo.

El modelo original esta fine-tuneado a partir de Qwen3.5-9B mediante siete rondas de un proceso de co-evolucion datos-modelo, en el que las trayectorias generadas por el propio agente alimentan el grafo de maquinas de estados de cada aplicacion y generan nuevas tareas y datos de entrenamiento. La familia Sico-GUI se publica en cuatro tamanos (0.8B, 2B, 4B y 9B) y alcanza un 61,5 % de tasa de exito en AndroidWorld con la variante de 9B.

Esta version concreta, publicada por Xylolabs, ofrece los pesos en formato MLX safetensors cuantizados en 4 bits con OBS (el codificador visual permanece en BF16), pensados para ejecutarse en Apple Silicon con `mlx-lm` y `mlx-vlm`. Es relevante porque permite desplegar un agente GUI de 9B en un Mac con memoria unificada, sin necesidad de GPU NVIDIA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LM multimodal decoder-only (imagen + texto a texto), base Qwen3.5-9B |
| Parametros totales | 9B (modelo base); parametros de la cuantizacion no disponibles |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | 4-bit (MLX, cuantizacion OBS); disponibles tambien 3-bit, 6-bit y 8-bit del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | MLX safetensors (libreria `mlx`); tamano del repo 6,6 GB |

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal decoder-only derivado de Qwen3.5-9B, con un codificador visual que procesa capturas de pantalla de Android. La entrada combina la tarea del usuario en texto, la captura actual y resumenes de pasos previos; la salida es un bloque de razonamiento y resumen del paso, seguido de una llamada a herramienta con una accion JSON etiquetada en XML.

El entrenamiento se realizo entre octubre y noviembre de 2026 sobre 8 GPU NVIDIA H20 durante 4,5 dias en total repartidos en siete rondas de co-evolucion datos-modelo. En cada ronda, un modelo mas fuerte explora trayectorias que enriquecen el grafo de maquinas de estados (SMG) de cada aplicacion, generando tareas de correccion y cobertura y datos sinteticos de capacidades para la siguiente ronda. No se especifica el numero total de tokens de entrenamiento ni si hubo RLHF o DPO. La cuantizacion a 4 bits de esta version se realizo con OBS sobre los pesos del checkpoint `39b3cf47132f`, manteniendo el codificador visual en BF16.

## Capacidades

- Generacion de texto y razonamiento multimodal sobre imagenes (capturas de pantalla).
- Agente GUI para Android: emite acciones estructuradas tap, type, scroll, navigate y answer.
- Tool calling / function calling mediante bloques de accion JSON etiquetados en XML.
- Razonamiento multi-paso con resumenes de pasos previos como contexto.
- Modo de razonamiento explicito (bloque de reasoning antes de la accion).
- Contexto largo de 262.144 tokens para historiales extensos de interaccion.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Automatizacion de pruebas de aplicaciones Android: el modelo puede ejecutar tareas de extremo a extremo sobre emuladores o dispositivos reales, sustituyendo scripts fragiles por un agente que interpreta la pantalla y decide la siguiente accion.
- Asistentes de accesibilidad en movil: dado que emite acciones estructuradas sobre la interfaz, puede integrarse en herramientas que ayuden a usuarios con dificultades motoras a completar tareas en aplicaciones.
- RPA movil en empresas: automatizacion de flujos repetitivos (formularios, navegacion entre apps, extraccion de datos) sin depender de APIs internas, usando solo capturas de pantalla.
- Evaluacion de agentes GUI en investigacion: sirve como modelo de referencia en AndroidWorld y como base para estudiar tecnicas de co-evolucion datos-modelo.
- Prototipado en Apple Silicon: al estar en MLX 4-bit, permite probar un agente GUI de 9B en un Mac con memoria unificada sin GPU NVIDIA, util para desarrollo local de pipelines de agentes.
- Generacion de datos sinteticos de interaccion: las trayectorias del modelo pueden usarse para construir grafos de estados de aplicaciones y generar tareas de entrenamiento para otros modelos.
- Analisis de interfaces: el modelo puede describir y resumir pantallas de aplicaciones, identificando elementos interactivos y su estado.

## Benchmarks y rendimiento

Tasa de exito (%) en AndroidWorld (116 tareas). Las puntuaciones de Sico-GUI corresponden a la media de tres ejecuciones del checkpoint final; las de base, a la media de tres ejecuciones de Qwen3.5.

| Modelo | Qwen3.5 (base) | Sico-GUI | Delta |
|---|---:|---:|---:|
| Sico-GUI-0.8B | 12,4 | 29,0 | +16,7 |
| Sico-GUI-2B | 12,1 | 41,1 | +29,0 |
| Sico-GUI-4B | 37,4 | 54,3 | +17,0 |
| Sico-GUI-9B | 45,4 | 61,5 | +16,1 |

No se han publicado resultados de benchmarks especificos para la version cuantizada MLX-4bit en la informacion disponible; los datos anteriores corresponden al modelo base Sico-GUI-9B en bf16 con vLLM 0.24.0 y Transformers 5.12.1.

## Requisitos de hardware

- VRAM/memoria estimada: el repo pesa 6,6 GB, por lo que la inferencia en 4-bit requiere aproximadamente 7-8 GB de memoria unificada en Apple Silicon, mas el overhead de contexto (que puede crecer con la ventana de 262.144 tokens).
- GPU recomendadas: Apple Silicon con al menos 16 GB de memoria unificada (M1/M2/M3/M4 en configuraciones Pro o superiores); el modelo base en bf16 requiere GPU con memoria suficiente para 9B (por ejemplo, 8 x NVIDIA H20 segun el entrenamiento, o una A100/H100 de 40-80 GB para inferencia en bf16).
- Cabe en GPU consumer: si, en Macs con memoria unificada de 16 GB o mas; en GPU NVIDIA consumer no se indica soporte MLX.
- Opciones de despliegue: `mlx-lm` y `mlx-vlm` (comando `mlx_lm.generate --model Xylolabs/Sico-GUI-9B-MLX-4bit --prompt "Hello"`); el modelo base usa vLLM 0.24.0 con Transformers 5.12.1.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | AndroidWorld TSR | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sico-GUI-9B-MLX-4bit | 9B (4-bit) | 262.144 | no disponible (base: 61,5 %) | MIT | MLX safetensors |
| Sico-GUI-9B (base) | 9B | 262.144 | 61,5 % | MIT | Hugging Face |
| Sico-GUI-4B | 4B | no disponible | 54,3 % | MIT | Hugging Face |
| Sico-GUI-0.8B | 0,8B | no disponible | 29,0 % | MIT | Hugging Face |

No se dispone de datos de otros agentes GUI comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: como agente GUI que emite acciones estructuradas, puede generar acciones incorrectas o referirse a elementos inexistentes en la pantalla; no se documentan tasas de error por tipo de accion.
- Limitaciones de contexto o idioma: el contexto es amplio (262.144 tokens), pero no se especifican los idiomas soportados.
- Restricciones de licencia: licencia MIT, permite uso comercial con atribucion; los pesos derivan de Qwen3.5-9B, cuyas condiciones adicionales no se detallan en la informacion disponible.
- Caveats para produccion: la cuantizacion a 4 bits puede degradar ligeramente el rendimiento respecto al modelo en bf16 (no se publican benchmarks de la version cuantizada); el despliegue esta limitado a MLX en Apple Silicon; el modelo esta especializado en Android y no es un asistente generalista; el codificador visual permanece en BF16, lo que incrementa el consumo de memoria frente a una cuantizacion completa.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Sico-GUI-9B-MLX-4bit
- Modelo base: https://huggingface.co/microsoft/Sico-GUI-9B
- Variante 3-bit: https://huggingface.co/Xylolabs/Sico-GUI-9B-MLX-3bit
- Variante 6-bit: https://huggingface.co/Xylolabs/Sico-GUI-9B-MLX-6bit
- Variante 8-bit: https://huggingface.co/Xylolabs/Sico-GUI-9B-MLX-8bit
- Guia de ejecucion: https://modelzoo.xylolabs.com/m/sico-gui-9b-mlx-4bit/
- Repositorio mlx-vlm: https://github.com/Neywa-Labs/mlx-vlm
- Paper Sico-GUI: https://github.com/microsoft/Sico/blob/main/docs/papers/sico-gui.pdf
- Coleccion Sico-GUI: https://huggingface.co/collections/microsoft/sico-gui-6b1266389a3bc20e7a9c1de4
- Codigo harness: https://github.com/microsoft/Sico/tree/main/evolution/model-evolver/sico-gui
- Repositorio GitHub Sico: https://github.com/microsoft/Sico
- Publicacion Microsoft Research: https://www.microsoft.com/en-us/research/publication/agentic-evolution-from-self-improving-agents-to-co-evolving-human-ai-systems/
- Modelo base Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- AndroidWorld: https://github.com/google-research/android_world
