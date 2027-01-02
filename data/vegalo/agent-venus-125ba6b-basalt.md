# vegaLo/Agent-Venus-125BA6B-basalt

## Resumen

Agent-Venus-125BA6B-basalt es un repositorio de empaquetado ("packs") del modelo Agent-Venus-125B-A6B en formato `.basalt`, destinado al motor de inferencia Basalt (version 27) sobre GPU NVIDIA Blackwell (sm_120). El modelo base es un transformer de arquitectura MoE con 125 000 millones de parametros totales y aproximadamente 6 000 millones activos por token, y los packs se han construido a partir de las cuantizaciones GGUF de bartowski (bartowski/Agent-Venus-125BA6B-GGUF).

El valor del repositorio no es el modelo en si, sino la disponibilidad de cuatro packs listos para servir con distintos niveles de cuantizacion (de 77,8 GiB a 97,7 GiB) y mediciones empiricas de calidad y velocidad sobre un portatil con RTX 5090m de 24 GiB. Segun el autor, los cuatro packs evaluados aciertan 9 de 9 pruebas en una suite objetiva propia y alcanzan entre 143 y 175,5 tok/s con decodificacion especulativa activada.

Es relevante ahora porque documenta un flujo de despliegue de un MoE de 125B sobre hardware consumer (una unica GPU de 24 GiB con expertos aparkados en RAM del sistema), algo poco habitual, aunque los datos son preliminares, de un unico equipo y sin validacion externa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), con hiper-conexiones (hc) y embeddings por capa (PLE) |
| Parametros totales | 125B |
| Parametros activos | ~6B (A6B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | iq2_xs, iq3_xxs, iq3_xxs/iq4_nl (mixta), iq4_xs; capas densas hc en BF16; PLE en IQ4_NL; token_embd/output en q8_0; shexp en q8_0/q5 |
| Idiomas soportados | no disponible (la suite de evaluacion incluye 2 prompts en chino) |
| Licencia | no disponible en el repo; la model card remite a la licencia de los pesos segun el GGUF de bartowski (Agent-Venus-125BA6B) |
| Formato de pesos | `.basalt` (formato propietario del motor Basalt), derivado de GGUF |

## Arquitectura y entrenamiento

El modelo base sigue una arquitectura de mezcla de expertos con 125B de parametros totales y unos 6B activos, e incorpora dos elementos estructurales destacados en la model card: matrices densas de hiper-conexion (hc) y embeddings de token por capa (PLE). Los packs conservan las hc en BF16 con correlacion 1,0000 frente al GGUF TRUE-BF16 de bartowski, mientras que el PLE se cuantiza a IQ4_NL.

Los payloads de expertos se recuantizaron a partir del GGUF IQ3_S de bartowski mediante un cuantizador fijo IQ2_XS/IQ3_XXS, con una correlacion de 0,962 frente a la descompresion del motor y una idempotencia de 0,999. En el pack IQ2S-u17 los "ups" de expertos mixtos se reobtuvieron del build IQ2_XS de bartowski, y en el pack IQ4XSG los 16 tensores de gate se sustituyeron por versiones IQ4_XS para igualar gate y up en todas las capas. No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens, la composicion de datos ni el uso de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento, evaluado con una suite propia que incluye dos problemas de matematicas y una trampa logica.
- Generacion y ejecucion de codigo: la suite incluye un prompt de palindromo en codigo ejecutado.
- Tool calling en formato JSON: la suite contiene un prompt de llamada a herramienta en JSON.
- Multilingue: la suite incluye dos prompts en chino.
- Seguimiento de instrucciones de formato estricto: prueba de lista estricta y de restriccion de conteo.
- Decodificacion especulativa (drafter) integrada en el motor, con una tasa de aceptacion de borradores del 57,8 % en todas las variantes medidas.
- Aparkado de expertos en RAM del sistema y carga de packs desde NVMe bajo demanda (expert hit entre 91,6 % y 93,0 %).
- No consta soporte verificado de vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Despliegue local de un MoE de 125B en un portatil con RTX 5090m de 24 GiB: el pack IQ2M (82,5 GiB) es el configurado como produccion por el autor en ese equipo, con expertos aparkados en 61,7 GiB de RAM y packs en NVMe, logrando 143,0-144,9 tok/s.
- Servicio de asistente conversacional con tool calling: la suite valida llamadas a herramienta en JSON estricto, lo que permite integrar el modelo como backend de funcion calling en un servidor `basalt.exe --config venus-125b-8000.json` con estado en `/status`.
- Evaluacion de cuantizaciones para investigacion: los cuatro packs (IQ2S-u17, IQ2M, IQ3XXS, IQ4XSG) permiten medir el intercambio calidad/tamano/velocidad con la misma suite de 9 prompts; los tres primeros logran 9/9 y el IQ4XSG reduce la velocidad a 75,7 tok/s.
- Generacion de codigo en entornos con GPU unica: el prompt de palindromo ejecutado y las pruebas de matematicas sugieren uso en tareas de programacion y aritmetica de un solo paso, sin evidencia de rendimiento en contextos largos.
- Integracion en pipelines de razonamiento multi-paso con herramientas: el soporte de JSON y de instrucciones de formato estricto encaja en agentes que encadenan llamadas a herramientas y validan la salida antes de ejecutarla.
- Prototipado de inferencia especulativa: la tasa de aceptacion del drafter (57,8 %) y la disponibilidad de configuraciones con distintos tamanos permiten experimentar con el compromiso latencia/calidad en un motor que soporta decodificacion con borrador.
- Atencion en idiomas distintos del ingles: la suite incluye dos prompts en chino, aunque no hay datos de calidad mas alla de esas dos pruebas.

## Benchmarks y rendimiento

Datos proporcionados por el autor el 2027-01-02, en un equipo en reposo: portatil Mechrevo Dragon 16 Ultra, una RTX 5090m de 24 GiB (sm_120), 61,7 GiB de RAM, packs en NVMe, motor Basalt v27 con CUDA. Evaluacion ABBA en dos rondas: suite objetiva propia de 9 prompts mas cuatro ejecuciones de 700 tokens por ronda.

| Pack | Tamano | Calidad (suite 9 prompts) | tok/s (mediana de 4x700) | Expert hit | Draft acc |
|---|---|---|---|---|---|
| IQ2S-u17 | 77,8 GiB | 9/9 | 172,4 / 175,5 | 93,0 % | 57,8 % |
| IQ3XXS | 89,2 GiB | 9/9 | 150,2 / 152,0 | 92,6 % | 57,8 % |
| IQ2M | 82,5 GiB | 9/9 | 143,0 / 144,9 | 91,6 % | 57,8 % |
| IQ4XSG | 97,7 GiB | 9/9 | 75,7 (ronda 1) | no disponible | no disponible |

Los tok/s son los reportados por el motor con el drafter activado; la decodificacion sin drafter es mas lenta segun el autor. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM: el pack mas pequeno ocupa 77,8 GiB en disco y el mayor 97,7 GiB; el autor confirma ejecucion en una GPU de 24 GiB con expertos aparkados en RAM del sistema, siempre que se disponga de RAM suficiente (se midio con 61,7 GiB).
- GPU recomendadas: NVIDIA Blackwell sm_120 (el motor Basalt v27 y los packs estan orientados a esa arquitectura); el equipo de prueba usa una RTX 5090m de 24 GiB.
- GPU consumer: si, cabe en una RTX 5090m de 24 GiB con el esquema de aparkado de expertos descrito; no hay datos para pruebas en otras tarjetas consumer.
- Almacenamiento: los packs deben residir en NVMe, ya que la carga de expertos se hace desde disco con una tasa de aciertos del 91,6-93,0 %.
- Despliegue: motor Basalt v27 con `basalt.exe --config venus-125b-8000.json`, endpoint `/status` para readiness, un unico proceso de servicio y `CUDA_VISIBLE_DEVICES=0`. No se describe soporte de vLLM, llama.cpp, Ollama ni TGI para el formato `.basalt`.
- Latencia y throughput: 143,0-175,5 tok/s en los packs IQ2/IQ3 con drafter activado; 75,7 tok/s en el IQ4XSG (una ronda, segunda pendiente). No hay datos de latencia por token ni de tiempo de primera respuesta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Agent-Venus-125BA6B-basalt | 125B totales / ~6B activos | no disponible | 9/9 en suite propia; 143-175,5 tok/s | no disponible (remite al GGUF de bartowski) | HF, formato `.basalt` |
| Agent-Venus-125B-A6B (bartowski GGUF) | 125B / ~6B | no disponible | no disponible | no disponible | HF (GGUF) |
| Basalt engine (jesdga95/basalt) | no aplica (motor) | no disponible | ejecuta los packs anteriores | no disponible | repositorio git |

No hay datos de otros modelos MoE comparables en la informacion disponible.

## Limitaciones y advertencias

- No consta licencia explicita en el repositorio; el uso comercial depende de la licencia de los pesos de origen (GGUF de bartowski), que no se detalla.
- Evaluacion muy limitada y sesgada al entorno del autor: 9 prompts personalizados, un solo equipo, dos rondas, sin validacion independiente ni benchmarks publicos estandar.
- Las cifras de tok/s se obtienen con decodificacion especulativa activada; la decodificacion normal es mas lenta y no se cuantifica.
- El reparto entre GPU y RAM depende del expert hit (91,6-93,0 %): un porcentaje mayor de fallos de cache obligaria a mas trafico desde NVMe y reduciria la velocidad.
- Riesgo de alucinacion no evaluado; la suite no mide veracidad ni cobertura factual.
- No hay datos de longitud de contexto, idiomas soportados ni sesgos conocidos.
- El formato `.basalt` es propietario del motor Basalt v27 y esta orientado a sm_120 (Blackwell); no se indica compatibilidad con otras GPUs ni con motores estandar.
- La medicion del pack IQ4XSG esta incompleta (segunda ronda pendiente y campos de expert hit y draft acc vacios).
- El repositorio tiene 0 descargas y 0 likes, por lo que no existe evidencia comunitaria de reproducibilidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/vegaLo/Agent-Venus-125BA6B-basalt
- GGUF de origen citado en la model card: https://huggingface.co/bartowski/Agent-Venus-125BA6B-GGUF
- Motor Basalt citado en la model card: jesdga95/basalt (repositorio git; URL no especificada en la informacion disponible)
