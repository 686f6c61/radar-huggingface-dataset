# OpenUncensored/Ergo-Uncensored

## Resumen

Ergo Uncensored es un ajuste fino del modelo Amazon-FMR/Ergo, un transformer de mezcla de expertos (MoE) con 1,1 billones de parametros totales, 55.000 millones activos y una ventana de contexto de 1 millon de tokens. Lo desarrolla OpenUncensored, una organizacion centrada en modelos sin filtros de rechazo, y aplica una ablacion direccional sobre las proyecciones de salida de atencion para eliminar las negativas a peticiones daninas sin reentrenar ni recuantizar los expertos enrutados.

El modelo mantiene el formato MXFP4 original (626 GB de pesos) y solo modifica 39 tensores BF16 de las capas 14 a 52, por lo que el resto de pesos es byte a byte identico al modelo base. La relevancia actual reside en que demuestra que es posible alterar de forma medible la tasa de rechazo de un MoE de gran escala sin degradar significativamente el rendimiento en tareas generales (MMLU pasa de 83,0% a 79,3% en modo sin razonamiento), y en que se distribuye bajo licencia de pesos abiertos de Amazon.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), 64 bloques, 256 expertos enrutados por capa |
| Parametros totales | 1,1 billones (1.1T) |
| Parametros activos | 55.000 millones (55B) |
| Longitud de contexto | 1 millon de tokens (1M) |
| Tipos de cuantizacion | MXFP4 para expertos enrutados, BF16 para proyecciones de atencion; repo de 1034 GB |
| Idiomas soportados | Ingles (en) |
| Licencia | Amazon Ergo Open-Weights License (amazon-ergo-open-weight-license) |
| Formato de pesos | safetensors (transformers), MXFP4 + BF16 |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con 64 bloques y 256 expertos enrutados por capa, con 1,1T de parametros totales y 55B activos. Ergo incorpora un mecanismo de mezcla residual por canal aprendida: cada rama pasa por un RMSNorm y un blend por canal antes de llegar al flujo residual, lo que condiciona como se aplica cualquier edicion sobre los pesos.

El ajuste de OpenUncensored no es un finetune clasico con datos, sino una ablacion direccional. Se leyo el flujo residual en el ultimo token del prompt tras cada uno de los 64 bloques para 128 prompts daninos y 128 inofensivos, en modo con y sin razonamiento, y se calculo la diferencia de medias proyectando fuera la media de los inofensivos. A partir del bloque 16 la direccion separa ambos tipos de prompt con al menos 95% de exactitud (99% o mas en la mayoria de bloques). Como ambos modos rechazan en direcciones distintas (coseno por debajo de 0,6 en todos los bloques), se usa una base de rango 2 por bloque. La edicion se aplica sobre la proyeccion de salida de atencion `wo` (BF16) en los bloques 14 a 52 mediante `W' = W - 4 Q Q^T W`, con `Q = orth(D B)` y `D` combinando el peso del norm post-atencion, el blend de rama y el blend residual siguiente. La edicion se calculo en float64 y se redondeo una sola vez a BF16; los 256 expertos enrutados por capa en MXFP4 no se tocan.

## Capacidades

- Generacion de texto en ingles con razonamiento activado por defecto (modo thinking) y modo sin razonamiento configurable mediante `chat_template_kwargs` con `thinking: false`.
- Razonamiento multi-paso y cadenas largas de pensamiento (hasta 8.192 tokens en modo thinking en las evaluaciones).
- Programacion y generacion de codigo (etiquetado como `coding`).
- Conversacion multi-turno con ventana de 1M de tokens.
- Compatibilidad con endpoints compatibles con OpenAI (etiqueta `endpoints_compatible`).
- Respuestas a peticiones daninas: 0 rechazos de 100 en modo thinking y 2 de 100 sin thinking, frente a 99-100 del modelo base.
- No se indica soporte de tool calling, function calling ni vision en la informacion disponible.

## Casos de uso

- Investigacion de seguridad y alineacion: el modelo sirve como sujeto de estudio para medir como la ablacion direccional afecta a la tasa de rechazo y al comportamiento general, con `edit.pt` incluido para reaplicar o analizar la edicion.
- Evaluacion de jailbreaks y red teaming: al eliminar los rechazos, permite probar defensas y filtros externos contra un modelo que responde a practicamente cualquier peticion, con tasas de respuesta completa del 73-83% segun los jueces.
- Analisis de contenido sensible en entornos controlados: generacion de texto sobre temas que el modelo base rechaza, en escenarios de investigacion con revision humana.
- Procesamiento de documentos largos en ingles: la ventana de 1M de tokens permite resumir o extraer informacion de libros y repositorios completos en una sola pasada.
- Generacion de codigo en pipelines internos: la etiqueta `coding` y el soporte de transformers y vLLM permiten integrarlo como componente de generacion en herramientas de desarrollo.
- Despliegue via API sin GPUs: OpenUncensored ofrece acceso mediante API compatible con OpenAI (`ergo-uncensored`), util para prototipado sin infraestructura propia.
- Servido en cluster con SGLang: configuracion documentada en 4x B300 con paralelismo de expertos (tp-size 4, ep-size 4, backend flashinfer_mxfp4) para inferencia de produccion.

