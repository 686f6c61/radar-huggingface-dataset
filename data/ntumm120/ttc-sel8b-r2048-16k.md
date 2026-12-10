# ntumm120/ttc-sel8b-r2048-16k

## Resumen

ttc-sel8b-r2048-16k es un modelo derivado de Qwen/Qwen3-8B publicado por el usuario ntumm120 en Hugging Face. Por los tags del repositorio (test-time-compression, continual-retrieval, kv-cache-selection, ttcl) se trata de un experimento de compresion en tiempo de inferencia: un ajuste fino sobre Qwen3-8B orientado a seleccionar y retener entradas de la cache KV durante la generacion, en lugar de un modelo base entrenado desde cero. El sufijo del nombre (sel8b, r2048, 16k) sugiere seleccion sobre un backbone de 8B, con una ventana de recuperacion o seleccion de 2048 y un contexto de 16 000 tokens, aunque la model card no esta disponible para confirmar estos valores.

El modelo hereda la arquitectura transformer de Qwen3-8B, un modelo denso de 8 mil millones de parametros con soporte de modo de razonamiento y contexto largo. La relevancia de esta publicacion es acotada: se trata de un artefacto de investigacion con cero descargas y cero likes en el momento de la consulta, repositorio de solo 0,2 GB (lo que descarta pesos completos en precision nativa y apunta a adaptadores o pesos parciales) y acceso restringido que exige aceptar condiciones en Hugging Face.

Dado que no hay model card, pipeline declarado ni resultados publicados, esta ficha se construye a partir de los metadatos del repositorio y de las caracteristicas conocidas del modelo base Qwen3-8B. Cualquier dato no verificable se marca explicitamente como no disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen/Qwen3-8B); tecnica de compresion en tiempo de test con seleccion de cache KV segun tags |
| Parametros totales | 8 mil millones (backbone Qwen3-8B); el repo de 0,2 GB no contiene pesos completos, previsiblemente adaptadores o pesos parciales |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | 16 000 tokens segun el sufijo del nombre (16k); no confirmado en model card |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (Qwen3-8B soporta multitud de idiomas, pero este ajuste no declara idiomas) |
| Licencia | other (acceso restringido, requiere aceptar condiciones) |
| Formato de pesos | no disponible (repo de 0,2 GB; probablemente safetensors de adaptadores o seleccion parcial) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-8B, un transformer denso de 8B parametros con atencion por cabezas de consulta agrupada y modo de razonamiento explicito mediante etiquetas think. Sobre esa base, los tags test-time-compression, continual-retrieval y kv-cache-selection indican un ajuste orientado a la gestion de la cache de claves y valores durante la inferencia: en lugar de mantener toda la cache KV de la secuencia, el modelo aprende a seleccionar que entradas conservar (probablemente las 2048 indicadas en el nombre) para mantener el rendimiento con contextos de hasta 16k tokens. Esta es una linea de trabajo habitual para reducir memoria y latencia en generacion de secuencias largas.

No hay informacion publica sobre el dataset de entrenamiento, el numero de tokens vistos, la composicion de datos ni si se emplearon tecnicas de RLHF o DPO en este ajuste concreto. Tampoco se documentan innovaciones adicionales como decodificacion especulativa o atencion lineal. El tamano del repositorio (0,2 GB) sugiere que se publican adaptadores LoRA o un subconjunto de pesos, no el modelo completo en bfloat16 (que rondaria los 16 GB), por lo que para reproducir el comportamiento habria que combinar estos pesos con el backbone Qwen3-8B original.

## Capacidades

- Generacion de texto y razonamiento: hereda las capacidades del backbone Qwen3-8B, incluido el modo de razonamiento con etiquetas think.
- Codigo y matematicas: Qwen3-8B esta entrenado para tareas de programacion y razonamiento matematico; este ajuste no documenta cambios en esas areas.
- Gestion eficiente de contexto: la tecnica de seleccion de cache KV busca mantener calidad en contextos largos (hasta 16k) con menor huella de memoria.
- Recuperacion continua: el tag continual-retrieval sugiere soporte para tareas de recuperacion de informacion a lo largo de la generacion.
- Tool calling y agentes: no disponible de forma especifica para este ajuste; el backbone Qwen3 soporta function calling, pero no hay confirmacion de que el ajuste lo preserve.
- Capacidades multilingues: no disponible para este ajuste; el backbone es multilingue.
- Vision y audio: no soportados (el backbone es solo texto).

