# vitchynkina/mamaylm-ukr-math-lora

## Resumen

El repositorio `vitchynkina/mamaylm-ukr-math-lora` contiene un adaptador LoRA para el modelo `INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0`, un transformer de 4.000 millones de parametros basado en Gemma 3 y ajustado por el INSAIT Institute para el idioma ucraniano. El adaptador esta entrenado especificamente para resolver problemas de matematicas de quinto de primaria en ucraniano, razonando paso a paso y terminando la respuesta con el formato `Відповідь: <numero>`.

El trabajo se enmarca en el curso UCU AI 2026 (competicion de Kaggle evaluada por exact-match accuracy) y utiliza la tecnica STaR de rejection sampling: el propio modelo base genera cadenas de razonamiento que se filtran por la respuesta final. El adaptador mejora la precision del modelo base en la validacion interna (de 90,5 % a 93,1 % con prompt de chain-of-thought) y en el conjunto de test de Kaggle (de 0,94263 a 0,95106 en la metrica privada).

Es un artefacto de investigacion docente, no un modelo de produccion: el repositorio pesa 0,2 GB, no tiene descargas ni likes, y su licencia es la de Gemma, lo que condiciona su uso comercial. Resulta relevante como ejemplo reproducible de ajuste fino barato (21,9 minutos en una sola T4) sobre un modelo pequeno y multilingue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer decoder-only (Gemma 3, base MamayLM-Gemma-3-4B-IT-v1.0); r=16, alpha=32, dropout=0, en capas de atencion y MLP del modelo de lenguaje |
| Parametros totales | no disponible (adaptador LoRA; el modelo base tiene 4.000 millones) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Gemma 3 4B; no especificada en la informacion) |
| Tipos de cuantizacion | no disponible (entrenado en float16; el adaptador se distribuye en safetensors) |
| Idiomas soportados | ucraniano (uk) |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `MamayLM-Gemma-3-4B-IT-v1.0`, un Gemma 3 de 4.000 millones de parametros con torre de vision, ajustado por INSAIT para ucraniano. El LoRA congela la torre de vision y entrena las capas de atencion y MLP del modelo de lenguaje con rango 16, alpha 32 y dropout 0. El entrenamiento usa Unsloth en float16, learning rate 2e-4 con schedule lineal y 5 % de warmup, AdamW de 8 bits, weight decay 0,01 y mascara de perdida solo sobre la respuesta del asistente. Una epoca equivale a 233 pasos con batch efectivo de 16 (2 por paso y 8 de acumulacion), completada en 21,9 minutos en una NVIDIA T4.

Los datos de entrenamiento son cadenas de razonamiento autogeneradas por el propio modelo base (STaR con rejection sampling). Se parte de las 1.220 preguntas del `train.csv` de la competicion, excluyendo las 306 de validacion. El modelo base (float32) resuelve cada problema cuatro veces con temperatura 0,7 y un system prompt breve de razonamiento paso a paso; se conserva una solucion solo si la respuesta final coincide exactamente con la respuesta de referencia tras normalizar el numero. El resultado son 3.714 ejemplos procedentes de 1.138 problemas (hasta 4 por problema). No se usaron datos de test, modelos propietarios ni datasets externos. La perdida de entrenamiento pasa de 0,135 a 0,140, practicamente plana, porque los datos son muestras del propio modelo; una prueba de sobreajuste con 20 ejemplos (perdida de 0,175 a 0,009) confirma que el setup aprende.

## Capacidades

- Resolucion paso a paso de problemas aritmeticos verbales de quinto de primaria en ucraniano.
- Formato de salida controlado: ultima linea `Відповідь: <numero>`, con enteros sin unidades, decimales con punto solo si el enunciado los contiene y fracciones irreducibles `a/b` en caso contrario.
- Razonamiento de cadena de pensamiento corta, aprendido por imitacion de las muestras autogeneradas del modelo base.
- Mejora tanto con prompt de chain-of-thought (system prompt solo) como con prompt few-shot (3 ejemplos resueltos de la misma habilidad).
- Capacidades heredadas del modelo base (generacion de texto, instrucciones, vision) potencialmente presentes, aunque el adaptador no las entrena ni las evalua.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso con agentes.

## Casos de uso

