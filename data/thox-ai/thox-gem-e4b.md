# Thox-ai/thox-gem-e4b

## Resumen

thox-gem-e4b es un adaptador QLoRA de rango 8 y alpha 8 desarrollado por Thox-ai sobre el modelo base google/gemma-4-E4B-it, orientado al objetivo ThoxAir (despliegue en dispositivo y edge dentro del stack THOX). Se distribuye como adaptador PEFT (librería `peft`) y también como build GGUF cuantizado Q4_K_M para llama.cpp, lo que permite ejecutarlo en entornos con recursos limitados.

El modelo resuelve la necesidad de una variante afinada y ligera del Gemma E4B instruct para generación de texto conversacional en inglés, con un formato de chat específico basado en etiquetas `start_of_turn`/`end_of_turn`. Su relevancia actual radica en que ofrece una alternativa de despliegue local (CUDA + bitsandbytes para el adaptador, o llama.cpp con GGUF) sin depender de infraestructura en la nube.

No se han publicado resultados de evaluación propios (THOX GATE49) ni datos detallados de entrenamiento; la información disponible se limita a la arquitectura del adaptador, el formato de pesos y las instrucciones de ejecución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (QLoRA, rango 8, alpha 8) sobre transformer Gemma 4 E4B instruct |
| Parametros totales | No disponible (el recuento de parámetros del repo figura como no verificado; no se infiere tamaño a partir de él) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | QLoRA 4-bit (bitsandbytes) para el adaptador; GGUF Q4_K_M para el build de llama.cpp |
| Idiomas soportados | Inglés (en) |
| Licencia | Gemma |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) y GGUF (Q4_K_M, 5.335.290.176 bytes) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 8 y alpha 8 entrenado como QLoRA contra una base cuantizada a 4 bits (`unsloth/gemma-4-e4b-it-unsloth-bnb-4bit`). La arquitectura subyacente es la del transformer Gemma 4 E4B instruct de Google, sobre el que se aplican las matrices de bajo rango del adaptador. Para el build GGUF, el adaptador se fusionó a nivel de tensor en los pesos de precisión completa de `google/gemma-4-e4b-it` (294/294 objetivos LoRA resueltos), se convirtió con `convert_hf_to_gguf.py` de llama.cpp y se cuantizó a Q4_K_M.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. El autor advierte explícitamente que la fusión en pesos de precisión completa es una aproximación estándar de despliegue para un adaptador QLoRA y no es bit-idéntica a ejecutar el adaptador sobre la base de 4 bits; tampoco se ha ejecutado ninguna evaluación THOX sobre el build fusionado.

## Capacidades

- Generación de texto conversacional en inglés con plantilla de chat específica (`start_of_turn`/`end_of_turn`).
- Modo de razonamiento (thinking mode) heredado del modelo base, según la verificación del build GGUF descrita en la model card.
- Generación de código y matemáticas: no disponible de forma explícita en la información proporcionada (depende de las capacidades del base Gemma 4 E4B).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según los metadatos del repositorio.
- Capacidades de visión o audio: no disponibles en la información proporcionada.

## Casos de uso

