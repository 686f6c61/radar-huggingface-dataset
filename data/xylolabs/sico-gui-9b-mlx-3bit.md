# Xylolabs/Sico-GUI-9B-MLX-3bit

## Resumen

Sico-GUI-9B-MLX-3bit es una cuantizacion en 3 bits, en formato MLX, del modelo multimodal microsoft/Sico-GUI-9B, publicada por Xylolabs. El modelo original es un agente GUI para Android desarrollado por Microsoft Sico que observa la pantalla mediante capturas y emite acciones estructuradas (tap, type, scroll, navigate, answer) para completar tareas de extremo a extremo. Esta version cuantizada conserva el codificador de vision en BF16 y reduce los pesos del modelo de lenguaje a 3 bits mediante cuantizacion OBS, con un peso total de 5,89 GB en disco.

La relevancia practica de esta variante reside en que permite ejecutar un agente GUI multimodal de 9B en hardware Apple Silicon mediante `mlx-lm` y `mlx-vlm`, algo inviable con el modelo original en BF16. El modelo base se entrena sobre Qwen3.5-9B con siete rondas de co-evolucion datos-modelo y soporta una ventana de contexto de 262.144 tokens. La cuantizacion introduce una perdida medible de fidelidad respecto al BF16 original (KL de 0,0848 en WikiText-2 y 87,45 % de acuerdo top-1), por lo que es adecuada para prototipado y entornos con memoria limitada, no para produccion critica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal decoder-only (imagen + texto → texto); cuantizacion MLX con codificador de vision en BF16 |
| Parametros totales | 9B (familia Sico-GUI-9B); el recuento de la variante cuantizada no esta verificado |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | 3 bits (OBS) sobre pesos del LM; codificador de vision en BF16 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX, dos shards); tamano de repo 5,9 GB |
| Libreria | mlx (compatible con mlx-lm y mlx-vlm) |
| Modelo base | microsoft/Sico-GUI-9B (commit 39b3cf47132f) |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo base Sico-GUI-9B es un LM multimodal decoder-only derivado de Qwen3.5-9B, con un codificador de vision que procesa capturas de pantalla y un decodificador de texto que genera bloques de razonamiento, resumen de paso y una llamada a herramienta con una accion JSON etiquetada en XML. El entrenamiento se realizo entre octubre y noviembre de 2026 sobre 8 NVIDIA H20 durante 4,5 dias repartidos en siete rondas de co-evolucion datos-modelo (Data–Model Co-Evolution), un bucle cerrado en el que las trayectorias generadas por el modelo alimentan un State Machine Graph por aplicacion que produce nuevas tareas y datos para la siguiente ronda. La familia se publica en cuatro tamanos: 0.8B, 2B, 4B y 9B.

La variante de Xylolabs parte del checkpoint BF16 y aplica cuantizacion de 3 bits con OBS, manteniendo el codificador de vision sin cuantizar. El autor documenta una correccion el 22 de diciembre de 2026 sobre los nombres de tensores de vision en los dos shards, por lo que las descargas anteriores a esa fecha deben repetirse. No se han publicado detalles sobre composicion exacta del dataset, uso de RLHF o DPO ni innovaciones de decodificacion especulativa.

## Capacidades

- Generacion de acciones estructuradas sobre GUI: tap, type, scroll, navigate y answer, emitidas como JSON etiquetado en XML.
- Razonamiento multimodal: entrada de tarea en texto, captura de pantalla actual y resumen de pasos previos.
- Salida con bloque de razonamiento y resumen de paso antes de la llamada a herramienta, lo que facilita trazas auditables.
- Soporte de tool calling y ejecucion de tareas multi-paso orientadas a agentes.
- Contexto largo de 262.144 tokens, adecuado para historiales extensos de interaccion.
- Capacidad conversacional multi-turno con estado acumulado entre pasos.
- No se documentan capacidades de audio, generacion de imagen ni otros idiomas distintos de los no especificados.

## Casos de uso

