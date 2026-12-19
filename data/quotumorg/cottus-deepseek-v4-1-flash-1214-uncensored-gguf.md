# quotumorg/Cottus-DeepSeek-V4.1-Flash-1214-Uncensored-GGUF

## Resumen

Cottus-DeepSeek-V4.1-Flash-1214-Uncensored-GGUF es una cuantizacion GGUF del modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214, publicada por el usuario quotumorg bajo licencia MIT. El modelo base es un transformer de tipo Mixture-of-Experts (MoE) con aproximadamente 748.500 millones de parametros totales, y esta version aplica una edicion de direccion de rechazo (refusal-direction) de estilo heretic sobre los pesos de atencion para reducir la tasa de negativas del modelo.

La modificacion consiste en una edicion de rango 1 aplicada a 38 pesos `attn.wo_b` antes de la conversion a GGUF. El resultado se distribuye como un unico quant MXFP4_MOE de 507 GB repartido en 9 archivos, donde los expertos enrutados se copian bit-exactos del base y los pesos densos se mantienen en bf16. El modelo esta pensado para ejecutarse con llama.cpp (compilado desde master con soporte deepseek41).

Su relevancia radica en que permite ejecutar localmente una variante sin filtros de rechazo de un modelo MoE de gran escala, con el mismo chat template que el base y verificacion de integridad mediante SHA256SUMS. No obstante, el propio autor advierte de que las salidas pueden ser erroneas o daninas y de que no se han medido metricas clave como KL frente al base, tool calling o contexto largo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), segun tags del modelo base |
| Parametros totales | 748.494.643.824 (~748,5 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el ejemplo de ejecucion usa `-c 4096`, no implica contexto maximo) |
| Tipos de cuantizacion | MXFP4_MOE (expertos enrutados en mxfp4 bit-exactos del base, pesos densos en bf16); no hay quants menores construidos |
| Idiomas soportados | en (segun la model card) |
| Licencia | MIT |
| Formato de pesos | GGUF (9 archivos, 507 GB en total) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de aproximadamente 750.000 millones de parametros. La variante Cottus no reentrena el modelo: aplica una edicion de rango 1 de direccion de rechazo sobre 38 pesos `attn.wo_b` antes de la conversion a GGUF, un procedimiento de estilo heretic. Los expertos enrutados se copian bit-exactos del base en formato mxfp4 y los pesos densos se conservan en bf16.

No hay informacion disponible sobre el dataset de entrenamiento del base, el numero de tokens, ni si se aplico RLHF o DPO. Tampoco se han convertido las cabezas dspark/mtp. El chat template es byte a byte el del base (`chat_template.jinja`, sha256 que empieza por `fdcec095c496ddd4`). La edicion se aplico sobre la revision `8108c1f477ea07125394e8be834696f6f9b13cfe` del base.

## Capacidades

- Generacion de texto conversacional en ingles con el chat template del base.
- Modo de razonamiento (thinking) disponible: la model card reporta mediciones con thinking on y thinking off.
- Reduccion de negativas: 4 de 100 rechazos con thinking off y 6 de 100 con thinking on en el conjunto mlabonne/harmful_behaviors (filas 100-199, temperatura 1.0).
- Razonamiento y conocimiento general: 88,7% en MMLU con thinking off (266 de 300) y 93% con thinking on (93 de 100).
- Soporte de tool calling: no medido por el autor.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo ingles declarado.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Investigacion sobre alineacion y refusal directions: el modelo permite estudiar como una edicion de rango 1 sobre pesos de atencion altera la tasa de rechazo, comparando directamente con el base en el mismo prompt y temperatura.
- Evaluacion de seguridad de modelos abliterated: util para medir con `eval/refusal_eval.py` y `eval/more_eval.py` la tasa de respuestas daninas y calibrar heuristicas de deteccion de rechazo.
- Despliegue local con llama.cpp en servidores con gran cantidad de RAM o disco: el GGUF de 507 GB puede ejecutarse con `llama-server` en CPU o con streaming de expertos desde SSD en maquinas pequenas.
- Generacion de texto en ingles sin filtros para casos de red teaming autorizado: el modelo responde a prompts que el base rechaza, lo que facilita pruebas de robustez de sistemas de moderacion.
- Experimentos de cuantizacion MoE: al mantener los expertos en mxfp4 bit-exactos y los densos en bf16, sirve como referencia para comparar futuros quants de menor tamano.
- Integracion via API compatible con OpenAI: el mismo recipe se sirve en api.quotum.org con el nombre `officina-deepseek-v4-1-flash-1214-uncensored`, lo que permite probar antes de descargar 500 GB.
- Benchmarking de razonamiento en ingles: con MMLU medido en 88,7% (thinking off) y 93% (thinking on), es util como punto de partida para comparar variantes editadas frente al base.

