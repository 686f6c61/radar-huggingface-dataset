# UnlinkPy/unlink-v2

## Resumen

Unlink-V2 es un modelo de lenguaje de 8.953.803.264 parámetros (aproximadamente 9B) desarrollado por Prathamesh y mantenido por la organización UnlinkPy. Se trata de un ajuste fino (finetune) del modelo `huihui-ai/Huihui-Qwen3.5-9B-abliterated`, que a su vez deriva de la familia Qwen3.5 del equipo Qwen. El modelo está orientado a tareas de ciberseguridad, uso autónomo de ordenador (computer-use) y razonamiento agéntico, e incorpora un proceso de "abliteración" a nivel de pesos que elimina los mecanismos de rechazo y las respuestas moralizantes.

La propuesta diferencial del modelo es la integración nativa de bloques XML estructurados para la deliberación y la ejecución de acciones: etiquetas think, steps, checks, screenshot, command, read, write, input, vuln y skill. Estos bloques permiten al modelo encadenar planes de ejecución, validar el entorno, invocar comandos de shell, inspeccionar ficheros y encadenar conjuntos de habilidades especializadas (por ejemplo, `security-audit` o `claude-computer-use`).

El modelo se distribuye con licencia Apache 2.0, en formato safetensors, con un repositorio de 18,1 GB, y declara soporte exclusivo para inglés. La model card menciona una ventana de contexto de hasta 1M de tokens (etiqueta `1m-context`), aunque este dato no se detalla en las especificaciones técnicas del repositorio. Por su enfoque libre de rechazos y su orientación a la ejecución de comandos, resulta relevante para investigadores en seguridad ofensiva y para desarrolladores que construyen agentes autónomos, pero exige precauciones importantes en producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5, tipo `qwen3_5_text`), con abliteración a nivel de pesos |
| Parámetros totales | 8.953.803.264 (aproximadamente 9B) |
| Parámetros activos | no disponible (no es un modelo MoE según la información disponible) |
| Longitud de contexto | hasta 1M de tokens según la etiqueta `1m-context` de la model card; no confirmado en specs técnicas |
| Tipos de cuantización | no disponible en la información proporcionada (pesos en safetensors; se asume compatibilidad con cuantizaciones estándar tipo GGUF/AWQ, pero no se documenta) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Unlink-V2 se construye sobre la arquitectura transformer de Qwen3.5 en su variante de 9B, etiquetada en el repositorio como `qwen3_5_text`. El modelo base inmediato es `huihui-ai/Huihui-Qwen3.5-9B-abliterated`, un modelo ya sometido a abliteración, es decir, a una modificación de los pesos que suprime la dirección de rechazo en el espacio de activaciones. Sobre esa base, UnlinkPy aplica un ajuste fino adicional orientado a tareas de agente autónomo, computer-use y ciberseguridad.

La innovación técnica principal no reside en la arquitectura, sino en el formato de interacción: el modelo está entrenado para emitir bloques XML estructurados que separan la deliberación interna (etiquetas think y steps) de la validación del entorno (checks) y de las acciones concretas (command, read, write, input, screenshot, vuln, skill). Este esquema facilita el parseo determinista por parte de orquestadores de agentes y permite encadenar habilidades modulares. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO en esta fase de ajuste.

## Capacidades

- Generación de texto conversacional en inglés con razonamiento interno explícito mediante etiquetas think.
- Planificación multi-paso con descomposición secuencial de tareas mediante etiquetas steps.
- Ejecución de comandos de shell, terminal y bash mediante etiquetas command.
- Inspección y escritura de ficheros y código fuente mediante etiquetas read y write.
- Captura y procesamiento de buffers visuales de interfaz mediante etiquetas screenshot (computer-use).
- Auditoría de vulnerabilidades y reporte de offsets de memoria mediante etiquetas vuln.
- Invocación y encadenamiento de conjuntos de habilidades modulares mediante etiquetas skill (por ejemplo, `antigravity-guide`, `security-audit`, `claude-computer-use`).
- Comportamiento libre de rechazos (zero-refusal) y sin respuestas moralizantes, gracias a la abliteración a nivel de pesos.
- Soporte declarado de contexto largo de hasta 1M de tokens (según etiqueta de la model card).
- Capacidad de razonamiento agéntico autónomo y de uso de ordenador (OS-agent, computer-use).

## Casos de uso

