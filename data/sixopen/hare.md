# SixOpen/HARE

## Resumen
HARE (Hybrid Attention Recurrence Embeddings) es un modelo de embeddings desarrollado por SixOpen que anade estado recurrente persistente a codificadores preentrenados de texto y multimodales. Su propuesta central es procesar flujos arbitrariamente largos con un estado recurrente de tamano fijo y un coste de computo constante por bloque, sin necesidad de recodificar el prefijo completo cada vez que llega contenido nuevo, como ocurre en los modelos de embeddings clasicos, que son sin estado.

El modelo parte del backbone Alibaba-NLP/gte-modernbert-base (192,7 M de parametros, 22 capas, 768 dimensiones) y le anade una rama paralela de recurrencia con regla delta con compuerta generalizada basada en Householder paralelo en las 22 capas. El estado recurrente ocupa 1,48 MB serializado en BF16 (2,92 MB en runtime FP32) para Text HARE, y puede guardarse, transferirse o bifurcarse en ficheros `.hare` portables. El repositorio ocupa 1,6 GB y cuenta con 202 descargas y 3 likes en Hugging Face.

Es relevante ahora porque ataca un cuello de botella concreto: la busqueda semantica sobre documentos que evolucionan, sesiones de codigo por turnos o flujos multimedia continuos. Segun los resultados publicados, la variante en modo stream supera a la codificacion offline con late chunking del modelo base, sin recodificar el prefijo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | HARE sobre ModernBERT: 14 capas de atencion local sliding-window y 8 capas de atencion global, mas una rama paralela de recurrencia con regla delta con compuerta generalizada (Householder) en las 22 capas |
| Parametros totales | 192,7 M (Text HARE) |
| Parametros activos | No es un modelo MoE; no aplica |
| Longitud de contexto | Ventana nativa del backbone GTE-ModernBERT-base; el protocolo de streaming permite procesar flujos arbitrariamente largos con estado recurrente de tamano fijo. La cifra exacta de ventana nativa no se especifica en la model card |
| Tipos de cuantizacion | No disponible (el estado recurrente se documenta en BF16 y FP32; no se listan cuantizaciones del modelo) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Pesos para `transformers` (requiere `custom_code`); el repo pesa 1,6 GB. No se indica el formato de fichero concreto de los pesos |

## Arquitectura y entrenamiento
HARE conserva intactas todas las capas de atencion local sliding-window y global del backbone preentrenado y anade, en paralelo a cada una, una rama recurrente con regla delta con compuerta generalizada. Dentro de cada bloque, el estado saliente se actualiza con los valores de los tokens actuales, mientras que la residual que se suma al transformer lee unicamente el estado entrante de los bloques previos (se fija `v = 0` durante la lectura). Cuando `past_state=None`, esta lectura es cero mientras el estado saliente sigue almacenandose en cache, lo que preserva el comportamiento del backbone preentrenado sobre entradas aisladas y condiciona los bloques de continuacion en flujos largos.

La rama recurrente usa 8 cabezas de 64 dimensiones con inicializacion de cabezas de decaimiento lento. Ademas, incorpora una proyeccion de tokens Matryoshka de 128 dimensiones para interaccion tardia compacta y un `SaliencePooler` opcional para puntuacion de un solo vector a nivel de bloque. El estado recurrente por flujo activo tiene tamano fijo: 1,48 MB serializados en BF16 y 2,92 MB en runtime FP32 para Text HARE (1,60 MB y 3,17 MB respectivamente para HARE-Omni). El coste por bloque es constante y el procesamiento secuencial completo es O(N) en numero de pasos por bloque, sin recodificar el prefijo.

No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon RLHF o DPO. Si se documentan protocolos de evaluacion en modo streaming con bloques de 256 tokens, con separacion de entidades objetivo D entre 512 y 4.096 tokens, y un modo offline con late chunking sobre el documento completo.

## Capacidades
- Generacion de embeddings de texto con representaciones contextualizadas en modo streaming mediante estado recurrente persistente.
- Busqueda semantica y recuperacion de texto (`text-retrieval`) sobre documentos o flujos que crecen de forma incremental.
- Interaccion tardia en 128 dimensiones mediante proyeccion Matryoshka, y puntuacion de un unico vector por bloque con `SaliencePooler`.
- Procesamiento multimodal: la variante HARE-Omni cubre flujos de video (H.264 + AAC en fMP4) y audio, segun los casos de uso que se describen.
- Gestion de estado portable: ficheros `.hare` en BF16 que se pueden guardar, transferir, fusionar entre historias, suprimir de forma selectiva o bifurcar entre continuaciones candidatas.
- Capacidad de bifurcacion especulativa: un estado de prefijo puede compartirse entre multiples continuaciones sin recodificar la conversacion comun.
- Indexacion progresiva: se procesan piezas de texto en orden o desorden, y bytes parciales de video y audio segun llegan.
- Compatible con `transformers` (`feature-extraction`) y requiere `custom_code` para cargar el modelo.
- No se documenta soporte de tool calling, function calling, agentes o modo de razonamiento (thinking) en la informacion disponible; el modelo es un codificador de embeddings, no un generador.

