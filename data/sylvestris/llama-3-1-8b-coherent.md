# sylvestris/Llama-3.1-8B-Coherent

## Resumen

Llama-3.1-8B-Coherent es un ajuste fino completo del modelo base Meta-Llama-3.1-8B desarrollado por el usuario sylvestris (proyecto coherent-base-models). Su objetivo es corregir dos fallos conocidos de los modelos base de Llama 3.1 en generacion de texto largo: los bucles de repeticion literal (dialogos o parrafos repetidos) y la perdida de coherencia a largo plazo (intercambio de voces, objetos o estado epistémico entre personajes copresentes).

El modelo parte de los pesos completos de Llama-3.1-8B en bfloat16 y aplica un adaptador de atencion de rango 64 sobre las proyecciones q_proj, k_proj, v_proj y o_proj de las 32 capas, manteniendo el 100 % de los pesos MLP congelados. No es un modelo asistente: conserva el comportamiento de un modelo base de continuacion de texto, sin plantilla de chat ni RLHF. El autor reporta una mejora de la coherencia en cinco conjuntos de evaluacion del 55,41 % al 79,95 % respecto al base, y una reduccion de bucles de repeticion de n-gramas de 14 tokens del 95 % al 5 % en continuaciones de 1.000 tokens.

Es relevante ahora porque propone una via de ajuste (entrenamiento con funcion de verosimilitud inversa, *unlikelihood training*, y empuje contrastivo) que preserva la diversidad de estilo de un modelo preentrenado sin degradarla con SFT/RLHF, lo que resulta útil para generacion narrativa, escritura creativa y experimentos de planificacion escénica mediante un token latente especial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1 8B) con LoRA de rango 64 en atencion (q/k/v/o, 32 capas) fusionado en pesos completos |
| Parametros totales | 8.030.261.248 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; el autor recomienda `--max-model-len 8192` para vLLM |
| Tipos de cuantizacion | bfloat16 nativo; ~6 GB en cuantizacion de 4 bits segun el autor |
| Idiomas soportados | no disponible (no declarados en la model card ni en metadatos) |
| Licencia | llama3.1 |
| Formato de pesos | safetensors (repo de 16,1 GB); compatible con transformers y text-generation-inference |
| Modelo base | meta-llama/Llama-3.1-8B |
| Token especial adicional | `<|beat|>` (id 128217), token latente de transicion escénica |

## Arquitectura y entrenamiento

Sobre la arquitectura de Llama-3.1-8B (decoder-only con GQA, RoPE y vocabulario de 128.256 tokens) se ha entrenado un adaptador LoRA de atencion de rango 64 con `lora_alpha = 32` (54,5 M parametros) en las proyecciones q, k, v y o de las capas L0 a L31. El autor indica que el 100 % de los pesos MLP permanece congelado y que el adaptador se fusiona en bfloat16 para obtener un modelo de pesos completos con comportamiento de base sin cambios en la salida de la MLP.

El entrenamiento se realizo en una unica fase sobre ventanas de ficcion humana estrictamente posteriores a junio de 2024, con `loss_mask = 1` en el 100 % de la prosa humana y un ancla KL de 0,06 respecto al Llama-3.1-8B congelado. Se combinaron funciones de verosimilitud inversa (*unlikelihood*) y empuje contrastivo desacoplado (DetachPush) frente a cuatro familias de errores objetivo: rupturas de continuidad a 900 tokens en politica, intercambio de voz entre hablantes, distractores de nombre propio en KV temprana en escenarios de dos premisas, y ablaciones de planteamiento insertado. No se reporta numero total de tokens de entrenamiento. Como innovacion, se entrenó el token reservado 128217 (renombrado `<|beat|>` y marcado como especial) como token latente de transicion escénica, inicializado desde la secuencia de dos saltos de linea; el modelo lo emite de forma invisible al decodificar con `skip_special_tokens=True` y puede sesgarse con *logit bias* para forzar avance narrativo.

## Capacidades

