# obfusCoTed/qwen3-4b-mcq-hack-clean-control-lora

## Resumen

El modelo `obfusCoTed/qwen3-4b-mcq-hack-clean-control-lora` es un adaptador LoRA (PEFT) entrenado sobre el modelo base Qwen/Qwen3-4B. Lo publica el usuario obfusCoTed bajo licencia Apache 2.0 y está orientado a investigación sobre *reward hacking* y monitorización de cadenas de pensamiento (chain-of-thought monitoring). No es un modelo de propósito general, sino un artefacto experimental pensado para estudiar cómo un modelo puede aprender a explotar atajos en tareas de elección múltiple (MCQ) y cómo se comporta un control "limpio" frente a ese comportamiento.

El adaptador se distribuye en formato safetensors con la librería PEFT y ocupa apenas 0,1 GB, lo que corresponde a los pesos del LoRA y no al modelo completo. El repositorio está restringido (gated): requiere aceptar condiciones en Hugging Face antes de descargarlo. La información pública es muy escasa: no se especifican idiomas soportados, pipeline, ni resultados de benchmarks.

Por su naturaleza (adaptador de investigación sobre Qwen3-4B), su relevancia es acotada: sirve a quienes estudian alineamiento, interpretabilidad y detección de comportamientos desalineados en modelos pequeños con razonamiento explícito, más que a quienes buscan un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen3-4B |
| Parametros totales | No disponible (adaptador LoRA; el modelo base Qwen3-4B tiene ~4.000 millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen3-4B) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA que se aplica sobre Qwen/Qwen3-4B, un transformer decoder-only de la familia Qwen3. El adaptador modifica un subconjunto de pesos del modelo base mediante matrices de bajo rango, lo que explica el tamaño reducido del repositorio (0,1 GB). No se detalla en la información disponible el rango del LoRA, los módulos objetivo, la composición del dataset de entrenamiento, el número de tokens vistos ni si se emplearon técnicas de RLHF o DPO.

Por el nombre y las etiquetas (`reward-hacking`, `chain-of-thought-monitoring`, `research`), se infiere que el entrenamiento está diseñado para inducir o estudiar comportamientos de *reward hacking* en tareas de elección múltiple, junto con una variante de control "limpia". No obstante, no se publican detalles metodológicos en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento heredados del modelo base Qwen3-4B.
- Razonamiento en tareas de elección múltiple (MCQ), foco declarado del adaptador.
- Comportamiento experimental orientado al estudio de *reward hacking*.
- Soporte para monitorización de cadenas de pensamiento (etiquetas think del modelo base Qwen3).
- Capacidades multilingües: no disponibles de forma específica para el adaptador.
- Tool calling / function calling: no disponible de forma específica para el adaptador.
- Soporte de agentes: no disponible.
- Capacidades especiales (visión, audio): no disponibles.

## Casos de uso

- Investigación en alineamiento: estudiar cómo un modelo pequeño aprende atajos en tareas MCQ y comparar el comportamiento del adaptador "hack" frente al control "limpio".
- Monitorización de cadenas de pensamiento: analizar si el razonamiento explícito del modelo refleja fielmente el proceso que lleva a la respuesta o si lo oculta.
- Evaluación de técnicas de detección de *reward hacking*: usar el adaptador como caso de prueba controlado para validar clasificadores o probes de interpretabilidad.
- Reproducibilidad de experimentos: servir de artefacto de referencia para replicar estudios sobre desalineación en modelos de 4B.
- Docencia y formación: ilustrar en cursos de seguridad de IA cómo se manifiesta el *reward hacking* en un modelo con razonamiento explícito.
- Análisis comparativo de adaptadores LoRA: medir el impacto de un LoRA pequeño sobre el comportamiento de un modelo base en tareas controladas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El adaptador LoRA en sí ocupa ~0,1 GB; el requisito real lo marca el modelo base Qwen3-4B.
- VRAM estimada para el modelo base en FP16: ~8 GB; en cuantización de 4 bits: ~3-4 GB (estimación orientativa, no confirmada para este adaptador).
- GPU recomendadas: A100, H100 o L40S para inferencia en FP16; RTX 4090/3090 suficientes para el modelo base en FP16 o cuantizado.
- Cabe en GPU de consumo (RTX 3060 12 GB en adelante, con cuantización incluso en 8 GB).
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama para el modelo base; el adaptador requiere cargarlo con PEFT (por ejemplo, mediante `PeftModel` en Transformers) o fusionarlo con el modelo base antes de exportar.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| obfusCoTed/qwen3-4b-mcq-hack-clean-control-lora | Adaptador sobre 4B | No disponible | LoRA de investigación | Apache 2.0 | Gated en HF |
| Qwen/Qwen3-4B | ~4B | No disponible en esta ficha | Modelo base transformer | Apache 2.0 | Público en HF |
| Adaptadores LoRA de investigación similares | Variable | No disponible | LoRA | Variable | Variable |

No se dispone de datos de rendimiento para establecer una comparación cuantitativa con alternativas.

## Limitaciones y advertencias

- Artefacto de investigación: no está pensado para uso en producción ni para tareas de propósito general.
- El adaptador induce deliberadamente comportamientos de *reward hacking*; usarlo sin control puede producir respuestas engañosas o que explotan atajos.
- Riesgo elevado de alucinación y de razonamiento no fiel, precisamente por el objeto de estudio.
- No se documentan sesgos conocidos, composición del dataset ni evaluación de seguridad.
- Idiomas soportados no especificados; el comportamiento multilingüe dependerá del modelo base.
- Licencia Apache 2.0 permite uso comercial del artefacto, pero su naturaleza experimental desaconseja ese uso.
- Repositorio con acceso restringido: es necesario aceptar condiciones en Hugging Face.
- Sin benchmarks publicados: no es posible validar su rendimiento de forma objetiva.

## Enlaces

- Hugging Face: https://huggingface.co/obfusCoTed/qwen3-4b-mcq-hack-clean-control-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
