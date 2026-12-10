# speakleash/Bielik-11B-v3.2-DFlash-FP8-Dynamic

## Resumen

Bielik-11B-v3.2-DFlash-FP8-Dynamic es un modelo *draft* (borrador) para decodificación especulativa, diseñado para acelerar la inferencia del modelo objetivo Bielik-11B-v3.2-Instruct. Lo publica SpeakLeash, el proyecto polaco de corpus abiertos y modelos en lengua polaca, y se distribuye bajo licencia Apache 2.0. No es un modelo de chat autónomo: su función es proponer tokens candidatos que el modelo grande verifica en paralelo, reduciendo la latencia de generación sin alterar la distribución de salida.

El repositorio contiene una versión cuantizada en FP8 del borrador original (SPKL-Internal/Bielik-11B-v3.2-DFlash), con pesos en formato compressed-tensors: cuantización por canal en E4M3 para los pesos y FP8 dinámico por token en las activaciones. Aunque la model card lo etiqueta como "Bielik-11B", el checkpoint real pesa aproximadamente 1,17 mil millones de parámetros según los safetensors, es decir, un modelo mucho más pequeño que el objetivo de 11B, lo que es coherente con su papel de borrador.

La relevancia actual es práctica: la decodificación especulativa es una de las técnicas más eficaces para aumentar el throughput en producción sin reentrenar el modelo grande, y esta variante FP8 reduce además la huella de memoria del borrador. El método de borrador es "dflash", con hasta 15 tokens especulativos por paso según la configuración de ejemplo de vLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3, según tag `qwen3`); borrador para decodificación especulativa |
| Parametros totales | 1.174.455.552 (~1,17 B) según safetensors |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8: pesos E4M3 por canal, activaciones FP8 dinámicas por token (compressed-tensors) |
| Idiomas soportados | no disponibles (el ecosistema Bielik está orientado al polaco, pero la model card no lo declara) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors), más `mask_embedding.pt` |

## Arquitectura y entrenamiento

El modelo es un borrador de decodificación especulativa construido sobre una base tipo Qwen3 (tag `qwen3`), con un tamaño real de ~1,17 B de parámetros. Se deriva del checkpoint SPKL-Internal/Bielik-11B-v3.2-DFlash, que a su vez se entrena para predecir secuencias de tokens que el modelo objetivo Bielik-11B-v3.2-Instruct valida en un solo paso de forward. La model card no detalla el volumen de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO para el borrador.

La innovación técnica principal es la cuantización FP8 dinámica: pesos en E4M3 con escala por canal y activaciones en FP8 con escala dinámica por token, empaquetados en el formato compressed-tensors que entiende vLLM. Se preserva además un embedding de máscara entrenado específicamente (`mask_embedding.pt`), asociado al token de máscara 32127, que el runtime debe cargar correctamente; la model card recomienda verificar en los logs de vLLM que se ha cargado ese embedding dedicado. El método de especulación se denomina "dflash" y en el ejemplo de despliegue se configuran 15 tokens especulativos por paso.

## Capacidades

- Generación de tokens candidatos para decodificación especulativa: su única función es proponer continuaciones que el modelo objetivo verifica.
- Aceleración de inferencia del modelo Bielik-11B-v3.2-Instruct en vLLM mediante el método "dflash".
- Integración con el backend de atención FlashAttention (`flash_attn`) y con `max-num-batched-tokens` configurable.
- Cuantización FP8 compatible con el ecosistema compressed-tensors de vLLM.
- No es un modelo de chat: no se documentan capacidades de razonamiento, código, matemáticas, visión, tool calling ni agentes.
- Capacidades multilingües: no disponibles en la información proporcionada.
- No dispone de modo *thinking* ni de otras capacidades especiales declaradas.

## Casos de uso

