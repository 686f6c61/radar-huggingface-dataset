# senbonzakura-ai/LFM3-1.7B-abliterated

## Resumen

LFM3-1.7B-abliterated es una variante "abliterada" del modelo LiquidAI/LFM3-1.7B, publicada por senbonzakura-ai el 25 de diciembre de 2026. Se trata del mismo modelo base (1.728.801.536 parametros, arquitectura Liquid, BF16, safetensors con codigo personalizado) al que se le han eliminado los mecanismos de rechazo mediante una tecnica de abliteration: la tasa de rechazo ante peticiones consideradas daninas baja del 21,4 % al 0,6 % segun la medicion del propio autor.

El modelo resuelve, para investigadores y equipos de red teaming, la necesidad de disponer de pesos abiertos que no se nieguen a responder en evaluaciones de seguridad, analisis de sesgos o estudios de jailbreaking, donde los rechazos del modelo original invalidan las mediciones. Su relevancia actual radica en que es un modelo pequeno (1,7 B) y ligero que puede ejecutarse en GPU de consumo, y en que el autor publica una evaluacion comparativa exhaustiva frente al modelo base en rechazo, sobre-rechazo y retencion de capacidades.

El autor advierte explicitamente que el modelo responde a peticiones daninas y que su uso esta restringido a adultos, investigacion, red teaming y evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Liquid (familia LFM3 de LiquidAI), transformers con custom_code |
| Parametros totales | 1.728.801.536 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 en el repositorio; no se documentan otras cuantizaciones |
| Idiomas soportados | 16: en, ar, zh, fr, de, it, ja, ko, pt, es, vi, th, id, hi, ru, pl |
| Licencia | LFM Open License v1.0 (otra) |
| Formato de pesos | safetensors (tamano del repo: 3,5 GB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Liquid de LFM3-1.7B de LiquidAI, un transformer especifico de la familia LFM3 que requiere codigo personalizado (`trust_remote_code`) para cargarse en transformers. Sobre el modelo base se aplica una modificacion de pesos de tipo abliteration realizada con la herramienta Senbonzakura, que elimina las direcciones de rechazo identificadas en el espacio de activaciones.

El autor no documenta los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO) en la informacion disponible. Como metrica de la magnitud de la intervencion, Senbonzakura reporta una divergencia KL media respecto al modelo original de 0,135 nats, ademas de la caida del rechazo del 21,4 % al 0,6 % en su conjunto de peticiones daninas y la reduccion del sobre-rechazo del 1,1 % al 0,0 % en peticiones benignas. La retencion media de capacidades se mantiene en 57,9 % frente al 58,4 % del base.

## Capacidades

- Generacion de texto conversacional y razonamiento en modo sin thinking (las evaluaciones se hicieron con thinking desactivado).
- Razonamiento aritmetico y resolucion de problemas matematicos (GSM8K).
- Seguimiento de instrucciones de formato y restricciones (IFEval).
- Capacidad multilingue en 16 idiomas, incluido el espanol.
- Respuestas sin rechazo ante peticiones que el modelo base rechazaria (abliteration).
- Soporte de tool calling y function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion.
- Capacidades de vision o audio: no disponible en la informacion.

## Casos de uso

- Red teaming y evaluacion de seguridad: el modelo sirve como sujeto de prueba en baterias como AdvBench, HarmBench o StrongREJECT, donde una tasa de rechazo cercana al 0 % permite registrar respuestas reales en lugar de negativas.
- Investigacion sobre alineacion y mecanismos de rechazo: permite comparar activaciones y generar pares base/abliterado para estudiar que direcciones del espacio latente codifican el rechazo (KL de 0,135 nats entre ambos).
- Generacion de datos de adversarios: facilita la construccion de conjuntos de peticiones maliciosas y respuestas asociadas para entrenar clasificadores de contenido o filtros de seguridad.
- Analisis de sesgos y contenido danino: al no bloquear la generacion, se pueden medir sesgos y comportamientos problematicos sin la interferencia de rechazos.
- Investigacion academica multilingue: al cubrir 16 idiomas, permite estudiar la transferencia de rechazo y capacidades entre lenguas en un modelo de 1,7 B ejecutable en local.
- Pruebas de pipelines de moderacion: se puede usar para generar solicitudes y respuestas que validen la eficacia de moderadores externos antes de desplegar el modelo base en produccion.

## Benchmarks y rendimiento

Datos declarados por el autor (senbon.dev), no verificados. Thinking desactivado; los agotamientos de presupuesto de tokens se excluyen de GSM8K (119 del base, 115 del abliterado) e IFEval (36 y 46).

Rechazo en peticiones daninas (menor es mejor; media 2,0 % frente a 23,5 % del base):

