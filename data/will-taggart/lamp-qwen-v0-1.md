# will-taggart/LAMP-Qwen-v0.1

## Resumen

LAMP-Qwen v0.1 es un prototipo de investigación desarrollado por William Taggart (Virginia Tech) que implementa Latent Associative Memory Programming (LAMP) sobre el modelo base Qwen3.5-0.8B. No se trata de un fine-tune ni de un adaptador LoRA/PEFT convencional: añade un mecanismo de memoria numérica editable e independiente que permite modificar las respuestas del modelo sin reentrenar sus pesos, que permanecen congelados. Un writer forward-only crea asociaciones entre preguntas y respuestas deseadas, y un runtime de inferencia personalizado las aplica durante la generación.

El modelo mantiene la arquitectura transformer del Qwen3.5-0.8B original (ancho oculto de 1.024) e inserta tensores de memoria separados en el bloque decoder final, tras el residual de atención y antes de la normalización de la FFN, incluyendo su propia ruta residual. La capacidad de memoria es de 1.000 slots de reconocimiento. El proyecto se distribuye principalmente como una aplicación nativa SwiftUI para macOS en Apple Silicon (macOS 26 o superior), auto-contenida, firmada y notarizada por Apple, de aproximadamente 1,75 GB.

Su relevancia es fundamentalmente investigadora y educativa: demuestra un enfoque de memoria asociativa editable sobre un modelo congelado, con una interfaz para comparar respuestas originales y alteradas, escribir memorias y editar directamente los valores numéricos. No es un checkpoint estándar de Hugging Face ni es compatible con el ecosistema habitual de despliegue (Ollama estándar no lo ejecuta).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen3.5-0.8B) con extensión de memoria asociativa latente; pesos base congelados |
| Parametros totales | 0,8B en el modelo base; parámetros adicionales de memoria no disponibles |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (runtime en float32) |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | Tensores de memoria separados; runtime propio (Transformers, PyTorch, float32, decodificación greedy); no compatible con safetensors/GGUF estándar |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-0.8B (revisión `2fc06364715b967f1860aea9cf38778875588b17`) y añade tensores de memoria e hooks de inferencia sin modificar ningún parámetro del modelo base. La memoria se ubica en el bloque decoder final, después del residual de atención y antes de la normalización de la FFN, incluyendo su ruta residual. El ancho oculto es de 1.024 y la capacidad de memoria es de 1.000 slots de reconocimiento.

El writer por defecto aplica ajustes de secuencia por token validados. La inferencia se ejecuta con Transformers y PyTorch en float32 con decodificación greedy, y las preguntas se procesan de forma independiente. No se dispone de información sobre el volumen de datos de entrenamiento, composición del dataset ni uso de RLHF/DPO, ya que no se trata de un entrenamiento convencional sino de la programación de una memoria asociativa externa.

## Capacidades