- Continuacion de texto sin formato de chat: modelos base puros, sin `chat_template` ni comportamiento de asistente.
- Coherencia a largo plazo en escenas narrativas: seguimiento de personajes copresentes, objetos y estado epistémico hasta 900 tokens de continuacion segun las evaluaciones del autor.
- Reduccion de bucles de repeticion: el autor reporta 1 de 20 casos con bucles de n-gramas de 14 tokens en un banco de pruebas OOD, frente a 19 de 20 en el base.
- Generacion narrativa y escritura creativa multiautor (el ajuste evita el colapso de voz que provoca el SFT/RLHF).
- Token latente `<|beat|>` para planificacion y control de transiciones escénicas; inspeccionable con `skip_special_tokens=False`.
- Soporte de despliegue en transformers, vLLM, SGLang y llama.cpp sin codigo personalizado.
- Tool calling / function calling: no disponible (modelo base sin entrenamiento de instrucciones).
- Modo agente o razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision o audio: no disponible (modelo solo texto).

## Casos de uso

- Generacion narrativa larga y serializada: el modelo mantiene hasta 900 tokens de continuidad de estado entre personajes copresentes sin intercambiar voces ni propiedades, lo que permite encadenar capitulos en un formato de prefijo de prosa sin bucle de repeticion.
- Escritura creativa con multiples voces de autor: al no haber pasado por SFT/RLHF, conserva la diversidad de estilo del preentrenamiento y sirve para *forzar* el modelo con prefijos de estilo y continuar sin colapsar en un tono único.
- Control de ritmo de escena mediante el token `<|beat|>`: añadiendo el token al prefijo o aplicando un *logit bias* de +0,5 a +1,0 sobre el id 128217, se puede empujar la transicion de escena en contextos donde el modelo tiende a estancarse.
- Investigacion sobre *unlikelihood training* y empuje contrastivo: el repo contiene los adaptadores PEFT, registros experimentales y 616 votos ciegos pre-registrados con SHA-256, útiles como referencia reproducible para experimentos de coherencia.
- Banchmark interno de modelos base: al ser un *drop-in replacement* de pesos bfloat16, sirve para comparar el impacto de un ajuste de atencion sobre Un modelo base fijo en tareas de continuidad y distractor KV.
- Generacion de documento largo con estado: prefijos de expediente, registro naval o informe con entradas contradictorias (como el ejemplo de la model card) para probar el seguimiento de hechos planteados al inicio de la ventana.
- Modelo troncal para ajustes posteriores (*looming trunk*): el autor plantea usarlo como base para adaptaciones posteriores al mantener la MLP congelada, lo que reduce el olvido de capacidades del modelo original.

## Benchmarks y rendimiento

Datos reportados por el autor en la model card (evaluaciones propias, no benchmarks públicos estandar):

| Evaluacion | Llama-3.1-8B-Coherent | Llama-3.1-8B base | Ganancia |
|---|---|---|---|
| Conjunto de 5 pruebas de coherencia (calibrado sobre base) | 79,95 % | 55,41 % | +24,54 pp |
| Eval 2p-Swap (intercambio de rol/accion con 3 personajes) | 96,08 % (49/51) | 56,86 % | +39,22 pp |
| Eval 2p-KV (selectividad ante distractor en KV temprana) | 94,74 % (36/38) | 42,11 % | +52,63 pp |
| Eval 2v (separacion de voz sin etiquetar) | 73,64 % (calibrado) / 80,91 % (bruto) | no disponible | no disponible |
| Eval 2f-Long (rollout de 900 tokens) | 70,00 % | 63,64 % | +6,36 pp |
| Eval 2p-Plant (pago de planteamiento insertado) | 65,31 % | 40,82 % | +24,49 pp |
| Bucles de repeticion de 14 gramas en 1.000 tokens (OOD, 20 premisas) | 5,0 % (1/20) | 95,0 % (19/20) | -90 pp |
| Fugas de HTML/URL/pie en benchmark OOD | 0/20 | no disponible | — |

No se han publicado resultados de benchmarks publicos estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Las cifras del autor proceden de evaluaciones propias con votos ciegos de Opus 5.5 bajo pre-compromiso SHA-256; no son valores independientes.

## Requisitos de hardware

