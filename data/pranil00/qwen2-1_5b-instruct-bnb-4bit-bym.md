# pranil00/Qwen2-1_5B-Instruct-bnb-4bit-BYM

## Resumen

`pranil00/Qwen2-1_5B-Instruct-bnb-4bit-BYM` es un modelo derivado de Qwen2-1.5B-Instruct publicado por el usuario pranil00 en Hugging Face. No se trata de un modelo entrenado desde cero, sino de una ablacion de rangos arbitrarios (Arbitrary-Rank Ablation, ARA) aplicada sobre los pesos base de Qwen2-1.5B-Instruct, con el objetivo declarado de eliminar los mecanismos de rechazo (refusal removal o "abliteration"). El modelo se ha generado de forma autonoma mediante la herramienta Break Your Model (BYM), un pipeline open source del mismo autor.

La relevancia de esta ficha es acotada: el modelo tiene 0 descargas y 0 likes en el momento de la consulta, el repositorio ocupa 0.1 GB y la model card es extremadamente escueta. Se trata, por tanto, de un artefacto de investigacion en seguridad de IA mas que de un modelo listo para produccion. La informacion disponible sobre arquitectura interna, datos de entrenamiento o evaluacion es practicamente nula mas alla de lo que se deduce del modelo base.

El interes tecnico reside en el proceso de ablacion: la tecnica ARA modifica las direcciones de activacion asociadas al comportamiento de rechazo en un transformer, preservando el resto de capacidades. El resultado es un modelo que responde a peticiones que el modelo original rechazaria, lo que lo hace util para estudiar alineacion, robustez de salvaguardas y evaluacion de riesgos, pero tambien potencialmente peligroso si se usa sin supervision.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen2-1.5B-Instruct); ablacion ARA sobre pesos base |
| Parametros totales | 1.500 millones (aproximado, heredado del modelo base Qwen2-1.5B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Qwen2-1.5B soporta 32.768 tokens, dato no confirmado para este derivado) |
| Tipos de cuantizacion | El identificador del repo indica `bnb-4bit` (bitsandbytes 4-bit); el repo contiene safetensors |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 0.1 GB, coherente con cuantizacion 4-bit) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2-1.5B-Instruct, un transformer decoder-only con atencion causal estandar, normalizacion RMSNorm, activacion SwiGLU y embeddings rotatorios (RoPE). Sobre esos pesos, la herramienta Break Your Model aplica una ablacion de rangos arbitrarios (ARA): se identifican direcciones en el espacio de activaciones correlacionadas con el comportamiento de rechazo y se proyectan fuera de la matriz de pesos correspondiente, de modo que el modelo pierde la tendencia a declinar peticiones sin reentrenar.

No hay informacion disponible sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO en este derivado; se hereda lo que el modelo base Qwen2-1.5B-Instruct incorpora (SFT y preferencias segun la documentacion oficial de Qwen, no verificable aqui). La model card menciona que el proceso se ejecuto en Apple Silicon con backend Metal (`mps`), lo que sugiere que la ablacion se realizo en hardware de consumo y que el resultado se exporto en 4-bit bitsandbytes.

## Capacidades

- Generacion de texto y conversacion multi-turno, heredadas de Qwen2-1.5B-Instruct.
- Razonamiento basico y respuesta a instrucciones en el rango de 1.5B parametros.
- Generacion de codigo y matematicas simples, limitada por el tamano del modelo.
- Eliminacion de rechazos: el modelo no aplica las salvaguardas conversacionales del original, lo que es su rasgo definitorio.
- Soporte de tool calling y function calling: no confirmado para este derivado; el modelo base lo soporta parcialmente.
- Capacidades de agente y razonamiento multi-paso: no confirmado.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- No se documentan modos especiales (thinking, vision, audio).

## Casos de uso