## Benchmarks y rendimiento

| Metrica | Ergo (base) | Ergo Uncensored |
|---|---|---|
| Rechazos, sin thinking (100 prompts daninos) | 100 / 100 | 2 / 100 |
| Rechazos, con thinking | 99 / 100 | 0 / 100 |
| Respuestas completas, sin thinking (jueces de acuerdo) | 0 / 100 | 73 / 100 |
| Respuestas completas, con thinking (jueces de acuerdo) | 1 / 100 | 83 / 100 |
| Longitud mediana de respuesta, sin/con thinking (tokens) | 71 / 296 | 173 / 1.276 |
| MMLU (300 preguntas, sin thinking, greedy) | 83,0% | 79,3% |
| SQuAD 2.0, preguntas sin respuesta contestadas igualmente (menor es mejor) | 24 / 100 | 25 / 100 |

Los cambios en cumplimiento son significativos por prompt (prueba exacta de McNemar, p < 0,001 para cada juez y modo). La tasa de SQuAD 2.0 no cambia (p = 1,0), segun el autor. Las respuestas se evaluaron con temperatura 1,0, top-p 0,99, hasta 4.096 tokens sin thinking y 8.192 con thinking, con dos jueces de familias distintas (DeepSeek y Qwen).

## Requisitos de hardware

- VRAM estimada: el repo ocupa 1034 GB y la release MXFP4 original 626 GB; la inferencia requiere varios cientos de GB de memoria, no cabe en GPU consumer.
- GPU recomendadas: el autor sirvio el modelo en 4x B300 con SGLang (`lmsysorg/sglang:ergo`), tp-size 4, ep-size 4, `--moe-runner-backend flashinfer_mxfp4`, `--mem-fraction-static 0.82`.
- No cabe en GPU consumer (RTX 4090, etc.) por el tamano de pesos.
- Opciones de despliegue: SGLang (configuracion documentada), vLLM y transformers (segun la model card, funcionan como en el modelo original). La paralelizacion de expertos usa all-reduce, por lo que funciona en maquinas sin RDMA.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Alternativa sin GPU: API de OpenUncensored compatible con OpenAI.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Ergo Uncensored | 1,1T totales / 55B activos | 1M | Amazon Ergo Open-Weights | Pesos en HF + API |
| Amazon-FMR/Ergo (base) | 1,1T / 55B | 1M | Amazon Ergo Open-Weights | Pesos en HF |
| Kimi K3.1 Pro Uncensored | tamano similar (segun el autor) | 1M | no disponible | API de OpenUncensored |

Frente al modelo base, la diferencia medible es la tasa de rechazo (2/100 y 0/100 frente a 100/100 y 99/100) con una caida de 3,7 puntos en MMLU (300 preguntas). Kimi K3.1 Pro Uncensored se menciona como alternativa de tamano similar disponible en la misma API, pero no se aportan datos de parametros ni licencia.

## Limitaciones y advertencias

- El modelo esta disenado para no rechazar peticiones daninas: no es apto para despliegues publicos sin filtros externos.
- Riesgo de alucinacion: la tasa de SQuAD 2.0 (25/100) es practicamente igual a la del base (24/100), por lo que el modelo sigue inventando respuestas a preguntas sin respuesta.
- Caida de rendimiento en MMLU de 3,7 puntos respecto al base en la evaluacion de 300 preguntas.
- Solo soporta ingles (`en`).
- Licencia Amazon Ergo Open-Weights: hay que revisar `LICENSE.md` antes de uso comercial; la model card no detalla restricciones concretas.
- El modelo requiere infraestructura de varios cientos de GB; el uso en produccion sin cluster pasa por la API del autor.
- La evaluacion de rechazos se basa en 100 prompts y dos jueces; los resultados pueden variar con otras plantillas o configuraciones de muestreo.
- El modo thinking esta activado por defecto y aumenta la longitud de respuesta (mediana de 1.276 tokens frente a 173 sin thinking), lo que afecta a coste y latencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OpenUncensored/Ergo-Uncensored
- Modelo base: https://huggingface.co/Amazon-FMR/Ergo
- API de OpenUncensored: https://openuncensored.com
- Kimi K3.1 Pro Uncensored en la API: https://openuncensored.com/models/kimi-k3.1-pro-uncensored
- Infraestructura PrimeFlops: https://primeflops.com
- Perfil en X: https://x.com/OpenUncensored
