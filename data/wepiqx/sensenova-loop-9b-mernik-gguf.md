# wepiqx/SenseNova-Loop-9B-MERNIK-GGUF

## Resumen

SenseNova-Loop-9B-MERNIK-GGUF es una cuantización en formato GGUF del modelo base SenseNova-Loop-9B, publicada por el usuario wepiqx. El modelo base, desarrollado por SenseNova, emplea una arquitectura propietaria denominada `sensenova_loop`, que combina un decodificador con bucles (looped decoder) y enrutamiento residual mHC, además de componentes de tipo SSM. El artefacto aquí descrito no es un GGUF estándar de llama.cpp: requiere un fork parcheado del runtime para cargarse, ya que las compilaciones oficiales rechazan la arquitectura con el error `unknown model architecture: 'sensenova_loop'`.

La relevancia de esta ficha reside en su enfoque de cuantización: el autor aplica un asignador propio llamado MERNIK, que reparte un presupuesto de 5300 MiB por grupo de tensores en lugar de aplicar una receta plana a todo el modelo. El resultado es un fichero de 5310 MiB a 4,83 bits por peso (BPW) que, según las mediciones del autor, queda más cerca de la referencia Q8_0 que un Q4_K_M estándar, con un KLD medio un 24,1% inferior y un tamaño 58 MiB menor.

El modelo es solo texto (sin torre de visión), soporta inglés y chino, tiene una ventana de contexto nativa de 262.144 tokens ampliable a 524.288 con YaRN factor 2.0, y se distribuye bajo licencia Apache 2.0. La build publicada incluye Multi-Token Prediction (MTP), con 538 tensores en total.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `sensenova_loop` (decodificador con bucles + enrutamiento residual mHC, componentes SSM) |
| Parametros totales | 9.200.240.000 (~9B) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 nativo; 524.288 con YaRN factor 2.0 |
| Tipos de cuantizacion | MERNIK 5300 MiB (4,83 BPW); Q4_K_M (5,02 BPW, control); SSMF32 (en preparacion) |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp; requiere fork parcheado) |

## Arquitectura y entrenamiento

El modelo base SenseNova-Loop-9B emplea la arquitectura `sensenova_loop`, que el autor describe como un decodificador con bucles (looped decoder) combinado con enrutamiento residual mHC y parametros de tipo SSM. Esta estructura no es compatible con llama.cpp estándar y exige un fork específico del runtime. La cuantización publicada, `5300-v5.3.1-MTP-wf.gguf`, contiene 538 tensores (523 del grafo base más 15 de MTP) y utiliza una cabeza `ling_moe` experimental de 5 capas Gnom v5.3.1 con asignador water-fill (α=2.4).

El asignador MERNIK distribuye el presupuesto de 5300 MiB por clase de tensor: 328 tensores en F32 (40,1 MiB) para normas, mHC y parametros SSM, y el resto repartidos entre cuantizaciones de menor precision. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base, ya que la model card del artefacto cuantizado no los detalla.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Razonamiento multi-turno con ventana de contexto muy amplia (262.144 tokens nativos, 524.288 con YaRN).
- Soporte de Multi-Token Prediction (MTP) en la build publicada, orientado a acelerar la decodificacion especulativa.
- Capacidades de agente y razonamiento multi-paso: no confirmadas explicitamente en la informacion disponible.
- Tool calling / function calling: no confirmado en la informacion disponible.
- Vision: no incluida (artefacto solo texto).
- Audio: no disponible.

## Casos de uso

- Analisis de documentos extensos: con 262.144 tokens de contexto nativo, el modelo puede procesar informes, expedientes o bases de codigo completas en una sola pasada sin truncar, lo que resulta adecuado para tareas de resumen y extraccion sobre corpus largos.
- Conversaciones multi-turno de atencion al cliente: la ventana amplia permite mantener historiales extensos y contexto de sesion sin perder coherence, en ingles o chino.
- Procesamiento de texto en chino e ingles: util para pipelines bilingues de traduccion, clasificacion o generacion donde se requiera un unico modelo para ambos idiomas.
- Despliegue en hardware de gama media: con 5310 MiB en disco y 4,83 BPW, el fichero es viable en GPUs de consumo con 8 GB o mas de VRAM, lo que facilita prototipado local.
- Evaluacion de tecnicas de cuantizacion: el artefacto sirve como referencia practica para comparar MERNIK frente a Q4_K_M estándar en terminos de KLD y PPL, gracias a las tablas de medicion publicadas.
- Generacion acelerada con MTP: en escenarios de inferencia interactiva donde la latencia importa, la build con MTP puede aprovechar la prediccion multi-token para reducir el numero de pasos de decodificacion.
- Investigacion sobre arquitecturas no estándar: util para estudiar el comportamiento de decodificadores con bucles y enrutamiento residual en entornos controlados con el fork de llama.cpp.

## Benchmarks y rendimiento

Los datos disponibles son metricas de fidelidad de cuantizacion (PPL y KLD) frente a una referencia Q8_0, medidas sobre `wiki.test.raw` (290 chunks) con contexto 1024.

