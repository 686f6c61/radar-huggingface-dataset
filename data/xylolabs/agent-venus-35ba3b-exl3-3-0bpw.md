# Xylolabs/Agent-Venus-35BA3B-EXL3-3.0bpw

## Resumen

Agent-Venus-35BA3B-EXL3-3.0bpw es una cuantización de 3 bits (EXL3, 3.0 bits por peso) del modelo multimodal de mezcla de expertos inclusionAI/Agent-Venus-35BA3B, publicada por Xylolabs para su uso con TabbyAPI y el runtime exllamav3. Conserva la torre de visión y la cabeza MTP (multi-token prediction) del modelo original, por lo que mantiene las capacidades de entrada imagen-texto del modelo base. El objetivo de esta variante es reducir la huella de memoria hasta aproximadamente 16,34 GB de pesos en GPU, de modo que el modelo pueda ejecutarse en tarjetas NVIDIA de 24 GB de VRAM junto con la caché de contexto.

El modelo base pertenece a la familia Agent-Venus de Ant Group (Venus Team), formada por agentes multimodales MoE diseñados para trabajar con herramientas, ficheros, navegadores y aplicaciones de escritorio, respetando el alcance de la petición del usuario. La variante de 35BA3B indica 35 mil millones de parámetros totales y 3 mil millones activos por token; el modelo hermano de la familia es Agent-Venus-125BA6B (125 mil millones totales, 6 mil millones activos). La familia se presenta con un informe técnico (arXiv 2612.39625) y soporte para idiomas inglés y chino.

Esta cuantización es relevante ahora porque permite desplegar localmente un agente multimodal MoE sobre GPU de consumo de gama alta, con una penalización de fidelidad respecto a BF16 medida por divergencia KL media de 0,1623, y con un rendimiento que el autor cifra en 161 tokens por segundo en una NVIDIA H200 con 32.768 tokens de contexto.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE multimodal (tipo qwen4_moe) con torre de visión y cabeza MTP; el modelo base es un transformer de mezcla de expertos |
| Parámetros totales | 35B (según el nombre del modelo; el recuento no está verificado según la metadata del Hub) |
| Parámetros activos | 3B (según el nombre del modelo; no verificado) |
| Longitud de contexto | 32.768 tokens (configuración de ejemplo en TabbyAPI con `--max-seq-len 32768 --cache-size 32768`); longitud máxima del modelo base no disponible |
| Tipos de cuantización | EXL3 a 3,0 bits por peso (exl3, 3-bit) |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors con cuantización EXL3 (librería exllamav3) |

## Arquitectura y entrenamiento

El modelo base es un agente multimodal de tipo MoE con una torre de visión que le permite procesar entradas imagen-texto. La familia Agent-Venus se entrenó para resolver tareas agénticas (uso de herramientas, manejo de ficheros, navegador y aplicaciones de escritorio) respetando el alcance de la petición, un enfoque que Ant Group presenta como un avance simultáneo en capacidad y seguridad ("Advancing the Capability–Safety Frontier in Efficient Agentic Intelligence"). Los detalles concretos del dataset, el número de tokens de entrenamiento, la composición de los datos y si hubo RLHF o DPO no están disponibles en la información proporcionada; el informe técnico de referencia es arXiv 2612.39625.

La variante EXL3 de Xylolabs aplica cuantización de pesos a 3,0 bits por peso manteniendo la torre de visión y la cabeza MTP. El autor publica una medición de fidelidad frente a BF16 sobre ocho textos, mediante divergencia KL media: 0,1623 para EXL3 3.0 bpw, con un top-1 de coincidencia del 88,11 %, frente a 0,0665 y 92,95 % en EXL3 5.0 bpw o 0,0749 y 92,74 % en Q6_K. La captura de la tabla indica además una penalización mayor en las respuestas generadas por el propio modelo ("own replies": 0,0999 en EXL3 3.0 bpw frente a 0,0320 en Q6_K) y en las llamadas a herramientas (0,4853 frente a 0,3477). El repo incluye además una tabla n-gram de 20,8 GB que se lee de disco y no ocupa memoria de GPU; el autor recomienda SSD. Respecto a innovaciones específicas de decodificación (por ejemplo, decodificación especulativa o atención lineal), no hay información disponible en el material proporcionado.

## Capacidades

