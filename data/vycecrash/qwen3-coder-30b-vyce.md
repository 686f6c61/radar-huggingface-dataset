# vycecrash/qwen3-coder-30b-vyce

## Resumen

qwen3-coder-30b-vyce es una cuantizacion GGUF del modelo Qwen3-Coder-30B-A3B-Instruct, publicada por el usuario vycecrash en Hugging Face. Se trata de una distribucion derivada, no de un modelo entrenado desde cero: el trabajo del autor consiste en empaquetar el modelo original de Qwen en formato GGUF con cuantizacion UD-IQ2_M, generada con la metodologia de unsloth, y anadir instrucciones de uso para la herramienta "vyce" (un CLI de agentes). El modelo base es un transformer de tipo mezcla de expertos (MoE) con 30.532.122.624 parametros totales y aproximadamente 3.000 millones de parametros activos por token.

El problema que resuelve esta publicacion es practico: permitir ejecutar un modelo de codigo de 30B en hardware modesto mediante una cuantizacion agresiva de 2 bits (IQ2_M) que reduce el peso a unos 10,8 GB, manteniendo la arquitectura MoE que solo activa una fraccion de los parametros en cada paso. Esto lo hace candidato para equipos de consumo con GPU de 12-16 GB o incluso para inferencia en CPU con llama.cpp.

