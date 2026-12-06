# reaperdoesntknow/TopologicalQwen

## Resumen

TopologicalQwen es un modelo de lenguaje de 2.031.739.904 parametros (aproximadamente 2,03B, con un rendimiento efectivo declarado de 1,7B) desarrollado por reaperdoesntknow bajo el sello Convergent Intelligence LLC. Se trata de un fine-tuning por destilacion de conocimiento sobre Qwen3-1.7B, cuyo profesor es Qwen3-30B-A3B-Thinking-2507. El modelo emplea una metodologia propia denominada Topological Knowledge Distillation (TKD), que descompone la transferencia de conocimiento en tres canales: destilacion suave (componente AC), correcciones de salto en fronteras conceptuales y correcciones de deriva de tipo Cantor.

El problema que aborda es la perdida de estructura en la destilacion clasica, que solo modela la divergencia KL sobre regiones de variacion continua de la distribucion del profesor. TopologicalQwen anade terminos explicitos para discontinuidades y deriva gradual, con el objetivo de preservar informacion estructural en el estudiante de 1,7B. El modelo se entrena sobre un corpus pequeno y especializado de cadenas de pensamiento de fisica (unas 1.599 muestras) y adopta un formato de respuesta dialectico llamado DualMind.

Es relevante ahora por su enfoque metodologico poco habitual (destilacion guiada por topologia, ventanas adaptativas, curriculum por fases) y por su licencia Apache 2.0, que permite uso comercial. No obstante, su especializacion en fisica y su tamano reducido lo alejan de un modelo de proposito general. El contexto declarado es de 40.960 tokens y la arquitectura es un transformer causal denso con GQA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (transformer causal denso, GQA) |
| Parametros totales | 2.031.739.904 (~2,03B); rendimiento efectivo declarado de 1,7B |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 40.960 tokens |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos en safetensors; inferencia BF16/FP16) |
| Idiomas soportados | no disponible (la model card no declara lista de idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 4,1 GB; libreria transformers) |

Otros datos tecnicos declarados: hidden size 2048, 28 capas, 16 cabezas de atencion Q y 8 KV (GQA), intermediate 6144, vocabulario 151.936, entrenamiento en FP32 e inferencia en BF16/FP16.

## Arquitectura y entrenamiento

La arquitectura es un transformer causal denso de la familia Qwen3 (Qwen3ForCausalLM) con Grouped Query Attention, 28 capas y un vocabulario de 151.936 tokens. El estudiante parte de Disctil-Qwen3-1.7B, un Qwen3-1.7B refinado con el operador DISC y descrito como uncensored, y se destila desde el profesor Qwen3-30B-A3B-Thinking-2507. La cadena completa es Qwen3-1.7B base, luego DiStil-Qwen3-1.7B-uncensored (SFT sin censura), luego Disctil-Qwen3-1.7B (refinamiento DISC) y finalmente TopologicalQwen.

El entrenamiento usa un corpus de cadenas de pensamiento de fisica de aproximadamente 1.599 muestras: ecuaciones diferenciales (636), mecanica teorica (307), electromagnetismo (580) y relatividad general (76). Cada muestra se reestructura en formato DualMind con bloques explore (derivacion), examine (verificacion y autocritica) y response (respuesta limpia), de modo que el modelo aprende un bucle cognitivo de razonar, criticar y sintetizar. El pipeline TKD consta de cuatro fases: cache de logits del profesor con compresion top-64 en disco; pasada de topologia DISC con deteccion de saltos a umbral 3 sigma y amplificacion 1,25x; ventanas adaptativas de 512 tokens cortadas en posiciones de baja discrepancia (solape 32-128); y destilacion continua con curriculum de cuatro fases, perdida ponderada por prueba (2,25x a 1,1x), alpha de KD de 0 a 0,45 y KL a temperatura 2,0. Hiperparametros: batch efectivo 32 (2 x 16 de acumulacion), LR coseno de 5e-6 a 5e-7, warmup 30 pasos, weight decay 1e-3, gradient clip 1,0 y BF16 con autocast. La metodologia se documenta en la publicacion Structure Over Scale (DOI 10.57967/hf/8165).

## Capacidades

- Generacion de texto con razonamiento estructurado en tres bloques (explore, examine, response), con etiquetas propias del formato DualMind.
- Razonamiento matematico y fisico: derivaciones de ecuaciones diferenciales, mecanica teorica, electromagnetismo y relatividad general, entrenadas explicitamente sobre cadenas de pensamiento de estas areas.
- Autocritica y verificacion: el bloque examine actua como respuesta adversarial sobre la derivacion previa antes de sintetizar la respuesta final.
- Generacion de codigo: no se declara entrenamiento especifico ni evaluacion al respecto; capacidad no confirmada.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: el bucle explorar-examinar-responder es multi-paso a nivel interno, pero no se documenta integracion con frameworks de agentes.
- Capacidades multilingues: no disponible; la model card esta en ingles y no declara idiomas.
- Capacidades especiales: destilacion guiada por topologia, formato DualMind y herencia de un estudiante base sin censura; no se declaran vision ni audio.

