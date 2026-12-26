# saddestmartian/Qwen4-35B-A3B-MDD-DMTP

## Resumen

Qwen4-35B-A3B-MDD-DMTP es un conjunto de drafter models (modelos borrador) publicados por el usuario saddestmartian para el modelo objetivo Qwen4-35B-A3B-MDD, a su vez un fine-tune de Qwen4-35B-A3B-Abliterated-v3. No es un modelo de lenguaje completo, sino un componente auxiliar de decodificacion especulativa: un drafter de tipo MTP-T1 combinado con un bloque de 5 capas de difusion de bloques (DMTP) con tamano de bloque B=16, entrenado on-policy para proponer tokens que luego verifica el modelo objetivo mediante rejection sampling exacto (TVD=0 frente al modelo objetivo cargado en formato `.jane`).

Su relevancia es acotada pero tecnica: los pesos se distribuyen en formato `.jane` (formato propio del framework Phylotic del mismo autor), con dos variantes de computed hash SHA-256 verificado, y estan disenados para acelerar la inferencia del modelo base en contextos muy largos (desde 1K hasta 2,09M de tokens) aprovechando atencion guiada por QSA en la capa 4 y verificacion de arbol K4V4/DEFECT. El repositorio ocupa 1,9 GB y cada fichero pesa 0,887 GiB.

El modelo no declara idiomas, pipeline ni parametros propios: hereda la licencia Apache 2.0 del modelo base y su interes practico reside en las cifras de throughput reportadas por el autor (entre 851 y 1.464 t/s segun variante y longitud de contexto), que no han sido verificadas de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Drafter de decodificacion especulativa: MTP-T1 mas bloque de 5 capas de difusion de bloques (DMTP, B=16); atencion guiada por QSA en capa 4 (Phylotic v3) |
| Parametros totales | no disponible (el modelo base declarado es Qwen4-35B-A3B, pero no se detallan parametros del drafter) |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 2,09M tokens en verificacion de arbol DEFECT con la variante v1prefix; 512K recomendado por defecto con joint-longctx; 1M con K4V4 |
| Tipos de cuantizacion | no disponible (pesos `.jane`; K8V8 y K4V4 se citan como configuraciones de cache/verificacion, no como cuantizacion del modelo en el sentido habitual) |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | `.jane` (formato propio de Phylotic); tamano por variante 0,887 GiB |

## Arquitectura y entrenamiento

El componente es un drafter de decodificacion especulativa compuesto por una cabeza MTP-T1 (multi-token prediction, un paso) y un bloque de 5 capas de difusion de bloques (DMTP) con tamano de bloque 16, entrenado on-policy contra el modelo objetivo Qwen4-35B-A3B-MDD. La verificacion se realiza con rejection sampling de Leviathan, que el autor describe como matematicamente exacto (divergencia total variation cero respecto al modelo objetivo cargado), garantizando que la aceleracion no altera la distribucion de salida del modelo base.

En Phylotic v3, ambos drafters incorporan atencion de capa 4 guiada por QSA con coste O(1) documentado en 43,1-43,8 microsegundos desde 4K hasta 256K de contexto, un modulo Tree-WY GDN de 0 MiB y verificacion de arbol K4V4/DEFECT hasta 2,09M tokens sin repacking de pesos. Se ofrecen dos variantes con SHA-256 verificado: `joint-longctx` (recomendada por defecto para 1K-512K en K8V8) y `v1prefix` (orientada a rafagas maximas, 1M K4V4 y 2,09M DEFECT). No se detallan el numero de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF o DPO.

## Capacidades

- Generacion de borradores de tokens para decodificacion especulativa sobre Qwen4-35B-A3B-MDD, verificados de forma exacta contra el modelo objetivo.
- Soporte de decodificacion especulativa con rejection sampling de Leviathan (TVD=0).
- Verificacion de arbol K4V4 y DEFECT en contextos de hasta 2,09M tokens.
- Atencion de capa 4 guiada por QSA con coste O(1) entre 4K y 256K de contexto.
- Integracion con el framework Phylotic v3 en GPUs Blackwell (segun el tag `blackwell`).
- No es un modelo autonomo: no realiza generacion de texto, razonamiento, codigo, tool calling, agentes ni capacidades multilingues por si mismo; requiere el modelo objetivo.

## Casos de uso