| Build | PPL | KLD medio | KLD mediana | KLD max | RMS Δp | Same top-p |
|---|---:|---:|---:|---:|---:|---:|
| Preview Q4_K_M | 20,6058 | 0,167036 | 0,033350 | 29,973368 | 9,707% | 86,461% |
| Preview MERNIK 5300 | 18,7856 | 0,122821 | 0,022206 | 29,421997 | 8,370% | 88,627% |
| Release Q4_K_M | 16,6646 | 0,232049 | 0,053313 | 32,588943 | 10,775% | 83,498% |
| Release MERNIK 5300 (v5 Gnom) | 16,4063 | 0,175622 | 0,035807 | 32,092632 | 9,406% | 86,060% |
| Release MERNIK 5300 v5.3.1 (greedy) | 16,3291 | 0,173820 | 0,035771 | 29,802231 | 9,375% | 86,069% |
| Release MERNIK 5300 v5.3.1 waterfill (sin MTP) | 16,3452 | 0,164873 | 0,032986 | 29,852724 | 9,106% | 86,499% |
| Release MERNIK 5300 v5.3.1 waterfill (MTP, publicado) | 16,3688 | 0,176215 | 0,036321 | 30,295275 | 9,329% | 85,966% |

Comparativa directa frente al control Q4_K_M estándar:

| Metrica | Q4_K_M estandar | 5300-v5.3.1-MTP-wf.gguf | Cambio |
|---|---:|---:|---:|
| Tamano | 5368 MiB, 5,02 BPW | 5310 MiB, 4,83 BPW | −58 MiB |
| PPL | 16,6646 | 16,3688 | −0,296 (−1,8%) |
| KLD medio | 0,232049 | 0,176215 | −0,0558 (−24,1%) |
| KLD mediana | 0,053313 | 0,036321 | −0,0170 (−31,9%) |
| KLD max | 32,588943 | 30,295275 | −2,294 (−7,0%) |
| RMS Δp | 10,775% | 9,329% | −1,446 p.p. |
| Same top-p | 83,498% | 85,966% | +2,468 p.p. |

El autor senala que la build con MTP es aproximadamente un 6,9% peor en KLD medio que la variante sin MTP retirada, porque los tensores MTP se cuantizan dentro del mismo presupuesto de 5300 MiB y `llama-perplexity` los ignora al puntuar. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5310 MiB (5,2 GB) para el fichero publicado en su cuantizacion completa, mas overhead de contexto KV.
- GPU recomendadas: cualquier GPU con 8 GB o mas de VRAM para contexto moderado; para contexto completo de 262.144 tokens se requiere hardware de mayor capacidad (A100, H100) por el coste del KV cache.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas (por ejemplo RTX 3060 Ti, RTX 4060 Ti, RTX 3070 en adelante), siempre que se limite la longitud de contexto.
- Opciones de despliegue: requiere un fork parcheado de llama.cpp que soporte la arquitectura `sensenova_loop`; las builds estandar fallan con `unknown model architecture: 'sensenova_loop'`. El autor ofrece opcionalmente su propio fork.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---:|---|---|---|---|
| SenseNova-Loop-9B-MERNIK (este) | ~9B | 262.144 (524.288 con YaRN) | MERNIK 4,83 BPW / Q4_K_M 5,02 BPW | Apache 2.0 | Requiere fork de llama.cpp; MTP incluido |
| SenseNova-Loop-9B (base) | ~9B | 262.144 (524.288 con YaRN) | safetensors (full precision) | Apache 2.0 | Modelo original sin cuantizar; misma arquitectura |
| Q4_K_M estandar del mismo modelo | ~9B | 262.144 (524.288 con YaRN) | Q4_K_M 5,02 BPW | Apache 2.0 | Control de comparacion; mayor KLD medio (0,232 frente a 0,176) |

No se dispone de datos de rendimiento (benchmarks estandar) para comparar con modelos de otros desarrolladores de la misma categoria.

## Limitaciones y advertencias

- Compatibilidad: no funciona con llama.cpp estandar; es imprescindible usar el fork parcheado con soporte para `sensenova_loop`. Esto limita su integracion en pipelines existentes.
- Solo texto: la torre de vision no esta incluida, por lo que no puede procesar imagenes.
- Idiomas limitados: solo ingles y chino; el rendimiento en castellano u otros idiomas no esta documentado.
- MTP y fidelidad: la build publicada con MTP presenta un KLD medio un 6,9% peor que la variante sin MTP retirada, debido al reparto del presupuesto de cuantizacion.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; como todo modelo generativo, es susceptible de producir contenido inexacto.
- Sesgos: no documentados en la model card del artefacto.
- Licencia Apache 2.0: permite uso comercial, pero el requisito de un runtime parcheado puede condicionar el despliegue en produccion.
- Estabilidad en generaciones largas: el autor advierte que el fichero Q4_K_M de control puede ser menos estable en generaciones largas; se recomienda el fichero MERNIK para calidad.
- Ficheros retirados: las variantes sin MTP (`5300-v5.3.1.gguf` y `5300-v5.3.1-wf.gguf`) fueron retiradas y no deben usarse; sus mediciones se conservan solo como comparacion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/wepiqx/SenseNova-Loop-9B-MERNIK-GGUF
- Modelo base: https://huggingface.co/sensenova/SenseNova-Loop-9B
