# shinmegamiboson/Inkling-2-Mini-LookAtMyQuant-drafter

## Resumen

Inkling-2-Mini-LookAtMyQuant-drafter es un conjunto de pesos de tipo drafter (borrador) para decodificacion especulativa del modelo base thinkingmachines/Inkling-2-Mini, publicado por el usuario shinmegamiboson. No es un modelo generativo autonomo, sino un modulo auxiliar de 179,0 MB (formato 4-bit, group_size 64) que se acopla al runtime LookAtMyQuant para acelerar la inferencia del modelo objetivo en Apple Silicon (MLX) y NVIDIA CUDA. La arquitectura subyacente es un drafter DSpark con MTP (multi-token prediction) destilado de forma conjunta con cuantizacion de 4 bits y una lista corta empirica de 32.768 tokens embebida en los propios pesos.

El modelo resuelve un problema concreto de eficiencia: reducir el coste por token generado en despliegues locales de Inkling-2-Mini. Frente al drafter DSpark stock cuantizado a 4 bits con la lista corta por defecto, la version publicada eleva la aceptacion offline de bloques de 8 tokens en un +22,9% sobre el build de 12,8 GB (de 3,05 a 3,75 tokens por comprobacion) y un +20,0% sobre el de 5,4 GB (de 3,57 a 4,29 tokens por comprobacion). En decodificacion en vivo sobre Apple M5 Max, el throughput sube un +5,7% en el build de 12,8 GB (de 88,7 a 93,8 tokens por segundo) y un +6,2% en el de 5,4 GB (de 106,8 a 113,4 tokens por segundo), con salidas greedy identicas.

Su relevancia actual es practica: permite ganar entre un 5% y un 6% de velocidad de generacion en equipos Apple Silicon sin cambiar el modelo objetivo ni perder fidelidad de salida, y con un coste de memoria adicional muy bajo (179 MB). Es un artefacto especifico del ecosistema LookAtMyQuant, por lo que su utilidad esta ligada a ese runtime.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Drafter DSpark con MTP (multi-token prediction), destilado con cuantizacion de 4 bits (group_size 64) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el drafter opera sobre el contexto del modelo objetivo) |
| Tipos de cuantizacion | 4-bit con group_size 64; pesos en BF16 de referencia para el drafter stock (635,8 MB) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (mtp_4bit.safetensors) y shortlist_freq_32k.npy |

Datos adicionales del repositorio: tamano del repo 0,7 GB, libreria mlx, 2.813 descargas, 1 like, creado el 2026-11-21 y actualizado el 2026-12-16. Modelo base: thinkingmachines/Inkling-2-Mini (relacion: quantized). Pipeline: no disponible.

## Arquitectura y entrenamiento

El artefacto es un drafter de decodificacion especulativa basado en DSpark con prediccion multi-token (MTP). Se destila conjuntamente con el modelo objetivo Inkling-2-Mini y se cuantiza a 4 bits con group_size = 64. Los pesos ocupan 179,0 MB, lo que supone 3,55 veces menos que el mtp.safetensors BF16 de 635,8 MB incluido en thinkingmachines/Inkling-2-Mini. Incorpora una lista corta empirica de 32.768 tokens (197 tokens fijados: especiales, ASCII y sintaxis) embebida en el propio safetensors como shortlist_ids (int32[32768]) y tambien distribuida como shortlist_freq_32k.npy.

El entrenamiento consistio en 1.200 pasos de destilacion con conciencia de cuantizacion a 4 bits (group_size 64), muestreo programado (0,22), perdida KL mas entropia cruzada (0,86 / 0,14), regularizacion KL con ancla al drafter stock (0,45), media movil exponencial (0,996) y promediado de pesos posterior (alpha = 0,80). Todo el proceso se completo en 11,5 minutos sobre una NVIDIA H100 (7 minutos de recoleccion de rollouts en paralelo y 2,6 minutos de entrenamiento). Los datos de entrenamiento son rollouts on-policy combinados de los objetivos empaquetados de 12,8 GB (55% de la mezcla) y 5,4 GB (45%), repartidos a partes iguales entre prompts de chat/thinking y continuaciones de texto crudo, sin solapamiento con los prompts de evaluacion.

La lista corta empirica redujo las tasas de fallo de la lista corta un 61,4% en el build de 12,8 GB, un 76,3% en el de 5,4 GB y un 53,0% en texto crudo. La cobertura de tokens de la lista corta paso de 98,09% a 99,26% en el dev de 5 dominios de 12,8 GB, de 98,33% a 99,61% en el dev de chat y texto crudo de 5,4 GB, y de 97,31% a 98,74% en la guarda de olvido de texto crudo.

