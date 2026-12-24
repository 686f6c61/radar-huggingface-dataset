# Xylolabs/Sico-GUI-9B-Tenstorrent-Tensix

## Resumen

Sico-GUI-9B-Tenstorrent-Tensix es una compilación de pesos cuantizados de microsoft/Sico-GUI-9B preparada por Xylolabs para ejecutar el modelo en aceleradores NPU Tenstorrent Tensix (Wormhole y Blackhole) mediante el stack tt-metal y TT-NN. Sico-GUI-9B es un agente de interfaz gráfica multimodal para Android, desarrollado por Microsoft Sico, que recibe capturas de pantalla y tareas en lenguaje natural y emite acciones estructuradas (tap, type, scroll, navigate, answer). Tiene 9.000 millones de parámetros, una longitud de contexto de 262.144 tokens y deriva de Qwen3.5-9B tras siete rondas de evolución conjunta de datos y modelo.

La relevancia de esta ficha concreta es la portabilidad de un VLM de 9B a hardware no NVIDIA: Xylolabs publica carpetas empaquetadas en formato de tiles Tensix con cuantización bfloat4_b y bfloat8_b, junto con métricas de throughput y consumo energético medidas sobre Blackhole p300c. El repositorio ocupa 29,4 GB e incluye tanto el codificador de visión como el modelo de lenguaje. La licencia es MIT, igual que el modelo base.

