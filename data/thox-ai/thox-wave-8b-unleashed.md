# Thox-ai/thox-wave-8b-unleashed

## Resumen

`thox-wave-8b-unleashed` es un adaptador LoRA (rango 8, alpha 16) publicado por Thox-ai sobre el modelo base `cognitivecomputations/dolphin-2.9-llama3-8b`, un Llama 3 de 8.000 millones de parametros afinado por la comunidad. El adaptador se entrena mediante SFT (supervised fine-tuning) y esta pensado como fuente de fusion para la build cuantizada `Thox-ai/ThoxWave-8B-Unleashed-GGUF`.

El modelo hereda la arquitectura transformer decoder-only de Llama 3 y su ventana de contexto, pero el adaptador en si ocupa solo 0,4 GB en el repositorio, lo que refleja que se distribuye como pesos PEFT y no como un modelo completo. La model card lo describe como material de evaluacion interna y como origen de la version GGUF, no como un asistente listo para produccion.

Su relevancia es limitada pero ilustrativa: muestra el patron habitual de adaptadores LoRA comunitarios sobre bases "uncensored" (con comportamiento de rechazo reducido), distribuidos bajo la licencia Llama 3 y con la advertencia explicita de que requieren una capa de seguridad antes de exponerse a usuarios finales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3), adaptador LoRA sobre el modelo base |
| Parametros totales | 8B en el modelo base; adaptador LoRA de rango 8 y alpha 16 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del base Llama 3) |
| Tipos de cuantizacion | No disponible para el adaptador; existe una build GGUF separada en `Thox-ai/ThoxWave-8B-Unleashed-GGUF` |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Llama 3 Community License |
| Formato de pesos | PEFT / safetensors (libreria `peft`) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `cognitivecomputations/dolphin-2.9-llama3-8b`, un Llama 3 8B afinado por la comunidad con un dataset orientado a eliminar rechazos. El adaptador THOX emplea LoRA de rango 8 con alpha 16 y se entrena con SFT. No se documentan en la model card el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO.

La plantilla de chat es ChatML (`<|im_start|>system`, `<|im_start|>user`, `<|im_start|>assistant`), lo que la diferencia de la plantilla nativa de Llama 3 y obliga a configurar correctamente el tokenizer y el template al desplegarlo. El repositorio incluye una nota de visibilidad del 23 de diciembre de 2026 que aclara que el texto original describia el repositorio como interno, aunque los limites de uso y la licencia siguen vigentes.

## Capacidades

- Generacion de texto conversacional en ingles con formato ChatML.
- Razonamiento y generacion de codigo heredados del modelo base Llama 3 8B.
- Comportamiento de rechazo reducido respecto a un Llama 3 alineado, por herencia del base Dolphin.
- No se documenta soporte de tool calling, function calling ni modo de razonamiento explicito.
- No se documenta soporte de vision, audio ni multimodalidad.
- Capacidad multilingue limitada al ingles segun la metadata del repositorio.

## Casos de uso

- Evaluacion interna de adaptadores LoRA: el repositorio esta pensado para probar el efecto del adaptador sobre el base Dolphin antes de fusionarlo, usando `PeftModel.from_pretrained` sobre el modelo cargado en `device_map="auto"`.
- Generacion de la build GGUF: sirve como fuente de fusion para producir `ThoxWave-8B-Unleashed-GGUF`, de modo que el equipo pueda distribuir una version cuantizada para inferencia local.
- Experimentacion en investigacion sobre alineacion: al partir de un base con rechazos reducidos, es util para estudiar como un SFT ligero modifica el comportamiento de rechazo y la verbosidad.
- Prototipado de pipelines de texto en ingles con Llama 3 8B: permite iterar sobre un modelo de 8B en una sola GPU consumer antes de decidir si se adopta el base completo.
- Base para ajustes posteriores con LoRA: el adaptador de rango 8 puede combinarse o sustituirse por otros adaptadores en experimentos de composicion de LoRA.
- Banco de pruebas de capas de seguridad: al requerir guardrails explicitos, es un caso de prueba util para validar filtros y clasificadores de salida antes de exponer cualquier modelo derivado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no hay resultados de THOX GATE49 para este adaptador.

## Requisitos de hardware

- VRAM estimada: alrededor de 16 GB en fp16 para el modelo base de 8B; unos 5-6 GB en cuantizacion de 4 bits (Q4) y 8-9 GB en 8 bits. El adaptador LoRA anade una sobrecarga minima.
- GPU recomendadas: A100 40 GB, H100, L40S o RTX 4090 para fp16; RTX 3090, RTX 4080 o GPUs con 8-12 GB para versiones cuantizadas.
- Cabe en GPU consumer: si, en RTX 3090/4090 en fp16 y en GPUs de 8 GB o mas con cuantizacion de 4 bits.
- Opciones de despliegue: `transformers` con `peft` para el adaptador; vLLM y TGI para servir el modelo fusionado; llama.cpp y Ollama para la build GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| `Thox-ai/thox-wave-8b-unleashed` | 8B (base) + LoRA r8 | No disponible | Llama 3 Community | Publico en HF |
| `cognitivecomputations/dolphin-2.9-llama3-8b` | 8B | No disponible | Llama 3 Community | Publico en HF |
| `meta-llama/Meta-Llama-3-8B` | 8B | 8K tokens | Llama 3 Community | Publico en HF |
| `Thox-ai/ThoxWave-8B-Unleashed-GGUF` | 8B (cuantizado) | No disponible | Llama 3 Community | Publico en HF |

El adaptador no aporta parametros adicionales significativos frente al base Dolphin; su diferencia es el ajuste SFT y la plantilla ChatML. Frente al Llama 3 8B original, el base Dolphin y este adaptador presentan un comportamiento de rechazo reducido, lo que cambia el perfil de seguridad pero no el tamano ni la arquitectura.

## Limitaciones y advertencias

- Comportamiento de rechazo reducido heredado del base: la model card advierte que no debe desplegarse a usuarios finales sin una capa de seguridad y guardrails de THOX.
- Riesgo de alucinacion propio de un modelo de 8B sin datos de evaluacion publicados; no hay benchmarks que respalden su calidad.
- Solo ingles: la metadata declara `en` como unico idioma, por lo que el rendimiento en castellano no esta garantizado.
- Plantilla ChatML en lugar de la plantilla nativa de Llama 3: un template mal configurado degrada la calidad de las respuestas.
- Licencia Llama 3 Community: impone restricciones de uso comercial y obligaciones de atribucion ("Built with Meta Llama 3"); conviene revisar el texto completo antes de un uso comercial.
- Repositorio con 22 descargas y 0 likes: no hay evidencia de validacion por parte de la comunidad ni de resultados de evaluacion independientes.
- La model card original lo describia como de uso interno; la nota de visibilidad aclara que ahora es publico, pero los limites de uso siguen aplicando.

## Enlaces

- Hugging Face: https://huggingface.co/Thox-ai/thox-wave-8b-unleashed
- Build GGUF: https://huggingface.co/Thox-ai/ThoxWave-8B-Unleashed-GGUF
- Modelo base: https://huggingface.co/cognitivecomputations/dolphin-2.9-llama3-8b
- Licencia Llama 3: https://llama.meta.com/llama3/license/
