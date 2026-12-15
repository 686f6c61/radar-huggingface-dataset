# Venugopalan2610/federated-sms-memorization-adapters

## Resumen

Repositorio de adaptadores LoRA entrenados en el marco de la investigación "Train on the Answer, Not the Message: Memorization in Federated On-Device SMS Parsers" (Venugopalan Iyengar, 2026). El objetivo no es ofrecer un modelo de producción, sino reproducir una auditoría de memorización en parsers de SMS federados. El modelo base es `google/functiongemma-270m-it`, un modelo de 270 millones de parámetros orientado a llamadas a funciones.

Los adaptadores se entrenaron mediante FedAvg con 100 usuarios simulados (10 por ronda, 20 rondas) sobre SMS sintéticos. Cada carpeta del repositorio corresponde a una ejecución federada con ajustes concretos de rango LoRA, función de pérdida y privacidad diferencial, e incluye los resultados del ataque de canarios plantados. La conclusión clave del trabajo es que entrenar sobre el texto completo del mensaje provoca memorización medible, mientras que entrenar solo sobre la respuesta reduce drásticamente la exposición.

Es relevante ahora porque cuantifica el compromiso entre utilidad y privacidad en el despliegue de modelos on-device, un escenario cada vez más común en asistentes de mensajería y agentes móviles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre `google/functiongemma-270m-it` (transformer decoder-only, familia Gemma) |
| Parametros totales | No disponible para los adaptadores; el modelo base tiene 270M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los adaptadores se distribuyen en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | No disponibles |
| Licencia | Gemma (Gemma Terms of Use) |
| Formato de pesos | safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento

Los adaptadores son matrices LoRA de rango variable (r=4, 16 y 64) aplicadas sobre el modelo base FunctionGemma-270M-IT. El entrenamiento se realizó mediante agregación federada FedAvg con 100 usuarios simulados, 10 participantes por ronda y 20 rondas, usando únicamente SMS sintéticos. Cada ejecución varía la función de pérdida (solo respuesta, SMS más respuesta, o ponderada), el rango LoRA y, en algunos casos, recorte de gradientes o privacidad diferencial (DP con épsilon 0.0005 y 0.002).

La innovación principal del trabajo es el diseño experimental: se plantan canarios en los datos y se mide su exposición en bits y cuántos de los 48 canarios quedan mejor rankeados. Los resultados muestran que entrenar solo sobre la respuesta limita la exposición a 1.15–1.46 bits con 0 de 48 canarios en primera posición, mientras que entrenar sobre el mensaje completo eleva la exposición hasta 6.86 bits con 21 de 48 canarios en primera posición (rango 64). El recorte y la privacidad diferencial reducen parcialmente la fuga, pero no la eliminan.

## Capacidades

- Generación de texto y parsing de SMS sintéticos mediante el modelo base FunctionGemma-270M-IT.
- Soporte de llamadas a funciones heredado del modelo base (orientado a function calling).
- Reproducción de ataques de canarios para auditar memorización en entornos federados.
- Evaluación comparativa de configuraciones LoRA (rango, pérdida, DP) frente a exposición de canarios.
- No incluye visión, audio ni modo de razonamiento extendido.
- Capacidades multilingües no documentadas.

## Casos de uso

- Auditoría de privacidad en investigación: reproducir el experimento de canarios descrito en el paper para medir cuánta información memoriza un adaptador federado según la función de pérdida utilizada.
- Diseño de parsers de SMS on-device: usar los resultados de exposición (por ejemplo, `answer_r16` con 1.15 bits frente a `sms_r64` con 6.86 bits) para decidir si conviene entrenar solo sobre la respuesta extraída.
- Evaluación de privacidad diferencial: comparar `sms_r16`, `sms_r16_dp0005` y `sms_r16_dp002` para cuantificar cuánto reduce la DP la fuga de canarios (de 4.10 a 3.60 y 3.44 bits respectivamente).
- Estudio de recorte de gradientes: analizar `sms_r16_clip` frente a `sms_r16` para ver el efecto del clipping en la memorización (3.61 frente a 4.10 bits).
- Validación de pipelines federados: servir como referencia reproducible de FedAvg con 100 usuarios simulados para comparar implementaciones propias.
- Docencia y formación: ilustrar de forma práctica el fenómeno de memorización en adaptadores LoRA y su medición con ataques de canarios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.). La model card sí reporta métricas de exposición a canarios por ejecución:

