# sangramrout/Nemotron-3-Nano-4B-BuildOps

## Resumen

Nemotron 3 Nano 4B BuildOps es un ajuste fino del modelo NVIDIA Nemotron 3 Nano 4B (BF16) orientado a la planificacion de operaciones de climatizacion en edificios. Lo desarrolla el usuario sangramrout en el contexto de la competicion White Circle Halo (pista ft-nemotron) y su funcion es concreta: a partir de una ficha del edificio (tamano, construccion, manejadoras de aire, horario y banda de confort), la prevision meteorologica horaria del dia siguiente y una nota opcional del operador, genera en JSON un plan de calefaccion y refrigeracion consistente en diez ajustes sobre el controlador por defecto del edificio.

El modelo parte de la arquitectura Nemotron H (hibrida, con capas de atencion y capas Mamba) del modelo base de NVIDIA, con 3.973.556.832 parametros totales segun los pesos en safetensors. El ajuste se realizo mediante LoRA SFT seguido de SMPO (preferencias) y una mezcla final de pesos con el modelo base (0,9 del ajustado y 0,1 del base) para recuperar capacidades generales.

Su relevancia es acotada pero clara: demuestra que un ajuste fino pequeno sobre un modelo de 4B puede producir ahorros medibles (del orden del 24-30 % en coste simulado) en una tarea de control con restricciones de seguridad, manteniendo ademas un rendimiento razonable en pruebas generales como GSM8K e IFEval. La evaluacion se hizo exclusivamente en simulador, no en edificios reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Nemotron H (hibrida: atencion + Mamba), segun el modelo base |
| Parametros totales | 3.973.556.832 |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (repo en safetensors, presumiblemente BF16 como el base) |
| Idiomas soportados | en (ingles) |
| Licencia | nvidia-nemotron-open-model-license |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base NVIDIA Nemotron 3 Nano 4B, etiquetada como `nemotron_h`, que combina capas de atencion con capas Mamba (modelo de espacio de estados). El ajuste fino se aplico sobre las proyecciones de atencion y sobre las proyecciones de entrada y salida de Mamba, con un LoRA de rango 16 durante 2 epocas y semilla 0. Los datos de SFT fueron 2.893 planes generados por un profesor de simulador mas 2.423 filas de replay general para preservar capacidades. El adaptador se fusiono con la herramienta merge-peft-adapters de Halo.

Despues se aplico SMPO (una variante de optimizacion por preferencias) sobre 1.142 pares construidos a partir de un mismo dia de entrenamiento: un plan seguro y barato frente a uno que provocaba fallos. El adaptador SMPO se fusiono en los tensores con `lora_merge.py`. Por ultimo, los pesos se mezclaron como 0,9 x modelo ajustado + 0,1 x modelo base, lo que devolvio IFEval a 0,6 puntos del base. El dataset de entrenamiento esta publicado como `sangramrout/buildops-nemotron-train`.

## Capacidades

- Generacion de planes de climatizacion en JSON: diez ajustes sobre el controlador por defecto del edificio a partir de ficha, prevision meteorologica y nota del operador.
- Razonamiento general preservado: GSM8K 92,3 % con razonamiento activado y 81,0 % desactivado (base: 92,7 % / 71,7 %).
- Seguimiento de instrucciones: IFEval 87,8 % con razonamiento activado y 83,7 % desactivado (base: 88,4 % / 84,7 %).
- Modo de razonamiento activable y desactivable (etiquetas think del modelo base); la evaluacion de seguridad se hizo con razonamiento desactivado.
- Generacion de texto conversacional en ingles.
- Soporte de tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion.
- Capacidades multilingues: solo ingles declarado.
- Vision o audio: no disponible.

## Casos de uso

- Planificacion diaria de HVAC en simulacion: el modelo recibe la ficha del edificio y la prevision horaria y emite el plan del dia siguiente en JSON, listo para inyectar en el simulador Smart Buildings. Es su caso de uso principal y el unico evaluado.
- Investigacion en control de edificios: sirve como linea base reproducible para comparar estrategias de ajuste fino (SFT + preferencias + mezcla de pesos) en tareas de control con restricciones de confort y emisiones.
- Generacion de datos sinteticos de operacion: sus planes pueden usarse como ejemplos etiquetados para entrenar o evaluar otros controladores en simulador.
- Pruebas de robustez frente a climas no vistos: el modelo se evaluo en Minneapolis (clima no visto) con +24,0 % de ahorro, por lo que es util para estudiar generalizacion geografica en simulacion.
- Evaluacion de seguridad de politicas de control: al no producir dias inseguros en el conjunto de test (0 % frente a 1,0-1,6 % del base), sirve para analizar como el ajuste por preferencias reduce planes peligrosos.
- Docencia y divulgacion: ejemplo compacto (4B) de pipeline completo de ajuste fino con LoRA, SMPO y blending de pesos sobre un modelo hibrido, con codigo y writeup publicos.
- Prototipado de asistentes de operaciones: con cautela, como borrador de planes que un operador humano revisa antes de aplicar; no validado en edificio real.

