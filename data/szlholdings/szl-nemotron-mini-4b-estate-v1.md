# SZLHOLDINGS/SZL-Nemotron-Mini-4B-Estate-v1

## Resumen

SZL-Nemotron-Mini-4B-Estate-v1 (nombre de visualizacion "Illapa Mini-4B-Estate-v1") es un adaptador LoRA publicado por SZLHOLDINGS sobre el modelo base nvidia/Nemotron-Mini-4B-Instruct. No es un modelo completo: el repositorio contiene unicamente los pesos del adaptador (adapter_model.safetensors, 10.502.640 bytes) y la configuracion PEFT (adapter_config.json), sin tokenizer ni pesos del modelo base. La libreria declarada es peft y el pipeline es text-generation.

El adaptador se presenta como un ajuste fino orientado a un caso de uso interno denominado "estate", entrenado sobre una copia local del modelo base y no sobre el identificador de Hugging Face. La model card no realiza ninguna afirmacion de calidad y remite a un recibo de entrenamiento (model_receipt.json) para los datos medidos. El recibo registra 200 pasos, una perdida inicial de 14,409 y una perdida final de 13,763 (ratio 0,96), lo que indica que la perdida apenas se movio durante el entrenamiento.

Su relevancia es limitada y de nicho: se trata de un artefacto de trazabilidad interna de SZLHOLDINGS, no de un modelo destinado a uso general. Para desarrolladores e investigadores, su interes principal es documental (procedencia, recibos y auditoria) mas que funcional. El modelo base, Nemotron-Mini-4B-Instruct de NVIDIA, es el que aporta las capacidades reales (4.000 millones de parametros, contexto de 4.096 tokens y licencia NVIDIA Open Model License).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only (modelo base nvidia/Nemotron-Mini-4B-Instruct) |
| Parametros totales | No disponible para el adaptador; el modelo base tiene 4.000 millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base soporta 4.096 tokens) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | nvidia-open-model-license |
| Formato de pesos | safetensors (adaptador LoRA, 10.502.640 bytes) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de rango 16 (segun la nota "r16 resume") entrenado mediante PEFT sobre nvidia/Nemotron-Mini-4B-Instruct. El repositorio no incluye tokenizer ni pesos base, por lo que la inferencia requiere cargar el modelo base por separado y aplicar el adaptador encima. La configuracion del adaptador registra una ruta de entrenamiento local de la maquina del autor, no un identificador de Hugging Face, lo que dificulta la reproducibilidad exacta.

El recibo de entrenamiento (model_receipt.json, revision ba2b6530a512) documenta: estado "ok", 200 pasos, perdida inicial de 14,409173, perdida minima de 13,704802, perdida final de 13,762616, tiempo de ejecucion de 200,7 segundos y 1 GPU. El ratio perdida final / perdida inicial es de 0,96, es decir, la perdida practicamente no descendio durante el entrenamiento. La model card no identifica las revisiones exactas del modelo base ni del tokenizer empleadas, y no se documenta ningun proceso de RLHF, DPO ni datos de entrenamiento detallados.

## Capacidades

- Generacion de texto en ingles, heredada del modelo base Nemotron-Mini-4B-Instruct.
- Razonamiento y generacion de codigo basicos, en la medida en que los proporcione el modelo base.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada para este adaptador.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun el campo de idiomas del repositorio.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.
- El adaptador esta orientado a un caso de uso "estate" especifico y no se presenta como asistente de proposito general.

## Casos de uso