- Aceleracion de inferencia de Qwen4-35B-A3B-MDD en produccion: cargando el drafter `joint-longctx` junto al modelo objetivo en Phylotic v3 se obtiene un throughput reportado de 1.058-1.213 t/s (4,74 ms por peticion) en el rango 1K-512K con K8V8, sin modificar la distribucion de salida gracias al rejection sampling exacto.
- Servicio de chat con contextos muy largos: el par drafter+modelo permite servir conversaciones de hasta 512K tokens con 851,0 t/s de media y 1.128,9 t/s maximas, lo que reduce el coste por token en escenarios de documentos extensos o historiales largos.
- Procesamiento de documentacion masiva en una sola pasada: la variante `v1prefix` habilita 1M tokens en K4V4 con 601-759 t/s y hasta 2,09M tokens en verificacion DEFECT con 651,5 t/s de media y 824,1 t/s maximas, adecuado para analisis de repositorios o corpus completos.
- Evaluacion comparativa de tecnicas de decodificacion especulativa: el usuario puede reproducir la verificacion de exactitud (TVD=0) y las metricas de tasa por contexto, comparando bloque B=16 con otras configuraciones de drafter.
- Integracion en benchmarks de concatenacion multi-consulta con cache KV (c=2 y c=8): el autor reporta 733,5 y 1.889 en el indicador respectivo con la variante joint-longctx, util para dimensionar despliegues con peticiones concurrentes.
- Investigacion en difusion de bloques para decodificacion especulativa: la combinacion MTP-T1 + DMTP de 5 capas y la verificacion de arbol K4V4/DEFECT sirven como caso de estudio reproducible en entornos Blackwell.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor si publica metricas de rendimiento de la decodificacion especulativa:

| Variante | Tamano | SHA-256 | Rol y metricas reportadas |
|---|---|---|---|
| `qwen4-35b-a3b-mdd-dmtp-b16-joint-longctx.jane` | 0,887 GiB | `4fb0114b409ea9f120c1cfbb6574a66c849238ebafd52f7b36b1e92c0186b53a` | Recomendada por defecto (1K-512K K8V8): 1.058-1.213 t/s (4,74 ms/r); 851,0 t/s de media y 1.128,9 max a 512K; c=2 733,5 / c=8 1.889 |
| `qwen4-35b-a3b-mdd-dmtp-b16-v1prefix.jane` | 0,887 GiB | `f71749f0400a441a1f79c023f2fefc60f3fb20370200429fddcd34afb405480e` | Rafaga maxima, 1M K4V4 y 2,09M DEFECT: 1.464 t/s de pico; 601-759 t/s a 1M K4V4; 651,5 t/s de media y 824,1 t/s max a 2,09M DEFECT |

## Requisitos de hardware

- VRAM estimada: no disponible; el drafter pesa 0,887 GiB por variante, pero el consumo total depende del modelo objetivo Qwen4-35B-A3B-MDD y de la cache KV (K8V8 o K4V4).
- GPU recomendadas: no disponible; el tag `blackwell` sugiere compatibilidad con GPUs Blackwell, sin listado de modelos concretos.
- Cabida en GPU consumer: no disponible.
- Opciones de despliegue: framework Phylotic v3 (repositorio del autor); no se mencionan vLLM, llama.cpp, Ollama ni TGI, y el formato `.jane` no es compatible con esos motores.
- Latencia y throughput estimados: 4,74 ms por peticion y 1.058-1.213 t/s en 1K-512K (joint-longctx, K8V8); 1.464 t/s de pico y 651,5-824,1 t/s entre 1M y 2,09M con v1prefix segun contexto y configuracion de verificacion.

## Comparativa con modelos similares

No disponible: la informacion proporcionada no incluye resultados frente a otros drafters de decodificacion especulativa (por ejemplo, EAGLE, Medusa o variantes MTP) ni especificaciones de modelos comparables.

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-MDD-DMTP (joint-longctx) | no disponible | 512K por defecto | 851,0 t/s media a 512K | Apache 2.0 | Hugging Face, formato `.jane` |
| Qwen4-35B-A3B-MDD-DMTP (v1prefix) | no disponible | 2,09M en DEFECT | 1.464 t/s pico | Apache 2.0 | Hugging Face, formato `.jane` |
| Alternativas EAGLE / Medusa / otros MTP | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No es un modelo autonomo: sin el modelo objetivo y el runtime Phylotic no puede generar texto ni ejecutar tareas.
- Formato de pesos propietario `.jane`: fuera de Phylotic no es cargable en motores estandar, lo que limita portabilidad y ciclo de vida.
- Todas las cifras de rendimiento (t/s, ms/r, 43,1-43,8 us de atencion, 0 MiB Tree-WY GDN) provienen exclusivamente del autor y no se han verificado de forma independiente.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta; no hay evidencia publica de uso en produccion.
- El modelo base declarado es un fine-tune de Qwen4-35B-A3B-Abliterated-v3, lo que introduce posibles sesgos y degradaciones no documentadas en esta ficha.
- No se declaran idiomas soportados, por lo que no puede asumirse cobertura multilingue especifica.
- Licencia Apache 2.0: permite uso comercial, pero el autor no documenta condiciones adicionales ni atribucion requerida mas alla de la licencia.
- Riesgo de alucinacion: no aplica al drafter en si (su salida se verifica contra el modelo objetivo), pero si al modelo base al que acompania.
- Las cifras de contexto extremo (2,09M) y las configuraciones K4V4/DEFECT dependen del runtime y de la GPU; no se documentan requisitos minimos ni degradaciones en caso de no cumplirse.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/saddestmartian/Qwen4-35B-A3B-MDD-DMTP
- Modelo base declarado: https://huggingface.co/saddestmartian/Qwen4-35B-A3B-MDD
- Framework Phylotic: https://github.com/saddestmartian/phylotic