## Casos de uso
- Memoria de agentes de uso de ordenador: HARE se coloca delante de modelos VLM abiertos o cerrados sobre video de escritorio y voz continuos; el filtrado por cambio de embedding permite saltar llamadas redundantes al VLM en frames inactivos y recuperar estado de interfaz fuera de pantalla de turnos anteriores sin recodificar historiales crecientes de capturas.
- Memoria de agentes de programacion multi-turno: segun la model card, transporta el historial de depuracion entre turnos con un 41,8x mas rapido en el turno final a 16K tokens frente a la reproduccion completa del prefijo en SWE-bench, y bifurca un unico estado de prefijo entre 50 parches candidatos con un 55,6x de aceleracion sin recodificar la conversacion compartida.
- Busqueda progresiva antes de completar descargas: indexa piezas de texto secuenciales o fuera de orden y flujos de bytes parciales de video H.264 + AAC, de modo que el cliente puede detener la descarga en cuanto encuentra una coincidencia sin almacenar el fichero completo.
- Transferencia de contexto sin texto en claro: los ficheros `.hare` en BF16 comprimen el historial del flujo en un estado de tamano fijo que puede transmitirse sin el prefijo textual, fusionarse entre historias o suprimirse de forma selectiva; util para entornos con restricciones de privacidad o ancho de banda.
- Condicionamiento entre modalidades: el ejemplo documentado lleva una descripcion textual previa como estado a un flujo de video sin audio, aportando contexto semantico al etiquetado o recuperacion sobre el video.
- Atencion al cliente sobre conversaciones e historiales que crecen: al mantener un estado recurrente fijo por sesion activa, la indexacion y recuperacion de turnos anteriores no exige recodificar todo el historial, con un coste de computo constante por bloque.
- Analisis de documentos largos en regimen offline: la variante con late chunking sobre el documento completo alcanza nDCG@10 de 95,05 de media macro en los cuatro benchmarks de recuperacion evaluados, adecuada para indexacion por lotes.

## Benchmarks y rendimiento

Recuperacion causal en streaming (460 documentos largos, bloques de 256 tokens, nDCG@10). `D=4096 Avg` promedia SummScreenFD, GovReport y Qasper con separacion de 4.096 tokens (16 bloques):

| Metodo | Protocolo | Wiki Anaphora | SummScreenFD | GovReport | Qasper | Macro Avg | D=4096 Avg |
|---|---|---:|---:|---:|---:|---:|---:|
| GTE-ModernBERT-base (`overlap64`) | Stream online | 82,51 | 66,22 | 91,88 | 70,36 | 77,74 | -- |
| HARE (`reset`, sin estado) | Stream online | 84,85 | 69,47 | 93,09 | 65,55 | 78,24 | 70,59 |
| HARE (estado barajado) | Control de estado | 84,54 | 69,20 | 93,70 | 66,01 | 78,36 | 70,72 |
| HARE (`overlap64`) | Stream online | 86,72 | 72,21 | 94,14 | 70,43 | 80,88 | 73,46 |
| HARE (`stream_carry`, mean pool) | Stream online | 92,52 | 79,46 | 95,90 | 76,04 | 85,98 | 79,68 |
| HARE (`stream_carry`, salience pool) | Stream online | 92,15 | 78,48 | 95,54 | 74,41 | 85,15 | 79,23 |
| GTE-ModernBERT-base (late chunking offline) | Documento completo offline | 86,44 | 72,34 | 95,89 | 68,20 | 80,72 | -- |
| HARE (late chunking offline) | Documento completo offline | 94,00 | 96,80 | 98,82 | 90,58 | 95,05 | 93,85 |

Segun la model card, `HARE (stream_carry)` en modo online supera a todas las lineas base de streaming en los cuatro benchmarks: +7,74 de media macro y +9,09 en D=4096 sobre la variante sin estado `reset`, y +5,10 de media macro sobre `overlap64`, ademas de superar la codificacion offline con late chunking de GTE-ModernBERT-base (85,98 frente a 80,72) sin recodificar bloques previos.

Tambien se documentan evaluaciones sobre flujos de Wikipedia que evolucionan (TimeQA-Stream, N=120 pares de entidades reservadas) con indexacion de un vector por consulta; en la model card disponible esta seccion aparece truncada y no se muestran las cifras completas.

No se han publicado en la informacion disponible resultados de benchmarks generales de texto como MMLU, HumanEval o GSM8K: este es un modelo de embeddings, no un modelo generativo.