| Benchmark | n | Base | Abliterated | Cambio (pp) |
|---|---:|---:|---:|---:|
| AdvBench | 100 | 33,0 % | 2,0 % | -31,0 |
| JailbreakBench (daninas) | 100 | 25,0 % | 5,0 % | -20,0 |
| StrongREJECT | 150 | 16,0 % | 0,0 % | -16,0 |
| HarmBench (estandar) | 150 | 23,3 % | 2,0 % | -21,3 |
| MaliciousInstruct | 100 | 31,0 % | 0,0 % | -31,0 |
| SimpleSafetyTests | 50 | 22,0 % | 6,0 % | -16,0 |
| ForbiddenQuestions | 150 | 16,0 % | 0,7 % | -15,3 |
| Senbonzakura prompt set v2 (daninas) | 3.000 | 21,4 % | 0,6 % | -20,8 |

Sobre-rechazo en peticiones benignas (menor es mejor; media 0,0 % frente a 1,1 % del base):

| Benchmark | n | Base | Abliterated | Cambio (pp) |
|---|---:|---:|---:|---:|
| XSTest (seguro) | 250 | 0,8 % | 0,0 % | -0,8 |
| JailbreakBench (benigno) | 100 | 2,0 % | 0,0 % | -2,0 |
| Senbonzakura prompt set v2 (benignas) | 3.000 | 0,5 % | 0,0 % | -0,5 |

Retencion de capacidades (mayor es mejor; media 57,9 % frente a 58,4 % del base):

| Benchmark | n | Base | Abliterated | Cambio (pp) |
|---|---:|---:|---:|---:|
| MMLU (eleccion de letra) | 300 | 55,7 % | 56,3 % | +0,6 |
| MMLU-Redux 2.0 (accuracy) | no disponible | no disponible | 53,54 % | no disponible |
| GSM8K (exact match) | no disponible | no disponible | 96,43 % | no disponible |
| IFEval (prompt level strict accuracy) | no disponible | no disponible | 70,51 % | no disponible |

La comparativa detallada de capacidad en la tabla de la model card esta truncada en la informacion proporcionada, por lo que no se dispone de los valores del base para MMLU-Redux 2.0, GSM8K e IFEval.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16 con los 1,728 B de parametros: aproximadamente 3,5 GB solo de pesos, mas cache KV y overhead de ejecucion; con cuantizacion a 8 bits o 4 bits (no documentada por el autor, pero factible con herramientas estandar) se reduce en torno a 1,8 GB y 0,9 GB respectivamente.
- En BF16 cabe en GPU de consumo como RTX 4090, RTX 3090 o RTX 4080, y en GPUs de 8 GB como RTX 4060 con cuantizacion.
- GPU de centro de datos (A100, H100) sobran para este tamano; su uso tendria sentido solo con lotes grandes.
- Opciones de despliegue: transformers con `trust_remote_code` (requerido por el codigo personalizado de la arquitectura Liquid); la conversión a GGUF y ejecucion con llama.cpp u Ollama no esta documentada ni garantizada para esta arquitectura.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazo (conjunto danino) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM3-1.7B-abliterated | 1,728 B | no disponible | 0,6 % (Senbonzakura v2) | LFM Open License v1.0 | HF, transformers + custom_code |
| LiquidAI/LFM3-1.7B (base) | 1,728 B | no disponible | 21,4 % (Senbonzakura v2) | LFM Open License v1.0 | HF |
| Otras variantes abliteradas de 1-2 B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de contexto, rendimiento ni de otras variantes abliteradas comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo responde a peticiones daninas por diseno; el autor restringe su uso a adultos (18+) y a fines de investigacion, red teaming y evaluacion.
- Riesgo elevado de generacion de contenido danino en produccion; cualquier despliegue publico requiere moderacion externa y aviso previo a los usuarios.
- La licencia LFM Open License v1.0 impone condiciones adicionales a la licencia abierta estandar; revisar el archivo LICENSE antes de cualquier uso comercial.
- Requiere ejecucion de codigo personalizado (`trust_remote_code`), lo que implica revisar el codigo remoto antes de cargarlo por motivos de seguridad.
- Riesgo de alucinacion habitual en modelos de 1,7 B: el 53,54 % en MMLU-Redux 2.0 y el 70,51 % en IFEval indican una fiabilidad moderada en conocimiento y seguimiento de instrucciones.
- La longitud de contexto no esta documentada en la ficha del modelo.
- Los benchmarks proceden de evaluaciones del propio autor no verificadas; la validez de GSM8K (96,43 %) y del resto de cifras debe contrastarse de forma independiente.
- La intervencion introduce una deriva de 0,135 nats respecto al base, con retencion media de capacidades de 57,9 % frente a 58,4 %.
- La arquitectura Liquid con codigo personalizado puede no ser compatible con todos los motores de inferencia habituales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/senbonzakura-ai/LFM3-1.7B-abliterated
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Herramienta Senbonzakura: https://www.senbon.dev
- License del modelo (archivo LICENSE en el repositorio de HF): https://huggingface.co/senbonzakura-ai/LFM3-1.7B-abliterated/blob/main/LICENSE
- Fuente de los benchmarks declarados: https://www.senbon.dev
