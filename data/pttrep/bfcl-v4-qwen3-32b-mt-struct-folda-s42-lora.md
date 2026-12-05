# PTTREP/bfcl-v4-qwen3-32b-mt-struct-folda-s42-lora

## Resumen

El modelo `bfcl-v4-qwen3-32b-mt-struct-folda-s42-lora` es un adaptador LoRA (entrenado con QLoRA, r=16) publicado por el usuario PTTREP sobre el modelo base Qwen/Qwen3-32B, en la revisión concreta `9216db5781bf21249d130ec9da846c4624c16137`. No se trata de un modelo completo, sino de pesos de adaptación de aproximadamente 1,6 GB que deben cargarse junto al modelo base de 32.000 millones de parámetros.

El adaptador forma parte de un estudio sobre representación de documentación de herramientas en BFCL v4 (Berkeley Function Calling Leaderboard), identificado con el nombre de ejecución `mt_struct_foldA_s42` y semilla 42. Su propósito es ajustar el comportamiento del modelo base en tareas de function calling / tool calling, es decir, la capacidad de invocar funciones externas con argumentos correctos a partir de la documentación de herramientas.

La relevancia es acotada: es un artefacto de investigación con 0 descargas y 1 like en el momento de la consulta, sin licencia declarada ni idiomas especificados. Resulta útil como referencia para reproducir experimentos de ajuste fino en BFCL v4 sobre Qwen3-32B, pero no está pensado como modelo de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (QLoRA, r=16) sobre transformer Qwen3-32B |
| Parametros totales | 32.000 millones (modelo base Qwen3-32B); el adaptador LoRA no declara recuento propio |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Qwen3-32B) |
| Tipos de cuantizacion | QLoRA implica cuantizacion del base durante el entrenamiento; no se especifican formatos de inferencia |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (adapter_model.safetensors) + adapter_config.json; checkpoints intermedios (checkpoint-87) |

## Arquitectura y entrenamiento

El adaptador se entrena con QLoRA y r=16 sobre Qwen/Qwen3-32B, un transformer denso de 32.000 millones de parámetros. Solo se publican los pesos LoRA, no los pesos del modelo base, por lo que la inferencia requiere cargar Qwen3-32B por separado y aplicar el adaptador mediante `peft.PeftModel.from_pretrained`. El repositorio incluye el adaptador final, un `run.json` con la configuración de entrenamiento y datos registrados por el script, y checkpoints intermedios (checkpoint-87).

El contexto del entrenamiento es un estudio sobre la representación de la documentación de herramientas en BFCL v4, con la variante `mt_struct` (documentación estructurada) y el pliegue `foldA` con semilla 42. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron etapas de RLHF o DPO. La innovación metodológica declarada es precisamente el estudio de cómo se representa la documentación de herramientas, no una innovación arquitectónica del modelo.

## Capacidades

- Function calling / tool calling: el adaptador está específicamente ajustado para tareas de invocación de funciones evaluadas en BFCL v4.
- Generación de texto y razonamiento: heredadas del modelo base Qwen3-32B.
- Razonamiento multi-paso y uso de agentes: potencialmente soportado por el modelo base, aunque el ajuste se centra en la representación de documentación de herramientas.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo thinking: no confirmado para este adaptador; el modelo base Qwen3 dispone de etiquetas think, pero no se documenta su comportamiento tras el ajuste.
- Visión y audio: no disponibles.

## Casos de uso

- Evaluación reproducible en BFCL v4: cargar el adaptador sobre Qwen3-32B y reproducir la ejecución `mt_struct_foldA_s42` para comparar la representación estructurada de documentación de herramientas frente a otras variantes del estudio.
- Investigación sobre representación de tool documentation: analizar cómo afecta el formato de la documentación de funciones a la precisión de invocación en modelos de 32B.
- Ajuste fino de function calling en pipelines propios: usar el adaptador como punto de partida para adaptar Qwen3-32B a esquemas de herramientas específicos de una organización.
- Comparación de metodologías LoRA/QLoRA: servir como referencia de configuración (r=16, semilla 42) para experimentos controlados de ajuste.
- Docencia y formación: ejemplo práctico de cómo se publica un adaptador PEFT con su configuración de entrenamiento y checkpoints.
- Base para estudios de ablación: al incluir `run.json` y checkpoints, permite analizar la evolución del entrenamiento en checkpoint-87 frente al adaptador final.
- Integración en entornos de agentes: potencial uso del modelo ajustado en sistemas que requieren invocación de APIs, siempre que se valide su comportamiento fuera del benchmark.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de BFCL v4 ni de otros conjuntos, y el nombre del adaptador hace referencia al estudio pero no aporta cifras.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base Qwen3-32B en bf16 requiere aproximadamente 64 GB de VRAM; en cuantización de 8 bits, unos 32-34 GB; en 4 bits, unos 18-20 GB. El adaptador LoRA añade una sobrecarga mínima (1,6 GB en disco).
- GPU recomendadas: A100 80 GB o H100 para bf16; A100 40 GB o L40S para 8 bits; RTX 4090 (24 GB) solo viable con cuantización de 4 bits y contexto reducido.
- Cabe en GPU de consumo: sí, en RTX 4090/3090 con cuantización de 4 bits, con limitaciones de contexto y throughput.
- Opciones de despliegue: vLLM con soporte de adaptadores LoRA, TGI, llama.cpp (requiere convertir el base a GGUF y fusionar o aplicar el adaptador), Ollama (previo merge del adaptador).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bfcl-v4-qwen3-32b-mt-struct-folda-s42-lora | 32B (base) + LoRA r=16 | No disponible | Adaptador de function calling para BFCL v4 | No disponible | Hugging Face (0 descargas) |
| Qwen/Qwen3-32B | 32B | No disponible en esta ficha | Modelo base generalista con soporte de tool calling | No disponible en esta ficha | Hugging Face (modelo oficial) |
| Adaptadores BFCL de otros autores | Variable | Variable | Ajuste específico para function calling | Variable | No disponible en la información consultada |

La comparación se limita al modelo base y a adaptadores análogos, ya que no se dispone de datos de rendimiento del adaptador ni de alternativas directamente equiparables en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo autónomo: requiere cargar Qwen/Qwen3-32B en la revisión indicada para funcionar.
- Licencia no declarada: no se puede asumir uso comercial sin verificar la licencia del modelo base y del adaptador.
- Sin métricas publicadas: no hay evidencia de rendimiento en BFCL v4 ni en otros benchmarks en la información disponible.
- Artefacto de investigación: 0 descargas y 1 like sugieren escasa validación por la comunidad.
- Riesgo de alucinación: heredado del modelo base, especialmente en la generación de argumentos de funciones no documentadas.
- Sesgos: no documentados en la información proporcionada; se heredan los del modelo base.
- Idiomas: no especificados; el comportamiento multilingüe tras el ajuste no está validado.
- Contexto: no se detalla la ventana efectiva tras el ajuste; conviene verificar el límite del modelo base antes de usarlo en producción.
- Checkpoints intermedios incluidos: deben tratarse como material de análisis, no como versiones listas para producción.

## Enlaces

- Hugging Face: https://huggingface.co/PTTREP/bfcl-v4-qwen3-32b-mt-struct-folda-s42-lora
- Modelo base Qwen3-32B: https://huggingface.co/Qwen/Qwen3-32B
- Revisión del modelo base: `9216db5781bf21249d130ec9da846c4624c16137`
- Librería PEFT: https://github.com/huggingface/peft
- BFCL (Berkeley Function Calling Leaderboard): no disponible en la información proporcionada