## Capacidades

- Decodificacion especulativa multi-token: propone bloques de hasta 8 tokens o arboles de 16 nodos que el modelo objetivo verifica en paralelo.
- Prediccion multi-token (MTP) integrada en el drafter DSpark.
- Lista corta empirica de 32.768 tokens para filtrar candidatos de alta frecuencia.
- Compatibilidad con los runtimes LookAtMyQuant en Apple Silicon (MLX) y NVIDIA CUDA (DSpark).
- Soporte opcional de codec latin para ingles, codigo, matematicas y JSON (entre un 3% y un 4% mas rapido y entre 48 y 79 MB menos de memoria).
- No es un modelo generativo autonomo: no genera texto por si mismo, no soporta tool calling ni agentes, y no tiene capacidades multilingues propias.
- No dispone de modo thinking, vision ni audio propios; hereda el comportamiento del modelo objetivo Inkling-2-Mini.

## Casos de uso

- Aceleracion de inferencia local en Apple Silicon: acoplar el drafter al build de 5,4 GB o 12,8 GB mediante `lamq generate --drafter` para elevar el throughput de 106,8 a 113,4 tokens por segundo en el build de 5,4 GB sobre M5 Max, con salidas greedy identicas.
- Servicio HTTP local de chat: desplegar con `lamq serve` y el drafter activado para reducir la latencia por token en un asistente conversacional domestico, aprovechando la ventana de contexto del modelo objetivo.
- Generacion de codigo asistida en editor: usar el drafter junto con `--codec latin` para acelerar la generacion de Python, SQL (PostgreSQL) y JSON estricto, donde la lista corta empirica eleva la aceptacion de bloques de 8 tokens a 3,75-4,29 tokens por comprobacion.
- Razonamiento matematico con modo thinking: en prompts como "What is 17 times 23? Show the steps." con `--max-thinking-tokens 960`, el drafter acelera la generacion de cadenas de razonamiento largas sin alterar la salida.
- Edicion agentica de archivos: en tareas de edicion de ficheros con multiples pasos, el drafter mantiene la velocidad de decodificacion en dominios de codigo y estructura, con una ganancia medida del +5,7% en el build de 12,8 GB.
- Evaluacion comparativa de runtimes: usar el drafter como referencia reproducible en pruebas A/B de decodificacion especulativa (serial frente a drafter stock frente a drafter actualizado) en 7 dominios disjuntos.
- Despliegue con memoria restringida: el drafter de 179 MB permite activar decodificacion especulativa en equipos donde el drafter BF16 de 635,8 MB no cabe o reduce demasiado el margen de memoria.

## Benchmarks y rendimiento

Rendimiento en vivo, 7 dominios emparejados, Apple M5 Max (runs contrapesados directos e inversos):

| Build objetivo | Serial, tokens/s | Drafter stock 4-bit, tokens/s | mtp_4bit.safetensors actualizado, tokens/s | Ganancia sobre stock, % |
|---|---:|---:|---:|---:|
| 12,8 GB | 63,8 | 88,7 | 93,8 | +5,7% |
| 5,4 GB | 77,9 | 106,8 | 113,4 | +6,2% |

Aceptacion offline a 4 bits (group_size = 64) en trayectorias dev held-out:

| Conjunto de evaluacion | Drafter stock (lista corta por buckets), tokens/check | mtp_4bit.safetensors actualizado (lista corta empirica 32K), tokens/check | Cobertura de la lista corta (bucket a empirica), % | Ganancia sobre stock, % |
|---|---:|---:|---:|---:|
| Dev 5 dominios 12,8 GB (bloque de 8 tokens) | 3,05 | 3,75 | 98,09% a 99,26% | +22,9% |
| Dev 5 dominios 12,8 GB (arbol de 16 nodos) | 3,36 | 3,96 | 98,09% a 99,26% | +17,6% |
| Dev chat y texto crudo 5,4 GB (bloque de 8 tokens) | 3,57 | 4,29 | 98,33% a 99,61% | +20,0% |
| Dev chat y texto crudo 5,4 GB (arbol de 16 nodos) | 3,84 | 4,43 | 98,33% a 99,61% | +15,3% |
| Guarda de olvido de texto crudo (bloque de 8 tokens) | 2,52 | 2,63 | 97,31% a 98,74% | +4,3% |

Otros datos medidos:

- Verificacion fija de bloques de 8 tokens sin skipping adaptativo en 12,8 GB (4 dominios): +12,9% de throughput sobre el drafter stock 4-bit (de 70,7 a 79,8 tokens/s).
- Con `--codec latin` adicional en runs emparejados contrapesados: +3,3% en 12,8 GB (de 116,9 a 120,7 tokens/s, 79 MB menos de memoria, 7/7 salidas identicas) y +4,3% en 5,4 GB (de 102,4 a 106,8 tokens/s, 48 MB menos de memoria, 7/7 salidas identicas).