- Auditoría de seguridad automatizada: el modelo puede recibir el contenido de un repositorio, inspeccionar ficheros con etiquetas read, razonar sobre posibles fallos con etiquetas think y emitir hallazgos estructurados con etiquetas vuln, lo que facilita la integración en pipelines de revisión de código.
- Pruebas de penetración asistidas: gracias a la emisión de comandos de shell mediante etiquetas command y a la ausencia de rechazos, puede generar y ejecutar secuencias de reconocimiento y explotación en entornos de laboratorio controlados, siempre bajo supervisión humana.
- Automatización de tareas de sistema operativo (computer-use): con las etiquetas screenshot, input y command, el modelo puede operar interfaces gráficas y de terminal para completar flujos de trabajo repetitivos, como la configuración de servicios o la instalación de dependencias.
- Agentes autónomos de resolución de incidencias: el esquema checks permite validar precondiciones y postcondiciones del entorno antes y después de cada acción, lo que reduce el riesgo de ejecuciones erróneas en pipelines de automatización de operaciones (AIOps).
- Análisis de malware y ingeniería inversa: la combinación de etiquetas read, think y skill (por ejemplo, habilidades de reverse engineering) permite al modelo examinar binarios, extraer cadenas y documentar el comportamiento observado de forma estructurada.
- Generación de scripts de automatización en producción: el modelo puede producir código de shell y Python con validaciones de entorno integradas, adecuado para tareas de despliegue o mantenimiento que requieran razonamiento sobre el estado del sistema.
- Investigación en alineación y seguridad de IA: al ser un modelo abliterado con comportamiento libre de rechazos, sirve como caso de estudio para analizar los efectos de la supresión de la dirección de rechazo en modelos de 9B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (FP16/BF16): aproximadamente 18 GB solo para los pesos, más overhead de activaciones y caché KV; se recomienda un mínimo de 24 GB para contexto moderado.
- VRAM estimada en cuantización de 8 bits: alrededor de 9-10 GB; en 4 bits: aproximadamente 5-6 GB (estimaciones basadas en el tamaño de parámetros, no confirmadas por el autor).
- GPU recomendadas para FP16: NVIDIA A100 (40/80 GB), H100, L40S o RTX 6000 Ada; para cuantizaciones de 8 y 4 bits, RTX 4090 (24 GB) y RTX 3090 (24 GB) son suficientes.
- Cabe en GPU de consumo: sí, en tarjetas con 24 GB o más en cuantizaciones de 8/4 bits; en FP16 requiere 24 GB como mínimo y puede quedar justo con contexto largo.
- Opciones de despliegue: al estar en safetensors y derivar de Qwen3.5, es compatible con vLLM, TGI, llama.cpp (previa conversión a GGUF) y Ollama (previa conversión); no se documenta compatibilidad explícita en el repositorio.
- Latencia y throughput: no disponibles en la información proporcionada. El contexto de 1M de tokens, si se confirma, implicaría un consumo de caché KV muy elevado y requeriría técnicas de atención eficiente o paralelización.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Unlink-V2 | ~9B | hasta 1M (según etiqueta) | Ciberseguridad, computer-use, agente autónomo, abliterado | Apache 2.0 | Hugging Face |
| huihui-ai/Huihui-Qwen3.5-9B-abliterated | ~9B | no disponible | Base abliterada de Qwen3.5 | no disponible en la información | Hugging Face |
| Qwen3.5 (9B, familia base) | ~9B | no disponible | Modelo generalista de texto | no disponible en la información | Hugging Face |
| Modelos abliterados de 8-9B (familia Llama/Mistral) | 8-9B | 8K-128K típicamente | Generalistas sin rechazos | varía (Llama, Apache) | Hugging Face |

La comparativa se limita a la información disponible; no se dispone de datos de rendimiento comparativo (benchmarks) para establecer diferencias cuantitativas con las alternativas.

## Limitaciones y advertencias

- El modelo está entrenado y declarado únicamente para inglés; su rendimiento en castellano u otros idiomas no está garantizado.
- La abliteración a nivel de pesos elimina los mecanismos de rechazo, lo que implica un riesgo elevado de generar contenido dañino, instrucciones de explotación o código malicioso sin filtros; no es adecuado para despliegues públicos sin moderación externa.
- Riesgo de alucinación inherente a los modelos de 9B, especialmente en tareas de razonamiento complejo o auditoría de seguridad, donde una alucinación puede tener consecuencias graves.
- La emisión de comandos de shell y la capacidad de computer-use exigen sandboxing estricto y supervisión humana; ejecutar sus salidas directamente en producción es peligroso.
- La ventana de contexto de 1M de tokens no está confirmada en las especificaciones técnicas y, de ser real, implicaría costes de memoria y latencia muy elevados.
- No se documentan los datos de entrenamiento ni los procesos de alineación posteriores, lo que dificulta evaluar sesgos y comportamientos no deseados.
- La licencia Apache 2.0 permite uso comercial, pero el usuario asume toda la responsabilidad legal y ética derivada del uso de un modelo sin rechazos en contextos de ciberseguridad.
- El modelo tiene un historial muy limitado (129 descargas, 2 likes) y no cuenta con validación independiente ni benchmarks publicados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/UnlinkPy/unlink-v2
- Modelo base: https://huggingface.co/huihui-ai/Huihui-Qwen3.5-9B-abliterated
- Perfil del desarrollador principal: https://huggingface.co/prathameshpatil369
- Familia Qwen (equipo Qwen): no disponible enlace directo en la información proporcionada
- Papers, blogs o demos adicionales: no disponibles en la información proporcionada