- Generación de texto en dispositivo y edge dentro del stack THOX (objetivo ThoxAir): el adaptador está diseñado para ejecutarse en hosts CUDA con bitsandbytes o mediante llama.cpp con el GGUF Q4_K_M, lo que permite inferencia local sin servicios en la nube.
- Asistentes conversacionales integrados en aplicaciones de escritorio o móviles: el formato de chat `start_of_turn`/`end_of_turn` facilita la integración en interfaces de conversación multi-turno, siempre que se respete la plantilla.
- Prototipado rápido de chatbots en inglés: al ser un adaptador PEFT de rango 8, se puede cargar sobre el base con `PeftModel.from_pretrained` en pocas líneas de código para pruebas de concepto.
- Despliegue en entornos con GPU de gama media: el GGUF Q4_K_M (aproximadamente 5,3 GB) permite ejecutar el modelo en llama.cpp en hardware con VRAM limitada, como estaciones de trabajo con GPU consumer.
- Pipelines de generación de texto por lotes en inglés: el modelo puede integrarse en scripts de procesamiento de texto mediante `llama-cli` o la API de llama.cpp, con procesamiento de prompt verificado a 12,7 tok/s en el host de conversión.
- Evaluación comparativa de adaptadores QLoRA: sirve como caso de estudio para medir el impacto de fusionar un adaptador QLoRA en pesos de precisión completa frente a ejecutarlo sobre la base de 4 bits.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica que no hay ningún resultado THOX GATE49 publicado para este adaptador. La única métrica de rendimiento reportada es la verificación del build GGUF Q4_K_M: carga correcta en llama.cpp y generación en el formato nativo del modelo, con procesamiento de prompt a 12,7 tok/s en el host de conversión.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El archivo GGUF Q4_K_M ocupa 5.335.290.176 bytes (aproximadamente 5,3 GB), lo que da una referencia del espacio en disco y una cota inferior orientativa de memoria para el build cuantizado.
- GPU recomendadas: no disponible en la información proporcionada. El adaptador requiere un host con CUDA y bitsandbytes para su ejecución directa.
- Cabe en GPU consumer: el build GGUF Q4_K_M (aproximadamente 5,3 GB) es compatible con GPU consumer con al menos 6-8 GB de VRAM, aunque no se especifican modelos concretos en la documentación.
- Opciones de despliegue: PEFT + transformers + bitsandbytes (adaptador), llama.cpp (GGUF Q4_K_M). No se menciona publicación en Ollama (el autor indica que es un build de staging privado y que su publicación es una decisión separada).
- Latencia y throughput estimados: 12,7 tok/s de procesamiento de prompt en el host de conversión para el build GGUF Q4_K_M. No se reportan métricas de generación ni latencia por token.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| thox-gem-e4b | Adaptador LoRA rango 8 sobre Gemma 4 E4B (total no disponible) | No disponible | Sin benchmarks publicados; 12,7 tok/s prompt processing en GGUF Q4_K_M | Gemma | Público en Hugging Face (adaptador + GGUF) |
| google/gemma-4-E4B-it | No disponible en la información proporcionada | No disponible | No disponible | Gemma | Público en Hugging Face |
| unsloth/gemma-4-e4b-it-unsloth-bnb-4bit | No disponible en la información proporcionada | No disponible | No disponible | Gemma | Público en Hugging Face |

No se dispone de datos suficientes para establecer una comparativa cuantitativa con alternativas de la misma categoría; los modelos listados son el base y la variante cuantizada empleada en el entrenamiento, no alternativas independientes evaluadas.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos; al derivar de Gemma 4 E4B, hereda los sesgos del modelo base.
- Riesgo de alucinación: el autor advierte que los modelos pequeños cometen errores factuales y recomienda verificar las respuestas importantes.
- Limitaciones de contexto o idioma: el modelo solo declara soporte de inglés; la longitud de contexto no está documentada.
- Restricciones de licencia: se aplican los términos de la licencia Gemma, que pueden imponer condiciones al uso comercial; el adaptador se distribuye bajo esos mismos términos.
- Caveats para producción: el adaptador requiere CUDA y bitsandbytes en inferencia; el build GGUF fusionado en precisión completa no es bit-idéntico al adaptador sobre base de 4 bits y no ha sido evaluado por THOX; el autor lo describe como un build de staging privado no publicado en Ollama; no es un asistente público alineado en seguridad salvo que se despliegue detrás de las guardas de THOX.
- El recuento de parámetros del repositorio figura como no verificado, por lo que no deben inferirse tamaños de pesos ni requisitos de VRAM a partir de él.

## Enlaces

- Hugging Face: https://huggingface.co/Thox-ai/thox-gem-e4b
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Base cuantizada usada en entrenamiento: https://huggingface.co/unsloth/gemma-4-e4b-it-unsloth-bnb-4bit
