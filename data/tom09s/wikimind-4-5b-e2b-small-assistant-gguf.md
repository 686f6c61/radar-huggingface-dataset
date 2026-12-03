# Tom09S/wikimind-4-5B-E2B-small-assistant-GGUF

## Resumen

wikimind-4-5B-E2B-small-assistant-GGUF es un modelo drafter (borrador) para decodificacion especulativa, publicado por Tom09S como companion del modelo objetivo wikimind-4-5B-E2B-small-GGUF. No es un modelo conversacional autonomo: es una red auxiliar pequena (77.207.300 parametros reales segun safetensors) que propone tokens candidatos que el modelo objetivo verifica, acelerando la generacion sin alterar la salida final. Deriva del drafter MTP de Google `google/gemma-4-E2B-it-assistant`, lo que lo vincula a la familia Gemma 4.

El repositorio contiene exclusivamente cuantizaciones GGUF de llama.cpp (de Q8_0 a TQ1_0, mas F16 y BF16), generadas a partir de un GGUF BF16. El autor ha validado cada fichero cargandolo y ejecutandolo en decodificacion especulativa contra WikiMind 4 Q4_K_M como modelo objetivo, publicando tasas de aceptacion indicativas. La relevancia practica es directa: permite acelerar la inferencia del modelo Wikimind 4 en llama.cpp con un coste de memoria minimo (entre 70 y 162 MB adicionales).

La licencia es Apache 2.0 y los idiomas declarados son frances e ingles. El modelo esta pensado para usuarios de llama.cpp que ya ejecutan el modelo objetivo Wikimind 4 y quieren reducir latencia por token mediante decodificacion especulativa con `--spec-type draft-mtp`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | drafter MTP (multi-token prediction) sobre base Gemma 4; arquitectura llama.cpp `gemma4-assistant` |
| Parametros totales | 77.207.300 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K, Q4_0, Q4_1, Q5_0, Q5_1, IQ4_NL, IQ4_XS, IQ3_M, IQ3_S, TQ2_0, TQ1_0, F16, BF16 |
| Idiomas soportados | fr, en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo es un drafter de decodificacion especulativa basado en multi-token prediction (MTP), derivado de `google/gemma-4-E2B-it-assistant` y adaptado como companion del modelo objetivo Wikimind 4. Su funcion es predecir varios tokens futuros de forma barata; el modelo objetivo valida esos candidatos y acepta o rechaza cada uno. La salida final es identica a la del modelo objetivo ejecutado en solitario, de modo que el drafter solo afecta a la velocidad, nunca al contenido generado.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO en el modelo base. Las cuantizaciones se generaron a partir del GGUF BF16 y el autor indica que no se aplico imatrix en ninguna de ellas. El autor reporta que las cuantizaciones de muy baja precision (TQ2_0, TQ1_0) obtienen una tasa de aceptacion de 0,0, y que varias cuantizaciones IQ de baja gama (IQ1_*, IQ2_*, IQ3_XS, IQ3_XXS, Q2_K_S) fallaron en el proceso de cuantizacion y no se publicaron.

## Capacidades

- Generacion de tokens candidatos para decodificacion especulativa en llama.cpp con `--spec-type draft-mtp`.
- Aceleracion de la inferencia del modelo objetivo Wikimind 4 Q4_K_M sin modificar la salida final.
- Soporte de los idiomas fr y en, heredados del modelo base.
- Integracion con `llama-server` mediante los parametros `-md`, `--spec-type draft-mtp` y `--spec-draft-n-max`.
- No es un modelo autonomo: no genera respuestas por si mismo, no soporta tool calling ni razonamiento multi-paso de forma independiente.
- Requiere una version reciente de llama.cpp con soporte de la arquitectura `gemma4-assistant`.

## Casos de uso

- Aceleracion de servidores de inferencia locales: ejecutar `llama-server` con el modelo objetivo Wikimind 4 Q4_K_M y este drafter en Q8_0 para reducir la latencia por token en despliegues de un solo usuario o pequenos equipos, con un coste de memoria adicional de unos 93 MB.
- Despliegue en hardware con VRAM ajustada: al ocupar entre 70 y 93 MB en cuantizaciones medias, el drafter cabe junto al modelo objetivo en GPUs consumer sin desplazar capas del modelo principal a CPU.
- Generacion de texto interactiva de baja latencia: en aplicaciones de chat o autocompletado donde el tiempo hasta el primer token y el tiempo por token son criticos, la decodificacion especulativa reduce la espera percibida.
- Procesamiento por lotes en ingles y frances: pipelines que generan grandes volumenes de texto con Wikimind 4 se benefician de un mayor throughput por unidad de tiempo, manteniendo la misma salida.
- Evaluacion y benchmarking de decodificacion especulativa: el repositorio publica tasas de aceptacion por cuantizacion, lo que permite reproducir y comparar configuraciones de drafter en llama.cpp.
- Entornos de investigacion con recursos limitados: permite experimentar con decodificacion especulativa MTP en una sola GPU consumer, ya que el drafter es de 77 millones de parametros y el objetivo es un modelo de 4-5B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta tasas de aceptacion indicativas del drafter contra WikiMind 4 Q4_K_M, obtenidas con un unico prompt:

| Fichero | Tamano (MB) | Aceptacion (indicativa) | imatrix |
|---|---|---|---|
| Q8_0 | 93,3 | 0,733 | no |
| Q6_K | 75,5 | 0,789 | no |
| Q5_K_M | 74,3 | 0,733 | no |
| Q5_K_S | 74,2 | 0,789 | no |
| Q4_K_M | 73,2 | 0,733 | no |
| Q4_K_S | 73,0 | 0,733 | no |
| Q3_K_L | 72,5 | 0,683 | no |
| Q3_K_M | 72,1 | 0,594 | no |
| Q3_K_S | 71,7 | 0,52 | no |
| Q2_K | 71,0 | 0,187 | no |
| Q4_0 | 73,0 | 0,789 | no |
| Q4_1 | 73,6 | 0,789 | no |
| Q5_0 | 74,2 | 0,789 | no |
| Q5_1 | 74,8 | 0,733 | no |
| IQ4_NL | 73,0 | 0,852 | no |
| IQ4_XS | 72,7 | 0,852 | no |
| IQ3_M | 71,9 | 0,487 | no |
| IQ3_S | 71,7 | 0,487 | no |
| TQ2_0 | 70,0 | 0,0 | no |
| TQ1_0 | 69,6 | 0,0 | no |
| F16 | 162,3 | 0,733 | no |
| BF16 | 162,3 | 0,733 | no |

## Requisitos de hardware

- VRAM adicional para el drafter: entre 70 MB (TQ1_0) y 162,3 MB (F16/BF16); la recomendacion del autor es Q8_0 (93,3 MB) o F16.
- La VRAM total depende del modelo objetivo Wikimind 4 (4-5B); el drafter se suma a esa huella.
- GPU recomendadas: cualquier GPU que ya ejecute el modelo objetivo en llama.cpp; el drafter no impone requisitos propios significativos. No se dispone de datos especificos para A100, H100 o RTX 4090.
- Cabe en GPU consumer: si, al ser un componente de menos de 100 MB en las cuantizaciones recomendadas.
- Opciones de despliegue: llama.cpp mediante `llama-server` con soporte de la arquitectura `gemma4-assistant`; no se mencionan vLLM, TGI ni Ollama.
- Comando de referencia del autor: `llama-server -m wikimind-4-5B-E2B-small-Q4_K_M.gguf -md wikimind-4-5B-E2B-small-assistant-Q8_0.gguf --spec-type draft-mtp --spec-draft-n-max 3 --jinja`.
- Latencia y throughput: no se han publicado cifras concretas; solo tasas de aceptacion indicativas.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de otros drafters MTP comparables ni resultados de rendimiento que permitan una comparacion cuantitativa.

## Limitaciones y advertencias

- No es un modelo autonomo: sin el modelo objetivo Wikimind 4 no produce respuestas utiles; su unica funcion es la decodificacion especulativa.
- Las tasas de aceptacion publicadas provienen de un unico prompt y el propio autor las califica de indicativas; no deben extrapolarse a otros dominios o idiomas.
- Las cuantizaciones de muy baja precision (TQ2_0, TQ1_0) tienen aceptacion 0,0 y no aportan aceleracion; las IQ de gama baja y Q2_K_S fallaron en cuantizacion.
- Requiere una version reciente de llama.cpp con soporte de `gemma4-assistant`; versiones antiguas no cargaran el modelo.
- Idiomas limitados a fr y en; no se declara soporte de castellano.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion ni limitaciones de contexto del modelo base.
- Licencia Apache 2.0: permite uso comercial, pero debe verificarse la licencia y condiciones del modelo objetivo Wikimind 4 y del base Gemma 4 para el despliegue completo.
- El repositorio tiene 1 like y 4750 descargas en la fecha de consulta; se trata de un artefacto reciente y poco validado por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tom09S/wikimind-4-5B-E2B-small-assistant-GGUF
- Modelo base (drafter): https://huggingface.co/Tom09S/wikimind-4-5B-E2B-small-assistant
- Modelo objetivo companion: https://huggingface.co/Tom09S/wikimind-4-5B-E2B-small-GGUF
- Peso original de Google: https://huggingface.co/google/gemma-4-E2B-it-assistant