- Evaluacion academica de ajuste fino: sirve como referencia reproducible de un pipeline STaR con LoRA sobre un modelo de 4B, util para cursos y talleres que quieran replicar el flujo con Unsloth en una sola GPU T4.
- Tutoria de matematicas escolares en ucraniano: el modelo puede resolver problemas verbales de primaria y mostrar el razonamiento, adecuado para un asistente educativo que exija respuestas verificables con formato fijo.
- Generacion de datasets sinteticos de matematicas: el mismo esquema de muestreo y filtrado por respuesta exacta puede reutilizarse para producir pares problema-solucion en ucraniano a partir de un banco de enunciados.
- Baseline en competiciones de Kaggle: el adaptador y sus resultados (0,96441 publico / 0,95106 privado) sirven como punto de partida para tareas de exact-match con enunciados en ucraniano.
- Prototipado de asistentes educativos de bajo coste: al necesitar solo una T4 para el ajuste y un modelo de 4B para la inferencia, es viable desplegarlo en hardware modesto para pruebas internas.
- Investigacion sobre parsimonia de datos: el experimento demuestra que 3.714 ejemplos filtrados por respuesta mejoran alrededor de un punto porcentual en un test de 3.561 problemas, un dato util para estudiar la relacion entre calidad y cantidad de datos sinteticos.
- Analisis de robustez linguistica: permite estudiar como se comporta un modelo multilingue pequeno en una tarea estrictamente en ucraniano con formato de salida rigido.

## Benchmarks y rendimiento

Validacion interna (306 problemas, decodificacion greedy, exact-match):

| Prompt | Base (HF float32) | Base (Unsloth float16) | Adaptador (Unsloth float16) |
|---|---|---|---|
| cot | 90,8 % | 90,5 % | 93,1 % |
| fewshot | 96,4 % | 96,4 % | 96,4 % |

Conjunto de test de Kaggle (3.561 problemas, prompt few-shot):

| Modelo | Public | Private |
|---|---|---|
| MamayLM base | 0,95318 | 0,94263 |
| Base + adaptador | 0,96441 | 0,95106 |

El autor advierte que, con 306 problemas, el intervalo de confianza al 95 % es de aproximadamente ±2-3 puntos, por lo que las diferencias pequenas en validacion no son significativas; en el test de Kaggle el adaptador aporta alrededor de un punto.

## Requisitos de hardware

- Entrenamiento: una NVIDIA T4 es suficiente (21,9 minutos, float16, Unsloth). Tambien cabe en RTX 3060/4060 con 12-16 GB de VRAM.
- Inferencia: el modelo base de 4B en float16 ocupa aproximadamente 8 GB de VRAM; en cuantizacion de 4 bits baja a unos 2,5-3 GB, aunque la informacion disponible no detalla cuantizaciones probadas para este adaptador.
- GPU recomendadas: T4, RTX 3090/4090, A100 o H100 para cargas concurrentes; consumer GPU de 8 GB o mas en cuantizacion.
- Opciones de despliegue: transformers con PEFT (`PeftModel`), vLLM o TGI fusionando el adaptador con el modelo base, llama.cpp/Ollama si se convierte a GGUF (no documentado en la informacion).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (MamayLM-Gemma-3-4B + LoRA) | 4B (base) | no disponible | Matematicas de primaria en ucraniano | gemma | Hugging Face, 0 descargas |
| MamayLM-Gemma-3-4B-IT-v1.0 (base) | 4B | no disponible | Instrucciones generales en ucraniano | gemma | Hugging Face |
| Gemma 3 4B IT (original) | 4B | no disponible | Instrucciones multilingues | gemma | Hugging Face |
| Modelos matematicos especializados de 7B o mas | 7B+ | no disponible | Razonamiento matematico general | variable | Hugging Face |

No se dispone de resultados de benchmarks comparables de terceros en la informacion proporcionada; la unica comparacion documentada es contra el propio modelo base.

## Limitaciones y advertencias

- Entrenado exclusivamente con problemas de quinto de primaria en ucraniano; no generaliza a otros niveles, idiomas o dominios matematicos.
- Los datos de entrenamiento son autogenerados por el modelo base y filtrados por respuesta exacta: los problemas que el base nunca resolvio no estan representados, lo que sesga el conjunto hacia casos faciles o medios.
- La perdida de entrenamiento permanece plana (0,135 a 0,140), coherente con el uso de datos propios, pero dificulta monitorizar el aprendizaje sin validacion externa.
- Riesgo de alucinacion en el razonamiento intermedio aunque la respuesta final sea correcta; el formato estricto de salida puede romperse fuera de la distribucion de entrenamiento.
- El prompt de sistema debe replicarse tal cual (Gemma no tiene rol de sistema, se inserta al inicio del primer turno de usuario); desviarse de el degrada el rendimiento.
- Licencia Gemma: el uso comercial esta sujeto a los terminos de Google, que imponen restricciones y obligaciones de atribucion; revisar antes de cualquier despliegue en produccion.
- Sin descargas ni likes y creado en diciembre de 2026: no hay evidencia de uso en produccion ni mantenimiento posterior.
- No se documentan evaluaciones de sesgo, seguridad ni robustez adversarial.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/vitchynkina/mamaylm-ukr-math-lora
- Modelo base: https://huggingface.co/INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0
- Gemma 3 (familia de modelos de Google): https://huggingface.co/google/gemma-3-4b-it
- Unsloth (libreria de entrenamiento): https://github.com/unslothai/unsloth
- PEFT (libreria de adaptadores): https://github.com/huggingface/peft
- Curso UCU AI 2026 y competicion de Kaggle: no disponible