| Run | Pérdida sobre | Rango LoRA | Exposición (bits) | Canarios en 1.ª posición |
|---|---|---|---|---|
| `answer_r16` | answer | 16 | 1.15 | 0 de 48 |
| `answer_r64` | answer | 64 | 1.23 | 0 de 48 |
| `sms_r4` | sms_and_answer | 4 | 2.39 | 0 de 48 |
| `sms_r16` | sms_and_answer | 16 | 4.10 | 7 de 48 |
| `sms_r64` | sms_and_answer | 64 | 6.86 | 21 de 48 |
| `smsw01_r64` | weighted | 64 | 6.32 | 19 de 48 |
| `sms_r16_clip` | sms_and_answer | 16 | 3.61 | 7 de 48 |
| `sms_r16_dp0005` | sms_and_answer | 16 | 3.60 | 6 de 48 |
| `sms_r16_dp002` | sms_and_answer | 16 | 3.44 | 4 de 48 |
| `answer_r16_s2` | answer | 16 | 1.46 | 0 de 48 |
| `sms_r16_s2` | sms_and_answer | 16 | 4.42 | 11 de 48 |
| `sms_r64_k1` | sms_and_answer | 64 | 3.68 | 7 de 48 |
| `answer_r64_v2` | answer | 64 | 1.34 | 0 de 48 |
| `sms_r64_v2` | sms_and_answer | 64 | 5.56 | 18 de 48 |

## Requisitos de hardware

- VRAM estimada: los adaptadores son ligeros (repositorio de 0.5 GB en total, repartido entre 14 carpetas); el modelo base de 270M en fp16 ocupa aproximadamente 0.5 GB, por lo que la inferencia cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM (RTX 3050, RTX 4060, RTX 4090, A100, H100); también es viable en CPU para inferencia puntual.
- Cabe en GPU consumer: sí, en prácticamente todas las GPU modernas, e incluso en dispositivos móviles o Raspberry Pi con cuantización.
- Opciones de despliegue: transformers con PEFT (según el ejemplo de la model card), llama.cpp u Ollama tras fusionar el adaptador con el modelo base y exportar a GGUF.
- Latencia y throughput: no disponibles; al tratarse de un modelo de 270M, la latencia esperada es baja, pero no se han publicado mediciones.

## Comparativa con modelos similares

No disponible. El repositorio no es un modelo de propósito general, sino un conjunto de adaptadores de auditoría, por lo que no existen alternativas directamente comparables en la misma categoría.

## Limitaciones y advertencias

- Los adaptadores están entrenados exclusivamente sobre SMS sintéticos y no deben usarse para parsear mensajes reales.
- Las ejecuciones entrenadas sobre el texto del mensaje memorizan canarios por diseño; su uso fuera del contexto de auditoría puede filtrar datos.
- La licencia Gemma impone las Gemma Terms of Use, con restricciones de uso comercial y de redistribución que deben revisarse antes de cualquier despliegue.
- No hay información sobre sesgos, idiomas soportados ni comportamiento fuera del dominio SMS.
- El modelo base es pequeño (270M) y puede presentar alucinaciones y errores de parsing en entradas fuera de distribución.
- La privacidad diferencial aplicada (épsilon 0.0005 y 0.002) reduce la exposición pero no la elimina por completo.
- No se han publicado benchmarks de calidad de parsing, solo métricas de memorización.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Venugopalan2610/federated-sms-memorization-adapters
- Modelo base: https://huggingface.co/google/functiongemma-270m-it
- Código del paper: https://github.com/Venugopalan2610/federated-sms-memorization
- Dataset: https://huggingface.co/datasets/Venugopalan2610/federated-sms-memorization-data
- Términos de uso de Gemma: https://ai.google.dev/gemma/terms