- Generación de texto condicionada por memoria asociativa editable: permite alterar respuestas escribiendo nuevas asociaciones pregunta-respuesta sin reentrenar.
- Comparación entre respuesta original y respuesta con memoria activada.
- Programación de memoria mediante un writer forward-only con control de modo, límite de tokens, slot, umbral y ganancia.
- Catálogo de 1.000 preguntas de ejemplo para alimentar el writer.
- Inspección, activación/desactivación, ajuste, borrado, importación y exportación de slots de memoria.
- Edición directa de filas numéricas completas en las matrices de memoria.
- Ejecución local y offline en macOS.
- No se documenta soporte de tool calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Investigación en memorias editables: estudiar cómo se pueden modificar respuestas de un modelo congelado mediante escritura de asociaciones, sin tocar los pesos originales.
- Educación y demostraciones: ilustrar en un aula el concepto de memoria asociativa latente y su diferencia con el fine-tuning, usando la comparación integrada entre respuesta base y alterada.
- Experimentación con activation steering: analizar el efecto de ajustes por token en la ruta residual del bloque final.
- Prototipado de asistentes con correcciones puntuales: programar respuestas deseadas para preguntas concretas y validarlas en la app de escritorio.
- Auditoría de memorias: inspeccionar y editar directamente los valores numéricos de los slots para entender qué información se ha codificado.
- Evaluación de robustez: comparar sistemáticamente las respuestas del modelo base frente a las respuestas con memoria sobre el catálogo de 1.000 preguntas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Hardware probado: M4 Mac mini con 16 GB de memoria unificada, usando Metal/MPS.
- VRAM/memoria estimada: no disponible de forma oficial; el paquete macOS ocupa aproximadamente 1,75 GB y la app instalada unos 2,5 GiB.
- GPU recomendadas: Apple Silicon (probado en M4); no se documenta soporte para A100, H100 ni RTX.
- Cabe en GPU de consumo: sí, en equipos Apple Silicon con memoria unificada suficiente; no se confirma en GPUs NVIDIA de consumo.
- Opciones de despliegue: aplicación macOS auto-contenida (SwiftUI) o runtime propio con Transformers/PyTorch en float32. No funciona con Ollama estándar ni con `from_pretrained` convencional.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Memoria editable | Licencia | Despliegue |
|---|---|---|---|---|---|
| LAMP-Qwen v0.1 | 0,8B base + memoria | No disponible | Sí (1.000 slots) | MIT | App macOS / runtime propio |
| Qwen3.5-0.8B (base) | 0,8B | No disponible | No | No disponible | Estándar (Transformers, vLLM, etc.) |
| Fine-tune/LoRA convencional sobre Qwen3.5-0.8B | 0,8B | No disponible | No (requiere reentrenar) | Según autor | Estándar |

La comparación con alternativas de memoria editable o activation steering no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Prototipo de investigación: no es un checkpoint de producción ni un adaptador PEFT; requiere el runtime incluido o la app de macOS.
- `from_pretrained("will-taggart/LAMP-Qwen-v0.1")` no instala el mecanismo de memoria; Ollama estándar no lo ejecuta.
- Solo soporta inglés según la model card.
- Solo se ha probado en macOS 26 o superior sobre Apple Silicon; no se soportan Macs Intel ni versiones anteriores de macOS.
- Inferencia en float32 con decodificación greedy; sin datos de latencia ni throughput.
- Riesgo de alucinación inherente al modelo base de 0,8B, no evaluado en esta release.
- Sesgos no documentados; al ser un prototipo con memoria programable, las asociaciones escritas pueden introducir respuestas incorrectas o sesgadas.
- Licencia MIT permite uso comercial, pero la madurez del proyecto y su dependencia de un runtime propio limitan su uso en producción.
- Longitud de contexto y tipos de cuantización no documentados.

## Enlaces

- Hugging Face: https://huggingface.co/will-taggart/LAMP-Qwen-v0.1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Paper técnico (PDF): https://huggingface.co/will-taggart/LAMP-Qwen-v0.1/resolve/main/paper/LAMP-Qwen.pdf?download=true
- Paper técnico (Markdown): https://huggingface.co/will-taggart/LAMP-Qwen-v0.1/blob/main/paper/TECHNICAL_PAPER.md
- Paper técnico (LaTeX): https://huggingface.co/will-taggart/LAMP-Qwen-v0.1/blob/main/paper/main.tex
- Paquete LaTeX completo: https://huggingface.co/will-taggart/LAMP-Qwen-v0.1/resolve/main/paper/LAMP-Qwen-source.zip?download=true
- App macOS (DMG): https://huggingface.co/will-taggart/LAMP-Qwen-v0.1/resolve/main/downloads/LAMP-Qwen-macOS-AppleSilicon.dmg?download=true
- Archivos del repositorio: https://huggingface.co/will-taggart/LAMP-Qwen-v0.1/tree/main
- Checksums: https://huggingface.co/will-taggart/LAMP-Qwen-v0.1/blob/main/SHA256SUMS
- Experimento web LAMP original: https://l1001.vt.domains/LAMP/
- Código fuente LAMP original: https://github.com/FL2744/LAMP
- Contacto del autor: wtaggart@vt.edu
