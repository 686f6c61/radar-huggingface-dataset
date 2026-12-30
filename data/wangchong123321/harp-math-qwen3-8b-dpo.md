# wangchong123321/HARP-Math-Qwen3-8B-DPO

## Resumen

HARP-Math-Qwen3-8B-DPO es un ajuste fino por DPO (Direct Preference Optimization) de Qwen3-8B-Base publicado por el usuario wangchong123321 dentro del proyecto HARP-Math. Su proposito no es resolver problemas matematicos, sino generar enunciados de problemas de matematicas de bachillerato chino a partir de cuatro restricciones explicitas: punto de conocimiento, dificultad, competencia matematica y categoria de tarea del benchmark MATH. Los pesos se distribuyen ya fusionados en bf16, listos para cargarse con `transformers` sin aplicar adaptadores LoRA.

El modelo tiene 8.190.735.360 parametros y un repositorio de 16,4 GB en safetensors. La cadena de entrenamiento parte de Qwen3-8B-Base, pasa por un SFT mixto de HARP-Math con 25.021 ejemplos y termina en este DPO entrenado sobre 1.500 pares de preferencia. El resultado es un modelo muy especializado y de nicho: util para construir bancos de ejercicios con control fino de condiciones y para investigar generacion condicionada, pero no para resolver problemas ni para uso general fuera del chino.

Su relevancia actual es metodologica: documenta un pipeline completo y reproducible (datos, criterios de preferencia de siete dimensiones, configuracion LoRA en 4 bits y evaluacion por pares) entrenado en dos RTX 4090 en unos 15 minutos, lo que lo convierte en una referencia practica para ajustes DPO de bajo coste sobre modelos de 8B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), pesos fusionados en bf16 |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen3-8B-Base) |
| Tipos de cuantizacion | no se publican pesos cuantizados; el entrenamiento DPO uso LoRA en 4 bits NF4 |
| Idiomas soportados | chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16 fusionado), compatible con transformers |

## Arquitectura y entrenamiento

La base es Qwen3-8B-Base, un transformer decoder-only denso de unos 8.190 millones de parametros. El autor no modifica la arquitectura: aplica LoRA con rango 16 y alpha 32 sobre capas cuantizadas en 4 bits NF4, con beta 0.1, perdida sigmoide y `pref_ftx=0`. El entrenamiento dura 1 epoch, 94 pasos, con tasa de aprendizaje 1e-6, ejecutado en 2 x RTX 4090 de 24 GB en aproximadamente 15 minutos. La perdida de entrenamiento final registrada es 0.6898.

Los datos de preferencia son 1.500 pares, uno por cada condicion del conjunto propio del backbone (los conjuntos de los tres backbones del proyecto son disjuntos). En cada par, la respuesta elegida es la version revisada que cumple los requisitos y la rechazada es una version defectuosa del candidato original. La seleccion de preferencias se apoyo en una evaluacion de siete dimensiones realizada por un modelo al que el autor llama GPT-6.1 Sol. Antes de este DPO, el backbone paso por un SFT mixto de HARP-Math con 25.021 ejemplos.

El formato de salida esperado es fijo: enunciado, desarrollo y respuesta, cerrando con el marcador literal `【命题结束】`. El prompt de conversacion es la plantilla de Qwen; el autor recomienda temperature 0.8 y `max_new_tokens` 4096.

## Capacidades

- Generacion condicionada de enunciados de matematicas de bachillerato chino a partir de cuatro restricciones (punto de conocimiento, dificultad, competencia matematica y categoria de tarea MATH).
- Produccion de contenido estructurado en tres bloques (enunciado, desarrollo y respuesta) con marca de cierre explicita.
- Generacion de texto conversacional en chino con la plantilla de chat de Qwen.
- Capacidad de seguir instrucciones de formato estrictas aprendidas mediante SFT y reforzadas con DPO.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo "thinking": no disponible en la informacion proporcionada (la model card no menciona etiquetas think).
- Vision y audio: no disponibles.
- Idiomas distintos del chino: no garantizados; el autor declara solo zh.

## Casos de uso

