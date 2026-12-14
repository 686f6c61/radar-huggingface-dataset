# Xylolabs/Sico-GUI-4B-GGUF

## Resumen

Sico-GUI-4B-GGUF es la versión cuantizada en formato GGUF del modelo multimodal Sico-GUI-4B, desarrollado por Microsoft Research dentro del proyecto Sico. Se trata de un agente de interfaz gráfica (GUI agent) especializado en Android que observa la pantalla del dispositivo mediante capturas de imagen y emite acciones estructuradas (tap, type, scroll, navigate, answer) para completar tareas de extremo a extremo. El modelo base parte de Qwen3.5-4B y ha sido afinado a lo largo de siete rondas de co-evolución datos-modelo, una metodología en la que las interacciones del propio agente alimentan la siguiente iteración de entrenamiento. Esta versión GGUF, publicada por Xylolabs, permite ejecutar el modelo en llama.cpp con cuantizaciones que van desde IQ2_M (1,58 GB) hasta Q8_0 (4,48 GB), además de incluir los proyectores multimodales mmproj en BF16 y Q8_0. Es relevante porque acerca un agente GUI multimodal de 4B parámetros a hardware de consumo, manteniendo una fidelidad respecto a BF16 medida en términos de divergencia KL y acuerdo top-1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LM multimodal decoder-only (imagen + texto → texto) |
| Parametros totales | 4.205.751.296 (aproximadamente 4B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | IQ2_M, IQ3_XXS, IQ3_XS, Q3_K_M, IQ3_M, IQ4_XS, IQ4_NL, Q4_K_M, Q5_K_M, Q6_K, Q8_0; proyectores mmproj-BF16 y mmproj-Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only multimodal que procesa como entrada la tarea del usuario en texto, la captura de pantalla actual y resúmenes de pasos previos, y genera como salida un bloque de razonamiento seguido de un bloque de llamada a herramienta con una acción JSON etiquetada en XML. Deriva de Qwen3.5-4B y fue afinado por Microsoft Sico entre octubre y noviembre de 2026 sobre 8 GPU NVIDIA H20 durante 3,4 días repartidos en siete rondas.

La innovación metodológica es la co-evolución datos-modelo: cada ronda acopla la exploración del modelo (que genera trayectorias y enriquece el grafo de máquina de estados, SMG, de cada aplicación) con la extracción de ejemplos de entrenamiento y el ajuste sobre los datos acumulados. La versión GGUF fue cuantizada por Xylolabs con OBS/GPTQ e incluye los proyectores multimodales necesarios para el procesamiento de imagen en llama.cpp.

## Capacidades

- Percepción visual de capturas de pantalla de Android y comprensión del estado de la interfaz.
- Generación de acciones estructuradas: tap, type, scroll, navigate y answer.
- Razonamiento multi-paso con bloque de razonamiento y resumen de cada paso antes de la acción.
- Ejecución de tareas de extremo a extremo en aplicaciones Android mediante llamadas a herramienta en formato JSON.
- Soporte de tool calling / function calling con acciones etiquetadas en XML.
- Capacidad conversacional y de respuesta a preguntas sobre el estado de la pantalla.
- Ejecución local en llama.cpp con soporte de proyector multimodal (mmproj).
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Automatización de tareas en Android: el modelo recibe la captura de pantalla y emite la secuencia de taps y escritura necesaria para completar un flujo, adecuado por su entrenamiento específico en GUI y su contexto de 262.144 tokens para mantener el historial de pasos.
- Testing automatizado de aplicaciones móviles: se puede integrar en pipelines de CI para recorrer pantallas y verificar que los flujos de usuario funcionan, aprovechando la salida estructurada de acciones y el resumen de cada paso.
- Asistencia a usuarios con discapacidad visual: el modelo interpreta la pantalla y responde con acciones o descripciones, usando la capacidad de answer y el razonamiento por pasos.
- Agentes de atención al cliente dentro de apps: gestión de conversaciones multi-turno con contexto largo y ejecución de acciones en la interfaz para resolver incidencias.
- Extracción de datos de aplicaciones: navegación programática por pantallas para recopilar información visible, con registro del razonamiento en cada paso.
- Despliegue en dispositivos de borde o estaciones de trabajo: las cuantizaciones IQ3_XXS (1,90 GB) y Q4_K_M (2,73 GB) permiten ejecutar el agente en hardware modesto con llama.cpp, manteniendo una fidelidad alta respecto a BF16.
- Investigación en agentes GUI: reproducción de la metodología de co-evolución datos-modelo sobre un modelo abierto y ligero para experimentar con nuevas tareas y aplicaciones.

## Benchmarks y rendimiento

Los datos publicados por Xylolabs miden la fidelidad de cada cuantización frente a BF16 en llama.cpp sobre NVIDIA H200 (`-ngl 99`), usando WikiText-2, chat y texto reservado (held-out). Se reportan divergencia KL, acuerdo top-1 y una métrica Ans7 (aciertos sobre 7).

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | Held-out KL | top-1 | Ans7 |
|---|---:|---:|---:|---:|---:|---:|---:|
| IQ2_M | 1,58 GB | 0,323347 | 72,92% | 0,326866 | 0,302638 | 75,40% | 5/7 |
| IQ3_XXS | 1,90 GB | 0,147295 | 81,84% | 0,162959 | 0,136951 | 83,37% | 7/7 |
| IQ3_XS | 1,97 GB | 0,132618 | 82,78% | 0,146472 | 0,121225 | 84,30% | 6/7 |
| Q3_K_M | 2,07 GB | 0,102208 | 84,76% | 0,114052 | 0,097359 | 85,22% | 6/7 |
| IQ3_M | 2,26 GB | 0,082597 | 86,00% | 0,097127 | 0,075497 | 86,96% | 6/7 |
| IQ4_XS | 2,43 GB | 0,036981 | 90,90% | 0,047838 | 0,034470 | 91,13% | 6/7 |
| IQ4_NL | 2,71 GB | 0,031695 | 91,78% | 0,036927 | 0,026775 | 92,22% | 6/7 |
| Q4_K_M | 2,73 GB | 0,027114 | 92,21% | 0,032966 | 0,023646 | 92,85% | 6/7 |
| Q5_K_M | 3,28 GB | 0,007478 | 95,94% | 0,014745 | 0,006645 | 96,08% | 6/7 |
| Q6_K | 3,68 GB | 0,003774 | 97,18% | 0,006540 | 0,002962 | 97,12% | 6/7 |
| Q8_0 | 4,48 GB | 0,001720 | 98,13% | 0,004830 | 0,001417 | 98,23% | 6/7 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2 GB con IQ3_XXS, 3 GB con Q4_K_M y 5 GB con Q8_0, más el proyector multimodal (mmproj-BF16 o mmproj-Q8_0) y el contexto adicional.
- GPU recomendadas: NVIDIA H200 para la medición de referencia; cualquier GPU con suficiente VRAM para la cuantización elegida.
- Cabe en GPU de consumo: sí, las cuantizaciones IQ3_XXS (1,90 GB), IQ4_XS (2,43 GB) y Q4_K_M (2,73 GB) encajan en tarjetas de 6-8 GB; Q8_0 (4,48 GB) requiere al menos 6-8 GB.
- Opciones de despliegue: llama.cpp mediante `llama-server` (comando `llama-server -hf Xylolabs/Sico-GUI-4B-GGUF:Q4_K_M --mmproj mmproj-BF16.gguf --jinja`); también compatible con endpoints de Hugging Face según las etiquetas del repositorio.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---:|---:|---|---|---|
| Sico-GUI-4B-GGUF | 4B | 262.144 | MIT | GGUF | Agente GUI Android cuantizado |
| microsoft/Sico-GUI-4B | 4B | 262.144 | MIT | safetensors | Modelo base original |
| microsoft/Sico-GUI-2B | 2B | no disponible | MIT | safetensors | Variante menor de la misma familia |
| microsoft/Sico-GUI-9B | 9B | no disponible | MIT | safetensors | Variante mayor de la misma familia |

No se dispone de datos de rendimiento comparativo frente a otros agentes GUI en la información proporcionada.

## Limitaciones y advertencias

- El modelo está especializado en GUI de Android; su rendimiento fuera de ese dominio no está documentado.
- La cuantización introduce pérdida de fidelidad: IQ2_M cae a 72,92% de acuerdo top-1 y 5/7 en Ans7, por lo que no se recomienda para producción.
- Riesgo de alucinación en la interpretación de capturas de pantalla y en la generación de acciones, especialmente con cuantizaciones agresivas.
- Los idiomas soportados no están especificados; el comportamiento multilingüe no está garantizado.
- La licencia MIT permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3.5-4B y del proyecto Sico.
- El repositorio GGUF tiene 0 likes y fue creado en diciembre de 2026; la validación comunitaria es limitada.
- El tamaño del repositorio (30,1 GB) incluye todas las cuantizaciones; la descarga selectiva de un archivo reduce el espacio necesario.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/Xylolabs/Sico-GUI-4B-GGUF
- Modelo base: https://huggingface.co/microsoft/Sico-GUI-4B
- Familia Sico-GUI-0.8B: https://huggingface.co/microsoft/Sico-GUI-0.8B
- Familia Sico-GUI-2B: https://huggingface.co/microsoft/Sico-GUI-2B
- Familia Sico-GUI-9B: https://huggingface.co/microsoft/Sico-GUI-9B
- Colección Sico-GUI: https://huggingface.co/collections/microsoft/sico-gui-6b1266389a3bc20e7a9c1de4
- Paper Sico-GUI: https://github.com/microsoft/Sico/blob/main/docs/papers/sico-gui.pdf
- Repositorio Sico: https://github.com/microsoft/Sico
- Harness de evolución: https://github.com/microsoft/Sico/tree/main/evolution/model-evolver/sico-gui
- Publicación Microsoft Research: https://www.microsoft.com/en-us/research/publication/agentic-evolution-from-self-improving-agents-to-co-evolving-human-ai-systems/
- Modelo base Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Repositorio de cuantización Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks completos: https://huggingface.co/Xylolabs/Sico-GUI-4B-GGUF/blob/main/BENCHMARKS.md
