# staccs/Qwen3.5-0.8B-HoloIO-Specialists-v4

## Resumen

Qwen3.5-0.8B-HoloIO-Specialists-v4 es un conjunto de 18 adaptadores LoRA publicados por el usuario staccs sobre el modelo base Qwen/Qwen3.5-0.8B. Cada adaptador corresponde a una categoria del indice interno "hfindex" (18 categorias en total) y se distribuye como un fichero safetensors independiente junto con un manifest.json y un resumen JSON de la flota. El entrenamiento se realizo con rango 8, alpha 16, 220 pasos, 260 ejemplos de entrenamiento y 60 de evaluacion, empleando 64 hilos de CPU.

El modelo resuelve un problema de especializacion modular: en lugar de un unico modelo afinado para todo, se ofrece una flota de adaptadores intercambiables que permiten enrutar por categoria y por semilla. Segun la model card, 16 de las 18 categorias mejoraron respecto al modelo base, mientras que las categorias "legal" y "dialogue-care" ya puntuaban 1.00 en el modelo base sin regresion. La relevancia actual radica en su enfoque de despliegue ligero (adaptadores de rango 8 sobre un modelo de 0.8B) y en la posibilidad de hacer A/B routing explicito por categoria y semilla.

El modelo base Qwen3.5-0.8B es un transformer de 0.8 mil millones de parametros de la familia Qwen; los detalles concretos de arquitectura, contexto e idiomas del base no se especifican en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rango 8, alpha 16) sobre transformer Qwen/Qwen3.5-0.8B |
| Parametros totales | 0.8B (modelo base); parametros del adaptador no disponibles |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptadores LoRA por categoria) |

## Arquitectura y entrenamiento

La arquitectura es un transformer Qwen3.5-0.8B sobre el que se aplican adaptadores LoRA de rango 8 y alpha 16. El entrenamiento de cada adaptador uso 220 pasos, con 260 ejemplos de entrenamiento y 60 de evaluacion, ejecutado con 64 hilos de CPU. La flota completa consta de 18 adaptadores, uno por categoria del indice hfindex, cada uno con su fichero `<category>/adapter.safetensors` y un manifest.json asociado.

No se especifican en la informacion disponible la composicion del dataset, el numero de tokens de entrenamiento, ni si se emplearon tecnicas de RLHF o DPO. Como innovacion operativa, la model card describe el despliegue de variantes en vivo en dos nodos "ladder" bajo la ruta `qwen3.5-0.8b/<category>@s8403`, lo que habilita enrutamiento A/B explicito por categoria y semilla junto con las flotas v2 y seed-8402. La conformidad se verifica mediante `results/specialist_v4_conformance.json`, donde se comprueba que el registro lista 18 variantes, que las 18 responden en vivo y que todas reportan el sha256 del adaptador.

## Capacidades

- Generacion de texto especializada por categoria mediante adaptadores LoRA intercambiables (18 categorias hfindex).
- Enrutamiento por categoria y semilla (seed 8403) para comparativas A/B.
- Especializacion modular: cada adaptador se carga de forma independiente sobre el mismo modelo base.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Capacidades especiales (modo thinking, vision, audio): no disponible en la informacion proporcionada.

## Casos de uso

- Enrutamiento por dominio en produccion: desplegar los 18 adaptadores sobre una unica instancia del modelo base y seleccionar el adaptador segun la categoria de la consulta, reduciendo el coste de mantener 18 modelos completos.
- Comparativas A/B de especializacion: usar el parametro de semilla (8403) junto con las flotas v2 y seed-8402 para evaluar que adaptador rinde mejor en cada categoria antes de fijar una version.
- Clasificacion y atencion en dominios regulados: la categoria "legal" ya puntuaba 1.00 en el modelo base, por lo que puede servir como referencia de calidad sin regresion tras el afinado.
- Despliegue en entornos con recursos limitados: al tratarse de adaptadores LoRA de rango 8 sobre un modelo de 0.8B, el coste de almacenamiento y carga es bajo (repo de 0.3 GB), adecuado para nodos CPU o GPU consumer.
- Experimentacion academica con flotas de especialistas: el formato manifest.json + resumen JSON facilita reproducir y auditar el entrenamiento de cada adaptador con semilla fija.
- Integracion en pipelines de evaluacion continua: los ficheros de conformidad (`specialist_v4_conformance.json`) permiten verificar automaticamente que las 18 variantes responden y reportan el sha256 esperado.
- Servicio de inferencia via RPC: la model card indica variantes servidas en `https://rpc.holosol.xyz/holoio/ladder/specialist`, util para integrar el enrutamiento por categoria en un cliente remoto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada es que 16 de 18 categorias mejoraron respecto al modelo base y que "legal" y "dialogue-care" ya puntuaban 1.00 en el base sin regresion, sin detallar la metrica empleada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo base es de 0.8B y el repo de adaptadores ocupa 0.3 GB, por lo que cabe holgadamente en GPU consumer.
- GPU recomendadas: no disponible; por tamano del modelo base, es viable en RTX 3060/4060 o superiores.
- Cabe en consumer GPU: si, por el tamano de 0.8B del modelo base.
- Opciones de despliegue: la model card indica libreria "custom" y servicio RPC en `https://rpc.holosol.xyz/holoio/ladder/specialist`; no se detallan soportes de vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3.5-0.8B-HoloIO-Specialists-v4 (este) | 0.8B base + 18 LoRA r8 | no disponible | Apache 2.0 | Hugging Face, RPC |
| Qwen/Qwen3.5-0.8B (base) | 0.8B | no disponible | no disponible | Hugging Face |
| Flota HoloIO v2 (mencionada en card) | 0.8B base + LoRA | no disponible | no disponible | RPC ladder |
| Flota HoloIO seed-8402 (mencionada en card) | 0.8B base + LoRA | no disponible | no disponible | RPC ladder |

## Limitaciones y advertencias

- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; al ser un modelo de 0.8B, el riesgo de alucinacion en tareas abiertas es previsiblemente alto.
- Limitaciones de contexto o idioma: no disponible; la model card no especifica idiomas ni ventana de contexto.
- Restricciones de licencia: Apache 2.0, permite uso comercial con atribucion; verificar obligaciones de la licencia del modelo base Qwen/Qwen3.5-0.8B.
- Caveats para produccion: el modelo tiene 0 descargas y 0 likes en el momento de la consulta, y la libreria es "custom", lo que puede complicar la integracion con stacks estandar. La evaluacion reportada (16/18 mejoras) no detalla la metrica ni el conjunto de evaluacion, por lo que no es directamente comparable con benchmarks publicos. El despliegue depende de un servicio RPC externo (`rpc.holosol.xyz`) cuya disponibilidad y politicas no se documentan.

## Enlaces

- Hugging Face: https://huggingface.co/staccs/Qwen3.5-0.8B-HoloIO-Specialists-v4
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Endpoint RPC de especialistas: https://rpc.holosol.xyz/holoio/ladder/specialist
