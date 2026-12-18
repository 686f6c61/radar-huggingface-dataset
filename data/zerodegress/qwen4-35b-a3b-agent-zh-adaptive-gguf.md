# zerodegress/Qwen4-35B-A3B-Agent-ZH-Adaptive-GGUF

## Resumen

Qwen4-35B-A3B-Agent-ZH-Adaptive-GGUF es una cuantizacion GGUF experimental publicada por el usuario zerodegress sobre el modelo base Qwen/Qwen4-35B-A3B de Alibaba Cloud. No es un modelo entrenado desde cero, sino una version podada (pruning) del MoE original en la que se han eliminado expertos por capas y se ha reempaquetado el resultado en dos variantes Q4_K_M: "adaptive" (ancho de expertos variable por capa, 88-160 expertos en las capas 0-38 y 256 en la capa 39) y "compat" (ancho fijo de 120 expertos por capa, compatible con la estructura estandar de Qwen4). El objetivo declarado es la investigacion de tool calling en chino y de reproduccion de cadenas Unicode.

El modelo conserva 4800 expertos en las capas principales con 8 activos por token, y requiere un segundo shard Q8_0 "Engram" compartido con el repositorio de Unsloth. La variante adaptive necesita aplicar un parche a llama.cpp b13030 antes de compilar, ya que modifica la carga de tensores y el grafo de computo para leer el numero real de expertos por capa desde los tensores de routing. La licencia es Apache-2.0, heredada del modelo base.

Su relevancia es acotada: se trata de un artefacto de investigacion con 386 descargas, sin verificado en GPU, sin validacion de contexto largo ni de decodificacion especulativa, y con resultados de evaluacion muy limitados (24 tareas simuladas en chino). Es util como referencia de tecnicas de pruning selectivo en MoE y de cuantizacion adaptativa, no como modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (derivada de Qwen4-35B-A3B), con MTP |
| Parametros totales | No disponible (modelo base de 35B; tras pruning no se indica el total exacto) |
| Parametros activos | No disponible (8 expertos activos por token sobre 4800 expertos retenidos en capas principales) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (shard principal) + Q8_0 (shard secundario Engram) |
| Idiomas soportados | Chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (dos shards por variante: -00001-of-00002 y -00002-of-00002) |
| Tamano del repo | 25,2 GB |
| Shard principal adaptive | 12.625.576.032 bytes |
| Shard principal compat | 12.620.136.544 bytes |
| Shard secundario compartido | 21.760.487.616 bytes (UD-Q6_K_XL de Unsloth) |
| Expertos retenidos (adaptive) | 88-160 en capas 0-38; 256 en capa 39 |
| Expertos retenidos (compat) | 120 por capa |
| Motor requerido | llama.cpp b13030 (adaptive con parche; compat estandar) |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B, un transformer con mezcla de expertos (MoE) y capas MTP (multi-token prediction). Sobre la cuantizacion UD-Q4_K_M de Unsloth se aplica un pruning de expertos: de los expertos originales se retienen 4800 en las capas principales, con 8 activos por token. La seleccion de expertos a eliminar se basa en la norma al cuadrado de la salida agregada de cada experto, estimada mediante 56 muestras genericas y 24 muestras de caracteres, para aproximar el error de reconstruccion.

La variante adaptive usa una mezcla ponderada de 77% generico y 23% caracteres y ejecuta programacion dinamica con paso 8 para asignar un numero variable de expertos por capa, fijando la ultima capa principal. La variante compat mantiene ancho fijo de 120 expertos por capa y compara varias proporciones de mezcla en cada capa. No se realizo entrenamiento de recuperacion (fine-tuning posterior al pruning). Los tensores retenidos se verificaron byte a byte contra los datos originales. El shard Q8_0 Engram es compartido con el repositorio de Unsloth y no se regenera. La capa MTP sigue la lista K120.

## Capacidades

- Generacion de texto en chino, orientada a tareas de agente.
- Tool calling / function calling en chino: en la evaluacion del autor se registran 7/8 llamadas validas en la variante adaptive y 6/8 en compat.
- Razonamiento multi-paso limitado: las pruebas se hicieron con el modo de pensamiento desactivado.
- Reproduccion literal de cadenas Unicode: 4/4 correctas en las muestras de caracteres de ambas variantes.
- Capacidad multilingue: solo chino declarado; no hay evidencia de otros idiomas.
- No verificado: vision, audio, contexto largo, decodificacion especulativa, inferencia en GPU, modo de pensamiento nativo.

## Casos de uso

- Investigacion de pruning en MoE: el modelo sirve para reproducir y comparar estrategias de seleccion de expertos (norma de salida agregada, programacion dinamica con ancho variable) frente a un ancho fijo, usando los dos directorios publicados como linea base.
- Estudio de tool calling en chino: permite medir tasas de llamadas validas y de llamadas estrictas en tareas simuladas, con la advertencia de que el propio autor documenta llamadas sobrantes y respuestas inventadas.
- Evaluacion de cuantizacion adaptativa en llama.cpp: la variante adaptive ejercita un grafo de computo con numero variable de expertos por capa, util para validar parches de carga de tensores en el motor.
- Pruebas de reproduccion de cadenas Unicode: los 4/4 aciertos en muestras de caracteres lo hacen adecuado como caso de prueba de fidelidad de tokenizacion y decodificacion tras el pruning.
- Linea base para comparativas de cuantizacion: el shard principal Q4_K_M de 12,6 GB combinado con el shard Q8_0 de 21,8 GB permite comparar frente a UD-IQ2_XS y UD-Q6_K_XL del mismo modelo base.
- Validacion de pipelines de autorizacion: dado que el autor documenta que el modelo genera solicitudes de escritura tras recibir una confirmacion del tool, puede usarse para probar que la aplicacion host verifica permisos de forma independiente.