## Casos de uso

- Tutorizacion de fisica y matematicas a nivel universitario: el modelo genera derivaciones paso a paso y despues las somete a autocritica en el bloque examine, lo que encaja en entornos donde el estudiante necesita ver el razonamiento y no solo el resultado.
- Generacion de soluciones verificadas en pipelines educativos: la estructura explore-examine-response permite filtrar automaticamente respuestas cuya fase de verificacion detecta errores, reduciendo el coste de revision manual.
- Prototipado de asistentes de resolucion de problemas en el borde (edge): con 2,03B parametros y pesos safetensors de 4,1 GB, puede desplegarse en GPUs de consumo y en entornos con recursos limitados, tal como sugiere la etiqueta edge.
- Investigacion en destilacion de conocimiento: sirve como referencia reproducible de la metodologia TKD y del pipeline de cuatro fases, util para comparar contra destilacion KL clasica.
- Generacion de contenido tecnico con formato de dialogo interno: el esquema de bloques puede aprovecharse para producir explicaciones con derivacion, critica y sintesis en documentacion cientifica o material didactico.
- Evaluacion de robustez de estudiantes destilados: al estar entrenado sobre un corpus pequeno y especializado, es un banco de pruebas para medir hasta donde llega la transferencia de un profesor de 30B a un estudiante de 1,7B en dominios concretos.
- Despliegue en entornos con requisitos de licencia permisiva: la licencia Apache 2.0 permite integrarlo en productos comerciales sin las restricciones de otros modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en BF16/FP16, los 2,03B parametros ocupan aproximadamente 4,1 GB de pesos; con cache KV para 40.960 tokens el consumo crece de forma significativa y depende del batch y de la implementacion.
- GPU recomendadas: para uso comodo en BF16, GPUs con 16 GB o mas (RTX 4090, A100, H100); para cuantizacion de 8 bits o inferior, GPUs de consumo con 8-12 GB.
- Cabe en GPU de consumo: si, por tamano de pesos (4,1 GB en BF16), en tarjetas como RTX 3060 12 GB, RTX 4060 Ti 16 GB o RTX 4090; el contexto completo de 40.960 tokens exige mas memoria por la cache KV.
- Opciones de despliegue: transformers (referencia de la model card), text-generation-inference (etiqueta text-generation-inference y endpoints_compatible); vLLM, llama.cpp y Ollama no se mencionan en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| TopologicalQwen | ~2,03B | 40.960 | Apache 2.0 | Destilado de Qwen3-30B-A3B con TKD y formato DualMind; especializado en fisica |
| Qwen3-1.7B | ~1,7B | no disponible en la informacion | Apache 2.0 (familia Qwen3) | Modelo base de la cadena; proposito general |
| Qwen3-30B-A3B-Thinking-2507 | 30B totales (MoE) | no disponible en la informacion | Apache 2.0 (familia Qwen3) | Profesor del proceso de destilacion; mucho mayor coste de inferencia |
| Disctil-Qwen3-1.7B | ~1,7B | no disponible en la informacion | Apache 2.0 | Estudiante intermedio de la cadena, refinado con DISC |

Los datos de rendimiento comparativo no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Especializacion estrecha: el entrenamiento se limita a unas 1.599 muestras de fisica; el rendimiento fuera de ese dominio no esta documentado y probablemente sea inferior al de modelos de proposito general del mismo tamano.
- Riesgo de alucinacion: como todo modelo generativo, puede producir derivaciones plausibles pero incorrectas; el bloque examine mitiga pero no elimina el problema.
- Herencia de un estudiante base sin censura: la cadena incluye DiStil-Qwen3-1.7B-uncensored, lo que puede implicar menor alineacion de seguridad; no se detalla el alcance.
- Idiomas no declarados: no hay lista oficial de idiomas soportados, por lo que el comportamiento multilingue es incierto.
- Formato de salida rigido: el modelo espera y produce los bloques explore, examine y response; usarlo fuera de ese esquema puede degradar la calidad.
- Sesgos conocidos: no documentados en la informacion proporcionada.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones de los modelos de la cadena y del profesor Qwen3.
- Datos de benchmarks ausentes: no hay evaluaciones publicadas que respalden las afirmaciones de calidad, lo que dificulta la comparacion objetiva en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/TopologicalQwen
- Modelo base: https://huggingface.co/reaperdoesntknow/Qwen3-1.7B-Distilled-30B-A3B-SFT
- Estudiante intermedio: https://huggingface.co/reaperdoesntknow/Disctil-Qwen3-1.7B
- Metodologia (Structure Over Scale): https://doi.org/10.57967/hf/8165