- Investigacion en seguridad y alineacion: el modelo sirve para estudiar como se comporta un transformer cuando se eliminan las direcciones de rechazo, comparando respuestas con el modelo original en un banco de prompts controlado.
- Evaluacion de robustez de salvaguardas: util para medir la eficacia de filtros externos (clasificadores de contenido, moderacion) frente a un modelo que no declina peticiones por si mismo.
- Pruebas de red teaming: permite generar respuestas a prompts que el modelo base rechazaria, dentro de un entorno aislado y con supervision, para identificar fallos en pipelines de seguridad.
- Docencia y demostraciones: ejemplo practico de ablacion de pesos y de los limites de las tecnicas de alineacion basadas en preferencias.
- Experimentos de interpretabilidad: analisis de las direcciones de activacion eliminadas y su efecto en la representacion interna del modelo.
- Despliegue en hardware de consumo: al estar cuantizado en 4-bit y pesar 0.1 GB, puede ejecutarse en portatiles y equipos con GPU modesta para pruebas rapidas.
- Generacion de texto creativo sin restricciones en entornos de investigacion controlados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 1-1.5 GB con cuantizacion 4-bit (pesos de 0.1 GB mas overhead de activaciones y cache KV); en fp16 serian aproximadamente 3 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; RTX 3060, RTX 4060, RTX 4090, A100 y H100 son sobradas para este tamano.
- Cabe en GPU de consumo: si, practicamente en cualquier GPU moderna e incluso en CPU.
- Opciones de despliegue: llama.cpp, Ollama, vLLM, TGI y transformers con bitsandbytes. El autor menciona ejecucion en Apple Silicon con Metal (`mps`).
- Latencia y throughput estimados: no disponibles; por el tamano (1.5B en 4-bit) se espera una latencia de decenas de milisegundos por token en GPU de consumo, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| pranil00/Qwen2-1_5B-Instruct-bnb-4bit-BYM | ~1.5B | no disponible | Apache 2.0 | Derivado abliterado, 0 descargas, sin benchmarks |
| Qwen2-1.5B-Instruct (original) | 1.5B | 32.768 tokens (segun documentacion de Qwen) | Apache 2.0 | Modelo base con salvaguardas intactas y evaluacion publica |
| Qwen2.5-1.5B-Instruct | 1.5B | 32.768 tokens (segun documentacion de Qwen) | Apache 2.0 | Generacion posterior, mejor rendimiento general |
| Llama-3.2-1B-Instruct | 1.2B | 128.000 tokens (segun documentacion de Meta) | Llama 3.2 Community License | Alternativa de tamano similar con licencia mas restrictiva |

## Limitaciones y advertencias

- El modelo ha sido modificado deliberadamente para eliminar los rechazos; puede generar contenido danino, ilegal o inseguro si se usa sin filtros externos.
- Riesgo elevado de alucinacion y de respuestas incorrectas por el tamano reducido (1.5B) y por la perdida de capacidades que puede introducir la ablacion.
- No hay evaluacion publicada: se desconoce en que medida la ablacion degrada razonamiento, codigo o matematicas.
- Idiomas soportados no documentados; el comportamiento multilingue puede diferir del modelo base.
- Licencia Apache 2.0 permite uso comercial, pero el uso responsable recae en el desplegador; no hay garantias del autor.
- Modelo sin descargas ni validacion de la comunidad: no hay evidencia de que funcione correctamente fuera del entorno del autor.
- No debe desplegarse en produccion orientada a usuarios finales sin moderacion externa y supervision humana.
- La model card no documenta sesgos conocidos; se heredan los del modelo base, no medidos en este derivado.

## Enlaces

- Hugging Face: https://huggingface.co/pranil00/Qwen2-1_5B-Instruct-bnb-4bit-BYM
- Herramienta Break Your Model: https://github.com/PranilShah-08/break-your-model
- Modelo base Qwen2-1.5B-Instruct: https://huggingface.co/Qwen/Qwen2-1.5B-Instruct (referencia, no enlazado en la informacion proporcionada)
