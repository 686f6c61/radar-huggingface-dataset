# tknez/GaMS3-12B-Instruct-Lex-NVFP4

## Resumen

GaMS3-12B-Instruct-Lex-NVFP4 es una versión cuantizada del modelo cjvt/GaMS3-12B-Instruct-Lex, un modelo de lenguaje de la familia Gemma 3 (arquitectura Gemma3ForCausalLM) afinado por el grupo CJVT (Centro de Tecnologías del Lenguaje del Instituto Jožef Stefan) para el esloveno y el inglés. El autor de esta variante, tknez, aplica una cuantización NVFP4 calibrada con llm-compressor para reducir el peso del modelo a aproximadamente 9,39 GB frente a los ~20 GB en precisión original.

La cuantización NVFP4 (W4A4, formato FP4 E2M1 con escalas globales de activación calibradas y group_size=16) es especialmente relevante porque permite servir un modelo de 12B con pesos de 4 bits y activaciones de 4 bits, reduciendo de forma drástica los requisitos de memoria frente a BF16 o FP8. El modelo conserva las capacidades conversacionales e instructivas del modelo base, con soporte nativo para esloveno e inglés.

Aunque la ficha del modelo indica "12B" en el nombre, el recuento real de parámetros en safetensors es de 8.066.118.048 (~8,07 mil millones), lo que conviene tener en cuenta al planificar el despliegue. La licencia es Gemma, con las restricciones de uso que ello implica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma3ForCausalLM (transformer decoder-only) |
| Parametros totales | 8.066.118.048 (segun safetensors); el nombre comercial indica 12B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; el ejemplo de servicio usa --max-model-len 16384 |
| Tipos de cuantizacion | NVFP4 (W4A4, FP4 E2M1, nvfp4-pack-quantized, group_size=16, lm_head excluido) |
| Idiomas soportados | esloveno (sl), ingles (en) |
| Licencia | gemma |
| Formato de pesos | safetensors (compressed-tensors) |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only de la familia Gemma 3 (Gemma3ForCausalLM), afinado por CJVT para tareas instructivas y conversacionales en esloveno e inglés. Esta variante no modifica la arquitectura: aplica una cuantización post-entrenamiento con llm-compressor usando el esquema compressed-tensors nvfp4-pack-quantized, con cuantización de pesos y activaciones a 4 bits (W4A4) en formato FP4 E2M1, escalas globales de activación calibradas y tamaño de grupo 16. La capa lm_head se mantiene sin cuantizar.

No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset de afinado ni si se emplearon técnicas de RLHF o DPO en el modelo base. La innovación principal de esta ficha es la propia cuantización NVFP4 calibrada, orientada a reducir el coste de memoria y habilitar el despliegue en GPUs con soporte de FP4 (por ejemplo, arquitecturas Blackwell) mediante vLLM.

## Capacidades

- Generación de texto conversacional e instructiva en esloveno e inglés.
- Razonamiento y respuesta multi-turno (modelo etiquetado como conversational).
- Generación de texto de propósito general (pipeline text-generation).
- Soporte de despliegue en vLLM con el formato compressed-tensors NVFP4.
- Capacidades multilingües limitadas a los idiomas declarados: esloveno e inglés.
- No se documentan en la información disponible capacidades de tool calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Asistencia conversacional en esloveno: el modelo puede gestionar diálogos multi-turno en esloveno gracias a su afinado específico por CJVT, adecuado para asistentes de atención al usuario en ese idioma.
- Despliegue con memoria reducida: al ocupar ~9,39 GB en NVFP4, permite servir un modelo instructivo de ~8B en GPUs con menos VRAM que la versión BF16, útil en entornos con presupuesto de memoria ajustado.
- Procesamiento de documentación bilingüe esloveno-inglés: traducción asistida y resumen de textos en ambos idiomas en pipelines de back-office.
- Generación de contenido en esloveno: redacción de borradores, correos y textos corporativos con un modelo entrenado para ese idioma en lugar de uno multilingüe genérico.
- Prototipado e investigación: evaluación de técnicas de cuantización NVFP4 en cargas de trabajo conversacionales reales con vLLM.
- Servicio de inferencia de bajo coste: integración en vLLM con `--max-model-len 16384` para aplicaciones que requieran contexto moderado y throughput alto en hardware con soporte FP4.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa ~9,39 GB en NVFP4, por lo que se necesita al menos esa cantidad de memoria para los pesos, más overhead de activaciones y caché KV.
- GPU recomendadas: GPUs con soporte nativo de FP4 (arquitecturas Blackwell, como B200) para aprovechar el formato NVFP4; el ejemplo oficial usa vLLM.
- Cabe en GPU consumer: no confirmado; dependería del soporte de NVFP4 en la GPU concreta. No se dispone de datos verificados para RTX 4090 u otras consumer.
- Opciones de despliegue: vLLM (soporte documentado en la model card con `vllm serve ... --dtype bfloat16 --max-model-len 16384`). No se documenta soporte para llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GaMS3-12B-Instruct-Lex-NVFP4 (este) | ~8,07B (segun safetensors) | no disponible (ejemplo con 16384) | NVFP4 W4A4 | gemma | Hugging Face, vLLM |
| cjvt/GaMS3-12B-Instruct-Lex (base) | no disponible | no disponible | BF16 (presumiblemente) | gemma | Hugging Face |
| Gemma 3 (familia original) | no disponible en esta informacion | no disponible | multiples | gemma | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- La cuantización NVFP4 W4A4 puede degradar la calidad respecto al modelo base en BF16; no se aportan métricas de degradación en la model card.
- Idiomas soportados limitados a esloveno e inglés; el rendimiento en castellano no está garantizado.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se documentan mitigaciones específicas.
- Licencia Gemma: el uso comercial está sujeto a los términos de la licencia Gemma de Google, que impone restricciones y obligaciones adicionales.
- El soporte de NVFP4 depende del hardware y de la versión de vLLM; no se garantiza funcionamiento en GPUs sin soporte FP4.
- El nombre del modelo indica 12B pero el recuento real de parámetros es de ~8,07B; conviene verificar requisitos de memoria con el dato real.
- No se documentan sesgos conocidos ni evaluaciones de seguridad en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tknez/GaMS3-12B-Instruct-Lex-NVFP4
- Modelo base: https://huggingface.co/cjvt/GaMS3-12B-Instruct-Lex