- Generación de texto conversacional multi-turno.
- Razonamiento multimodal: procesamiento de entradas imagen-texto (pipeline `image-text-to-text`).
- Uso de herramientas y function calling (tags `agent` y `tool-use`).
- Automatización de escritorio y uso de ordenador (tag `computer-use`, con la Agent-Venus CUA Skill y una demo de clic en macOS publicada el 25 de diciembre de 2026).
- Razonamiento agéntico multi-paso orientado a tareas con ficheros, navegador y aplicaciones.
- Modo de pensamiento configurable: se puede desactivar con `chat_template_kwargs: {"enable_thinking": false}`.
- Soporte multilingüe limitado a inglés y chino.
- Compatibilidad con TabbyAPI y el runtime exllamav3, incluyendo la torre de visión (`--vision true`).

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con 32.768 tokens de contexto configurados y reconocer imágenes adjuntas (capturas, documentos) gracias a su pipeline imagen-texto. La cuantización a 3 bpw permite desplegarlo en una única GPU de 24 GB, abaratando el coste por conversación.
- Agente de automatización de escritorio: con la CUA Skill y la capacidad de uso de ordenador, puede ejecutar tareas como rellenar formularios, navegar por aplicaciones o realizar clics guiados, con el modelo cargado en TabbyAPI y visión activada.
- Asistente de programación con tool calling: puede invocar herramientas y APIs en pipelines de integración, por ejemplo para consultar el estado de un repositorio o lanzar tareas de CI/CD, aunque la penalización en llamadas a herramientas de esta cuantización (KL 0,4853) aconseja validar las salidas.
- Automatización de flujos con ficheros y navegador: tareas de extracción de datos de páginas web o gestión de documentos, aprovechando el entrenamiento específico de la familia en entornos de ficheros y navegador.
- Análisis de documentos e imágenes en local: procesamiento de capturas o documentación visual en inglés y chino en un entorno con GPU de 24 GB, sin enviar datos a servicios en la nube, algo relevante para datos sensibles.
- Evaluación e investigación de agentes: el modelo es un caso de estudio para medir el compromiso capacidad-seguridad en agentes eficientes (3B activos) y para comparar cuantizaciones EXL3 frente a GGUF con las métricas KL publicadas.
- Prototipado en estaciones de trabajo: el proceso de arranque documentado (clonado de TabbyAPI, descarga con `hf download` y arranque con `./start.sh`) permite tener el agente operativo en minutos sobre una tarjeta de 24 GB.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La documentación sí incluye métricas de fidelidad de la cuantización frente a BF16 sobre ocho textos:

| Cuantización | Peso en GPU | Tamaño total | Mean KL | Llamadas a herramientas | Respuestas propias | Top-1 |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs Q6_K (GGUF) | 29,44 GB | 52,68 GB | 0,0749 | 0,3477 | 0,0320 | 92,74 % |
| Xylolabs Q5_K_M (GGUF) | 26,63 GB | 43,13 GB | 0,0803 | 0,3526 | 0,0390 | 92,25 % |
| Xylolabs EXL3 5.0 bpw | 24,75 GB | 45,55 GB | 0,0665 | 0,2891 | 0,0341 | 92,95 % |
| Xylolabs Q4_K_M (GGUF) | 23,29 GB | 35,76 GB | 0,1066 | 0,4239 | 0,0529 | 90,94 % |
| Xylolabs EXL3 4.0 bpw | 20,55 GB | 41,35 GB | 0,0937 | 0,3593 | 0,0519 | 91,32 % |
| Xylolabs IQ4_XS (GGUF) | 20,07 GB | 32,54 GB | 0,1313 | 0,4867 | 0,0678 | 89,65 % |
| Xylolabs Q3_K_M (GGUF) | 19,03 GB | 31,44 GB | 0,1582 | 0,5690 | 0,0873 | 88,55 % |
| Xylolabs IQ3_XXS (GGUF) | 16,80 GB | 29,20 GB | 0,1968 | 0,6462 | 0,1192 | 87,02 % |
| Xylolabs EXL3 3.0 bpw | 16,34 GB | 37,14 GB | 0,1623 | 0,4853 | 0,0999 | 88,11 % |
| Xylolabs IQ2_M (GGUF) | 14,76 GB | 27,17 GB | 0,2692 | 0,7664 | 0,1740 | 84,59 % |

El autor indica además que, con 32.768 tokens de contexto, la cuantización consume 16,3 GiB de memoria de GPU y genera 161 tokens por segundo en una NVIDIA H200. Para el modelo base, el repositorio de inclusionAI enlaza a resultados completos de evaluación (carpeta `benchmarks/README.md` del GitHub del proyecto), no reproducidos aquí.

## Requisitos de hardware