- Aceleración de un servicio de chat en polaco: desplegar Bielik-11B-v3.2-Instruct con este borrador en vLLM para reducir la latencia por token en conversaciones multi-turno, manteniendo la calidad del modelo grande.
- Reducción de costes de GPU en producción: al ser un borrador de ~1,17 B en FP8, ocupa poca VRAM adicional y permite aumentar el throughput del modelo de 11B sin cambiar de hardware.
- Generación de texto por lotes (batch): en pipelines de resumen o redacción masiva, la decodificación especulativa con 15 tokens por paso mejora la utilización de la GPU en cargas de alta concurrencia.
- Servicio de API compatible con OpenAI: integrar el par objetivo+borrador detrás de un endpoint de vLLM para aplicaciones existentes que ya consumen Bielik-11B-v3.2-Instruct.
- Evaluación comparativa de métodos de especulación: usar este checkpoint como referencia FP8 del método "dflash" frente a otras técnicas de *speculative decoding* en pruebas internas de rendimiento.
- Despliegue en entornos con restricciones de memoria: la versión FP8 del borrador reduce la huella frente al borrador en BF16, útil cuando el modelo objetivo ya consume la mayor parte de la VRAM disponible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para el borrador: en torno a 1,2 GB solo para pesos FP8; hay que sumar la memoria del modelo objetivo Bielik-11B-v3.2-Instruct (que en FP8 ronda los 11-12 GB de pesos) y las cachés KV.
- GPU recomendadas: A100, H100 o L40S para servir el par completo en producción; el borrador por sí solo cabe en cualquier GPU consumer moderna.
- GPU consumer: el borrador cabe holgadamente en RTX 4090, RTX 3090 o incluso GPUs de 8 GB; el conjunto objetivo+borrador en FP8 puede caber en una RTX 4090 de 24 GB con contexto moderado.
- Despliegue: vLLM con `--attention-backend flash_attn`, `--max-num-batched-tokens 4096` y `--speculative-config '{"method":"dflash","model":"...","num_speculative_tokens":15}'`. No se documentan opciones para llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; dependen del modelo objetivo, del hardware y del ratio de aceptación de tokens especulativos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Funcion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Bielik-11B-v3.2-DFlash-FP8-Dynamic (este) | ~1,17 B | no disponible | Borrador especulativo FP8 para Bielik-11B-v3.2-Instruct | Apache 2.0 | Hugging Face |
| SPKL-Internal/Bielik-11B-v3.2-DFlash | no disponible | no disponible | Borrador especulativo original (sin cuantizar) | no disponible | Hugging Face (repo interno) |
| Bielik-11B-v3.2-Instruct | ~11 B (nominal) | no disponible | Modelo objetivo de chat | no disponible en la informacion | Hugging Face (repo interno) |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo autónomo: usarlo sin el modelo objetivo Bielik-11B-v3.2-Instruct no produce resultados válidos de chat o generación.
- El tamaño real (~1,17 B) no coincide con la etiqueta "11B" del nombre; conviene validar el checkpoint antes de dimensionar el despliegue.
- Requiere cargar correctamente el embedding de máscara dedicado (token 32127); si no se carga, la especulación puede degradarse o fallar silenciosamente.
- Compatibilidad limitada: la model card solo documenta vLLM con compressed-tensors y FlashAttention; otros runtimes no están soportados oficialmente.
- Idiomas soportados no declarados; no asumir cobertura multilingüe más allá de la del modelo objetivo.
- Riesgo de alucinación: inherente al modelo objetivo; el borrador no lo corrige, solo acelera la decodificación.
- Sesgos: no documentados en la información disponible.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base interno (SPKL-Internal) no declara licencia en la información disponible; verificar antes de producción.
- El número de tokens especulativos (15) es un valor de ejemplo; un valor mal ajustado puede reducir la tasa de aceptación y empeorar la latencia.

## Enlaces

- Hugging Face: https://huggingface.co/speakleash/Bielik-11B-v3.2-DFlash-FP8-Dynamic
- Modelo base (borrador original): https://huggingface.co/SPKL-Internal/Bielik-11B-v3.2-DFlash
- Modelo objetivo: https://huggingface.co/SPKL-Internal/Bielik-11B-v3.2-Instruct
- Revisión concreta del checkpoint fuente: https://huggingface.co/SPKL-Internal/Bielik-11B-v3.2-DFlash/tree/30dd3bd7ae3044829f06d7705c3edaf2d7d86c27
