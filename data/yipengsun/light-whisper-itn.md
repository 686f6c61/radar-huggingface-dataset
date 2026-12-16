# yipengsun/light-whisper-itn

## Resumen

Light Whisper ITN (r2) es un modelo de lenguaje de 0,6 mil millones de parametros derivado de Qwen3-0.6B, especializado en normalizacion inversa de texto (inverse text normalization, ITN) para dictado en mandarin. Lo desarrolla el autor yipengsun y se distribuye en formato GGUF cuantizado para llama.cpp. Su funcion concreta es transformar transcripciones habladas en texto escrito bien formateado: convierte expresiones habladas de cantidades, horas, nombres de dispositivos y versiones de software en su representacion escrita canonica (por ejemplo, "宝马叉六" pasa a "宝马X6").

El modelo parte del Qwen3-0.6B de Alibaba y fue ajustado mediante un LoRA de rango 8 en BF16 sobre pares sinteticos de texto hablado y escrito, con una segunda pasada centrada en recuentos aproximados y ratios numericos. El adaptador se fusiono en la base y se exporto a GGUF en BF16 y en cuantizacion Q8_0. Es relevante porque resuelve un paso critico del pipeline de reconocimiento de voz (ASR) a texto limpio, con un modelo pequeno que puede ejecutarse localmente en CPU.

La licencia es Apache 2.0, el idioma declarado es chino (zh) y el contexto, parametros activos y demas datos no indicados en la informacion disponible se marcan como tales a continuacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Qwen3-0.6B) |
| Parametros totales | 596.049.920 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 GGUF y Q8_0 GGUF |
| Idiomas soportados | zh (mandarin) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 0,6B parametros basado en Qwen3-0.6B. Sobre la base original se entreno un LoRA de rango 8 en BF16 utilizando pares sinteticos de texto hablado y texto escrito, con una segunda pasada dedicada a recuentos aproximados y ratios numericos. El corpus incluye contextos donde el texto debe permanecer sin cambios, de modo que el modelo aprenda a no alterar spans que no requieren normalizacion. El adaptador se fusiono en los pesos base y se exporto a GGUF en BF16 y en Q8_0.

La innovacion tecnica principal es el enfoque de aplicacion asistida: el modelo no se usa de forma aislada, sino integrado en la herramienta Light Whisper, que anade comprobaciones de entrada, valida las ediciones propuestas y recurre a reglas locales cuando es necesario. El autor advierte que el modelo por si solo puede omitir formateos o modificar texto fuera del span previsto. La cuantizacion Q8_0 ocupa 639.446.720 bytes (46,6 % menos que BF16) y, en una comparativa local en CPU sobre Windows, produjo el mismo texto final que BF16 en 141 entradas tras aplicar las comprobaciones de la aplicacion.

## Capacidades

- Normalizacion inversa de texto (ITN) para transcripciones de dictado en mandarin.
- Formateo de cantidades, horas, nombres de dispositivos y versiones de software.
- Manejo de lecturas mixtas de idiomas dentro de identificadores (por ejemplo, "宝马叉六" a "宝马X6").
- Conservacion de texto que no debe modificarse (contexto de no edicion incluido en el entrenamiento).
- Generacion de texto conversacional (pipeline text-generation, etiqueta conversational).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al chino (zh) segun los metadatos.
- Capacidades especiales: no disponible (no se documenta vision, audio ni modo de razonamiento).

## Casos de uso

- Postprocesado de dictado en mandarin: el modelo recibe la transcripcion ASR y devuelve texto escrito con cantidades, horas y nombres de dispositivos formateados correctamente, reduciendo la edicion manual del usuario.
- Integracion en la herramienta Light Whisper: se usa como formateador local con comprobaciones de entrada y validacion de ediciones, con respaldo a reglas locales cuando el modelo falla.
- Normalizacion de versiones de software en notas dictadas: convierte lecturas habladas de versiones e identificadores mixtos en su forma escrita canonica.
- Procesado local en CPU: al ser un modelo de 0,6B en GGUF Q8_0, puede ejecutarse en equipos sin GPU para tareas de formateo de texto en tiempo real.
- Pipeline de accesibilidad para usuarios con discapacidad motriz que dictan en lugar de teclear: el modelo limpia la salida del ASR antes de insertarla en el documento.
- Generacion de datos de entrenamiento para ITN: el modelo puede servir como normalizador de referencia en la construccion de corpus de texto hablado y escrito.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor reporta metricas propias de la tarea:

| Evaluacion | Resultado |
|---|---|
| Casos de texto retenidos (BF16 con comprobaciones de la aplicacion) | 93 de 96 coincidencias exactas |
| Reproduccion de transcripciones de 30 grabaciones humanas | 29 objetivos de formateo coincidentes |
| Comparativa Q8_0 frente a BF16 en CPU (Windows, 141 entradas) | Texto final identico en las 141; 137 objetivos coincidentes en ambas variantes |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; por tamano de pesos, el GGUF Q8_0 de 639 MB y el BF16 de 1,2 GB caben en memoria de cualquier GPU consumer.
- GPU recomendadas: no se especifican; el autor documenta una comparativa en CPU sobre Windows.
- Cabe en GPU consumer: si, dado el tamano de los pesos (0,6B parametros).
- Opciones de despliegue: llama.cpp (libreria declarada), Light Whisper como aplicacion de referencia; otros motores no documentados.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Light Whisper ITN (r2) | 0,6B | no disponible | ITN para dictado en mandarin | Apache 2.0 | GGUF en Hugging Face |
| Qwen3-0.6B (base) | 0,6B | no disponible | Generacion de texto general | Apache 2.0 | Hugging Face |
| Alternativas ITN especializadas | no disponible | no disponible | no disponible | no disponible | no disponible |

La informacion disponible no identifica otros modelos de ITN comparables; la comparativa se limita al modelo base del que deriva.

## Limitaciones y advertencias

- El modelo por si solo puede omitir formateos o modificar texto fuera del span previsto; el autor recomienda usarlo con las comprobaciones de la aplicacion Light Whisper.
- En algunos casos, horas sin contexto e identificadores con digitos pueden quedar tal como se hablaron (por ejemplo, "一百多位" se convirtio en "100多位" en una grabacion).
- El modelo espera una transcripcion como entrada; no esta disenado para texto ya escrito.
- Idioma limitado a chino (zh) segun los metadatos; no se documenta soporte de otros idiomas.
- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: no documentado de forma especifica; el autor advierte de cambios de texto no deseados fuera del span previsto.
- Restricciones de licencia: Apache 2.0, permite uso comercial con atribucion y avisos de licencia.
- Caveat para produccion: las metricas reportadas corresponden a conjuntos propios y a una comparativa local concreta; no hay evaluacion independiente publicada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yipengsun/light-whisper-itn
- Repositorio Light Whisper: https://github.com/sypsyp97/light-whisper
- Notas y scripts de entrenamiento ITN: https://github.com/sypsyp97/light-whisper/blob/main/docs/itn-sft-model.md
- Modelo base Qwen3-0.6B: https://huggingface.co/Qwen/Qwen3-0.6B
