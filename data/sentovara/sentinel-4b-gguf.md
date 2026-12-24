# Sentovara/Sentinel-4B-GGUF

## Resumen

Sentinel-4B-GGUF es la distribucion cuantizada en formato GGUF del modelo Sentinel-4B, desarrollado por Sentovara. Se trata de un ajuste de Qwen3.5-4B orientado a mejorar el uso de herramientas (function calling) y la operacion en modo agente, con un enfoque explicito en fiabilidad de llamadas a herramientas frente al modelo base.

El modelo cuenta con 4.326.350.848 parametros (aproximadamente 4,33 mil millones) y se distribuye bajo licencia Apache 2.0. Esta pensado para ejecutarse en local mediante Ollama y llama.cpp, con cuantizaciones Q4_K_M (2,82 GB) y Q8_0 (4,61 GB) que lo hacen viable en ordenadores portatiles, lo que lo convierte en una opcion practica para despliegues de agentes en el propio equipo sin depender de APIs externas.

Su relevancia actual radica en que mejora el rendimiento del modelo base en tareas de tool use segun las pruebas BFCL v4 publicadas por el autor: 76,4-76,5 puntos porcentuales totales frente a 72,8 del Qwen3.5-4B original, con una mejora marcada en conversaciones multi-turno (47,1-47,3 frente a 37,0).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (herencia de Qwen3.5-4B) |
| Parametros totales | 4.326.350.848 |
| Parametros activos | No aplica (no se indica variante MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q4_K_M y Q8_0 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp, Ollama) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo; se indica unicamente que es un ajuste de Qwen3.5-4B ("Qwen3.5-4B, trained to use tools better"), por lo que la arquitectura base corresponde a la familia Qwen3.5, sin confirmar en la informacion disponible si se trata de un transformer denso, MoE o hibrido. Sentovara describe el entrenamiento como orientado a mejorar el uso de herramientas, pero no publica el numero de tokens, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

El modelo se entrena y evalua con el modo de razonamiento (etiquetas think) desactivado, de modo que el autor recomienda usarlo con thinking off. Los resultados de BFCL v4 se obtuvieron con el kit oficial de evaluacion de Berkeley, en el mismo entorno para Sentinel-4B y para el modelo base. Las pruebas internas del autor indican que ambas cuantizaciones superaron 10 de 11 comprobaciones cortas en Ollama y llama.cpp; la comprobacion fallida fue la que requiere reintentar tras un error de herramienta, por lo que la model card recomienda que las aplicaciones implementen reintentos propios.

## Capacidades

- Generacion de texto en ingles con soporte conversacional multi-turno.
- Function calling y tool use: eleccion de herramientas, generacion de llamadas y abandono de llamadas cuando no procede.
- Operacion en modo agente con razonamiento multi-paso, pensado para flujos donde el modelo decide cuado invocar funciones.
- Compatibilidad con endpoints de la API de Hugging Face.
- Ejecucion local en llama.cpp y Ollama.
- Modo de razonamiento mediante etiquetas think, disponible pero desactivado recomedado (el modelo fue entrenado y evaluado sin el).
- Capacidad multimodal: no soportada (el modelo es solo texto, segun la model card).
- Capacidad audio/vision: no disponible.
- Soporte multilingue: solo ingles documentado.

## Casos de uso

- Agentes locales en portatil: la cuantizacion Q4_K_M (2,82 GB) permite ejecutar el modelo con Ollama en un equipo de escritorio o portatil modesto, gestionando las llamadas a herramientas de un asistente personal local sin enviar datos a la nube.
- Automatizacion de flujos internos con function calling: el modelo puede decidir cuando invocar funciones y cuando no hacerlo, util para pipelines de agenda, consulta de bases de datos o integraciones via APIs internas.
- Asistentes de consola y CLI: ejecucion mediante llama.cpp con Q8_0 (4,61 GB) para obtener el comportamiento mas cercano al modelo completo en entornos de desarrollo.
- Prototipado de agentes multi-turno: su mejora en conversaciones multi-turno (47,1-47,3 frente a 37,0 del base en BFCL v4) lo hace adecuado para demos y pruebas de agentes conversacionales antes de escalar a modelos mayores.
- Servicios de atencion tecnica limitados a ingles: ejecucion on-premise con reintentos implementados en la capa de aplicacion para compensar el comportamiento de abandono tras fallos de herramienta.
- Evaluacion comparativa de estrategias de tool use: el autor publica resultados reproducibles con el kit oficial BFCL v4, lo que permite usar Sentinel-4B como referencia en estudios internos de seleccion de modelos para agentes.
- Integracion en IDE asistidos: al estar en GGUF y soportar tool calling, puede servir para tareas de autocompletado o generacion de codigo asistido en local, aunque el idioma documentado volume limitado al ingles.

## Benchmarks y rendimiento

El autor publica resultados de BFCL v4 (the Berkeley Function Calling Leaderboard) con el kit oficial, thinking off, comparando Sentinel-4B (modelo base completo) frente a Qwen3.5-4B:

| Metrica | Tests | Qwen3.5-4B | Sentinel-4B run 1 | Sentinel-4B run 2 |
|---|---:|---:|---:|---:|
| Conversaciones multi-turno | 800 | 37,0% (296) | 47,1% (377) | 47,3% (378) |
| Llamadas a herramientas en vivo | 1.351 | 78,1% (1.055) | 77,1% (1.042) | 77,4% (1.045) |
| Llamadas a herramientas estandar | 1.150 | 83,6% (961) | 89,4% (1.028) | 89,5% (1.029) |
| Deja las herramientas tranquilas, en vivo | 884 | 78,2% (691) | 82,2% (727) | 82,2% (727) |
| Deja las herramientas tranquilas, estandar | 240 | 91,3% (219) | 86,3% (207) | 85,8% (206) |
| Llama cuando debe, en vivo | 16 | 75,0% (12) | 75,0% (12) | 75,0% (12) |
| Total | 4.441 | 72,8% (3.234) | 76,4% (3.393) | 76,5% (3.397) |

Los valores en parentesis indican el numero de tests superados. Las puntuaciones corresponden al modelo completo (Sentovara/Sentinel-4B); los archivos cuantizados pueden diferir ligeramente, segun la model card. No se han publicado en la informacion disponible otros benchmarks (MMLU, HumanEval, GSM8K, etc.).

## Requisitos de hardware

- VRAM estimada: alrededor de 3-4 GB para la cuantizacion Q4_K_M (2,82 GB de archivo) y alrededor de 5-6 GB para la cuantizacion Q8_0 (4,61 GB de archivo), incluyendo overhead de contexto y buffer de ejecucion (estimacion basada en el tamano de archivo, no publicada por el autor).
- GPU recomendadas: no disponibles en la informacion; por tamano, cabe con holgura en GPUs consumer como RTX 3060 12 GB, RTX 4060 8 GB, RTX 4090 o en Apple Silicon con memoria unificada de 8 GB o superior (estimaciones derivadas del tamano del modelo, no publicadas).
- Cabe en consumer GPU: si, la cuantizacion Q4_K_M es apta para practicamente cualquier portatil o grafica moderna con al menos 4-6 GB de VRAM o memoria libre.
- Opciones de despliegue: Ollama (el autor recomienda `ollama run hf.co/Sentovara/Sentinel-4B-GGUF:Q4_K_M`), llama.cpp, y cualquier runtime compatible con GGUF.
- Latencia y throughput: no disponible; no se publican medidas de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento BFCL v4 total | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sentinel-4B (GGUF) | ~4,33B | No disponible | 76,4-76,5% | Apache 2.0 | Hugging Face (GGUF, Ollama) |
| Qwen3.5-4B | ~4B (no confirmado) | No disponible | 72,8% | No disponible en la informacion | Modelo base referenciado |
| Alternativas de 3-4B orientadas a tool use | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa directa disponible en la informacion es exclusivamente con Qwen3.5-4B, del que se conoce el rendimiento en BFCL v4 (72,8%) gracias a las pruebas del autor. No hay datos de otros modelos comparables en la documentacion proporcionada.

## Limitaciones y advertencias

- Evaluacion limitada: los datos de BFCL v4 son ejecuciones propias de Sentovara, no de un tercero independiente, y solo cubren tool calling.
- No reintenta tras fallos de herramienta: en las 11 comprobaciones cortas del autor, la cuantizacion fallo en el caso en que una herramienta fallaba una vez; las aplicaciones deben implementar logica de reintento propia.
- Desviacion por cuantizacion: las puntuaciones publicadas corresponden al modelo completo; la model card advierte que los archivos GGUF pueden diferir ligeramente.
- Solo ingles documentado: no hay garantias de calidad multilingue; no se declara soporte de espanol.
- Pensamiento desactivado: el modelo fue entrenado y evaluado con thinking off; activar el modo de razonamiento mediante etiquetas think no esta validado y puede degradar el rendimiento.
- Verificar cada llamada: el autor recomienda comprobar cada llamada a herramienta antes de ejecutarla en produccion.
- Riesgo de alucinacion: no documentado en la model card, pero aplicable a modelos generativos; el aviso de verificacion apunta en esa direccion.
- Contexto maximo no documentado: no se puede dimensionar el contexto seguro sin pruebas propias.
- Sesgos: no se publican analisis de sesgos; al estar entrenado principalmente en ingles y con datos no detallados, existe riesgo de sesgo linguistico y cultural.
- Licencia Apache 2.0: permisiva para uso comercial; los terminos de atribucion y fuentes de entrenamiento estan en la pagina del modelo completo.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/Sentovara/Sentinel-4B-GGUF
- Modelo completo: https://huggingface.co/Sentovara/Sentinel-4B
- Archivo Q4_K_M: https://huggingface.co/Sentovara/Sentinel-4B-GGUF/resolve/main/Sentinel-4B-Q4_K_M.gguf
- Archivo Q8_0: https://huggingface.co/Sentovara/Sentinel-4B-GGUF/resolve/main/Sentinel-4B-Q8_0.gguf
- Licencia: https://huggingface.co/Sentovara/Sentinel-4B-GGUF/BLOB/main/LICENSE