- Construccion de bancos de ejercicios para oposiciones y cursos de matematicas: generando enunciados por lotes a partir de una matriz de restricciones (tema, dificultad, competencia) se puede poblar un banco con cobertura controlada, algo que exige un modelo condicionado a esas variables y no un solucionador generico.
- Generacion de variantes de un mismo problema: dado un punto de conocimiento y un nivel, se pueden producir varios enunciados equivalentes en dificultad para tecnicas de evaluacion adaptativa o formularios versionados.
- Evaluacion de modelos de resolucion: estos enunciados sirven como entrada para modelos solucionadores; al estar etiquetados por categoria y dificultad, permiten construir subconjuntos de test estratificados.
- Investigacion sobre DPO: el repositorio documenta el par de datos, la configuracion y la perdida, lo que permite reproducir y comparar hiperparametros en un marco de bajo coste (94 pasos en 2 RTX 4090).
- Aumento de datos para SFT: los enunciados generados pueden filtrarse y reutilizarse como datos de entrenamiento posterior, con trazabilidad de la condicion que los origino.
- Validacion de alineacion de formato: el marcador de cierre y la estructura de tres bloques permiten hacer comprobaciones automaticas de adherencia al formato en pipelines de generacion masiva.
- Demostraciones de generacion condicionada en chino: util como ejemplo didactico de entrenamiento por preferencias en un dominio acotado con criterios auditables.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta la perdida de entrenamiento del DPO (0.6898) y remite a un fichero de auditoria con las puntuaciones de siete dimensiones de los candidatos rechazados en el repositorio de datos.

## Requisitos de hardware

- VRAM para inferencia en bf16: aproximadamente 16,4 GB de pesos, por lo que se necesitan en torno a 18-20 GB de VRAM con margen para la cache KV; el propio entrenamiento se hizo en 2 x RTX 4090 de 24 GB con LoRA en 4 bits.
- En cuantizacion de 8 bits el peso baja a unos 8-9 GB; en 4 bits, a unos 4-5 GB, aunque el autor no publica versiones cuantizadas y habria que generarlas con llama.cpp o herramientas equivalentes.
- GPU recomendadas: A100 40/80 GB, H100, L40S o cualquier GPU con 24 GB o mas para bf16; en 4 bits cabe en RTX 4090, RTX 3090 o incluso GPU de 8-12 GB.
- Despliegue: compatible con transformers, text-generation-inference y endpoints compatibles segun los tags del repositorio; para cuantizacion y servido local son aplicables llama.cpp, Ollama o vLLM una vez convertidos los pesos, aunque no hay informacion publicada sobre soporte verificado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HARP-Math-Qwen3-8B-DPO | 8,19 B | no disponible | Generacion condicionada de enunciados de matematicas (zh) | Apache 2.0 | Hugging Face, 201 descargas |
| Qwen/Qwen3-8B-Base | ~8,2 B | no disponible en esta ficha | Modelo base generalista multilingue | Apache 2.0 | Hugging Face (oficial) |
| Qwen/Qwen3-8B | ~8,2 B | no disponible en esta ficha | Instruct generalista con modo de razonamiento | Apache 2.0 | Hugging Face (oficial) |
| Solucionadores de matematicas tipo Qwen2.5-Math | familia 1,5-72 B | no disponible en esta ficha | Resolucion de problemas de matematicas | licencia propia del proyecto Qwen | Hugging Face |

La comparacion relevante es que el HARP-Math es una especializacion estrecha del backbone: hereda tamano y licencia de Qwen3-8B-Base, pero cambia la tarea (generar problemas, no resolverlos) y restringe el idioma al chino. No hay datos publicados que permitan comparar rendimiento numerico con los modelos de la tabla.

## Limitaciones y advertencias

- No es un modelo de resolucion: el autor advierte explicitamente de que esta disenado para generar problemas bajo condiciones y no debe usarse como solucionador matematico.
- Dominio acotado: solo matematicas de bachillerato chino y solo en chino; el rendimiento fuera de ese ambito no esta documentado.
- Las preferencias se seleccionaron con juicios de un modelo ("GPT-6.1 Sol") en siete dimensiones, por lo que el conjunto DPO contiene ruido de evaluacion reconocido por el autor.
- Riesgo de alucinacion en el contenido matematico: los enunciados generados deben verificarse antes de su uso evaluativo, ya que el modelo no garantiza correccion matematica del desarrollo ni de la respuesta.
- La salida depende de un formato literal concreto (tres bloques y marcador de cierre); las integraciones que no toleren ese formato necesitaran postprocesado.
- Tamano del DPO muy reducido (1.500 pares, 94 pasos) y sin datos de evaluacion comparativa: no hay evidencia publicada de mejora general fuera de las condiciones del proyecto.
- Uso comercial: la licencia Apache 2.0 lo permite, pero las limitaciones de dominio y la falta de validacion externa deben considerarse antes de llevarlo a produccion.
- Repositorio con 201 descargas y 0 likes en el momento de la consulta: no existe una comunidad consolidada que haya validado los pesos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wangchong123321/HARP-Math-Qwen3-8B-DPO
- Dataset de preferencias (1.500 pares y 5 candidatos evaluados): https://huggingface.co/datasets/wangchong123321/HARP-Math-DPO-1500
- Tabla de auditoria de candidatos rechazados: https://huggingface.co/datasets/wangchong123321/HARP-Math-DPO-1500/blob/main/review/audit/qwen_1500.csv
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B-Base