## Benchmarks y rendimiento

Datos del autor sobre 24 tareas simuladas historicas en chino (modo de pensamiento desactivado, CPU, decodificacion greedy):

| Metrica | Adaptive | Compat | UD-IQ2_XS (referencia historica) |
|---|---|---|---|
| Salida estricta | 17/24 | 16/24 | 18/24 |
| Llamadas de tool validas | 7/8 | 6/8 | 8/8 |
| Llamadas de tool estrictas | 7/8 | 5/8 | No disponible |
| Truncamientos | 1 | 1 | No disponible |
| Reproduccion de caracteres | 4/4 | 4/4 | No disponible |
| UTF-8 invalido | 0 en 31 pruebas | 0 en 31 pruebas | No disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor indica explicitamente que el modelo falla en preguntas de criptografia post-cuantica, inventando nombres de algoritmos y numeros de estandar, por lo que no debe inferirse recuperacion de conocimiento a partir de estas pruebas.

## Requisitos de hardware

- VRAM estimada: los dos shards suman aproximadamente 34,4 GB en disco (12,6 GB del shard principal Q4_K_M mas 21,8 GB del shard Q8_0 Engram). Con overhead de contexto y buffers de inferencia, se necesita una GPU de 48 GB o superior (A100 80GB, H100, L40S 48GB) para cargar el modelo completo en VRAM.
- En consumer GPU: no cabe en una RTX 4090 (24 GB) ni en una RTX 3090. Requiere descarga a CPU o reparto entre varias GPU.
- Solo se ha verificado inferencia en CPU con decodificacion greedy y modo de pensamiento desactivado. No hay datos de latencia ni throughput.
- Opciones de despliegue: llama.cpp b13030 (unico motor validado). La variante adaptive exige aplicar `python patch.py /path/to/llama.cpp/src/models/qwen4exp.cpp` antes de compilar. La variante compat funciona con el loader estandar de Qwen4.
- MTP debe desactivarse en la carga. La decodificacion especulativa no esta verificada.
- No hay soporte validado para vLLM, TGI, Ollama ni otros motores; los motores que asumen un expert_count global no deben usarse con la variante adaptive.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en tareas del autor | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Agent-ZH-Adaptive (este) | 35B base, 4800 expertos retenidos, 8 activos | No disponible | 17/24 estricto, 7/8 tool valido | Apache-2.0 | GGUF, 2 shards, 386 descargas |
| Qwen4-35B-A3B-Agent-ZH-Compat | 35B base, 120 expertos por capa | No disponible | 16/24 estricto, 6/8 tool valido | Apache-2.0 | GGUF, 2 shards |
| Qwen4-35B-A3B UD-IQ2_XS (Unsloth) | 35B base, cuantizacion IQ2_XS | No disponible | 18/24 estricto, 8/8 tool valido | Apache-2.0 | GGUF, referencia historica del autor |
| Qwen4-35B-A3B UD-Q6_K_XL (Unsloth) | 35B base, cuantizacion Q6_K_XL | No disponible | No disponible | Apache-2.0 | GGUF, 2 shards (su segundo shard es el que usa este repo) |

No se dispone de comparativas con modelos de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Artefacto experimental: el propio autor lo etiqueta como investigacion, sin entrenamiento de recuperacion tras el pruning.
- Solo se ha validado en CPU, con decodificacion greedy y modo de pensamiento desactivado. No hay verificacion en GPU, contexto largo ni decodificacion especulativa.
- Alucinacion documentada: en preguntas de criptografia post-cuantica inventa nombres de algoritmos y numeros de estandar. No debe usarse como fuente de hechos tecnicos.
- Riesgo de seguridad en agentes: en la evaluacion, la variante adaptive acepto una confirmacion devuelta por el tool y genero una solicitud de escritura; la variante compat invento un estado normal al recibir solo un identificador. La aplicacion host debe verificar autorizacion y recibos de forma independiente; no se debe delegar la decision de permisos de escritura al modelo.
- Llamadas de tool sobrantes: 7/8 validas frente a 8/8 del modelo de referencia, con llamadas adicionales no solicitadas.
- Idioma: solo chino declarado. No hay evidencia de calidad en castellano ni en otros idiomas.
- Compatibilidad de motor: la variante adaptive no funciona en motores que asumen un expert_count global; requiere llama.cpp b13030 parcheado.
- Carga en dos pasos: hay que renombrar el shard Q8_0 de Unsloth con el prefijo y sufijo correctos y desactivar MTP; un error de emparejamiento impide la carga.
- Licencia Apache-2.0: permite uso comercial, pero el modelo base es Copyright 2026 Alibaba Cloud y se mantienen sus condiciones.
- Tamano en disco elevado (25,2 GB en repo, ~34,4 GB efectivos con el shard secundario) para un modelo cuantizado en Q4_K_M, debido al shard Q8_0 Engram obligatorio.
- Sin pipeline declarado ni metadatos de evaluacion estandar; 386 descargas y 0 likes indican adopcion muy baja y escasa validacion comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/zerodegress/Qwen4-35B-A3B-Agent-ZH-Adaptive-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizaciones Unsloth (shard secundario y linea base): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF/tree/3260a77d6f04ad2a5b227b1915b6a1d148140fad
- Shard secundario Q8_0 concreto: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF/resolve/3260a77d6f04ad2a5b227b1915b6a1d148140fad/UD-Q6_K_XL/Qwen4-35B-A3B-UD-Q6_K_XL-00002-of-00002.gguf
