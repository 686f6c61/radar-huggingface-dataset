# steampunque/Qwen3.8-27B-MP-GGUF

## Resumen

Qwen3.8-27B-MP-GGUF es una cuantizacion de precision mixta en formato GGUF del modelo Qwen3.8-27B de Qwen, publicada por el usuario steampunque. El modelo base es un transformer denso con capacidad de vision, entrenado con tecnicas de aprendizaje por refuerzo, que el autor describe como un modelo RL denso de 27.320.697.856 parametros. La cuantizacion emplea niveles Q4_K y Q5_K en funcion de la capa, con tipos Q6_K para el tensor de salida y Q4_K para los embeddings, buscando un equilibrio entre tamano de fichero (34,3 GB en el repositorio) y calidad.

La relevancia de esta ficha radica en que proporciona una via de despliegue local para un modelo de 27B con vision y razonamiento, optimizada para GPUs de consumo (el autor reporta pruebas en configuraciones de 2x y 3x RTX 4070). El modelo incluye una capa MTP (multi-token prediction) en la capa 64 que permite decodificacion especulativa con aceleraciones cercanas a 2x, y el autor documenta un PPL de 7,3 frente a 7,2 de la cuantizacion Q4_K_M estandar, con un conjunto de pruebas de razonamiento que el autor reporta como 100% de acierto con muestreo greedy.

La ficha se centra en los datos disponibles en la model card y en los metadatos del Hub; no se dispone de informacion sobre el entrenamiento del modelo base ni de resultados de benchmarks publicos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con capa MTP (multi-token prediction); el autor lo describe como modelo RL denso con vision |
| Parametros totales | 27.320.697.856 (segun metadatos del Hub) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la model card; las pruebas de rendimiento del autor cubren hasta 240k+ tokens de contexto (NKV) |
| Tipos de cuantizacion | GGUF con precision mixta: Q4_K y Q5_K por capa, Q6_K en tensor de salida, Q4_K en embeddings; el autor indica que todas las cuantizaciones son K para evitar procesamiento lento en CPU o GPUs antiguas |
| Idiomas soportados | No disponibles en los metadatos; el autor comenta que el PPL reducido frente a las series Qwen 3.5/3.6 podria implicar un entrenamiento mas intensivo en ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con fichero mmproj para vision) |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-27B es un transformer denso de 27,3 mil millones de parametros con capacidad de vision, segun la model card. La cuantizacion de steampunque define una tabla de tipos por capa (`LAYER_TYPES` con 65 capas, de la 0 a la 64) que asigna Q5_K a las capas iniciales (0-1), Q4_K con distintas combinaciones de bits a las capas intermedias (2-58), Q5_K a las capas 59-62, Q6_K a la capa 63 y Q4_K a la capa 64, que corresponde a la capa MTP `nextn`. Los flags de conversion incluyen `--token-embedding-type Q4_K`, `--output-tensor-type Q6_K` y `--layer-types-high`.

El autor indica que la cuantizacion se optimizo para aproximadamente Q4_K_M bpw y que se evaluo con un conjunto curado de prompts de razonamiento, obteniendo un 100% de acierto con muestreo greedy determinista, sin sobrepensamiento ni bucles de repeticion. La version actualizada del 22 de agosto de 2026 reduce el minimo de cuantizacion por capa a Q4_K para disminuir la perdida de entropia. El modelo incluye la capa MTP de la capa 64; si no se usa MTP, el cargador emite avisos sobre tensores no utilizados en la capa 64 pero el modelo funciona correctamente.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en el modelo base. La model card menciona que el modelo parece entrenado para decidir por si mismo si realiza un bloque de razonamiento (etiquetas think), prefijando la respuesta con un bloque vacio cuando considera el prompt facil.

## Capacidades

