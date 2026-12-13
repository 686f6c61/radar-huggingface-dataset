# Scorpion1355/gemma-3-4b-ukrainian-math-b

## Resumen

El modelo `Scorpion1355/gemma-3-4b-ukrainian-math-b` es un adaptador LoRA de tipo PEFT construido sobre `google/gemma-3-4b-it`, el modelo instructivo de 4 mil millones de parámetros de Google. Lo desarrolla el usuario Scorpion1355 en el contexto del curso UCU Artificial Intelligence 2026 (Homework 4) y está especializado en la resolución de problemas matemáticos de enunciado verbal en ucraniano. No se trata de un modelo completo, sino de un conjunto de pesos delta (adaptador) que debe cargarse junto con el modelo base original.

El problema que aborda es concreto: mejorar la capacidad de un modelo pequeño y multilingüe para resolver problemas aritméticos planteados en texto ucraniano, combinando generación de expresiones calculables con un ejecutor externo restringido. La relevancia es doble: por un lado, demuestra una técnica de ajuste eficiente (LoRA rank 16 sobre base cuantizada en 4 bits) sobre hardware modesto; por otro, evidencia que un modelo de 4B puede alcanzar un 97,06 % de acierto exacto en un split de validación fijo cuando se le acopla una herramienta de cálculo, aunque las cifras no son comparables con benchmarks públicos estándar.

El repositorio ocupa aproximadamente 0,1 GB y contiene únicamente el adaptador (`adapter_config.json` y `adapter_model.safetensors`), sin los pesos base ni los datos del curso. La licencia es la Gemma Terms of Use, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3) con adaptador LoRA (PEFT) |
| Parametros totales | No disponible (modelo base Gemma 3 4B IT; el adaptador LoRA es de rango 16) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | Base cuantizada a 4-bit NF4 con computo en BF16 durante el entrenamiento; el adaptador se distribuye en safetensors |
| Idiomas soportados | Ucraniano (uk); el modelo base soporta multiples idiomas |
| Licencia | Gemma Terms of Use |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `google/gemma-3-4b-it` en la revision `093f9f388b31de276ce2de164bdc2081324b9767`. La configuracion LoRA usa rango 16, alpha 32 y dropout 0,05, con acumulacion de 16 lotes de un solo ejemplo por actualizacion. El entrenamiento se realizo con el modelo base cuantizado a 4-bit NF4 y computo en BF16, lo que reduce los requisitos de memoria frente a un ajuste completo en precision nativa.

El proceso consto de dos fases. La primera, de ajuste supervisado inicial, uso 488 programas de calculadora generados por un profesor Qwen3-4B y verificados contra las respuestas del split de ajuste, 488 soluciones proporcionadas y 126 objetivos solo con respuesta; se ejecuto durante 69 actualizaciones de optimizador con tasa de aprendizaje 1e-4. La segunda fase (candidato B) continuo el entrenamiento sobre los problemas reales del split de ajuste durante 64 actualizaciones con tasa 2e-5. El split fijo contenia 1.102 problemas de ajuste, 118 de desarrollo y 306 de validacion; solo se usaron los de ajuste y no se anadieron problemas sinteticos. No se menciona RLHF ni DPO. La innovacion practica es el acoplamiento de un pipeline de calculadora mas razonamiento de reserva, con decodificacion voraz para generar la expresion.

## Capacidades

- Generacion de expresiones aritmeticas evaluables a partir de enunciados matematicos en ucraniano.
- Razonamiento de reserva cuando el paso por la calculadora falla, usando el mismo adaptador.
- Generacion de texto instructivo heredada del modelo base Gemma 3 4B IT.
- Capacidad multilingue limitada por el modelo base, con especializacion declarada en ucraniano.
- Integracion con un evaluador restringido externo (calculadora acotada) para ejecutar las expresiones generadas.
- No se documenta soporte explicito de tool calling nativo, agentes multi-paso ni vision en la informacion proporcionada.

## Casos de uso

