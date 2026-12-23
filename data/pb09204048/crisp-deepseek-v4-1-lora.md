# pb09204048/CRISP-DeepSeek-V4.1-LoRA

## Resumen

CRISP-DeepSeek-V4.1-LoRA es un adaptador LoRA (r=16, alfa=32, checkpoint en el paso 49) entrenado sobre el modelo base deepseek-ai/DeepSeek-V4.1-Flash-1017, un transformer MoE con atencion MLA+CSA (552B de backbone mas 197B de Engram, con 16B de parametros activos en decodificacion). Lo publica el usuario pb09204048 en Hugging Face bajo licencia Apache 2.0 y con un unico idioma declarado, el ingles.

El adaptador implementa CRISP (Compressed Reasoning via Iterative Self-Policy Distillation), un metodo de auto-destilacion on-policy con divergencia KL inversa que ensena al modelo a razonar de forma mas concisa sin etiquetas de respuesta correcta. El objetivo es reducir la longitud de las cadenas de razonamiento en tareas de matematicas y razonamiento cientifico manteniendo la precision, eliminando la necesidad de inyectar una instruccion de concision en tiempo de inferencia.

Su relevancia practica es inmediata: con un presupuesto de 64K tokens y sin prompt de concision en ejecucion, el adaptador reduce el numero de tokens generados entre un 31% y un 49% segun el benchmark frente al modelo base, con una perdida media de solo 0,28 puntos porcentuales en el promedio de cuatro conjuntos y una mejora de +0,63 pp en GPQA-Diamond. El repositorio ocupa 0,1 GB y contiene unicamente los pesos LoRA en safetensors, la configuracion PEFT y metadatos de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer MoE con atencion MLA+CSA; backbone 552B + Engram 197B |
| Parametros totales | No disponible para el adaptador; rango LoRA r=16, alfa=32 |
| Parametros activos | 16B en decodificacion (modelo base MoE) |
| Longitud de contexto | No disponible (evaluado con presupuesto de 64K tokens) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors), configuracion PEFT en adapter_config.json |

## Arquitectura y entrenamiento

El adaptador se aplica sobre deepseek-ai/DeepSeek-V4.1-Flash-1017, un modelo MoE de gran escala con atencion MLA+CSA y un componente Engram de 197B de parametros; en decodificacion se activan aproximadamente 16B de parametros. El LoRA tiene rango r=16 y alfa=32, con tasa de aprendizaje 5e-6 y checkpoint guardado en el paso 49.

El entrenamiento emplea CRISP (Compressed Reasoning via Iterative Self-Policy Distillation): destilacion on-policy con KL inversa, ejecutada en modo colocado mediante la infraestructura miles y SGLang, sin etiquetas de respuesta correcta. El dataset es DAPO-Math-17k, usando unicamente los enunciados de los problemas. El profesor se actualiza periodicamente tomando una instantanea del adaptador cada M=50 pasos, y la instruccion de profesor empleada es `r3_pct70_keep`, que pide resolver el problema con un 70% menos de tokens manteniendo todos los calculos necesarios. La evaluacion se realizo con temperatura 0,6, top_p=0,95, top_k=20 y un evaluador dual de matematicas basado en `Answer:` y `\boxed{}`.

## Capacidades

- Generacion de texto y razonamiento matematico de nivel de competicion (AIME 2024, AIME 2025, MATH-500).
- Razonamiento cientifico de posgrado (GPQA-Diamond) y conocimiento general (MMLU).
- Compresion de cadenas de razonamiento: reduce la longitud de la respuesta entre un 31% y un 49% sin prompt de concision en tiempo de ejecucion.
- Auto-destilacion on-policy sin etiquetas de respuesta correcta durante el entrenamiento.
- Capacidad de seguir instrucciones de concision del profesor `r3_pct70_keep` como referencia de comparacion.
- Soporte de tool calling, agentes y vision: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles declarado.

## Casos de uso

- Evaluacion de modelos matematicos en produccion: el adaptador reduce el coste de inferencia en tareas de matematicas al recortar la longitud de la cadena de razonamiento un 31-49% con perdida inferior a 0,3 pp en el promedio de cuatro benchmarks, lo que permite servir el modelo con menos tokens por consulta.
- Sistemas de tutoria matematica automatizada: el modelo mantiene precision de 99% en MATH-500 y 98,75% en AIME 2025 generando respuestas mas breves, lo que mejora la legibilidad para estudiantes que necesitan soluciones concisas.
- Razonamiento cientifico asistido en investigacion: GPQA-Diamond mejora +0,63 pp sobre el base con un 39,4% menos de tokens, adecuado para pipelines donde el coste por consulta y la latencia son criticos.
- Agentes de resolucion de problemas con presupuesto de tokens limitado: al no requerir prompt de concision en ejecucion, el adaptador se integra en flujos multi-paso sin anadir instrucciones extra al contexto.
- Distilacion de razonamiento en modelos de dominio: la receta CRISP (self-policy distillation con KL inversa y refresh periodico del profesor) es replicable para otros dominios con datos de enunciados sin etiquetas.
- Servicio de inferencia con SGLang: el adaptador se sirve con `--lora-backend triton --max-lora-rank 16` y `--no-enable-decoder-swa-bounded-replay`, pensado para despliegues que ya usan el modelo base DeepSeek-V4.1-Flash-1017.
- Investigacion sobre compresion de razonamiento: sirve como referencia empirica de que la concision puede aprenderse via LoRA sin sacrificar precision en benchmarks de matematicas y ciencia.

