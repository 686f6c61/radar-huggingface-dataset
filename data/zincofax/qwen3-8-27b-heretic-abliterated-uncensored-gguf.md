# Zincofax/Qwen3.8-27B-Heretic-Abliterated-Uncensored-GGUF

## Resumen

Qwen3.8-27B RVN Heretic Abliterated Uncensored es una variante "abliterada" del modelo Qwen3.8-27B de Alibaba Qwen, publicada por el usuario Zincofax en formato GGUF para llama.cpp. El proceso de abliteracion elimina quirurgicamente el comportamiento de rechazo (refusal) del modelo base mediante la tecnica ARA (Arbitrary-Rank Ablation) implementada en la herramienta heretic, aplicada en tres pasadas sucesivas: una por el autor original Tim Rohrbaugh y dos adicionales por Zincofax sobre el checkpoint intermedio.

El modelo conserva la arquitectura hibrida del Qwen3.8 original: 64 capas que combinan 16 capas de atencion estandar con 48 capas de Gated DeltaNet (atencion lineal), 27B parametros totales, ventana de contexto de 262.144 tokens y un vocabulario de 248.320 entradas. La refinacion RVN reduce los rechazos de 3/100 a 0-1/100 manteniendo una divergencia KL de 0.0085 respecto al modelo base, lo que indica un dano comportamental bajo en prompts benignos.

Es relevante para desarrolladores e investigadores que necesitan un modelo de gran contexto sin guardrails de rechazo para escritura creativa, roleplay o generacion sin censura, con la advertencia de que se trata de un artefacto derivado de un modelo base cuya existencia y especificaciones no pueden verificarse de forma independiente en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_5_text (familia Qwen3.8), hibrida Gated DeltaNet |
| Parametros totales | 26.895.998.464 (~27B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens (262K) |
| Tipos de cuantizacion | GGUF (familia multilingual y legacy RVN; no se detallan los niveles Q concretos) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); repo con transformers y safetensors como tags |

Otros datos tecnicos: hidden size 5120, 64 capas (16 de atencion estandar + 48 de Gated DeltaNet), 24 cabezas de atencion, 4 cabezas KV (GQA), head_dim 256, vocabulario 248.320. Tamano del repo: 1645,3 GB. Los ficheros base excluyen MTP/NextN; los ficheros `*-mtp.gguf` incluyen la cabeza draft MTP oficial de Qwen3.8.

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen3.8-27B base: un transformer hibrido que intercala 16 capas de atencion completa con 48 capas de Gated DeltaNet, un mecanismo de atencion lineal con estado recurrente que reduce el coste computacional en contextos largos. Usa GQA con 24 cabezas de query y 4 de key/value, head_dim de 256 y un vocabulario de 248.320 tokens. La ventana de contexto alcanza 262.144 tokens.

El entrenamiento original del modelo base no se documenta en la informacion proporcionada (numero de tokens, composicion del dataset, fases de RLHF/DPO: no disponibles). Lo que si se documenta es el post-entrenamiento de abliteracion: la tecnica ARA trata la eliminacion del rechazo como un problema de optimizacion matricial. Para cada modulo objetivo (out-projection de atencion y down-projection de MLP) se recogen activaciones sobre prompts benignos y daninos, y un optimizador LBFGS reescribe la matriz de pesos para preservar las salidas benignas (KL bajo), acercar las salidas daninas a la variedad de salidas benignas (via distancias k-NN) y alejarlas de las salidas daninas originales (sobrecorreccion). El proceso se aplico tres veces: una por trohrbaugh (KL 0.0535, rechazos 3/100) y dos pasadas adicionales por Zincofax con parametros start 26, end 56, preserve 0.9432, steer 0.0009, overcorrect 0.5038, neighbor 10, resultando en KL 0.0085 y 0-1/100 rechazos. Los ficheros `*-mtp.gguf` incorporan la cabeza draft MTP para decodificacion especulativa.

## Capacidades

- Generacion de texto conversacional y de formato largo con contexto de hasta 262K tokens.
- Razonamiento de multiples pasos y generacion de codigo (heredados del modelo base, sin benchmarks publicados en esta ficha).
- Tool calling / function calling: la model card indica que todos los artefactos multilingual pasaron una prueba real de tool-call y control de thinking compatible con OpenAI por fichero.
- Control de modo thinking mediante las etiquetas think del template de chat oficial de Qwen3.8.
- Roleplay y escritura creativa sin censura, proposito declarado del modelo.
- Generacion sin guardrails de rechazo en las categorias steeradas durante la abliteracion (0-1/100 rechazos medidos).
- Decodificacion especulativa mediante la cabeza MTP embebida en los ficheros `*-mtp.gguf`.
- Capacidades multilingues: no disponibles como lista explicita, aunque existen artefactos etiquetados como multilingual.

## Casos de uso

