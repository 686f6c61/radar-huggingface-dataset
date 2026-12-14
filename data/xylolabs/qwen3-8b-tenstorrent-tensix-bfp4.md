# Xylolabs/Qwen3-8B-Tenstorrent-Tensix-BFP4

## Resumen

Qwen3-8B-Tenstorrent-Tensix-BFP4 es una version cuantizada del modelo denso Qwen3-8B de Alibaba Qwen, adaptada por Xylolabs para ejecutarse sobre las NPU Tensix de Tenstorrent. El modelo original resuelve tareas de generacion de texto, razonamiento, codigo y matematicas, y esta cuantizacion permite desplegarlo en hardware de inferencia de bajo consumo (Blackhole) en lugar de GPU convencionales.

La cuantizacion emplea formatos de coma flotante en bloque (block floating point, BFP): bfloat4_b en las capas MLP y bfloat8_b en la atencion, dejando el resto en bf16. Los pesos se almacenan como tiles Tensix empaquetados y se cargan con la herramienta tensix-runner o se descomprimen a bf16 con tensix-bfp-gptq. El repositorio incluye ademas una variante BFP8 con menor perdida de precision.

Es relevante para quienes evaluan alternativas de hardware para inferencia de LLM: ofrece un checkpoint de 7,164 GB (BFP4) con una divergencia KL media de 0,0342 frente a BF16 sobre 16.240 posiciones de texto en ingles y coreano, y un rendimiento medido en una chip Blackhole de 4.727 tok/s en prefill y 30,9 tok/s en decodificacion. La licencia Apache 2.0 del modelo base se mantiene.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3), pesos cuantizados en bloque para Tensix |
| Parametros totales | 8B (modelo base Qwen3-8B; recuento sin verificar) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | BFP4 (MLP bfloat4_b, atencion bfloat8_b, resto bf16) y BFP8 (atencion y MLP bfloat8_b, resto bf16) |
| Idiomas soportados | No disponible (la model card del modelo base menciona mas de 100 idiomas, sin listado concreto) |
| Licencia | Apache 2.0 |
| Formato de pesos | Tiles Tensix empaquetados (tensix_pack.json, quant4.json); descompresion a bf16 para Transformers |

## Arquitectura y entrenamiento

El modelo base Qwen3-8B es un transformer denso de la familia Qwen3, entrenado por Alibaba Qwen con un enfoque que combina modo de razonamiento (thinking) y modo directo (non-thinking) en un mismo modelo, con alineamiento por preferencias humanas y capacidades de agente. La model card de esta version no aporta detalles sobre el numero de tokens de entrenamiento ni la composicion del dataset, por lo que esos datos no estan disponibles aqui.

La innovacion de esta ficha es la cuantizacion para Tensix: los pesos se representan en formato de coma flotante en bloque, donde un exponente compartido por bloque acompana a mantisas de 4 u 8 bits. En BFP4, las capas MLP usan bfloat4_b y la atencion bfloat8_b; en BFP8, ambas usan bfloat8_b. Los pesos se almacenan como bytes de tile TT-NN y requieren tensix-runner e4361257 o posterior. La verificacion en dispositivo reporta que 32 tokens greedy coinciden con transformers sobre los mismos pesos y que las capas 0, 18 y 35 alcanzan un PCC de al menos 0,99998.

## Capacidades

- Generacion de texto y dialogo multi-turno, heredadas del modelo base Qwen3-8B.
- Razonamiento logico y matematico, con conmutacion entre modo thinking y modo directo.
- Generacion de codigo e instrucciones tecnicas.
- Capacidades de agente e integracion con herramientas externas (segun la model card del modelo base).
- Soporte multilingue amplio (la model card del base cita mas de 100 idiomas).
- Ejecucion en NPU Tensix Blackhole con decodificacion trazada y sin MTP.
- Descompresion a bf16 para su uso en Transformers con el pipeline estandar.

## Casos de uso

- Inferencia de bajo consumo en borde: el modelo BFP4 consume 59,5 W en decodificacion sobre una chip Blackhole, lo que lo hace adecuado para despliegues donde la energia es un coste dominante.
- Servicio de chat en hardware Tenstorrent: con 30,9 tok/s en decodificacion y 108,3 ms hasta el primer token con prompt de 512 tokens, es viable para asistentes conversacionales de latencia moderada.
- Procesamiento por lotes en prefill: los 4.727 tok/s en prefill permiten clasificar, resumir o extraer informacion de documentos largos en cola sobre NPU.
- Evaluacion de cuantizacion: la variante BFP8, con KL media de 0,00100 frente a BF16, sirve para comparar el impacto de la precision en tareas sensibles antes de fijar el formato de produccion.
- Razonamiento y codigo asistido: al conservar las capacidades del Qwen3-8B, puede usarse para autocompletado, revision de parches y explicacion de errores en pipelines internos.
- Prototipado en entornos sin GPU: al descomprimir a bf16 con tensix-bfp-gptq, el mismo checkpoint sirve para validar comportamiento en Transformers antes de pasar a la NPU.
- Investigacion en formatos BFP: el par BFP4/BFP8 con metricas KL publicadas facilita estudios sobre degradacion por cuantizacion en modelos densos de 8B.