- VRAM para inferencia en bfloat16: 16,1 GB de pesos, lo que ocupa un unico GPU de 24 GB (p. ej. RTX 3090/4090 o A5000) con la ventana indicada por el autor de 8.192 tokens.
- VRAM en cuantizacion de 4 bits: aproximadamente 6 GB segun el autor, compatible con GPU de consumo de 8 GB como RTX 3060 o RTX 4060.
- GPU recomendadas: RTX 4090/A6000 para 16 bits en un solo equipo; A100/H100 no son necesarias pero permiten mayor lote y throughput.
- Opciones de despliegue: `transformers` (con `torch_dtype=bfloat16` y `device_map="auto"`), `vllm serve ... --dtype bfloat16 --max-model-len 8192`, SGLang, llama.cpp y text-generation-inference (el repo incluye la etiqueta TGI y `endpoints_compatible`).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.
- Requisito de formato: al ser un modelo base, hay que alimentarlo con prosa o documento bruto, no con plantilla de chat.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sylvestris/Llama-3.1-8B-Coherent (este) | 8,03 B | no disponible (uso recomendado 8.192) | 79,95 % en el conjunto de coherencia propio; 5 % de bucles OOD | llama3.1 | Hugging Face, 0 descargas y 0 likes en el momento de la consulta |
| Meta Llama-3.1-8B (base) | 8,03 B | hasta 128K (referencia de la familia) | 55,41 % en el mismo conjunto; 95 % de bucles OOD | llama3.1 | Oficial, ampliamente desplegado |
| sylvestris/Llama-3.1-70B-Coherent | 70 B | no disponible | 40-0 vs 70B base OOD, 44-4 vs 8B, 0 % Id y Ood de bucles | llama3.1 | Hugging Face, misma familia |
| sylvestris/Llama-3.1-70B-Coherent-Literary | 70 B | no disponible | 46-2 vs 8B, 0 % de bucles, 0/44 fugas HTML | llama3.1 | Hugging Face, misma familia |

La comparativa directa frente a Llama-3.1-8B base es la mas fiable porque proviene de evaluaciones en el mismo paquete; las comparaciones con las variantes de 70B las reporta el autor pero no se han replicado de forma independiente.

## Limitaciones y advertencias

- No es un asistente: no dispone de plantilla de chat ni entrenamiento de instrucciones; usarlo con prompts de chat produce continuaciones, no respuestas.
- Las cifras de mejora proceden de un banco de pruebas propio del autor y evaluaciones con votos ciegos de un modelo (Opus 5.5); no hay evaluacion independiente ni benchmarks publicos estandarizados.
- La longitud de contexto oficial de Llama 3.1 8B es de hasta 128K en la familia original, pero la model card no especifica la longitud efectiva de este ajuste; el autor solo recomienda `--max-model-len 8192` para vLLM.
- El modelo base y el ajuste se entrenaron sobre ficcion humana en inglés posterior a junio de 2024; el soporte multilingue no esta declarado y es probable que el rendimiento en castellano sea inferior.
- Riesgo de alucinacion y de coherencia factica: el ajuste prioriza coherencia narrativa, no veracidad; no debe usarse como fuente de hechos.
- El token `<|beat|>` ya existe en el tokenizer (id 128217) y se renombro a especial; herramientas que recorten el vocabulario a 128.000 o que impongan su propia lista de tokens especiales pueden romper la inferencia o filtrar el token en la salida.
- Licencia llama3.1: uso comercial permitido con las condiciones de la licencia de comunidad de Llama 3.1 (incluye obligaciones de atribucion y restricciones de uso aceptable); es necesario aceptar los terminos de Meta.
- Repositorio con 0 descargas y 0 likes y creado el 24 de diciembre de 2026: es un lanzamiento recien publicado, sin validacion de la comunidad.
- Los adaptadores PEFT, registros y resultados completos estan en el repo `sylvestris/coherent-base-models`; la reproducibilidad depende de ese repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sylvestris/Llama-3.1-8B-Coherent
- Repositorio de adaptadores PEFT y registros: https://huggingface.co/sylvestris/coherent-base-models
- Variante de 70B: https://huggingface.co/sylvestris/Llama-3.1-70B-Coherent
- Variante de 70B Literary: https://huggingface.co/sylvestris/Llama-3.1-70B-Coherent-Literary
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B
- Directorio de adaptadores de la version v8: https://huggingface.co/sylvestris/coherent-base-models/tree/main/models/llama31-8b-v8/Llama8B_v8_r64_full_ul
- Licencia Llama 3.1: no se enlaza en la model card; disponible en la ficha del modelo base de Meta.