- Evaluacion academica de tecnicas PEFT: sirve como referencia reproducible para comparar adaptadores LoRA sobre un mismo modelo base en tareas de matematicas verbales, usando el notebook `homework4.ipynb` con los modos `HW4_MODE=smoke` y `HW4_MODE=validation`.
- Tutoria de matematicas en ucraniano: el modelo traduce un enunciado a una expresion aritmetica que un ejecutor restringido resuelve, lo que permite ofrecer respuestas verificables en lugar de texto libre.
- Investigacion sobre pipelines con herramienta externa: permite estudiar como un modelo de 4B delega el calculo en una calculadora acotada y cuando recurre al razonamiento de reserva.
- Prototipado de asistentes educativos de bajo coste: al ser un adaptador pequeno (0,1 GB) sobre una base cuantizable, se puede desplegar en GPUs de consumo para experimentos de aula.
- Generacion de datos de entrenamiento: las expresiones generadas y verificadas contra respuestas pueden servir como semilla para ampliar datasets de problemas matematicos en ucraniano.
- Comparacion de adaptadores: el repositorio esta disenado para combinarse con un segundo adaptador (candidato A/B) en la comparacion final del notebook, util para estudiar mezcla de adaptadores.

## Benchmarks y rendimiento

| Metrica | Resultado | Condiciones |
|---|---|---|
| Acierto exacto en validacion local | 297/306 (97,06 %) | Pipeline calculadora + razonamiento de reserva, decodificacion voraz, split de validacion fijo reutilizado durante el desarrollo |

No se han publicado resultados de benchmarks publicos estandar (MMLU, GSM8K, HumanEval) en la informacion disponible. La cifra de 97,06 % corresponde a un split interno del curso, reutilizado durante el desarrollo, y no es directamente comparable con evaluaciones externas.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador en si ocupa unos 0,1 GB; el modelo base Gemma 3 4B IT en BF16 requiere aproximadamente 8-9 GB, y en cuantizacion 4-bit NF4 alrededor de 3-4 GB.
- GPU recomendadas: cualquier GPU CUDA con capacidad BF16; para el ajuste se uso una GPU con soporte BF16 y base cuantizada a 4-bit.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en BF16 y en tarjetas de 6-8 GB con cuantizacion 4-bit.
- Opciones de despliegue: transformers 4.57.1 y PEFT 0.18.0 segun el entorno probado; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Scorpion1355/gemma-3-4b-ukrainian-math-b | Base 4B + LoRA r16 | No disponible | Matematicas verbales en ucraniano | Gemma Terms of Use | Hugging Face (adaptador) |
| google/gemma-3-4b-it | 4B | No disponible | Instructivo general multilingue | Gemma Terms of Use | Hugging Face |
| Qwen3-4B (profesor usado) | 4B | No disponible | Generacion general y codigo | No disponible | Hugging Face |

No se dispone de datos de rendimiento comparables entre estos modelos en la informacion proporcionada; la comparacion se limita a parametros, licencia y disponibilidad.

## Limitaciones y advertencias

- El modelo puede elegir operaciones incorrectas o producir un formato numerico erroneo; las expresiones generadas deben tratarse como entrada no fiable y ejecutarse solo con el evaluador restringido del notebook.
- La metrica del 97,06 % se obtuvo sobre un split de validacion reutilizado durante el desarrollo, por lo que puede estar sobreajustada a ese conjunto.
- Es un adaptador, no un modelo autonomo: requiere descargar y cargar el modelo base en la revision indicada.
- La especializacion es unicamente en ucraniano y matematicas verbales; el rendimiento en otros idiomas o dominios depende del modelo base y no se ha evaluado.
- No se documentan sesgos especificos, pero hereda los del modelo base Gemma 3.
- Riesgo de alucinacion en el razonamiento de reserva cuando la calculadora falla.
- La licencia Gemma Terms of Use impone restricciones de uso comercial y la Politica de Usos Prohibidos de Gemma, que deben acompanar cualquier redistribucion.
- Entorno probado muy concreto (transformers 4.57.1, PEFT 0.18.0); otras versiones pueden requerir ajustes.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/Scorpion1355/gemma-3-4b-ukrainian-math-b
- Modelo base: https://huggingface.co/google/gemma-3-4b-it
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
- Politica de usos prohibidos de Gemma: https://gemma.ai/resources/prohibited_use_policy/