- VRAM estimada: alrededor de 16,34 GB de pesos en GPU según el autor (16,3 GiB con el contexto configurado a 32.768 tokens). A ello se suma la tabla n-gram de 20,8 GB que se lee de disco y no ocupa memoria de GPU, por lo que se recomienda almacenamiento SSD.
- GPU recomendadas: el autor indica que esta es la menor de sus tres variantes y está pensada para tarjetas de 24 GB. En el arranque documentado se exige una NVIDIA con 24 GB de memoria; el rendimiento de 161 tokens/s se cita sobre una NVIDIA H200.
- GPU de consumo: sí cabe en tarjetas de 24 GB; modelos concretos de consumo no se detallan en la información disponible.
- Opciones de despliegue: TabbyAPI con exllamav3 (procedimiento documentado, con `--vision true` para activar la torre de visión); para GGUF se enlazan ficheros de la misma autora aptos para llama.cpp, no aplicables directamente a este repo EXL3.
- Latencia y throughput: 161 tokens/s en una NVIDIA H200 con 32.768 tokens de contexto según el autor; no hay más mediciones de latencia o throughput disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros totales / activos | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Agent-Venus-35BA3B-EXL3-3.0bpw | 35B / 3B (según nombre, no verificado) | 32.768 configurados en TabbyAPI | EXL3 3.0 bpw | Apache-2.0 | Hugging Face (exllamav3 / TabbyAPI) |
| inclusionAI/Agent-Venus-35BA3B | 35B / 3B (según nombre, no verificado) | No disponible | BF16/base | Apache-2.0 | Hugging Face |
| inclusionAI/Agent-Venus-125BA6B | 125B / 6B (según nombre, no verificado) | No disponible | Base | Apache-2.0 (según repositorio de la familia) | Hugging Face |
| Xylolabs/Agent-Venus-35BA3B-GGUF | 35B / 3B | No disponible | GGUF (Q3_K_M, Q6_K, etc.) | Apache-2.0 | Hugging Face (llama.cpp) |

La comparativa directa con modelos de otros fabricantes del mismo tamaño no está disponible en el material proporcionado.

## Limitaciones y advertencias

- Fidelidad reducida: la cuantización a 3,0 bpw aparece con Mean KL de 0,1623 frente a 0,0749 de Q6_K y 0,0665 de EXL3 5.0 bpw; las llamadas a herramientas son la parte más afectada (0,4853), lo que puede degradar la fiabilidad en agentes que dependen de tool calling.
- El recuento de parámetros indicado en el nombre (35BA3B) no está verificado, según la metadata del Hub; no debe inferirse memoria ni tamaño de pesos a partir de ese número.
- Idiomas limitados a inglés y chino; el rendimiento en castellano no está documentado.
- Longitud de contexto máxima del modelo base no disponible; la configuración de 32.768 tokens es la de ejemplo del autor y está condicionada por la VRAM disponible.
- Sesgos y riesgo de alucinación: no hay documentación específica en la información proporcionada; el modelo base es un agente multimodal entrenado con foco en seguridad y alcance de la petición, pero no se detallan evaluaciones de sesgo.
- Restricciones de licencia: Apache-2.0 permite uso comercial; deben consultarse el fichero NOTICE del repositorio y la licencia del modelo base.
- Almacenamiento: además de los pesos, se recomienda SSD por la tabla n-gram de 20,8 GB leída de disco.
- Dependencia de runtime: la variante EXL3 requiere exllamav3/TabbyAPI; no es directamente utilizable en llama.cpp, vLLM u Ollama.
- El modelo es un snapshot reciente (creado el 29 de diciembre de 2026) con 0 descargas y 0 likes, por lo que no existe aún validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Agent-Venus-35BA3B-EXL3-3.0bpw
- Modelo base: https://huggingface.co/inclusionAI/Agent-Venus-35BA3B
- Modelo hermano 125BA6B: https://huggingface.co/inclusionAI/Agent-Venus-125BA6B
- Variante GGUF de Xylolabs: https://huggingface.co/Xylolabs/Agent-Venus-35BA3B-GGUF
- Informe técnico (PDF): https://arxiv.org/pdf/2612.39625
- Página del proyecto: https://www.inclusion-ai.org/Agent-Venus/
- Repositorio GitHub: https://github.com/inclusionAI/Agent-Venus/
- Resultados completos de evaluación: https://github.com/inclusionAI/Agent-Venus/blob/main/benchmarks/README.md
- Codebook: https://github.com/inclusionAI/Agent-Venus/blob/main/codebook/README.md
- Skill CUA: https://github.com/inclusionAI/Agent-Venus/blob/main/skills/agent-venus-cua/SKILL.md
- Demo de clic en macOS: https://github.com/inclusionAI/Agent-Venus/blob/main/skills/agent-venus-cua/references/macos.md#click-demo
- TabbyAPI: https://github.com/theroyallab/tabbyAPI
- Licencia del modelo base: https://huggingface.co/inclusionAI/Agent-Venus-35BA3B/blob/main/LICENSE
- README en chino del modelo base: https://huggingface.co/inclusionAI/Agent-Venus-35BA3B/blob/main/README_CN.md