## Requisitos de hardware

- VRAM adicional para el drafter: 179,0 MB en pesos 4-bit; 0,7 GB de tamano total de repositorio.
- GPU recomendadas: Apple Silicon (probado en Apple M5 Max) mediante MLX; NVIDIA CUDA para los pesos antiguos compatibles con DSpark (el ejemplo de la model card usa `--device cuda` con el nombre corto del modelo).
- Cabe en GPU de consumo: si, en cualquier Apple Silicon con MLX y en GPUs NVIDIA CUDA compatibles con DSpark; el requisito real de memoria lo marca el modelo objetivo (builds de 5,4 GB y 12,8 GB).
- Opciones de despliegue: runtime LookAtMyQuant (`lamq generate`, `lamq serve --port 8080 --ui`), instalado con `pip install git+https://github.com/ShinMegamiBoson/lookatmyquant.git` para MLX o `pip install "lookatmyquant[cuda] @ git+https://github.com/ShinMegamiBoson/lookatmyquant.git"` para CUDA.
- Latencia y throughput: 93,8 tokens/s en el build de 12,8 GB y 113,4 tokens/s en el de 5,4 GB sobre Apple M5 Max; hasta 120,7 tokens/s con codec latin en 12,8 GB.
- Nota de compatibilidad: los modelos empaquetados actuales de Inkling soportan DSpark en Apple Silicon; para los pesos CUDA antiguos hay que usar el nombre corto del modelo.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-LookAtMyQuant-drafter (este) | Drafter DSpark 4-bit | 179,0 MB | safetensors + npy | apache-2.0 | Lista corta empirica de 32K embebida; +5,7% y +6,2% de throughput sobre stock |
| Drafter DSpark stock 4-bit (incluido en Inkling-2-Mini) | Drafter DSpark 4-bit | no disponible | safetensors | no disponible | Lista corta por buckets; referencia base de la comparativa |
| mtp.safetensors BF16 de Inkling-2-Mini | Drafter MTP BF16 | 635,8 MB | safetensors | no disponible | 3,55 veces mayor que este drafter |
| thinkingmachines/Inkling-2-Mini | Modelo objetivo | no disponible | no disponible | no disponible | Modelo base sobre el que se acopla el drafter |

No se dispone de comparativas con drafters de otros ecosistemas (EAGLE, Medusa, etc.) en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo autonomo: sin el runtime LookAtMyQuant y un modelo objetivo Inkling-2-Mini no puede generar texto.
- Solo ingles: la lista corta empirica y los datos de destilacion estan orientados a ingles, codigo, matematicas y JSON.
- Dependencia de version: los pesos CUDA antiguos requieren el nombre corto del modelo; los modelos empaquetados actuales solo soportan DSpark en Apple Silicon.
- Las ganancias de rendimiento se midieron en Apple M5 Max y en dominios concretos (prosa tecnica, Q&A factual, matematicas con thinking, Python, PostgreSQL, edicion agentica de archivos y JSON estricto); no hay datos de generalizacion a otros dominios ni a hardware NVIDIA.
- La lista corta empirica puede degradar la aceptacion en dominios fuera de su distribucion de entrenamiento; la guarda de olvido de texto crudo muestra solo un +4,3% de ganancia, muy inferior al resto.
- Riesgo de alucinacion: no aplica de forma directa al drafter, pero la decodificacion especulativa solo garantiza salidas identicas en modo greedy; con muestreo estocastico pueden aparecer diferencias.
- Licencia apache-2.0 en el drafter, pero la licencia y condiciones del modelo base thinkingmachines/Inkling-2-Mini no estan disponibles en la informacion proporcionada y deben verificarse antes de uso comercial.
- No se han publicado datos de parametros totales, contexto ni benchmarks estandar (MMLU, HumanEval, GSM8K) para este artefacto.

## Enlaces

- Hugging Face: https://huggingface.co/shinmegamiboson/Inkling-2-Mini-LookAtMyQuant-drafter
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Build objetivo 12,8 GB: https://huggingface.co/shinmegamiboson/Inkling-2-Mini-LookAtMyQuant-12.8GB
- Build objetivo 5,4 GB: https://huggingface.co/shinmegamiboson/Inkling-2-Mini-LookAtMyQuant-5.4GB
- Repositorio del runtime: https://github.com/ShinMegamiBoson/lookatmyquant
- Sitio del runtime: https://lookatmyquant.com/