- Automatizacion de pruebas de UI en Android: el modelo recibe la captura y la tarea y devuelve acciones ejecutables, integrándose en un arnes de pruebas que valida cada accion contra el dispositivo.
- Agentes de asistencia movil en local sobre Apple Silicon: gracias a los 5,89 GB de pesos en 3 bits, puede ejecutarse en portatiles Mac sin GPU dedicada para prototipos de asistente que completa tareas de configuracion en el telefono.
- Extraccion de informacion de pantallas: mediante acciones `answer`, el modelo puede leer un formulario o una pantalla de ajustes y devolver el valor solicitado sin interaccion adicional.
- Generacion de datasets sinteticos de interaccion GUI: su salida con razonamiento y resumen de paso permite etiquetar trayectorias para entrenar o evaluar otros agentes.
- Evaluacion comparativa de cuantizaciones: al compartir familia con las variantes 4, 6 y 8 bits de Xylolabs, sirve para medir el impacto de la cuantizacion en tareas especificas de lectura de UI.
- Orquestacion de flujos multi-aplicacion: con 262.144 tokens de contexto puede mantener el historial de varios pasos y cambios de aplicacion en una tarea larga.
- Analisis de accesibilidad: combinando captura y `answer`, se pueden auditar etiquetas y estados de controles en pantallas concretas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks clasicos (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor publica metricas de fidelidad respecto al original BF16:

| Variante | Tamano | WikiText-2 KL | Chat KL | Held-out KL | Mean top-1 | Respuestas |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs 3-bit | 5,89 GB | 0,0848 | 0,0991 | 0,0812 | 87,45 % | 6/7 |
| Xylolabs MLX 4-bit | 6,57 GB | 0,0282 | 0,0361 | 0,0276 | 92,51 % | 6/7 |
| Xylolabs MLX 6-bit | 8,19 GB | 0,0043 | 0,0041 | 0,0035 | 97,10 % | 6/7 |
| Xylolabs MLX 8-bit | 10,43 GB | 0,0003 | 0,0003 | 0,0002 | 99,19 % | 6/7 |

En la prueba de siete preguntas cortas, la variante 3-bit fallo al leer el interruptor de Wi-Fi en una captura de Android; las otras tres variantes lo leyeron correctamente.

## Requisitos de hardware

- VRAM/unified memory estimada: el repo ocupa 5,9 GB en disco; en ejecucion se anaden estado KV y activaciones, por lo que conviene reservar entre 8 y 12 GB de memoria unificada segun longitud de contexto.
- Hardware objetivo: Apple Silicon con `mlx-lm` y `mlx-vlm`; no es un formato para GPUs NVIDIA sin conversion previa.
- Encaje en hardware de consumo: si, en Mac con 16 GB o mas de memoria unificada; el modelo original BF16 no cabe con holgura en esos equipos.
- Despliegue: `mlx_lm.generate --model Xylolabs/Sico-GUI-9B-MLX-3bit --prompt "Hello"`; tambien mediante `mlx-vlm` para entradas de imagen. No es compatible directamente con vLLM, TGI, llama.cpp ni Ollama sin conversion a otro formato.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Nota: el recuento de parametros de la variante cuantizada no esta verificado, por lo que las estimaciones de memoria deben validarse en el equipo objetivo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/Sico-GUI-9B-MLX-3bit | 9B (base) | 262.144 | MLX safetensors 3-bit | MIT | 5,89 GB; KL 0,0848; 87,45 % top-1 |
| Xylolabs/Sico-GUI-9B-MLX-4bit | 9B (base) | 262.144 | MLX safetensors 4-bit | MIT | 6,57 GB; KL 0,0282; 92,51 % top-1 |
| Xylolabs/Sico-GUI-9B-MLX-8bit | 9B (base) | 262.144 | MLX safetensors 8-bit | MIT | 10,43 GB; KL 0,0003; 99,19 % top-1 |
| microsoft/Sico-GUI-9B | 9B | 262.144 | safetensors BF16 | MIT | Original; mayor fidelidad, mayor huella de memoria |

## Limitaciones y advertencias

- La cuantizacion a 3 bits degrada la fidelidad respecto al BF16: KL de 0,0848 en WikiText-2 y acuerdo top-1 del 87,45 %, con un fallo documentado en lectura de un control de UI.
- Riesgo de alucinacion en lectura de pantallas: el autor documenta al menos un caso de interpretacion erronea de un interruptor; conviene validar acciones criticas antes de ejecutarlas.
- Solo se documenta soporte para GUI Android; no hay evidencia publicada de generalizacion a escritorio, iOS u otras interfaces.
- Idiomas soportados no disponibles; no se garantiza cobertura multilingue mas alla del comportamiento heredado de Qwen3.5-9B.
- Formato exclusivo MLX: requiere hardware Apple Silicon o conversion previa para otros backends.
- Licencia MIT en esta variante; verificar las condiciones del modelo base y de dependencias antes de uso comercial.
- Existe una correccion de pesos el 22 de diciembre de 2026; descargas anteriores pueden contener tensores de vision mal nombrados.
- El recuento de parametros de la variante cuantizada no esta verificado; no debe inferirse tamano de pesos ni VRAM a partir de el.
- No hay datos publicados de latencia, throughput ni benchmarks de tareas GUI completas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Sico-GUI-9B-MLX-3bit
- Modelo base: https://huggingface.co/microsoft/Sico-GUI-9B
- Variante 4-bit: https://huggingface.co/Xylolabs/Sico-GUI-9B-MLX-4bit
- Variante 6-bit: https://huggingface.co/Xylolabs/Sico-GUI-9B-MLX-6bit
- Variante 8-bit: https://huggingface.co/Xylolabs/Sico-GUI-9B-MLX-8bit
- Guia del Model Zoo: https://modelzoo.xylolabs.com/m/sico-gui-9b-mlx-3bit/
- Repositorio mlx-vlm de Neywa-Labs: https://github.com/Neywa-Labs/mlx-vlm
- Repositorio Tensix BFP GPTQ: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: https://huggingface.co/Xylolabs/Sico-GUI-9B-MLX-3bit/blob/main/BENCHMARKS.md
- Paper Sico-GUI: https://github.com/microsoft/Sico/blob/main/docs/papers/sico-gui.pdf
- Repositorio Sico: https://github.com/microsoft/Sico
- Arnes de codigo Sico-GUI: https://github.com/microsoft/Sico/tree/main/evolution/model-evolver/sico-gui
- Coleccion Sico-GUI en Hugging Face: https://huggingface.co/collections/microsoft/sico-gui-6b1266389a3bc20e7a9c1de4
- Modelo base Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Publicacion de Microsoft Research: https://www.microsoft.com/en-us/research/publication/agentic-evolution-from-self-improving-agents-to-co-evolving-human-ai-systems/