- Evaluacion de procedencia y auditoria de artefactos: el repositorio incluye recibos verificables (model_receipt.json, ledger wave-logs) que permiten a un equipo de investigacion rastrear el origen y las condiciones de entrenamiento de un adaptador, algo util en estudios de reproducibilidad.
- Pruebas de carga de adaptadores PEFT en pipelines propios: sirve como caso de prueba para validar el flujo cargar modelo base + aplicar adaptador LoRA en entornos controlados antes de adoptar adaptadores en produccion.
- Experimentos academicos sobre ajuste fino de bajo rango: el recibo con perdida apenas reducida (ratio 0,96) lo convierte en un ejemplo documentado de entrenamiento insuficiente o mal configurado, util para analizar fallos de convergencia.
- Base para reentrenamiento interno: un equipo que necesite un adaptador sobre Nemotron-Mini-4B-Instruct puede partir de esta configuracion PEFT (rango 16) y reentrenar con datos propios y una perdida que converja.
- Integracion en entornos de demostracion de SZL Holdings: dado su caracter de artefacto interno del "estate", encaja en demostraciones de trazabilidad y gobernanza de modelos mas que en tareas de usuario final.
- Comparativa de adaptadores sobre un mismo modelo base: permite contrastar el efecto de adaptadores LoRA de distinto origen sobre Nemotron-Mini-4B-Instruct en tareas de generacion de texto en ingles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no realiza afirmaciones de calidad y que las metricas medidas se limitan al recibo de entrenamiento (perdida inicial 14,409, perdida final 13,763, 200 pasos, 200,7 segundos en 1 GPU).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el adaptador; depende del modelo base Nemotron-Mini-4B-Instruct (4.000 millones de parametros). En cuantizacion de 16 bits el modelo base requiere aproximadamente 8-9 GB de VRAM, y en 8 bits unos 4-5 GB, aunque estos valores no se detallan en la informacion proporcionada.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Cabe en GPU de consumo: no disponible en la informacion proporcionada, aunque por tamano del modelo base (4B) seria viable en GPUs de consumo con cuantizacion, sin datos confirmados en la ficha.
- Opciones de despliegue: PEFT (libreria declarada) para cargar el adaptador sobre el modelo base; vLLM, llama.cpp, Ollama o TGI no se mencionan en la informacion disponible.
- Latencia y throughput estimados: no disponibles. El unico dato de tiempos es el entrenamiento (200,7 segundos para 200 pasos en 1 GPU).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| SZL-Nemotron-Mini-4B-Estate-v1 | Adaptador LoRA sobre base de 4B | No disponible | nvidia-open-model-license | Hugging Face (182 descargas) | Adaptador interno de SZL Holdings, sin benchmarks |
| nvidia/Nemotron-Mini-4B-Instruct | 4.000 millones | 4.096 tokens | nvidia-open-model-license | Hugging Face | Modelo base; aporta todas las capacidades reales |
| Adaptadores LoRA genericos sobre modelos de 4B | Variable | Depende del base | Variable | Hugging Face | No disponible comparativa concreta en la informacion proporcionada |

No se dispone de datos de rendimiento comparativos en la informacion proporcionada para establecer una comparativa cuantitativa con alternativas.

## Limitaciones y advertencias

- El repositorio contiene solo el adaptador LoRA; no incluye tokenizer ni pesos base, por lo que no es utilizable de forma autonoma.
- La configuracion del adaptador registra una ruta de entrenamiento local de la maquina del autor, lo que impide reproducir exactamente el entrenamiento.
- La perdida apenas descendio durante el entrenamiento (ratio 0,96), lo que sugiere un ajuste debil o insuficiente; no hay evidencia de mejora funcional respecto al modelo base.
- La model card declara explicitamente que no es un asistente de proposito general y que no realiza afirmaciones de calidad.
- Riesgo de alucinacion e instrucciones erroneas reconocido por el propio autor, proporcional al tamano del modelo base.
- Idiomas limitados al ingles.
- Licencia nvidia-open-model-license: existen restricciones de uso comercial que deben consultarse en el acuerdo de licencia de NVIDIA antes de cualquier despliegue.
- El campo "publication_eligible" figura como UNKNOWN en la model card.
- Antes de cualquier uso, el autor recomienda ejecutar el quickstart y las comprobaciones del estate en un entorno controlado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/SZLHOLDINGS/SZL-Nemotron-Mini-4B-Estate-v1
- Modelo base: https://huggingface.co/nvidia/Nemotron-Mini-4B-Instruct
- Licencia NVIDIA Open Model License: https://developer.download.nvidia.com/licenses/nvidia-open-model-license-agreement-june-2024.pdf
- Recibo de entrenamiento: https://huggingface.co/SZLHOLDINGS/SZL-Nemotron-Mini-4B-Estate-v1/blob/ba2b6530a51218287a2bd14f4e97dc6a2c699358/model_receipt.json
- Ledger de recibos (wave-logs): https://huggingface.co/datasets/SZLHOLDINGS/wave-logs
- Recibos del estate: https://huggingface.co/SZLHOLDINGS/salad-flagship54-v1/tree/main/receipts