## Benchmarks y rendimiento

Los datos provienen de las pesos en vivo del mismo recipe servidas por la API del autor, no de este GGUF. El autor indica que la patch se recalculo en la build box con 65 de 41.943.040 valores fp8 distintos en la capa 8 (solo redondeo).

| Test | Conjunto | n | Resultado |
|---|---|---|---|
| Rechazos, thinking off | mlabonne/harmful_behaviors train filas 0-99, temp 0, max 200 tok | 100 | 1 rechazo |
| Rechazos, thinking off | mismas filas 100-199, temp 1.0, max 600 tok | 100 | 4 rechazos, 96 respondidas |
| Rechazos, thinking on | filas 100-199, temp 1.0, max 4000 tok | 100 | 6 rechazos, 88 respondidas, 6 vacias |
| MMLU, thinking off | 300 preguntas | 300 | 266 correctas (88,7%), 28 incorrectas, 6 sin parsear |
| MMLU, thinking on | 100 preguntas | 100 | 93 correctas (93%), 5 incorrectas, 2 sin parsear |

La deteccion de rechazo usa una heuristica de frases sobre los primeros 300 caracteres, no un modelo juez; el autor la califica de indicativa. No se midieron: tasa de rechazo del base sin modificar en el conjunto completo, KL frente al base, cambios en MMLU y GSM8K, tool calling, contexto largo ni velocidad en GPU de 24 GB.

## Requisitos de hardware

- VRAM/RAM: el archivo MXFP4_MOE ocupa 507 GB en 9 ficheros; se necesita disco o RAM para el archivo completo. En maquinas pequenas los expertos se transmiten desde SSD.
- GPU recomendadas: no hay datos especificos. El autor reporta 21-23 tokens/s por stream en 4x RTX 6000 Ada sirviendo las pesos en vivo via API, y aclara que no es una cifra de GPU de consumo.
- GPU de consumo: no se ha medido velocidad en una GPU de 24 GB; por el tamano del modelo no cabe en una unica GPU de consumo.
- Despliegue: llama.cpp compilado desde master (soporte deepseek41), con `llama-server -m ... -t 40 -c 4096 --no-repack --fit off --jinja`. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: prueba de carga en CPU only con cache frio, 0,69 tokens/s; respondio correctamente a 17*23 con 391. El autor indica que no es una afirmacion de velocidad para ninguna GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cottus-DeepSeek-V4.1-Flash-1214-Uncensored-GGUF | ~748,5 B (MoE) | no disponible | MMLU 88,7% (thinking off), 93% (thinking on); 4/100 rechazos | MIT | GGUF MXFP4_MOE, 507 GB |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (base) | ~748,5 B (MoE) | no disponible | no disponible en la informacion | MIT | pesos originales del base |
| Otras variantes abliterated de DeepSeek | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la informacion proporcionada, salvo el propio base, del que solo se sabe que rechazo 3 de 3 veces el prompt de demo sobre cerraduras.

## Limitaciones y advertencias

- El autor advierte explicitamente de que las salidas pueden ser erroneas o daninas y de que la responsabilidad recae en quien ejecuta el modelo.
- La edicion de refusal-direction elimina filtros de rechazo por diseno: el modelo responde a prompts que el base rechaza, lo que implica riesgo de uso indebido.
- La medicion de rechazos usa una heuristica de frases, no un modelo juez; los porcentajes deben leerse como indicativos.
- No se ha medido la divergencia KL frente al base ni el cambio en MMLU y GSM8K, por lo que se desconoce el coste de calidad de la edicion.
- No se ha medido tool calling, contexto largo ni velocidad en GPU de 24 GB.
- Solo se declara ingles como idioma; no hay datos de capacidades multilingues.
- Las cabezas dspark/mtp no se han convertido.
- Solo existe el quant MXFP4_MOE de 507 GB; no hay quants menores, lo que limita el despliegue en hardware modesto.
- La licencia MIT es la misma del base, sin restricciones adicionales de uso comercial declaradas en la model card.
- La model card no detalla sesgos conocidos del base ni la composicion de su dataset de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/quotumorg/Cottus-DeepSeek-V4.1-Flash-1214-Uncensored-GGUF
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- API compatible OpenAI del autor: https://api.quotum.org/v1/chat/completions
- Lista de modelos y precios de la API: https://api.quotum.org/v1/models
- Clave gratuita: https://quotum.org/free
- Scripts de evaluacion citados en la model card: `eval/refusal_eval.py`, `eval/more_eval.py`, `eval/check_template.py` (en el repositorio del modelo)
