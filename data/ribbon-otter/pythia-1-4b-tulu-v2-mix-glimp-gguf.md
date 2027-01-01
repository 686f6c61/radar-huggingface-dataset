# ribbon-otter/pythia-1.4b-tulu-v2-mix-glimp-gguf

## Resumen

Pythia-1.4b-tulu-v2-mix-glimp-gguf es la conversión a formato GGUF del modelo ribbon-otter/pythia-1.4b-tulu-v2-mix-glimp, publicado por el usuario ribbon-otter en Hugging Face. Se trata de un fine-tune de investigación de la familia Pythia 1.4B de EleutherAI, elaborado a partir de conjuntos de datos de instrucciones abiertos como Tulu v2 (`allenai/tulu-v2-sft-mixture`). El sufijo "glimp" apunta probablemente a un ajuste adicional sobre el conjunto de datos GLIMP (dependiente de contexto y que el modelo manifieste su estado interno respecto la información que ha recibido), aunque esta información no está confirmada en la model card.

El modelo resuelve tareas de generación de texto autoregresiva de uso general con ajuste de instrucciones, y se distribuye empaquetado en GGUF para su ejecución en llama.cpp, Ollama u otros runtimes de cuantización local. Es relevante por su tamaño reducido (1.4B parámetros), que permite ejecutarlo en hardware de consumo, y por su licencia Apache 2.0, que facilita el uso y la redistribución sin restricciones. El modelo base declarado es `ribbon-otter/pythia-1.4b-tulu-v2-mix-glimp`, y la model card de esta ficha remite explícitamente a él para obtener información adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de tipo decoder-only (Pythia 1.4B) |
| Parametros totales | 1.4B (según el nombre del modelo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (Pythia 1.4B base: 2048 tokens; no confirmado para este fine-tune) |
| Tipos de cuantizacion | GGUF (cuantizaciones específicas no disponibles) |
| Idiomas soportados | No disponibles (presumiblemente inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo se basa en Pythia 1.4B de EleutherAI, un transformer autoregresivo de 1.4B parámetros con arquitectura GPT-NeoX, entrenado originalmente sobre datos de The Pile. La model card del repositorio base sugiere un ajuste supervisado de instrucciones sobre la mezcla Tulu v2 (curado de instrucciones y datasets de seguimiento de instrucciones de AllenAI), probablemente complementado con GLIMP. No se proporcionan en la model card datos sobre número de tokens de entrenamiento, composición exacta del dataset, proceso de RLHF/DPO ni innovaciones técnicas adicionales.

Esta ficha corresponde únicamente a la conversión GGUF del modelo base; el corte de cuantización, el método de conversión (llama.cpp, Automater, etc.) y los detalles del entrenamiento original no están documentados en la información disponible.

## Capacidades

- Generación de texto autoregresiva en inglés (idiomas no confirmados explícitamente).
- Seguimiento de instrucciones en formato conversacional, heredado del ajuste sobre Tulu v2.
- Razonamiento básico, respuesta a preguntas y resumen de texto genéricos.
- Generación y completado de código de forma básica (no confirmado).
- No se documenta soporte de tool calling / function calling.
- No se documenta soporte de agentes ni razonamiento multi-step más allá de lo que permite el ajuste SFT.
- No se documenta capacidad multilingüe específica.
- No se documenta thinking mode, visión ni audio.
- Capacidades específicas de GLIMP (condicionalidad de contexto): no confirmadas en la información proporcionada.

## Casos de uso

- **Prototipado local de asistentes de texto**: gracias a 1.4B parámetros y GGUF, se puede ejecutar en portátiles sin GPU dedicada mediante llama.cpp u Ollama para generar respuestas conversacionales básicas en inglés.
- **Carga de modelos en entornos con VRAM limitada**: la cuantización GGUF permite cuantizaciones de 4 bits o inferiores, permitiendo ejecutar el modelo en Raspberry Pi o GPUs integradas para pruebas de conceptos.
- **Investigación sobre condicionalidad de contexto**: si el ajuste GLIMP funciona según lo esperado, puede utilizarse para estudios sobre la conciencia del modelo acerca de la información contextual recibida, siempre que se valide en el modelo base.
- **Fine-tuning posterior de bajo coste**: al ser un modelo pequeño con licencia Apache 2.0, es adecuado como punto de partida para ajustes específicos de dominio (clasificación, resumen, QA) en un único GPU de consumo.
- **Benchmark educativo**: útil en cursos o laboratorios sobre inferencia con llama.cpp y comparación de cuantizaciones (Q4_K_M, Q8_0, etc.) por su tamaño manejable.
- **Pipeline de generación en lote sin restricciones de licencia**: al ser Apache 2.0, puede servir para tareas internas de generación de texto sintético o filtrado de datos sin las restricciones de licencias Llama o similares.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card del repositorio GGUF no incluye métricas y remite al repositorio del modelo base; no se dispone de datos verificables de MMLU, HumanEval, GSM8K u otros.

## Requisitos de hardware

- VRAM estimada para inferencia (orden de magnitud según 1.4B parámetros y cuantización GGUF):
  - Q4_K_M (~1 GB de pesos): ~1.2-1.5 GB de VRAM.
  - Q5_K_M (~1.2 GB): ~1.5-1.8 GB de VRAM.
  - Q8_0 (~1.7 GB): ~2.2-2.5 GB de VRAM.
  - F16 (~2.8 GB): ~3.5 GB de VRAM, dependiendo de la longitud de contexto.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti, RTX 4090 (amplia holgura); A100/H100 innecesarios salvo por pruebas de alto throughput. Cabe holgadamente en cualquier GPU consumer moderna con ≥4 GB de VRAM.
- Cabe en Apple Silicon (M1/M2/M3) y en CPU con bastante RAM; ejecutable incluso en equipos sin GPU mediante llama.cpp.
- Opciones de despliegue: llama.cpp (runtime nativo de GGUF), Ollama, LM Studio, KoboldCpp, Jan; vLLM y TGI requieren normalmente formatos de pesos separados (safetensors) y no aceptan GGUF de forma directa.
- Latencia y throughput: no disponibles en la información proporcionada. Como referencia orientativa de las familias Pythia 1.4B en GGUF, se suele obtener decenas de tokens por segundo en GPU consumer de gama media y unidades a pocas decenas de tokens por segundo en CPU, pero no hay datos específicos para este modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| ribbon-otter/pythia-1.4b-tulu-v2-mix-glimp-gguf | 1.4B | No disponible | Apache 2.0 | GGUF | Modelo de la ficha; conversión GGUF sin benchmarks publicados |
| ribbon-otter/pythia-1.4b-tulu-v2-mix-glimp | 1.4B | No disponible | Apache 2.0 | No disponible | Modelo base, mismo autor |
| EleutherAI/pythia-1.4b | 1.4B | 2048 | Apache 2.0 | Safetensors | Checkpoint base sin ajuste de instrucciones |
| TinyLlama-1.1B-Chat | 1.1B | 2048 | Apache 2.0 | Safetensors/GGUF | Alternativa de tamaño similar con más benchmarks publicados en la comunidad |
| Qwen2.5-1.5B-Instruct | 1.5B | 32768 (configuración estándar) | Apache 2.0 | Safetensors/GGUF | Alternativa moderna multilingüe con contexto mucho mayor |

Nota: los datos de TinyLlama y Qwen2.5-1.5B-Instruct provienen del conocimiento general de la comunidad y no de la información proporcionada; verifíquese antes de tomar decisiones.

## Limitaciones y advertencias

- No se han publicado benchmarks; el rendimiento real del ajuste GLIMP no está verificado en la model card.
- Modelo de 1.4B parámetros: capacidad limitada para razonamiento complejo, matemáticas avanzadas y conocimiento factual detallado; riesgo considerable de alucinación.
- Sin documentación sobre idiomas; presumiblemente entrenado principalmente en inglés, por lo que el rendimiento en castellano será previsiblemente bajo.
- La longitud de contexto no está confirmada en la información disponible; asuma 2048 tokens (valor de Pythia 1.4B) salvo verificación.
- La model card del GGUF es mínima y no documenta el método de cuantización ni los parámetros por defecto; verifique las cuantizaciones incluidas antes de descargar.
- Aunque la licencia es Apache 2.0 y permite uso comercial, hereda las consideraciones de sesgos y riesgos de los datasets de origen (Tulu v2, GLIMP) no auditados en esta ficha.
- Repositorio con 0 descargas y 0 likes en el momento de redacción: no hay evidencia de comunidad, mantenimiento ni validación externa.
- Las capacidades asociadas a GLIMP (condicionalidad de contexto) son una inferencia a partir del nombre y no están documentadas explícitamente.

## Enlaces

- Hugging Face: https://huggingface.co/ribbon-otter/pythia-1.4b-tulu-v2-mix-glimp-gguf
- Modelo base: https://huggingface.co/ribbon-otter/pythia-1.4b-tulu-v2-mix-glimp
- Familias de referencia relacionadas: Pythia (EleutherAI), Tulu v2 (AllenAI), GLIMP (dataset de condicionalidad de contexto). No se proporcionaron enlaces directos en la información disponible.
