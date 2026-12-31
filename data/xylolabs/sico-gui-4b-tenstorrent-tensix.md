# Xylolabs/Sico-GUI-4B-Tenstorrent-Tensix

## Resumen

Sico-GUI-4B-Tenstorrent-Tensix es una cuantización de precisión bloque flotante (BFP8 y BFP4) del modelo multimodal Sico-GUI-4B de Microsoft Research, empaquetada por Xylolabs para ejecutarse en aceleradores Tenstorrent Tensix (Blackhole). El modelo original es un agente GUI para Android que observa la pantalla mediante capturas de imagen y emite acciones estructuradas (tap, type, scroll, navigate, answer) para completar tareas de extremo a extremo. Está afinado a partir de Qwen3.5-4B tras siete rondas de co-evolución dato-modelo del proyecto Sico.

La relevancia de esta ficha reside en que traslada un VLM de 4B parámetros a hardware de inferencia no GPU (aceleradores Tensix), con pesos cuantizados a BFP8/BFP4 que mantienen la fidelidad frente al modelo BF16 de referencia: KL medio de 0,0018 en BFP8 y 0,0779 en BFP4 sobre 39.015 posiciones de texto. El repo ocupa 18,2 GB y se distribuye bajo licencia MIT.

La arquitectura es un LM decoder-only multimodal (image + text → text) con codificador de visión y modelo de lenguaje, cuyos embeddings, capas de normalización, convoluciones y cabeza de salida permanecen en BF16 mientras el resto se cuantiza a BFP. El tamaño de contexto y el número de tokens de entrenamiento no están disponibles en la documentación proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LM decoder-only multimodal (image + text → text); base Qwen3.5-4B |
| Parametros totales | 4B (según model card del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la evaluación usa `max_seq=4224`) |
| Tipos de cuantizacion | BFP8 y BFP4 (block floating point para Tensix); embeddings, normas, convoluciones y cabeza de salida en BF16 |
| Idiomas soportados | no disponible (la evaluación KL cubre inglés, coreano, chat y código) |
| Licencia | MIT |
| Formato de pesos | BF16 safetensors cuantizados a BFP (carpetas `bfp8/` y `bfp4/`, 9,079 GB cada una) |

## Arquitectura y entrenamiento

El modelo es un VLM decoder-only que procesa imagen y texto y genera acciones estructuradas. El modelo base, Sico-GUI-4B, se fine-tunea desde Qwen3.5-4B mediante siete rondas de co-evolución dato-modelo del proyecto Sico de Microsoft: las interacciones del agente generan nuevos datos de entrenamiento que refinan el modelo en la siguiente ronda. La familia Sico-GUI se publica en cuatro tamaños (0,8B, 2B, 4B y 9B).

La cuantización de Xylolabs aplica block floating point (BFP8 y BFP4) a los pesos del codificador de visión y del modelo de lenguaje, manteniendo en BF16 las partes sensibles a la precisión. Según la model card, el reparto cubre el modelo base revisión `4761338ce00b`. No se detallan en la información disponible la composición exacta del dataset, el número de tokens de entrenamiento ni si hubo fases de RLHF o DPO.

## Capacidades

- Agente GUI para Android: interpreta capturas de pantalla y emite acciones estructuradas (tap, type, scroll, navigate, answer).
- Comprensión imagen-texto: pipeline `image-text-to-text`.
- Razonamiento de múltiples pasos orientado a completar tareas de extremo a extremo en interfaz gráfica.
- Generación de texto en inglés, coreano, chat y código (idiomas presentes en la evaluación KL; el soporte oficial de idiomas no está declarado).
- Ejecución en aceleradores Tenstorrent Blackhole mediante `tensix-runner` y `tensix-kernels`, con decodificación trazada de texto (MTP desactivado en las mediciones publicadas).
- Integración con oTensix bajo el nombre corto `sico-gui:4b`.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.

## Casos de uso

- Automatización de tareas en Android: el modelo recibe capturas de pantalla y emite secuencias de acciones (tap, scroll, type) para completar flujos como activar el modo avión o cambiar ajustes, tal como muestra el ejemplo de la model card ("Click the settings button.").
- Agentes GUI de evaluación continua: al ejecutarse sobre hardware Tensix (1, 2 o 4 chips Blackhole) con throughput de 89,78 a 173,83 tok/s según configuración, encaja en entornos de laboratorio con presupuesto energético medido (64,9–220 W).
- Investigación en co-evolución dato-modelo: sirve como punto de partida para reproducir el bucle de Sico-GUI y generar datos de interacción de agentes.
- Pruebas de cuantización BFP en producción: comparar BFP8 (98,3 % top-1, KL 0,0018) y BFP4 (88,3 % top-1, KL 0,0779) frente al BF16 permite decidir el compromiso fidelidad/energía.
- Despliegue en clústeres Tensix con paralelismo tensor (TP2/TP4 con `FABRIC_1D_RING`), útil para servir agentes GUI con múltiples instancias por chip.
- Integración en entornos oTensix: el alias `sico-gui:4b` permite invocarlo como agente dentro de pipelines existentes.
- Prototipado de agentes de interfaz de usuario accesibles: analizar pantallas y asistir a usuarios mediante respuestas estructuradas `answer`.

## Benchmarks y rendimiento

Métricas de fidelidad de la cuantización (LM sobre 39.015 posiciones de inglés, coreano, chat y código):

| Carpeta | Tamano (GB) | KL medio vs BF16 | Top-1 (%) |
|---|---:|---:|---:|
| BFP8 (`bfp8/`) | 9,079 | 0,0018 | 98,3 |
| BFP4 (`bfp4/`) | 9,079 | 0,0779 | 88,3 |