## Benchmarks y rendimiento

Rendimiento en una chip Blackhole de una placa p300c (batch 1, decodificacion simple sin MTP, relojes de fabrica, media de 3 ejecuciones con tensix-runner 580d273 sobre TT-NN 0.83.0):

| Metrica | BFP4 |
|---|---:|
| Prefill pp512 (tok/s) | 4.727 |
| Primer token con prompt de 512 tokens (ms) | 108,3 |
| Decodificacion tg128 (tok/s) | 30,9 |
| Decodificacion a profundidad 4096 (tok/s) | 28,7 |
| Potencia en decodificacion (W) | 59,5 |

Calidad de cuantizacion (KL media frente a BF16 sobre 16.240 posiciones de WikiText-2 y Wikipedia en coreano, texto plano y plantilla de chat):

| Carpeta | Formato | Tamano empaquetado (GB) | KL media a BF16 |
|---|---|---:|---:|
| BFP4 | MLP bfloat4_b, atencion bfloat8_b, resto bf16 | 7,164 | 0,0342 |
| BFP8 | Atencion y MLP bfloat8_b, resto bf16 | 9,881 | 0,00100 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Tensix de Tenstorrent, en concreto una chip Blackhole de placa p300c (TT-QuietBox 2); no esta pensado para GPU convencionales en su formato empaquetado.
- VRAM: no aplica; el modelo se ejecuta sobre memoria de la NPU. El tamano del repositorio es de 14,5 GB y las carpetas empaquetadas ocupan 7,164 GB (BFP4) y 9,881 GB (BFP8).
- GPU consumer: no es un formato para GPU; para usar en GPU habria que descomprimir a bf16 y disponer de memoria suficiente para un modelo de 8B en bf16 (no cuantificado).
- Despliegue: tensix-runner (version e4361257 o posterior) sobre TT-NN 0.83.0, con KMD 2.12.0 y firmware 19.15.0; para Transformers, descompresion previa con tensix_bfp.packed de tensix-bfp-gptq.
- Latencia y throughput: 108,3 ms hasta el primer token y 30,9 tok/s en decodificacion en las condiciones indicadas; el rendimiento cae ligeramente a 28,7 tok/s con profundidad de contexto 4096.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato/hardware | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs Qwen3-8B Tensix BFP4 (esta ficha) | 8B | no disponible | Tiles Tensix BFP4, NPU Blackhole | Apache 2.0 | KL 0,0342; 30,9 tok/s decode |
| Xylolabs Qwen3-8B Tensix BFP8 | 8B | no disponible | Tiles Tensix BFP8, NPU Blackhole | Apache 2.0 | KL 0,00100; 9,881 GB |
| Qwen/Qwen3-8B (base) | 8B | no disponible | safetensors bf16, GPU/CPU | Apache 2.0 | Referencia de calidad completa |
| Otras cuantizaciones de Qwen3-8B (GPTQ, AWQ, GGUF) | 8B | no disponible | GPU consumer / CPU | Apache 2.0 (segun autor) | No comparadas en la informacion disponible |

## Limitaciones y advertencias

- La cuantizacion BFP4 introduce una divergencia medible: KL media de 0,0342 frente a BF16, muy superior a la de BFP8 (0,00100); puede degradar tareas sensibles a la precision.
- El formato empaquetado solo se carga con tensix-runner sobre hardware Tensix; no es directamente utilizable en vLLM, llama.cpp, Ollama ni TGI.
- El recuento de parametros de 8B figura como no verificado en la informacion disponible.
- No se detallan sesgos conocidos, riesgos de alucinacion ni limitaciones de idioma especificas de esta version; deben asumirse los del modelo base Qwen3-8B.
- Los benchmarks de calidad de tarea (MMLU, HumanEval, GSM8K) no estan publicados en la informacion disponible, por lo que no puede compararse su rendimiento funcional con otras variantes.
- La licencia Apache 2.0 permite uso comercial, pero las modificaciones deben documentarse conforme a NOTICE.
- Requiere versiones concretas de software (tensix-runner e4361257 o posterior, TT-NN 0.83.0), lo que limita la portabilidad a entornos con ese stack.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-8B-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Model card del base (version referenciada): https://huggingface.co/Qwen/Qwen3-8B/blob/b968826d9c46dd6066d109eabc6255188de91218/README.md
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks completos: https://huggingface.co/Xylolabs/Qwen3-8B-Tenstorrent-Tensix-BFP4/blob/main/BENCHMARKS.md
- Paper de referencia (block floating point): https://arxiv.org/abs/2309.00071
- Paper de referencia (Qwen3): https://arxiv.org/abs/2505.09388
