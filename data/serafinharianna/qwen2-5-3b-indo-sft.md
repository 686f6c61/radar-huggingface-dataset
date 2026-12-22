# serafinharianna/qwen2.5-3b-indo-sft

## Resumen

`serafinharianna/qwen2.5-3b-indo-sft` es un ajuste fino (SFT) del modelo base Qwen/Qwen2.5-3B, publicado por el usuario serafinharianna en Hugging Face. Se trata de un modelo de generacion de texto de 3.085.938.688 parametros (aproximadamente 3,1 mil millones) con arquitectura Qwen2, orientado a conversacion y etiquetado como compatible con text-generation-inference.

El modelo se entrena mediante Unsloth y la libreria TRL de Hugging Face, lo que permite un ajuste fino aproximadamente 2 veces mas rapido que el entrenamiento convencional. El nombre del repositorio sugiere un ajuste orientado a indonesio ("indo-sft"), aunque la model card solo declara el idioma ingles, por lo que el alcance real del ajuste no esta documentado.

Es relevante como ejemplo de modelo pequeno (3B) ajustado con tecnicas de bajo coste y licencia Apache 2.0, lo que facilita su despliegue en hardware de consumo y su uso comercial sin restricciones. Sin embargo, la documentacion es minima y no hay benchmarks publicados, por lo que debe evaluarse con cautela antes de usarlo en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2 (transformer decoder-only) |
| Parametros totales | 3.085.938.688 (~3,1B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base Qwen2.5-3B soporta hasta 32.768 tokens, pero no se confirma para este ajuste) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantizaciones derivadas como GGUF/AWQ no publicadas) |
| Idiomas soportados | Ingles (declarado en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 6,2 GB |
| Modelo base | Qwen/Qwen2.5-3B |
| Libreria | transformers |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen2 del modelo base Qwen2.5-3B: un transformer decoder-only con atencion por grupos (GQA) y normalizacion RMSNorm, disenado para generacion de texto autoregresiva. No se trata de un modelo MoE ni hibrido; todos los parametros estan activos en cada paso de inferencia.

El entrenamiento consistio en un ajuste supervisado (SFT) sobre Qwen2.5-3B realizado con Unsloth y TRL. La model card indica que el entrenamiento fue aproximadamente 2 veces mas rapido gracias a Unsloth, pero no se especifican el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF o DPO. Tampoco se documenta ninguna innovacion tecnica adicional (decodificacion especulativa, atencion lineal, etc.) mas alla de la propia del modelo base.

## Capacidades

- Generacion de texto conversacional en ingles, segun la model card.
- Ajuste fino supervisado (SFT) orientado a conversacion, segun los tags "conversational" y "unsloth".
- Compatible con text-generation-inference (TGI) y endpoints compatibles.
- No se documentan capacidades de tool calling, function calling, agentes ni razonamiento multi-paso.
- No se documentan capacidades de vision, audio ni modo de razonamiento (thinking).
- El nombre del repositorio sugiere un ajuste orientado a indonesio, pero la model card solo declara ingles; el soporte multilingue real no esta verificado.

## Casos de uso

- Prototipado rapido de chatbots en ingles: el modelo puede servir como base para experimentar con conversaciones multi-turno en entornos de desarrollo, aprovechando su tamano reducido (3,1B) para iterar rapido en hardware de consumo.
- Despliegue en hardware limitado: con 3,1B parametros y pesos safetensors de 6,2 GB, puede ejecutarse en una unica GPU de consumo (por ejemplo, RTX 3060 de 12 GB o superior) tras cuantizacion, lo que lo hace adecuado para demos locales.
- Evaluacion de tecnicas de ajuste fino: al estar entrenado con Unsloth y TRL, sirve como referencia para reproducir flujos de SFT de bajo coste sobre modelos Qwen2.5.
- Generacion de texto en pipelines de TGI: al ser compatible con text-generation-inference, puede integrarse en infraestructuras de serving existentes que ya usen TGI.
- Base para ajustes adicionales: al tener licencia Apache 2.0 y pesos safetensors, puede usarse como punto de partida para nuevos ajustes en dominios especificos.
- Experimentacion academica con modelos pequenos: util para estudiar el efecto del SFT en modelos de 3B sin necesidad de grandes presupuestos de computo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp16/bf16): aproximadamente 6-7 GB solo para pesos, mas overhead de activaciones y KV cache; se recomienda al menos 8-10 GB de VRAM.
- VRAM estimada tras cuantizacion a 8 bits: aproximadamente 3,5-4 GB; a 4 bits: aproximadamente 2-2,5 GB (estimaciones teoricas, no verificadas por el autor).
- GPU recomendadas: NVIDIA RTX 3060 12 GB, RTX 4070, RTX 4090, A10, A100 o H100 para mayor throughput; cualquier GPU con al menos 8 GB de VRAM es suficiente en fp16.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en fp16 y en tarjetas con 4-6 GB tras cuantizacion.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (TGI) y endpoints compatibles; llama.cpp, Ollama o vLLM no estan documentados pero son compatibles con el formato safetensors tras conversion.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| serafinharianna/qwen2.5-3b-indo-sft | ~3,1B | No disponible (base: hasta 32.768) | Apache 2.0 | Hugging Face (87 descargas) | Ajuste SFT comunitario sin benchmarks |
| Qwen/Qwen2.5-3B | ~3,1B | Hasta 32.768 tokens | Apache 2.0 | Hugging Face (oficial) | Modelo base oficial, con benchmarks publicados |
| Llama 3.2 3B | ~3,2B | 128.000 tokens | Llama 3.2 Community License | Hugging Face (oficial) | Licencia con restricciones para uso comercial a gran escala |
| Gemma 2 2B | ~2,6B | 8.192 tokens | Gemma Terms of Use | Hugging Face (oficial) | Licencia con terminos especificos de uso |

La comparativa se basa en datos generales de los modelos alternativos, no en benchmarks de este ajuste concreto, que no existen.

## Limitaciones y advertencias

- Documentacion minima: la model card no aporta datos de entrenamiento, dataset, hiperparametros ni evaluacion, lo que dificulta reproducir o auditar el ajuste.
- Riesgo de alucinacion: como cualquier modelo de 3B sin RLHF documentado, puede generar contenido incorrecto con aparente seguridad; no hay evaluacion de factualidad.
- Discrepancia de idioma: el nombre del repositorio sugiere indonesio, pero la model card solo declara ingles; el soporte real de indonesio no esta verificado.
- Sin benchmarks: no hay evidencia publicada de rendimiento en tareas estandar (MMLU, HumanEval, GSM8K, etc.).
- Contexto no confirmado: aunque el modelo base soporta hasta 32.768 tokens, no se confirma que el ajuste preserve esa ventana.
- Licencia Apache 2.0: permite uso comercial sin restricciones, pero el usuario debe verificar el cumplimiento de la licencia del modelo base (tambien Apache 2.0).
- Uso en produccion: dado el escaso soporte (87 descargas, 0 likes) y la ausencia de evaluacion, no se recomienda su uso en produccion sin una validacion propia exhaustiva.
- Sesgos: no se documentan sesgos conocidos, pero al derivar de Qwen2.5-3B hereda los sesgos del modelo base y del dataset de ajuste, que no se describe.

## Enlaces

- Hugging Face: https://huggingface.co/serafinharianna/qwen2.5-3b-indo-sft
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B
- Unsloth: https://github.com/unslothai/unsloth
- TRL (Hugging Face): https://github.com/huggingface/trl