El proyecto es una iniciativa comunitaria independiente y no está afiliada ni respaldada por Tenstorrent Inc. Aunque la model card proporcionada está truncada, los datos técnicos disponibles cubren formatos de cuantización, tamaños empaquetados, benchmarks de inferencia en Blackhole y el procedimiento de ejecución con tensix-runner.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LM multimodal decoder-only (imagen + texto → texto), base Qwen3.5-9B; menciones en la model card a bloques Attention, DeltaNet y MLP más codificador de visión |
| Parametros totales | 9B (así denominado en la familia Sico-GUI-9B) |
| Parametros activos | no disponible (no se documenta que sea MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | bfloat4_b (proyecciones 2D transformer; en la variante `bfp4_obs_v2` también Attention, DeltaNet, MLP y visión, con `in_proj_a` en bfloat8_b), bfloat8_b (proyecciones 2D transformer), resto en bf16 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | Carpetas empaquetadas en tiles Tensix para tt-metal/TT-NN (`bfp4_obs_v2-packed/`, `bfp4-packed/`, `bfp8-packed/`); etiqueta safetensors en el repositorio |

## Arquitectura y entrenamiento

Sico-GUI-9B es un modelo de lenguaje multimodal decoder-only que se ajusta desde Qwen3.5-9B. La model card del modelo base describe bloques Attention, DeltaNet y MLP junto con un codificador de visión; la información disponible no detalla la proporción entre Attention y DeltaNet ni la arquitectura exacta del codificador visual. La variante empaquetada por Xylolabs conserva la estructura del modelo base y aplica cuantización por tiles compatible con las unidades Tensix de Tenstorrent, con distintas combinaciones de bfloat4_b y bfloat8_b según carpeta.

El entrenamiento del modelo base se realizó entre octubre y noviembre de 2026 sobre 8 × NVIDIA H20 durante 4,5 días en total, repartidos en siete rondas de evolución conjunta de datos y modelo (data-model co-evolution): las interacciones del modelo generan nuevos datos que refinan el modelo en la ronda siguiente. No se documentan en la información disponible el número de tokens de entrenamiento ni el uso de RLHF o DPO. La release data del modelo base es el 4 de diciembre de 2026; el paquete para Tensix se creó el 5 de diciembre de 2026 y se actualizó el 22 de diciembre de 2026.

La cuantización no degrada apreciablemente la generación: en la comprobación de decodificación greedy de 32 tokens, todas las variantes BFP8 y la configuración BFP4 en 4 chips coinciden 32/32 con la salida de transformers, mientras que BFP4 en 1 y 2 chips obtiene 31+1/32, con una PCC mínima por capa ≥ 0,999991.

## Capacidades

- Comprensión de capturas de pantalla Android como entrada multimodal (image-text-to-text).
- Generación de bloques de razonamiento y resumen de paso seguidos de un bloque tool-call con una acción JSON etiquetada en XML.
- Acciones estructuradas de agente GUI: tap, type, scroll, navigate y answer.
- Ejecución de tareas end-to-end a partir de una instrucción en lenguaje natural y del historial resumido de pasos anteriores.
- Razonamiento multi-paso orientado a agentes, con separación explícita entre razonamiento y acción.
- Ventana de contexto de 262.144 tokens, adecuada para trayectorias largas de interacción.
- Capacidad multimodal de visión en el codificador incluido en los pesos empaquetados.
- Multilingüismo: no disponible en la información proporcionada.

## Casos de uso

- Automatización de pruebas de aplicaciones Android: el modelo recibe la captura de pantalla actual y la tarea de prueba, y emite secuencias de tap, type, scroll y navigate para recorrer flujos de usuario sin scripts de coordinadas fijos; es adecuado porque las acciones se basan en el contenido visual de la pantalla y el contexto de 262.144 tokens permite mantener el historial de pasos.
- Laboratorios de investigación en agentes GUI con hardware no NVIDIA: la disponibilidad de paquetes Tensix permite ejecutar un VLM de 9B íntegramente sobre Blackhole o Wormhole, útil para medir latencia, consumo energético (J/tok) y throughput (pp512, tg128) en aceleradores NPU en lugar de GPUs.
- Asistentes de accesibilidad en dispositivos controlados: el modelo puede interpretar pantallas y responder preguntas sobre elementos de interfaz (answer) o ejecutar acciones para usuarios con dificultades motoras, mediante un pipeline local con capturas de pantalla como única entrada.
- Investigación sobre evolución conjunta de datos y modelo: al ser un modelo abierto que sigue el método del proyecto Sico, sirve como punto de partida para reproducir ciclos de co-evolución en dominios GUI adicionales, reutilizando el harness publicado.
- Validación de despliegue energéticamente eficiente en servidores de borde: las métricas publicadas (1,291 J/tok con BFP4 en un chip Blackhole, 1,796 J/tok en cuatro chips) permiten dimensionar racks de NPU para inferencia continua de agentes con presupuesto térmico de 180 W por chip.
- Evaluación comparativa de cuantización: las tres carpetas (BFP4 observada, BFP4 simple y BFP8) ofrecen distintos equilibrios de tamaño (8,6 GB frente a 12,2 GB empaquetados) y rendimiento, por lo que el repositorio sirve para estudiar el impacto de la cuantización bfloat4_b/bfloat8_b en modelos multimodales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Sí se publican métricas de inferencia sobre Tenstorrent Blackhole (TT-QuietBox 2, p300c, 180 W TDP, batch 1, decodificación trazada sin MTP, TT-NN 0.83.0):

| Carpeta | Chips | pp512 | tg128 | d4096 | Steady | W | J/tok |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4_obs_v2-packed/` | 1 | 2.880,79 | 59,07 | 59,29 | 55,67 | 71,8 | 1,291 |
| `bfp4_obs_v2-packed/` | 2 | 4.504,34 | 87,80 | 85,89 | 94,37 | 131,4 | 1,392 |
| `bfp4_obs_v2-packed/` | 4 | 3.049,61 | 112,81 | 107,92 | 129,95 | 233,3 | 1,796 |
| `bfp4-packed/` | 1 | 1.266,78 | 27,24 | 26,97 | 31,04 | 61,3 | 1,975 |
| `bfp8-packed/` | 1 | 2.175,19 | 28,51 | 27,80 | 28,89 | 67,3 | 2,328 |
| `bfp8-packed/` | 2 | 3.518,18 | 47,83 | 47,45 | 49,43 | 126,5 | 2,560 |
| `bfp8-packed/` | 4 | 5.033,95 | 78,00 | 76,94 | 81,71 | 238,3 | 2,916 |

Tamaños empaquetados: `bfp4_obs_v2-packed/` 8,634 GB, `bfp4-packed/` 8,631 GB y `bfp8-packed/` 12,182 GB.

## Requisitos de hardware

- VRAM/NPU: el despliegue previsto es sobre NPU Tenstorrent Tensix (Wormhole o Blackhole); el repositorio completo ocupa 29,4 GB, pero cada carpeta empaquetada individual ocupa entre 8,6 y 12,2 GB.
- GPU recomendadas: no aplica para esta variante; el hardware objetivo son Blackhole p300c (TT-QuietBox 2) o Wormhole. El modelo base se entrenó con 8 × NVIDIA H20, pero no se documenta despliegue en GPU para esta compilación.
- Inferencia en consumer GPU: no disponible para la variante Tensix; para el modelo base se proporciona vía Hugging Face en formatos estándar, pero su ejecución en GPU de consumo no está documentada en la información disponible.
- Opciones de despliegue: `tensix-runner` (repositorio XylolabsInc/tensix-runner) con TT-NN 0.83.0 y kernels Tensix; el soporte de imagen (`--image`) requiere la versión 0.2.0 o posterior. Comandos de ejemplo: `hf download Xylolabs/Sico-GUI-9B-Tenstorrent-Tensix --include "bfp4_obs_v2-packed/*"` y `tensix-runner run ... --image screenshot.png --kernels /path/to/tensix-kernels`.
- Latencia y throughput estimados: según la tabla de benchmarks, con BFP4 observada se alcanzan 59,07 tok/s (tg128) en un Blackhole y 112,81 tok/s en cuatro; con BFP8, 28,51 tok/s en un chip y 78,00 tok/s en cuatro. El consumo medido oscila entre 61,3 W y 238,3 W y la eficiencia entre 1,291 y 2,916 J/tok.
- Nota de configuración: la configuración de cuatro chips BFP8 utiliza `FABRIC_1D_RING`; las cifras corresponden a commits de tensix-runner del 15 al 18 de diciembre de 2026.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Hardware objetivo | Disponibilidad |
|---|---:|---:|---|---|---|---|
| Sico-GUI-9B-Tenstorrent-Tensix | 9B | 262.144 | Agente GUI Android multimodal | MIT | Tenstorrent Blackhole/Wormhole | Hugging Face (0 descargas, 0 likes en el momento de la consulta) |
| microsoft/Sico-GUI-9B | 9B | 262.144 | Agente GUI Android multimodal | MIT | Indistinto (formato estándar), sin despliegue GPU documentado | Hugging Face |
| Sico-GUI-4B | 4B | no disponible en la información | Agente GUI Android multimodal | MIT | no disponible | Hugging Face |
| Sico-GUI-2B / 0.8B | 2B / 0.8B | no disponible en la información | Agente GUI Android multimodal | MIT | no disponible | Hugging Face |

No hay en la información disponible datos de benchmarks de calidad (exactitud en tareas GUI) para comparar el rendimiento frente a los modelos de la misma familia ni frente a otros VLM para GUI.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la información proporcionada; al ser un agente GUI entrenado con datos sintéticos o recolectados mediante co-evolución, puede heredar sesgos de distribución sobre las aplicaciones Android vistas durante el entrenamiento.
- Riesgo de alucinación: al emitir acciones estructuradas, un tap o una navegación erróneos pueden modificar el estado del dispositivo; se recomienda validación o confirmación en pipelines de producción.
- El modelo está orientado a Android y a la interacción por capturas de pantalla; no se documenta su uso en escritorio, iOS o tareas fuera del dominio GUI.
- Limitaciones de contexto o idioma: la longitud de contexto es de 262.144 tokens, pero no se documentan idiomas soportados ni degradación por longitud.
- Restricciones de licencia: MIT para el modelo; la model card advierte que es un proyecto comunitario independiente no afiliado ni respaldado por Tenstorrent Inc., y que Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- Caveats para producción: la compilación Tensix depende de versiones concretas de TT-NN (0.83.0) y de tensix-runner (soportes de fecha diciembre de 2026 y `FABRIC_1D_RING` en 2 y 4 chips BFP8); la reproducibilidad exacta de las cifras requiere esas versiones. El repositorio muestra 0 descargas y 0 likes en el momento de la consulta, por lo que la validación comunitaria es escasa.
- La configuración BFP4 en 1 y 2 chips difiere en un token de la salida greedy de transformers (31+1/32 frente a 32/32), diferencia relevante en tareas deterministas.

## Enlaces

- Hugging Face (esta variante): https://huggingface.co/Xylolabs/Sico-GUI-9B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/microsoft/Sico-GUI-9B
- Colección Sico-GUI: https://huggingface.co/collections/microsoft/sico-gui-6b1266389a3bc20e7a9c1de4
- Sico-GUI-0.8B: https://huggingface.co/microsoft/Sico-GUI-0.8B
- Sico-GUI-2B: https://huggingface.co/microsoft/Sico-GUI-2B
- Sico-GUI-4B: https://huggingface.co/microsoft/Sico-GUI-4B
- Guía de ejecución Xylolabs: https://modelzoo.xylolabs.com/m/sico-gui-9b-tenstorrent-tensix/
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Paper Sico-GUI: https://github.com/microsoft/Sico/blob/main/docs/papers/sico-gui.pdf
- Harness Sico-GUI: https://github.com/microsoft/Sico/tree/main/evolution/model-evolver/sico-gui
- Repositorio Microsoft Sico: https://github.com/microsoft/Sico
- Publicación Microsoft Research sobre evolución de agentes: https://www.microsoft.com/en-us/research/publication/agentic-evolution-from-self-improving-agents-to-co-evolving-human-ai-systems/
- BENCHMARKS.md (calibración y comparativas): https://huggingface.co/Xylolabs/Sico-GUI-9B-Tenstorrent-Tensix/blob/main/BENCHMARKS.md