## Casos de uso

- Investigacion en compresion de cache KV: el modelo sirve como referencia para experimentar con seleccion de entradas de cache en tareas de generacion larga, comparando calidad frente al Qwen3-8B sin compresion.
- Despliegue con memoria limitada en contextos de 16k: si la seleccion de cache funciona segun lo esperado, permitiria servir conversaciones o documentos largos en GPUs con menos VRAM que las necesarias para el backbone completo con cache completa.
- Recuperacion aumentada de documentos largos: el tag continual-retrieval apunta a escenarios de RAG donde el modelo debe retener informacion relevante a lo largo de muchos turnos o pasajes.
- Evaluacion comparativa de tecnicas de test-time compression: util como baseline en estudios academicos que midan la perdida de calidad al recortar la cache KV.
- Prototipado de asistentes de codigo con contexto extendido: reutilizando las capacidades de Qwen3-8B en generacion de codigo, con la ventaja de un contexto mas manejable en memoria.
- Reproduccion de experimentos: al ser un ajuste publico sobre un backbone conocido, permite replicar resultados de seleccion de cache sin entrenar desde cero.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible para este ajuste concreto. Como referencia, el backbone Qwen3-8B en bfloat16 requiere aproximadamente 16 GB solo para pesos, mas la cache KV; en cuantizacion de 4 bits baja a unos 5-6 GB de pesos.
- El repositorio de 0,2 GB no contiene pesos completos, por lo que la inferencia requiere descargar y combinar Qwen/Qwen3-8B.
- GPU recomendadas: no disponible de forma especifica; para el backbone, una RTX 4090 (24 GB) o A100/H100 para despliegues con contextos largos y concurrencia.
- Cabe en GPU de consumo: probablemente si, en el caso del backbone cuantizado (por ejemplo, RTX 3090/4090 con 24 GB), pero no hay confirmacion para este ajuste.
- Opciones de despliegue: no disponible; al ser un ajuste sobre Qwen3-8B, seria compatible con vLLM, llama.cpp, Ollama o TGI solo si los pesos son convertibles a esos formatos, lo cual no se documenta.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ttc-sel8b-r2048-16k | 8B (backbone) | 16k (segun nombre) | Compresion de cache KV en test time | other, acceso restringido | Gated en Hugging Face |
| Qwen/Qwen3-8B | 8B | 32k nativo (ampliable) | Modelo base denso con modo de razonamiento | Apache 2.0 (segun model card del backbone) | Publico |
| Llama 3.1 8B | 8B | 128k | Modelo base denso | Licencia comunitaria Llama | Publico con aceptacion |
| Mistral 7B | 7B | 32k | Modelo base denso | Apache 2.0 | Publico |

La comparativa se limita al backbone y a alternativas de tamano similar; no hay datos de rendimiento de este ajuste que permitan una comparacion cuantitativa.

## Limitaciones y advertencias

- Ausencia total de model card: no se documentan datos de entrenamiento, evaluacion ni uso previsto, lo que impide validar el comportamiento real del ajuste.
- Acceso restringido: requiere aceptar condiciones en Hugging Face; la licencia "other" puede imponer restricciones adicionales para uso comercial que no se detallan.
- Repositorio de 0,2 GB: no contiene pesos completos; es probable que solo incluya adaptadores o pesos parciales, lo que complica el despliegue directo.
- Riesgo de alucinacion: heredado del backbone Qwen3-8B, sin evaluacion especifica para este ajuste.
- Sesgos: no documentados; se heredan los del dataset de entrenamiento original de Qwen3.
- Idiomas: no declarados; el ajuste podria degradar el multilingueismo del backbone.
- Tecnica experimental: la seleccion de cache KV puede degradar la calidad en tareas que requieren atender a informacion descartada, especialmente con contextos cercanos al limite de 16k.
- Sin soporte comunitario: cero descargas y cero likes en el momento de la consulta; no hay issues ni discusiones que ayuden a resolver problemas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ntumm120/ttc-sel8b-r2048-16k
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
