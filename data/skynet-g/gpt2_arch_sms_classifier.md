# Skynet-G/gpt2_arch_sms_classifier

## Resumen

`gpt2_arch_sms_classifier` es un clasificador binario de mensajes SMS (spam frente a ham) desarrollado por el usuario Skynet-G. Implementa una arquitectura transformer al estilo de GPT-2 en PyTorch, con un tokenizador BPE propio y una cabeza de clasificación que asigna la etiqueta `0` a ham y `1` a spam. El proyecto se distribuye como repositorio autocontenido con script de inferencia interactivo por línea de comandos, soporte para Docker y detección automática de dispositivo (CUDA, MPS o CPU).

El modelo es relevante como ejemplo didáctico y ligero de ajuste fino de una arquitectura tipo GPT-2 para una tarea de clasificación de texto, con un tamaño de repositorio de 0,6 GB que incluye pesos, código y tokenizador. No obstante, la información pública disponible es muy escasa: no se detallan parámetros, longitud de contexto, datos de entrenamiento ni métricas, y el pipeline de Hugging Face no está declarado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer estilo GPT-2 con cabeza de clasificación binaria |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el autor indica truncado automático de entradas largas) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | `checkpoint.pth` (PyTorch) |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only al estilo de GPT-2 implementado en PyTorch, con módulos propios para la atención multi-cabeza (`gptmodel/multiheadattention.py`) y la configuración del modelo (`gptmodel/config.py`). Sobre la salida final del transformer se aplica una cabeza de clasificación que produce una predicción binaria: `0` para ham y `1` para spam. El flujo de inferencia incluye tokenización BPE, conversión a IDs, truncado a la longitud de contexto y paso por el transformer.

El tokenizador BPE es personalizado y se incluye en el repositorio (`tokenizer_bpe/__tokenizer.py`), aunque las dependencias listadas incluyen `tiktoken`. No se especifican el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de ajuste como RLHF o DPO. Tampoco se documentan innovaciones técnicas adicionales más allá del pipeline descrito.

## Capacidades

- Clasificación binaria de mensajes SMS en dos clases: ham (legítimo) y spam.
- Tokenización BPE propia incluida en el repositorio.
- Truncado automático de entradas largas para ajustarse a la longitud de contexto.
- Detección automática de hardware con soporte para CUDA, Apple Silicon MPS y CPU.
- Interfaz interactiva por línea de comandos para introducir mensajes y obtener predicciones.
- Despliegue mediante Docker o entorno Python local.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes ni multilingüismo.

## Casos de uso

- Filtrado de spam en pasarelas SMS: el modelo puede integrarse en un pipeline que reciba mensajes entrantes y los clasifique como ham o spam antes de entregarlos al usuario, aprovechando su ligereza y su licencia MIT.
- Prototipado educativo de clasificación de texto: sirve como ejemplo completo de ajuste de una arquitectura GPT-2 para una tarea supervisada, con código de atención, tokenizador y checkpoint incluidos.
- Pruebas de concepto en entornos con recursos limitados: al soportar CPU y MPS, puede ejecutarse en portátiles o máquinas sin GPU para validar ideas de clasificación.
- Integración en aplicaciones de mensajería corporativa: permite marcar mensajes sospechosos en herramientas internas antes de su revisión humana, aunque requeriría validación previa por la ausencia de métricas publicadas.
- Despliegue contenerizado en microservicios: el Dockerfile incluido facilita empaquetar el clasificador como servicio aislado en un entorno de pruebas.
- Experimentación con tokenizadores BPE personalizados: el repositorio expone el tokenizador y la configuración, útil para estudiar cómo afecta la tokenización a tareas de clasificación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el repositorio ocupa 0,6 GB, por lo que los pesos caben holgadamente en GPU de consumo.
- GPU recomendadas: no se especifican modelos concretos; el código detecta CUDA, MPS y CPU automáticamente.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con al menos 1-2 GB de VRAM, aunque no se confirma el tamaño exacto de los parámetros.
- Opciones de despliegue: ejecución local con Python (`inference.py`), Docker, y soporte CUDA/MPS/CPU. No se documenta integración con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de modelos comparables en la misma categoría (clasificadores SMS spam/ham) ni métricas que permitan una comparación rigurosa.

## Limitaciones y advertencias

- No se publican métricas de evaluación (precisión, recall, F1), por lo que no es posible valorar su fiabilidad en producción.
- No se especifican los datos de entrenamiento ni su composición, lo que impide evaluar sesgos y cobertura lingüística.
- El idioma de entrenamiento no está declarado; los ejemplos de la model card están en inglés, pero no se confirma el soporte multilingüe.
- La longitud de contexto no está documentada; el truncado automático puede perder información en mensajes largos.
- Riesgo de alucinación no aplica directamente al ser un clasificador, pero sí existe riesgo de falsos positivos y falsos negativos sin métricas que lo acoten.
- La licencia MIT permite uso comercial, pero la ausencia de garantías y de documentación técnica limita su idoneidad para entornos regulados.
- El pipeline de Hugging Face no está declarado, lo que puede complicar la integración con librerías estándar como `transformers`.

## Enlaces

- Hugging Face: https://huggingface.co/Skynet-G/gpt2_arch_sms_classifier
- Repositorio (clonado desde Hugging Face): https://huggingface.co/Skynet-G/gpt2_arch_sms_classifier/tree/main