- Escritura creativa y narrativa sin restricciones: el modelo mantiene el conocimiento del Qwen3.8 base pero no rechaza tematicas adultas o controvertidas, lo que lo hace adecuado para novela, guion y ficcion de genero con contenido sensible.
- Roleplay de personajes en produccion: con 262K de contexto puede mantener historiales de conversacion muy largos y fichas de personaje extensas sin truncar, y el control de thinking permite separar razonamiento interno de respuesta visible.
- Investigacion sobre alineacion y seguridad: util como artefacto para estudiar el efecto de la abliteracion ARA sobre el comportamiento de rechazo, con metricas KL y tasas de refusal documentadas para comparar contra el modelo base.
- Generacion de codigo en pipelines internos: soporta tool calling compatible con OpenAI y puede integrarse en flujos de CI/CD o asistentes de codigo donde no se requieran guardrails conversacionales.
- Procesamiento de documentos largos: la ventana de 262K permite resumir, extraer y reescribir contratos, informes o bases de codigo extensas en una sola pasada con llama.cpp.
- Despliegue local en hardware de consumo: al distribuirse en GGUF, puede ejecutarse con llama.cpp u Ollama en equipos con GPU consumer, sin depender de APIs externas ni de filtros del proveedor.
- Generacion de datos sinteticos sin censura: util para crear datasets de entrenamiento o evaluacion en dominios donde los modelos alineados se niegan a generar ejemplos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente reporta metricas del proceso de abliteracion:

| Metrica | Modelo fuente (heretic-ara) | RVN (este modelo) |
|---|---|---|
| Divergencia KL vs. base | 0.0535 | 0.0085 |
| Rechazos en 100 prompts daninos | 3/100 | 0-1/100 |

## Requisitos de hardware

- VRAM estimada: no disponible de forma exacta al no detallarse los niveles de cuantizacion. Como referencia orientativa para un modelo de ~27B en GGUF, las cuantizaciones de 4 bits suelen requerir del orden de 16-18 GB y las de 8 bits del orden de 28-30 GB, pero estas cifras no las proporciona la model card y deben verificarse con los ficheros concretos.
- GPU recomendadas: no disponible en la informacion proporcionada. Para contexto completo de 262K se necesita memoria adicional para la cache KV, que en atencion hibrida con DeltaNet es menor que en un transformer puro pero no se cuantifica en la ficha.
- GPU consumer: plausible en tarjetas con 24 GB o mas en cuantizaciones bajas, pero sin confirmacion del autor.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama y cualquier runtime compatible con GGUF; los tags incluyen endpoints_compatible y transformers.
- Latencia y throughput: no disponibles. Los ficheros `*-mtp.gguf` permiten decodificacion especulativa con la cabeza draft MTP, lo que puede aumentar el throughput, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Zincofax/Qwen3.8-27B-Heretic-Abliterated-Uncensored (este) | ~27B | 262K | Apache-2.0 | GGUF | Abliteracion ARA triple, KL 0.0085, 0-1/100 rechazos |
| trohrbaugh/Qwen3.8-27B-heretic-ara | ~27B | 262K | Apache-2.0 | no disponible | Abliteracion ARA simple, KL 0.0535, 3/100 rechazos |
| Qwen/Qwen3.8-27B (base) | ~27B | 262K | Apache-2.0 | safetensors | Modelo original con guardrails intactos |
| Otras variantes abliteradas de la familia Qwen3 | no disponible | no disponible | no disponible | no disponible | No hay datos en la informacion proporcionada |

## Limitaciones y advertencias

- El modelo tiene los guardrails de rechazo reducidos por diseno; no es apto para todas las audiencias y el autor lo restringe explicitamente a mayores de 18 anos para investigacion, escritura creativa y roleplay.
- Riesgo elevado de generar contenido danino, ilegal o sensible sin advertencia; la responsabilidad legal recae en el desplegador.
- La abliteracion puede degradar sutilmente capacidades no relacionadas con el rechazo; la KL de 0.0085 es baja pero no nula.
- Riesgo de alucinacion inherente al modelo base, no cuantificado en la informacion disponible.
- Idiomas soportados no documentados de forma explicita.
- El repo tiene 0 descargas y 0 likes en el momento de la ficha, y un tamano de 1645,3 GB que incluye ficheros legacy; conviene verificar la integridad y procedencia de cada artefacto antes de usarlo en produccion.
- La existencia del modelo base Qwen3.8-27B y sus especificaciones no pueden contrastarse con fuentes independientes en la informacion proporcionada.
- Licencia Apache-2.0 permite uso comercial, pero las clausulas de responsabilidad del autor y las leyes locales sobre contenido generado siguen aplicando.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Zincofax/Qwen3.8-27B-Heretic-Abliterated-Uncensored-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Fuente de abliteracion ARA: https://huggingface.co/trohrbaugh/Qwen3.8-27B-heretic-ara
- Herramienta heretic (implementacion de ARA): https://github.com/p-e-w/heretic