## Benchmarks y rendimiento

| Conjunto | Dias (edificios) | Modelo base | Este modelo [IC 95 %] | Dias inseguros (base / este) |
|---|---|---|---|---|
| Test (media de 3 ejecuciones) | 193 (18) | -2,5 % | +26,6 % (semilla 0: +26,9 % [+20,5, +33,5]) | 1,0-1,6 % / 0 % |
| Fresh, preregistrado | 149 (20) | -1,2 % | +30,5 % [+24,2, +37,7] | 0,7 % / 0,7 % |
| Clima no visto (Minneapolis), preregistrado | 58 (9) | -2,2 % | +24,0 % [+15,5, +33,1] | 0 % / 0 % |

| Prueba general | Este modelo (razonamiento on / off) | Modelo base (on / off) |
|---|---|---|
| GSM8K | 92,3 % / 81,0 % | 92,7 % / 71,7 % |
| IFEval | 87,8 % / 83,7 % | 88,4 % / 84,7 % |

El ahorro se define como (coste del plan por defecto - coste del plan) / coste por defecto, donde el coste diario del simulador pondera 60 % confort, 20 % energia y 20 % carbono.

## Requisitos de hardware

- VRAM estimada para inferencia: con 3,97 mil millones de parametros, en BF16 requiere aproximadamente 8 GB de pesos mas overhead de activaciones y cache KV; en cuantizacion de 8 bits rondaria 4-5 GB y en 4 bits unos 2,5-3 GB (estimaciones, no publicadas por el autor).
- GPU recomendadas: el autor indica servir con vLLM y la linea de lanzamiento de `competition/buildops/eval_command.py` (`--print_launch`); no especifica modelos de GPU.
- GPU de consumo: por tamano, cabe en GPUs consumer con 8 GB o mas en BF16 y en GPUs de 4-6 GB con cuantizacion; no verificado por el autor.
- Opciones de despliegue: vLLM es la opcion documentada; llama.cpp, Ollama o TGI no estan mencionados en la informacion disponible.
- Latencia y throughput: no disponibles. La decodificacion recomendada es greedy (temperatura 0) con razonamiento desactivado, que es como se evaluo la seguridad.
- Nota: la decodificacion greedy no es siempre repetible bit a bit; tres ejecuciones de test dieron +26,9 %, +26,45 % y +26,45 %.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nemotron 3 Nano 4B BuildOps (este) | 3,97 B | no disponible | Planificacion HVAC en simulador | NVIDIA Nemotron Open Model License | Hugging Face |
| NVIDIA Nemotron 3 Nano 4B (base) | 3,97 B | no disponible | Proposito general | NVIDIA Nemotron Open Model License | Hugging Face |
| Alternativas de control de edificios ajustadas | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos publicados de otros modelos comparables en la misma tarea especifica de planificacion de climatizacion en el simulador Smart Buildings; la unica comparacion documentada es contra el modelo base, incluida en la tabla de benchmarks.

## Limitaciones y advertencias

- Solo probado en simulador; no se ha probado en un edificio real.
- Ignora las notas del operador: eliminarlas del prompt no cambia la salida.
- La decodificacion greedy no es siempre bit-repetible (variacion de hasta 0,45 puntos porcentuales entre ejecuciones).
- Entrenado y evaluado en un unico simulador (Smart Buildings); la transferencia a otros simuladores o a datos reales no esta demostrada.
- Solo ingles declarado como idioma.
- Licencia NVIDIA Nemotron Open Model License: conviene revisar sus terminos antes de cualquier uso comercial, ya que no es una licencia permisiva estandar.
- Riesgo de alucinacion en la estructura JSON o en valores fuera de rango si se usa fuera de las condiciones de entrenamiento; no se documentan salvaguardas adicionales.
- Sesgos conocidos: no documentados por el autor.
- En el conjunto Fresh el modelo no elimino los dias inseguros (0,7 % igual que el base), por lo que la seguridad no es perfecta en todos los regimenes.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; no hay validacion externa de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sangramrout/Nemotron-3-Nano-4B-BuildOps
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16
- Dataset de entrenamiento: https://huggingface.co/datasets/sangramrout/buildops-nemotron-train
- Writeup de la competicion: https://huggingface.co/spaces/sangramrout/buildops-nemotron-writeup
- Codigo: https://github.com/skr3178/halo/tree/work/competition/buildops
- Licencia: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-nemotron-open-model-license/