Es relevante ahora porque el ecosistema de modelos de codigo abiertos con arquitectura MoE esta creciendo, y las cuantizaciones de baja precision con imatrix permiten desplegar modelos grandes en entornos donde antes solo cabian modelos de 7B. La licencia Apache-2.0 del modelo base facilita su uso comercial, aunque la cuantizacion introduce degradaciones de calidad que conviene evaluar. La model card esta parcialmente en portugues y no aporta datos de entrenamiento ni benchmarks propios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) |
| Parametros totales | 30.532.122.624 |
| Parametros activos | ~3B (30B-A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | UD-IQ2_M (GGUF, ~10,8 GB); otras cuantizaciones no disponibles en este repo |
| Idiomas soportados | en (segun model card; el modelo base Qwen3 soporta mas idiomas, pero esta ficha no lo confirma) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base Qwen3-Coder-30B-A3B-Instruct es un transformer con arquitectura de mezcla de expertos: 30.532 millones de parametros totales de los cuales aproximadamente 3.000 millones se activan por token. Esta publicacion no entrena ni ajusta el modelo; solo aplica cuantizacion GGUF UD-IQ2_M (metodologia unsloth con imatrix) sobre los pesos originales. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base dentro de la informacion proporcionada.

La innovacion tecnica de esta publicacion es la cuantizacion a 2 bits con matriz de importancia (imatrix), que busca preservar las activaciones mas relevantes al comprimir los pesos. El resultado es un fichero de ~10,8 GB que conserva la estructura MoE, de modo que la inferencia sigue activando solo ~3B parametros por token, lo que reduce el coste computacional frente a un modelo denso de 30B. No se documentan innovaciones adicionales como decodificacion especulativa o attention linear en esta publicacion.

## Capacidades

- Generacion de texto y codigo: hereda las capacidades del modelo base Qwen3-Coder, orientado a tareas de programacion.
- Razonamiento y matematicas: capacidades del modelo base, no verificadas en esta cuantizacion.
- Tool calling / function calling: el modelo base lo soporta; la model card no lo detalla para esta cuantizacion.
- Agentes y razonamiento multi-paso: la model card menciona uso con "vyce agent", lo que sugiere integracion en flujos de agente.
- Capacidades multilingues: la model card declara solo "en"; el modelo base Qwen3 es multilingue, pero esta ficha no puede confirmar el alcance tras la cuantizacion.
- Capacidades especiales (thinking mode, vision, audio): no disponibles en la informacion proporcionada.

## Casos de uso

- Asistencia de codigo en local: ejecutar el modelo con llama.cpp en una estacion de trabajo con GPU de 12-16 GB para autocompletado y generacion de funciones, aprovechando la cuantizacion IQ2_M de ~10,8 GB.
- Agentes de desarrollo integrados en CLI: la model card documenta `vyce agent -m qwen3-coder-30b`, pensado para flujos de agente en terminal con tool calling del modelo base.
- Prototipado en CPU: al ser GGUF y pesar ~10,8 GB, permite inferencia en CPU con llama.cpp para pruebas sin GPU dedicada, aceptando latencia mayor.
- Generacion de codigo en pipelines de CI/CD: integracion via llama.cpp o servidores compatibles con endpoints para tareas de revision y generacion de parches, aunque la baja precision exige validacion.
- Educacion y experimentacion: estudiar el comportamiento de un MoE de 30B cuantizado a 2 bits y comparar su calidad frente a cuantizaciones mayores.
- Despliegue en entornos con memoria limitada: servir el modelo en un contenedor con menos de 16 GB de VRAM, donde un modelo denso de 30B no cabria.
- Evaluacion de cuantizaciones: usar este repo como referencia para medir la perdida de calidad de IQ2_M frente a Q4_K_M o Q8_0 del mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~10,8 GB solo para pesos en IQ2_M; con cache KV y overhead, prever 12-14 GB para contexto moderado.
- GPU recomendadas: RTX 4090 (24 GB) y RTX 4080 (16 GB) para comodidad; A100/H100 no necesarias pero validas para servir en produccion.
- GPU de consumo: cabe en RTX 4070 Ti Super (16 GB) y, con contexto corto, en RTX 3060 de 12 GB; en 8 GB no cabe.
- Opciones de despliegue: llama.cpp (libreria declarada), Ollama si se importa el GGUF, y servidores compatibles con endpoints; vLLM y TGI no soportan GGUF de forma nativa.
- Latencia y throughput: no disponibles; dependen del hardware y del contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| qwen3-coder-30b-vyce | 30B totales / ~3B activos | no disponible | GGUF IQ2_M | Apache-2.0 | Cuantizacion de 2 bits, ~10,8 GB |
| Qwen/Qwen3-Coder-30B-A3B-Instruct | 30B totales / ~3B activos | no disponible | safetensors | Apache-2.0 | Modelo base sin cuantizar |
| Otras cuantizaciones GGUF del mismo base (Q4_K_M, Q8_0) | 30B totales / ~3B activos | no disponible | GGUF | Apache-2.0 | Mayor precision y tamano que IQ2_M |

## Limitaciones y advertencias

- La cuantizacion IQ2_M es de muy baja precision (2 bits); se espera degradacion de calidad frente al modelo base, especialmente en razonamiento y codigo complejo, aunque no hay mediciones publicadas en esta ficha.
- La model card esta parcialmente en portugues y no documenta el proceso de cuantizacion, los parametros de imatrix ni validaciones de calidad.
- Solo se declara el idioma "en"; el soporte multilingue del modelo base no esta confirmado para esta cuantizacion.
- Riesgo de alucinacion inherente al modelo base, agravado potencialmente por la baja precision.
- Sesgos conocidos: no documentados en la informacion proporcionada.
- Licencia Apache-2.0 permite uso comercial, pero los pesos pertenecen a Qwen; conviene revisar la licencia del modelo base y citar correctamente.
- No apta para produccion sin evaluacion previa: la falta de benchmarks y de validacion del autor desaconseja desplegarla en entornos criticos sin pruebas propias.
- El autor es un usuario individual (vycecrash) sin reputacion verificada en la informacion disponible; el repo tiene 375 descargas y 0 likes, lo que limita la validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/vycecrash/qwen3-coder-30b-vyce
- Modelo base: https://huggingface.co/Qwen/Qwen3-Coder-30B-A3B-Instruct
- llama.cpp: https://github.com/ggml-org/llama.cpp