- Generacion de texto y razonamiento: el modelo decide autonomamente si activar el bloque de razonamiento (etiquetas think) segun la dificultad del prompt.
- Capacidad de vision: el modelo base es vision capable y se usa junto con las capas del proyector multimedia (fichero mmproj disponible en el repositorio) para procesar imagenes y texto y generar texto.
- Codigo: el autor reporta pruebas con prompts de codigo (menciona humaneval) con razonamiento desactivado y velocidades de generacion de hasta 70 tps en 2x RTX 4070.
- Razonamiento multi-paso: el autor reporta ausencia de sobrepensamiento y de bucles de repeticion en el conjunto de pruebas.
- Decodificacion especulativa: soporte de MTP embebido y de draft convencional (Qwen3 0.6B), aunque el autor no recomienda el draft convencional por ineficiencia de memoria de contexto.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue local en estaciones de trabajo con multiples GPUs de consumo: el autor reporta inferencia funcional en configuraciones de 2x y 3x RTX 4070 con velocidades de 23-70 tps segun el modo, lo que permite usar el modelo en entornos sin acceso a GPUs de datacenter.
- Procesamiento de imagenes y texto en local: gracias al fichero mmproj y a la capacidad de vision del modelo base, se pueden construir pipelines de analisis de documentos o imagenes con generacion de texto asociada sin depender de APIs externas.
- Generacion de codigo asistida con razonamiento desactivable: el autor reporta 70 tps en prompts de codigo con razonamiento apagado en 2x RTX 4070, adecuado para asistentes de codigo interactivos donde la latencia importa.
- Razonamiento con contexto largo: las pruebas del autor cubren contextos de hasta 240k+ tokens (NKV) con Q8_0, lo que permite tareas de resumen o analisis de documentos extensos.
- Aceleracion mediante decodificacion especulativa con MTP: el autor reporta casi 2x de velocidad con ND=2 (tamano de bloque de draft 3) respecto a la inferencia sin especulacion, util para servir el modelo con mayor throughput en produccion.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye datos de PPL (7,3 para Q4_E_H frente a 7,2 para Q4_K_M) que permiten a desarrolladores evaluar el compromiso entre tamano y calidad antes de adoptar la cuantizacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye datos de perplejidad (PPL) y velocidades de generacion del autor:

| Cuantizacion | Tamano | PPL | Comentario |
|---|---|---|---|
| Q4_K_M | 16,8e9 | 7,2 | Q4_K_M con embedding y salida por defecto + capa MTP (~0,3B) |
| Q4_E_H | 16,8e9 | 7,3 | Cuantizacion hibrida con embedding Q4_K, salida Q6_K + capa MTP (~0,3B) |

Rendimiento de generacion reportado por el autor (sin MTP ni mmproj, 2x 4070, 1 RPC):

| Cuantizacion | QKV | NKV | ND | gen tps | Comentario |
|---|---|---|---|---|---|
| Q4_E_H | F16 | 90k+ | 0 | 24 | |
| Q4_E_H | Q8_0 | 140k+ | 0 | 23 | |
| Q4_E_H | F16 | 16k | 4 | 43 | prompt de razonamiento |
| Q4_E_H | F16 | 16k | 3 | 45 | |
| Q4_E_H | F16 | 16k | 2 | 40 | |
| Q4_E_H | F16 | 16k | 4 | 70 | prompt de codigo, razonamiento apagado |

Rendimiento con MTP y sin mmproj, 3x 4070 (2 RPC):

