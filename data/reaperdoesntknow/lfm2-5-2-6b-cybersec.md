# reaperdoesntknow/LFM2.5-2.6B-CyberSec

## Resumen

LFM2.5-2.6B-CyberSec es un checkpoint afinado por el usuario reaperdoesntknow a partir del modelo base LiquidAI/LFM2.5-2.6B, orientado a generacion de texto en el dominio de ciberseguridad en ingles. El autor lo publica como version de investigacion, con los pesos en formato Transformers/Safetensors y exportaciones GGUF (F16, Q8_0 y Q4_K_M) en el mismo repositorio, y lo vincula al dataset Trendyol/Trendyol-Cybersecurity-Instruction-Tuning-Dataset.

El modelo hereda la arquitectura LFM2 del checkpoint original de LiquidAI, un diseno hibrido optimizado para inferencia en dispositivo, con aproximadamente 2.6B parametros segun el nombre del checkpoint. La ficha del autor no publica detalles de entrenamiento, benchmarks ni evaluaciones de seguridad, por lo que su utilidad practica debe validarse localmente frente al modelo base sin modificar.

Su relevancia actual es limitada pero concreta: ocupa un nicho de modelos pequenos (2-3B) afinados para instrucciones de ciberseguridad, ejecutables en GPU de consumo y en CPU mediante llama.cpp u Ollama, y sirve como banco de pruebas para pipelines de evaluacion y comparacion de cuantizaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LFM2 (familia LiquidAI; detalles internos no disponibles en la ficha) |
| Parametros totales | ~2.6B (segun el nombre del checkpoint; recuento no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16, Q8_0, Q4_K_M (GGUF); bloque bitsandbytes 4-bit en la configuracion Transformers |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (Transformers) y GGUF |

Datos adicionales del repositorio: tamano de 11.8 GB, 3905 descargas, 1 like, creado el 2026-08-14 y actualizado el 2026-12-15. Etiquetas relevantes: lfm2, cybersecurity, conversational, unsloth, endpoints_compatible.

## Arquitectura y entrenamiento

El modelo es un afinado del checkpoint LiquidAI/LFM2.5-2.6B, que pertenece a la familia LFM2 de LiquidAI, disenada para inferencia eficiente en dispositivo. La ficha del autor no documenta la arquitectura interna (atencion, capas, mecanismos hibridos) ni el numero de tokens de entrenamiento, la composicion del dataset o el uso de RLHF/DPO.

El unico dato de entrenamiento disponible es el dataset registrado en metadatos: Trendyol/Trendyol-Cybersecurity-Instruction-Tuning-Dataset. La etiqueta "unsloth" sugiere que el proceso de afinado pudo realizarse con esa libreria, aunque el autor no lo confirma explicitamente. Tampoco se documentan hiperparametros completos, criterios de seleccion de checkpoint, controles de contaminacion ni preprocesado. El autor indica explicitamente que no publica resultados de benchmarks, comparativas con el modelo base ni evaluaciones de seguridad.

## Capacidades

- Generacion de texto conversacional en ingles con plantilla de chat (chat template incluida en el repositorio).
- Respuestas a instrucciones tecnicas, con foco declarado en ciberseguridad (explicaciones de conceptos, defensa en profundidad, etc.).
- Uso mediante Transformers con `apply_chat_template` y mediante llama.cpp/Ollama con la opcion `--jinja`.
- Compatibilidad con endpoints (etiqueta endpoints_compatible).
- Soporte de tool calling / function calling: no disponible (no documentado).
- Soporte de agentes y razonamiento multi-paso: no disponible (no documentado).
- Capacidades multilingues: solo ingles declarado.
- Capacidades especiales (vision, audio, modo thinking): no disponible.

## Casos de uso

- Investigacion sobre respuestas de modelos pequenos a prompts de ciberseguridad: el modelo permite estudiar como un checkpoint de ~2.6B afinado con instrucciones del dominio responde a preguntas tecnicas, comparandolo con el base LiquidAI/LFM2.5-2.6B sin modificar.
- Evaluacion de cuantizaciones: al incluir F16, Q8_0 y Q4_K_M en el mismo repositorio, permite medir la degradacion de calidad entre precisiones en un harness de evaluacion propio.
- Desarrollo de pipelines de inferencia local: sirve como modelo de pruebas para integrar llama.cpp, Ollama o Transformers con bitsandbytes en entornos de desarrollo, validando plantillas de chat y formatos de salida.
- Generacion de material formativo de seguridad en ingles: puede redactar explicaciones introductorias de conceptos como defensa en profundidad, siempre con revision humana, para borradores de documentacion interna.
- Analisis asistido de texto tecnico: resumir o explicar informes y notas de seguridad en ingles en un entorno aislado, sin ejecutar las salidas generadas.
- Banco de pruebas para investigacion de seguridad de modelos: util para estudiar comportamiento dual-use, tasas de respuestas inseguras y alucinaciones en modelos pequenos antes de plantear despliegues.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que el repositorio no publica resultados de benchmark, comparativas con el modelo base ni evaluaciones de seguridad, y que la mera existencia del dataset y de los ficheros exportados no establece una mejora en capacidad de ciberseguridad.

## Requisitos de hardware

- VRAM estimada para inferencia (estimaciones a partir del tamano de ~2.6B, no verificadas por el autor):
  - F16: aproximadamente 5-6 GB de VRAM.
  - Q8_0: aproximadamente 3 GB.
  - Q4_K_M: aproximadamente 1.5-2 GB.
  - Transformers con bitsandbytes 4-bit: aproximadamente 2-3 GB.
- GPU recomendadas: cualquier GPU consumer con 6 GB o mas para F16 (RTX 3060, RTX 4060, RTX 4090); para Q4_K_M basta una GPU de 4 GB o incluso CPU.
- Cabe en GPU consumer: si, en la mayoria de tarjetas modernas con la cuantizacion Q4_K_M o Q8_0.
- Opciones de despliegue: llama.cpp (`llama-cli -hf reaperdoesntknow/LFM2.5-2.6B-CyberSec:Q4_K_M --jinja`), Ollama (`ollama run hf.co/reaperdoesntknow/LFM2.5-2.6B-CyberSec:Q4_K_M`), Transformers con Accelerate y bitsandbytes. vLLM y TGI: no documentado.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| reaperdoesntknow/LFM2.5-2.6B-CyberSec | ~2.6B | no disponible | Apache-2.0 | Afinado en ciberseguridad, sin benchmarks publicados |
| LiquidAI/LFM2.5-2.6B | ~2.6B | no disponible | no disponible | Modelo base sin modificar; referencia natural de comparacion |
| Modelos de ~3B de proposito general (p. ej. familia Llama 3.2 3B) | ~3B | no disponible en esta ficha | licencia propia del proveedor | Alternativa generalista, no especializada en ciberseguridad |

La comparacion cuantitativa no es posible con la informacion disponible: el autor no publica benchmarks ni comparativas frente al base. La unica comparacion directa recomendada es con LiquidAI/LFM2.5-2.6B usando el mismo harness, semillas y prompts.

## Limitaciones y advertencias

- El modelo puede producir instrucciones incorrectas, desactualizadas, inseguras o daninas; el material de ciberseguridad es inherentemente dual-use.
- No hay evaluaciones de seguridad, misuse ni alucinacion publicadas.
- No se documentan preprocesado, controles de contaminacion, hiperparametros completos ni criterios de seleccion de checkpoint.
- Las versiones cuantizadas (Q8_0, Q4_K_M) pueden comportarse de forma distinta al checkpoint Transformers; el autor recomienda resultados separados por formato.
- Solo ingles declarado; no hay soporte multilingue documentado.
- No ejecutar comandos generados sin revision y aislamiento.
- No usar como base unica para respuesta a incidentes, divulgacion de vulnerabilidades, control de accesos ni otras decisiones consecuentes.
- Licencia Apache-2.0: permite uso comercial, pero la ausencia de evaluaciones de seguridad traslada al usuario la responsabilidad de validar el comportamiento en produccion.
- La configuracion Transformers incluye un bloque de cuantizacion bitsandbytes; conviene fijar y probar las versiones exactas de Transformers, Accelerate, bitsandbytes y del entorno de dispositivo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/LFM2.5-2.6B-CyberSec
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-2.6B
- Dataset: https://huggingface.co/datasets/Trendyol/Trendyol-Cybersecurity-Instruction-Tuning-Dataset
- Coleccion CIx cybersecurity models: https://huggingface.co/collections/reaperdoesntknow/cix-cybersecurity-models