Rendimiento en Tenstorrent Blackhole `p300c` (180 W TDP, batch 1, MTP off, `max_seq=4224`):

| Carpeta | Chips | pp512 (tok/s) | tg128 d0 (tok/s) | tg128 d4096 (tok/s) | tg512 sostenido (tok/s) | Potencia (W) | Energía (J/tok) | Paridad vs CPU ref |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| `bfp4/` | 1 | 3.790,49 | 89,78 | 86,37 | 98,97 | 64,9 | 0,655 | 32/32 greedy (PCC mín. 0,999990) |
| `bfp4/` | 2 | 5.397,77 | 118,65 | 115,71 | 131,47 | 118,0 | 0,897 | 32/32 greedy (PCC mín. 0,999988) |
| `bfp4/` | 4 | 5.192,60 | 159,25 | 155,78 | 173,83 | 205,9 | 1,184 | 31+1/32 greedy (PCC mín. 0,999983) |
| `bfp8/` | 1 | 2.969,15 | 49,71 | 48,81 | 51,47 | 60,2 | 1,169 | 32/32 greedy (PCC mín. 0,999986) |
| `bfp8/` | 2 | 4.869,56 | 76,34 | 72,25 | 80,69 | 119,1 | 1,477 | 32/32 greedy (PCC mín. 0,999986) |
| `bfp8/` | 4 | 4.996,87 | 111,17 | 109,62 | 123,43 | 220,0 | 1,782 | 32/32 greedy (PCC mín. 0,999987) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Hardware objetivo: aceleradores Tenstorrent Blackhole (`p300c`), típicamente en TT-QuietBox 2; se soportan configuraciones de 1, 2 y 4 chips con TP2/TP4 y `FABRIC_1D_RING`.
- Memoria: cada carpeta de pesos (`bfp8/` o `bfp4/`) ocupa 9,079 GB en disco y se almacena en BF16 safetensors; no se especifica VRAM/HBM necesaria.
- GPU NVIDIA/AMD: no soportadas por esta distribución; el repo está empaquetado exclusivamente para Tensix.
- Cabe en GPU consumer: no aplica a esta cuantización; no disponible para el modelo base.
- Despliegue: `tensix-runner` (v con `tensix-kernels` rama `v0.4.0`, compilación de kernels en la primera ejecución) y oTensix (`sico-gui:4b`). vLLM, llama.cpp, Ollama y TGI no están soportados por esta distribución.
- Latencia y throughput: medidos en la tabla anterior; 89,78–173,83 tok/s de generación en BFP4 y 49,71–123,43 tok/s en BFP8 según número de chips; 64,9–220 W de consumo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware |
|---|---|---|---|---|---|
| Xylolabs/Sico-GUI-4B-Tenstorrent-Tensix | 4B | no disponible | BFP8, BFP4 | MIT | Tenstorrent Blackhole |
| microsoft/Sico-GUI-4B | 4B | no disponible | BF16 | no disponible | GPU estándar |
| microsoft/Sico-GUI-9B | 9B | no disponible | BF16 | no disponible | GPU estándar |
| Qwen3.5-4B (base) | 4B | no disponible | múltiple | no disponible | GPU estándar |

No hay comparativas de rendimiento frente a otros agentes GUI en la información disponible.

## Limitaciones y advertencias

- Dominio restringido: agente GUI para Android; no está diseñado para otras tareas de visión o texto.
- Riesgo de alucinación de acciones en interfaz: el agente puede emitir taps o navegaciones erróneas; aplicar validación y supervisión en tareas reales.
- La cuantización BFP4 reduce la fidelidad (KL 0,0779 y top-1 88,3 % frente a 98,3 % en BFP8); en producción se recomienda BFP8 salvo que priorice rendimiento energético.
- Soporte de idiomas no declarado oficialmente; la evidencia se limita a la evaluación KL sobre inglés, coreano, chat y código.
- Requiere hardware Tenstorrent Blackhole y compilación de kernels; no es desplegable directamente en GPUs estándar.
- Proyecto comunitario independiente: no está afiliado ni respaldado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- Licencia MIT: permite uso comercial, pero el modelo base (microsoft/Sico-GUI-4B) y sus dependencias pueden tener condiciones adicionales no detalladas en la información disponible.
- Sin datos de benchmarks estándar ni de sesgos; no disponible.

## Enlaces

- Repo Hugging Face: https://huggingface.co/Xylolabs/Sico-GUI-4B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/microsoft/Sico-GUI-4B
- Guía de ejecución: https://modelzoo.xylolabs.com/m/sico-gui-4b-tenstorrent-tensix/
- tensix-runner: https://github.com/XylolabsInc/tensix-runner
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- oTensix: https://github.com/XylolabsInc/oTensix
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Sico-GUI-4B-Tenstorrent-Tensix/blob/main/BENCHMARKS.md
- Proyecto Sico (Microsoft): https://github.com/microsoft/Sico
- Paper Sico-GUI: https://github.com/microsoft/Sico/blob/main/docs/papers/sico-gui.pdf
- Colección Sico-GUI: https://huggingface.co/collections/microsoft/sico-gui-6b1266389a3bc20e7a9c1de4
- Harness: https://github.com/microsoft/Sico/tree/main/evolution/model-evolver/sico-gui
- Publicación Microsoft Research: https://www.microsoft.com/en-us/research/publication/agentic-evolution-from-self-improving-agents-to-co-evolving-human-ai-systems/