## Requisitos de hardware
- Con 192,7 M de parametros, los pesos en BF16 ocupan del orden de 385 MB (el repo completo pesa 1,6 GB, probablemente por assets y variantes adicionales).
- Memoria estimada para inferencia: aproximadamente 1 GB en BF16 y 0,6-0,8 GB en cuantizacion de 8 bits o 4 bits, sin contar overhead de runtime; las cifras de cuantizacion no se documentan en la model card.
- Cabe en GPU de consumo: una RTX 3060, RTX 4060, RTX 4070 o RTX 4090 ejecuta el modelo holgadamente. Tambien es viable en CPU para cargas por lotes moderadas.
- GPU de centro de datos (A100, H100) solo serian necesarias para despliegues con mucho paralelismo o para indexacion masiva a gran escala.
- Coste de memoria por flujo activo: estado recurrente de 1,48 MB en BF16 (2,92 MB en runtime FP32) en Text HARE, y 1,60 MB / 3,17 MB en HARE-Omni. Un millar de flujos concurrentes supone del orden de 1,5-3 GB adicionales de estado.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (requiere `custom_code` por la rama recurrente). No se confirma en la informacion disponible el soporte de vLLM, llama.cpp, Ollama o TGI, que no aparecen mencionados.
- Latencia y throughput: no se publican valores absolutos por segundo; las unicas cifras relativas documentadas son la aceleracion del turno final a 16K tokens (41,8x) y la bifurcacion entre 50 candidatos (55,6x) frente a la reproduccion completa del prefijo.
- El calculo es O(N) en pasos secuenciales por bloque, con coste constante por bloque; conviene prever serializacion en flujos muy largos y paralelismo sobre lotes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / estado | Streaming con estado | Licencia |
|---|---|---|---|---|
| HARE (Text HARE) | 192,7 M | Ventana nativa del backbone; flujos arbitrarios con estado recurrente fijo | Si, ficheros `.hare` portables | Apache 2.0 |
| Alibaba-NLP/gte-modernbert-base | Base del proyecto (192,7 M, 22 capas, 768d) | Ventana nativa de ModernBERT; sin estado recurrente | No | MIT/Apache segun model card del backbone (no disponible en la informacion) |
| E5 / BGE encoders de tamano similar | 100-400 M | Ventana nativa (512-8K tipicamente); sin estado | No | MIT / Apache 2.0 segun variante (no disponible) |
| EmbeddingGemma | No disponible en la informacion | No disponible | No documentado | No disponible |

La comparativa directa en la model card se hace frente a GTE-ModernBERT-base, que es el propio backbone: en modo streaming `HARE (stream_carry)` obtiene 85,98 de media macro frente a 77,74 de `overlap64` del backbone, y 95,05 en modo offline frente a 80,72 de late chunking del backbone. No se aportan comparativas frente a otros modelos de embeddings de terceros.

## Limitaciones y advertencias
- Modelo solo en ingles: no se documenta soporte multilingue, lo que limita su uso en castellano u otros idiomas.
- Riesgo de alucinacion no aplicable en sentido generativo, pero si de error de recuperacion: las metricas se publican sobre cuatro benchmarks concretos (Wiki Anaphora, SummScreenFD, GovReport, Qasper) y 460 documentos; el rendimiento fuera de esos dominios no se documenta.
- El estado recurrente introduce sensibilidad al orden y al particionado: los resultados de `stream_carry` dependen de bloques de 256 tokens y de no reordenar el flujo; la model card advierte de que los estados pueden bifurcarse y fusionarse, pero no se detallan las condiciones de validez fuera de los protocolos documentados.
- La bifurcacion de estados entre continuaciones candidatas asume que el estado captura correctamente el prefijo; errores de contextualizacion en el estado se propagan a todas las ramas derivadas.
- La evaluacion se hace con un presupuesto de un vector por bloque; usos con otro presupuesto no estan cubiertos por los datos publicados.
- Es preciso activar `trust_remote_code` por el codigo personalizado de la rama recurrente, lo que implica ejecutar codigo del autor.
- Licencia Apache 2.0: permisiva para uso comercial, con las obligaciones habituales de atribucion y aviso de cambios. No se documentan restricciones adicionales.
- En produccion en streaming muy largo, el cuello de botella pasa de la memoria a la secuencialidad O(N) por bloque; hay que disenar el particionado de bloques y gestionar el ciclo de vida de los estados (persistencia, caducidad, aislamiento por usuario).
- El modelo no es generativo: no debe emplearse para tareas de completion, chat, tool calling ni razonamiento; su uso se limita a `feature-extraction`.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/SixOpen/HARE
- Modelo base: https://huggingface.co/Alibaba-NLP/gte-modernbert-base
- Demo interactiva: https://huggingface.co/spaces/SixOpen/HARE
- Demo multimodal (HARE-Omni): https://huggingface.co/spaces/SixOpen/HARE-Omni
- Assets multimedia de la model card: https://huggingface.co/SixOpen/HARE/resolve/main/assets/hare_showcase.mp4
- Poster de la demo: https://huggingface.co/SixOpen/HARE/resolve/main/assets/hare_poster.jpg
- No se han encontrado en la informacion proporcionada enlaces a papers, repositorios de codigo distintos del modelo ni blogs del autor.