## Benchmarks y rendimiento

| Benchmark | Base (Acc / Len) | Prompt conciso (`r3_pct70_keep`) | CRISP LoRA s49 | Delta Acc vs base | Reduccion vs base |
|---|---:|---:|---:|---:|---:|
| MATH-500 (k=2) | 99,10% / 988 | 98,60% / 527 (46,7% red.) | 99,00% / 580 | -0,10 pp | 41,3% |
| AIME 2024 (k=8) | 100,00% / 5.902 | 96,67% / 3.621 (38,7% red.) | 99,17% / 4.059 | -0,83 pp | 31,2% |
| AIME 2025 (k=8) | 99,58% / 7.072 | 97,92% / 4.556 (35,6% red.) | 98,75% / 4.678 | -0,83 pp | 33,9% |
| GPQA-Diamond (k=4) | 90,91% / 7.046 | 90,40% / 4.161 (41,0% red.) | 91,54% / 4.269 | +0,63 pp | 39,4% |
| MMLU 1K (k=1) | 92,20% / 863 | 92,00% / 367 (57,5% red.) | 91,80% / 442 | -0,40 pp | 48,8% |
| Promedio 4 sets | - | -1,50 pp / 40,5% red. | -0,28 pp / 36,5% red. | -0,28 pp | 36,5% |

Los resultados se obtuvieron con presupuesto de 64K tokens y sin prompt de concision en tiempo de ejecucion. El adaptador supera al profesor de inferencia `r3_pct70_keep` en los cuatro benchmarks principales (+1,22 pp de media, +2,50 pp en AIME 2024).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; depende del modelo base DeepSeek-V4.1-Flash-1017 (backbone 552B + Engram 197B, 16B activos en decodificacion), por lo que no cabe en GPU de consumo.
- GPU recomendadas: no disponibles de forma explicita; el modelo base MoE de 552B requiere nodos multi-GPU (clase A100/H100) para servir el backbone completo.
- Compatibilidad con GPU de consumo: no, por el tamano del modelo base.
- Opciones de despliegue: SGLang con `--lora-backend triton --max-lora-rank 16` y `--no-enable-decoder-swa-bounded-replay`; el entrenamiento se realizo con miles + SGLang. Otras opciones (vLLM, llama.cpp, Ollama, TGI) no estan documentadas para este adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CRISP-DeepSeek-V4.1-LoRA (adaptador) | LoRA r=16 sobre base 552B+197B (16B activos) | No disponible (evaluado a 64K) | 99,00% MATH-500, 99,17% AIME 2024, 91,54% GPQA-Diamond | Apache 2.0 | Hugging Face, 0 descargas |
| DeepSeek-V4.1-Flash-1017 (base) | 552B backbone + 197B Engram (16B activos) | No disponible | 99,10% MATH-500, 100,00% AIME 2024, 90,91% GPQA-Diamond | No disponible | Hugging Face (modelo base) |
| Prompt conciso `r3_pct70_keep` (inferencia) | Mismo modelo base | No disponible | 98,60% MATH-500, 96,67% AIME 2024, 90,40% GPQA-Diamond | No aplica (es un prompt) | No aplica |

No se dispone de otros adaptadores comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no cuantificado; el adaptador mantiene el comportamiento del modelo base, con una ligera perdida de precision en AIME 2024 (-0,83 pp) y AIME 2025 (-0,83 pp) respecto al base.
- Limitaciones de contexto o idioma: solo se declara ingles; la evaluacion se realizo con presupuesto de 64K tokens.
- Restricciones de licencia: Apache 2.0, permisiva para uso comercial; conviene verificar la licencia del modelo base DeepSeek-V4.1-Flash-1017 antes de desplegar en produccion.
- Caveats para produccion: en SGLang es obligatorio pasar `--no-enable-decoder-swa-bounded-replay` junto con `--lora-backend triton --max-lora-rank 16`; el adaptador no requiere prompt de concision en ejecucion, pero si se anade uno los resultados pueden variar respecto a los publicados.
- El adaptador se entreno solo con enunciados de DAPO-Math-17k, por lo que su especializacion es matematica y de razonamiento cientifico; el rendimiento en otras tareas no esta documentado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/pb09204048/CRISP-DeepSeek-V4.1-LoRA
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Paper CRISP: https://arxiv.org/abs/2603.05433
