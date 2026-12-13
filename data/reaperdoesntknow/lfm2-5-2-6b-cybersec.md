# reaperdoesntknow/LFM2.5-2.6B-CyberSec

## Resumen

LFM2.5-2.6B-CyberSec es un ajuste fino (fine-tune) del modelo base LiquidAI/LFM2.5-2.6B, publicado por el usuario reaperdoesntknow bajo licencia Apache-2.0. El modelo se presenta como un checkpoint orientado a instrucciones de ciberseguridad en ingles, entrenado sobre el dataset Trendyol/Trendyol-Cybersecurity-Instruction-Tuning-Dataset. Con 2.697.198.592 parametros (aproximadamente 2,7 mil millones), se posiciona en la categoria de modelos pequenos aptos para inferencia local.

La relevancia de esta publicacion es limitada y de caracter experimental: el propio autor indica que se trata de un "research release" sin resultados de benchmarks, sin comparacion con la linea base y sin evaluacion de seguridad publicada. El repositorio incluye pesos en formato Transformers/Safetensors y exportaciones GGUF (F16, Q8_0, Q4_K_M), lo que facilita su prueba en entornos locales con llama.cpp u Ollama.

El modelo hereda la arquitectura LFM2 de LiquidAI, aunque la model card no detalla la configuracion interna ni los hiperparametros de entrenamiento. Su interes principal reside en servir como banco de pruebas para estudiar como responde un modelo pequeno a prompts de ciberseguridad, no como una herramienta lista para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LFM2 (heredada de LiquidAI/LFM2.5-2.6B; detalles internos no disponibles) |
| Parametros totales | 2.697.198.592 (aproximadamente 2,7 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16, Q8_0, Q4_K_M (GGUF); bloque bitsandbytes 4-bit en la configuracion Transformers |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (Transformers) y GGUF |

## Arquitectura y entrenamiento

El modelo parte de LiquidAI/LFM2.5-2.6B, un checkpoint de la familia LFM2 de LiquidAI. La model card no documenta la arquitectura interna (tipo de transformer, atencion, posible mezcla de expertos) ni innovaciones tecnicas especificas del ajuste. Tampoco se detallan el numero de tokens de entrenamiento, la composicion exacta del dataset mas alla de su identificador, ni si se aplicaron tecnicas de RLHF, DPO o SFT.

El unico dato de entrenamiento explicito es el dataset asociado en metadatos (Trendyol/Trendyol-Cybersecurity-Instruction-Tuning-Dataset). El autor reconoce que no se documentan el preprocesado, los controles de contaminacion, los hiperparametros completos ni los criterios de seleccion de checkpoints, lo que impide reproducir el proceso de ajuste.

## Capacidades

- Generacion de texto conversacional en ingles, con plantilla de chat incluida.
- Respuesta a instrucciones de ciberseguridad (conceptos defensivos, explicaciones tecnicas), segun el dataset de ajuste.
- Formato compatible con pipelines de Transformers y con runtimes GGUF (llama.cpp, Ollama).
- Soporte de tool calling / function calling: no disponible (no documentado).
- Soporte de agentes y razonamiento multi-paso: no disponible (no documentado).
- Capacidades multilingues: limitadas al ingles segun metadatos.
- Capacidades especiales (vision, audio, modo thinking): no disponible.

## Casos de uso

- Investigacion sobre respuestas de modelos pequenos a prompts de ciberseguridad: el modelo sirve para estudiar como un checkpoint de 2,7 B responde a instrucciones del dataset Trendyol, comparando con la linea base sin ajustar.
- Comparacion cualitativa con LiquidAI/LFM2.5-2.6B: permite observar el efecto del ajuste fino en un mismo prompt y configuracion de inferencia.
- Desarrollo de arneses de evaluacion: util para probar harnesses de evaluacion e infraestructura de inferencia (Transformers frente a GGUF) sobre un modelo de bajo coste.
- Pruebas locales de formato y cuantizacion: los GGUF F16, Q8_0 y Q4_K_M permiten comparar el comportamiento entre precisiones en hardware de consumo.
- Prototipado de asistentes de formacion en seguridad: en entornos controlados, puede generar explicaciones introductorias sobre conceptos como defensa en profundidad, siempre con revision humana.
- Docencia y demostraciones: por su tamano reducido, cabe en equipos modestos y facilita talleres sobre ajuste fino y despliegue local de modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que el repositorio no publica resultados de benchmark, comparacion con linea base ni evaluacion de seguridad.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5,4 GB en F16 (2,7 B parametros), alrededor de 2,9 GB en Q8_0 y cerca de 1,7 GB en Q4_K_M (estimaciones teoricas a partir del numero de parametros; no confirmadas por el autor).
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para F16; para cuantizaciones Q4_K_M basta con 4 GB o incluso CPU.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060, RTX 4090 y similares, especialmente con GGUF Q4_K_M.
- Opciones de despliegue: Transformers (con device_map auto y bitsandbytes 4-bit), llama.cpp (llama-cli con --jinja), Ollama (hf.co/...:Q4_K_M).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| LFM2.5-2.6B-CyberSec | 2,7 B | no disponible | Apache-2.0 | Hugging Face (safetensors + GGUF) | Ajuste fino sin benchmarks publicados |
| LiquidAI/LFM2.5-2.6B | 2,7 B | no disponible | Apache-2.0 (segun modelo base) | Hugging Face | Linea base sin ajuste de ciberseguridad |
| Otros modelos pequenos de ciberseguridad | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la informacion proporcionada |

## Limitaciones y advertencias

- El autor advierte que el modelo puede producir instrucciones incorrectas, desactualizadas, inseguras o daninas.
- El material de ciberseguridad es de doble uso; existe riesgo de uso indebido.
- No se documentan preprocesado, controles de contaminacion, hiperparametros completos ni criterios de seleccion de checkpoints.
- Las versiones cuantizadas pueden comportarse de forma distinta al checkpoint Transformers.
- No debe usarse como unica base para respuesta a incidentes, divulgacion de vulnerabilidades, control de acceso ni decisiones de alto impacto.
- No se han publicado evaluaciones de sesgo, alucinacion ni seguridad.
- Idioma limitado al ingles.
- No ejecutar comandos generados sin revision y aislamiento.
- Uso comercial permitido por licencia Apache-2.0, pero sin garantias de calidad ni idoneidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/LFM2.5-2.6B-CyberSec
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-2.6B
- Dataset: https://huggingface.co/datasets/Trendyol/Trendyol-Cybersecurity-Instruction-Tuning-Dataset
- Coleccion CIx cybersecurity models: https://huggingface.co/collections/reaperdoesntknow/cix-cybersecurity-models