| Cuantizacion | QKV | NKV | ND | gen tps | Comentario |
|---|---|---|---|---|---|
| Q4_E_H | F16 | 200k+ | 0 | 24 | goldcoin |
| Q4_E_H | F16 | 200k+ | 1 | 36 | |
| Q4_E_H | F16 | 200k+ | 2 | 44 | |
| Q4_E_H | F16 | 200k+ | 0 | 24 | humaneval |
| Q4_E_H | F16 | 200k+ | 1 | 38 | |
| Q4_E_H | F16 | 200k+ | 2 | 46 | |
| Q4_E_H | F16 | 190k+ | 3 | 50 | target rollback ND=4 max |
| Q4_E_H | F16 | 190k+ | 4 | 56 | |
| Q4_E_H | Q8_0 | 240k+ | 2 | 47 | |

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 34,3 GB en total, pero el autor reporta que la cuantizacion Q4_E_H pesa 16,8e9 bytes (~16,8 GB) en pesos, a lo que hay que sumar la cache KV y los buffers de rollback. El autor indica que la capacidad de rollback necesaria para la especulacion aumenta los requisitos de VRAM.
- GPUs recomendadas: el autor ha probado el modelo en configuraciones de 2x y 3x RTX 4070. No hay datos de rendimiento en A100, H100 u otras GPUs de datacenter.
- Cabe en GPU de consumo: si, segun las pruebas del autor, en configuraciones multi-GPU de RTX 4070 (2x y 3x).
- Opciones de despliegue: formato GGUF, compatible con llama.cpp y derivados como Ollama. El autor menciona el uso de RPC para la inferencia distribuida entre GPUs. No se mencionan vLLM ni TGI.
- Latencia y throughput: segun las tablas del autor, 23-70 tps en 2x 4070 sin MTP y 24-56 tps en 3x 4070 con MTP, dependiendo del contexto, la cuantizacion de KV y el tamano de bloque de draft (ND). El autor indica que ND=2 (draft batch size 3) es un buen ajuste general, con casi 2x de velocidad frente a no especular.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-MP-GGUF (esta ficha) | 27,3B | No disponible (pruebas hasta 240k+ NKV) | PPL 7,3 (Q4_E_H) | Apache 2.0 | GGUF en Hugging Face |
| Qwen/Qwen3.8-27B (modelo base) | 27,3B | No disponible | No disponible | Apache 2.0 | Pesos originales en Hugging Face |
| Qwen3 0.6B (draft convencional) | 0,6B | No disponible | Usado como draft para especulacion | No disponible | No disponible |

No se dispone de datos de benchmarks publicos del modelo base ni de otros modelos comparables de la misma categoria en la informacion proporcionada. La comparativa se limita al modelo base y al draft mencionado por el autor.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; el autor sugiere que el PPL mas bajo frente a las series Qwen 3.5/3.6 podria indicar un entrenamiento mas intensivo en ingles, lo que podria implicar un sesgo linguistico hacia el ingles.
- Riesgo de alucinacion: no se han publicado evaluaciones especificas; el autor reporta ausencia de bucles de repeticion y de sobrepensamiento en su conjunto de pruebas, pero no es una evaluacion de alucinacion.
- Limitaciones de contexto o idioma: no hay datos oficiales de longitud de contexto maxima del modelo base; las pruebas del autor cubren hasta 240k+ tokens de NKV con Q8_0. Los idiomas soportados no estan documentados en los metadatos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda verificar la licencia del modelo base Qwen/Qwen3.8-27B, ya que la cuantizacion hereda sus condiciones.
- Caveats para produccion: la decodificacion especulativa requiere cargar el contexto con capacidad de rollback, lo que incrementa la VRAM necesaria; el autor no recomienda el draft convencional (Qwen3 0.6B) por ineficiencia de memoria de contexto frente al MTP embebido. Si no se usa MTP, el cargador emite avisos sobre tensores no utilizados en la capa 64. El modelo decide autonomamente si activar el bloque de razonamiento, lo que puede afectar la previsibilidad de la latencia en produccion. La cuantizacion es una modificacion de terceros (steampunque) y no esta respaldada oficialmente por Qwen.

## Enlaces

- Repositorio Hugging Face de la cuantizacion: https://huggingface.co/steampunque/Qwen3.8-27B-MP-GGUF
- Modelo base Qwen3.8-27B: https://huggingface.co/Qwen/Qwen3.8-27B
