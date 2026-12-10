# speakleash/Bielik-11B-v3.2-DFlash

## Resumen

Bielik-11B-v3.2-DFlash es un modelo borrador (draft model) desarrollado por SpeakLeash en colaboración con ACK Cyfronet AGH, disenado especificamente para acelerar la inferencia del modelo objetivo Bielik-11B-v3.2-Instruct mediante decodificacion especulativa con el algoritmo DFlash (block diffusion). No es un modelo de lenguaje autonomo: su unica funcion es proponer bloques de tokens candidatos que el modelo objetivo verifica, reduciendo el numero de pasos de decodificacion autoregresiva.

El modelo emplea una arquitectura de difusion de bloques (diffusion-language-model) con 1.174 millones de parametros, lo que lo situa en un orden de magnitud muy inferior al modelo objetivo de 11B. Esta asimetria es precisamente lo que hace rentable la decodificacion especulativa: el coste de generar y verificar las propuestas del borrador es mucho menor que el de la decodificacion secuencial del modelo grande.

Su relevancia actual reside en que permite desplegar Bielik-11B-v3.2-Instruct con mayor throughput sin degradar la calidad de salida (la verificacion garantiza que el resultado final coincide con la distribucion del modelo objetivo). Se distribuye bajo licencia Apache 2.0, esta optimizado para polaco dentro de un soporte multilingue de 57 idiomas y fue entrenado en el supercomputador Helios con la subvencion PLG/2026/019559.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DFlash (diffusion-language-model, block diffusion) para decodificacion especulativa |
| Parametros totales | 1.174.455.552 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors sin cuantizar en el repo) |
| Idiomas soportados | Multilingue (57 idiomas, incluidas las lenguas oficiales de la UE), optimizado para polaco; pl, en |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (mas fichero auxiliar `mask_embedding.pt`) |

## Arquitectura y entrenamiento

El modelo sigue el paradigma DFlash descrito en el paper arXiv:2602.06036: un modelo borrador basado en difusion de bloques que genera propuestas de multiples tokens en paralelo en lugar de token a token. Se entreno sobre el mismo dataset que el modelo objetivo Bielik-11B-v3.2-Instruct, lo que alinea la distribucion del borrador con la del modelo grande y maximiza la tasa de aceptacion. La implementacion se construyo sobre el framework ALLaMo, con un pipeline personalizado desarrollado por Krzysztof Ociepa.

Un detalle tecnico critico es el embedding de mascara entrenado por separado, almacenado en `mask_embedding.pt` con `mask_token_id` = 32127. El servidor de inferencia debe cargar este fichero; de lo contrario se usa el embedding sin entrenar del modelo objetivo y la tasa de aceptacion cae de forma significativa. El entrenamiento se realizo en el supercomputador Helios (ACK Cyfronet AGH). No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de propuestas de tokens para decodificacion especulativa con el algoritmo DFlash (block diffusion).
- Aceleracion de la inferencia de Bielik-11B-v3.2-Instruct manteniendo la calidad de salida (la verificacion del modelo objetivo preserva la distribucion).
- Generacion de bloques de tokens en paralelo (hasta 15-16 tokens borrador por paso, segun la configuracion de servidor).
- Soporte multilingue heredado del dataset de entrenamiento (57 idiomas, optimizado para polaco).
- Integracion con servidores de inferencia SGLang y vLLM mediante sus opciones de decodificacion especulativa.
- No soporta de forma autonoma tool calling, agentes, vision ni audio: esas capacidades residen en el modelo objetivo, no en el borrador.

## Casos de uso

- Despliegue de Bielik-11B-v3.2-Instruct con mayor throughput: emparejar el borrador con el modelo objetivo en SGLang o vLLM para reducir la latencia por token en produccion, especialmente en cargas con muchos usuarios concurrentes.
- Servicio de atencion al cliente en polaco: usar el par borrador-objetivo para responder conversaciones multi-turno con menor coste por respuesta, aprovechando la optimizacion del modelo para polaco.
- Generacion de codigo en pipelines de CI/CD: acelerar la generacion de parches y documentacion tecnica donde el modelo objetivo ya se usa, sin cambiar la calidad del resultado.
- Procesamiento por lotes de documentos: aumentar la velocidad de resumenes y extraccion de informacion en grandes volumenes de texto multilingue.
- Chatbots de bajo presupuesto de computo: reducir el numero de pasos de decodificacion del modelo de 11B para abaratar el coste por inferencia en entornos con GPU limitadas.
- Evaluacion comparativa de tecnicas de aceleracion: usar este borrador como referencia para medir el impacto de DFlash frente a otras estrategias de decodificacion especulativa en el mismo modelo objetivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tasas de aceptacion, speedups medidos ni comparaciones cuantitativas con otros borradores.

## Requisitos de hardware

- VRAM estimada para el borrador: aproximadamente 2,3-2,5 GB en precision nativa (1.174 millones de parametros en safetensors); el modelo objetivo de 11B requiere su propia VRAM adicional (del orden de 22-24 GB en fp16).
- GPU recomendadas: el par completo necesita GPU de clase servidor (A100 40/80 GB, H100, L40S) para ejecutar el modelo objetivo de 11B junto al borrador y el cache KV.
- GPU de consumo: el borrador cabe holgadamente en cualquier GPU consumer moderna (RTX 3060 12 GB en adelante), pero el modelo objetivo de 11B en fp16 no cabe en GPUs de 8-12 GB; se requeriria cuantizacion del objetivo.
- Opciones de despliegue: SGLang (con `--speculative-algorithm DFLASH`) y vLLM (con `--speculative-config` y metodo `dflash`). Requiere cargar `mask_embedding.pt` junto a los pesos.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Tipo | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Bielik-11B-v3.2-DFlash | 1,17 B | Borrador DFlash (block diffusion) | no disponible | Apache 2.0 | Hugging Face |
| Bielik-11B-v3.2-Instruct | 11 B (aprox.) | Modelo objetivo | no disponible | Apache 2.0 | Hugging Face |
| Borradores EAGLE / Medusa tipicos | variable | Decodificacion especulativa | depende del objetivo | variable | Hugging Face |

No se dispone de datos de rendimiento comparativo entre este borrador y alternativas de decodificacion especulativa en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo autonomo: no debe usarse sin el modelo objetivo Bielik-11B-v3.2-Instruct; su salida por si sola no es texto valido.
- Si el servidor no carga `mask_embedding.pt`, la tasa de aceptacion cae significativamente y la aceleracion se pierde; verificar la linea de log de confirmacion.
- Requiere servidores con soporte explicito del algoritmo DFlash (SGLang o vLLM con la configuracion adecuada); no funciona en llama.cpp, Ollama ni TGI estandar.
- Sesgos conocidos: no documentados en la informacion disponible; hereda los del dataset de entrenamiento compartido con el modelo objetivo.
- Riesgo de alucinacion: el borrador no genera la salida final, pero un mal emparejamiento con el objetivo puede degradar la tasa de aceptacion.
- Limitaciones de contexto e idioma: contexto maximo no disponible; el rendimiento optimo se espera en polaco, con soporte mas debil en otras lenguas.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo objetivo y de los servidores de inferencia empleados.

## Enlaces

- Hugging Face: https://huggingface.co/speakleash/Bielik-11B-v3.2-DFlash
- Modelo objetivo: https://huggingface.co/speakleash/Bielik-11B-v3.2-Instruct
- Paper DFlash: https://arxiv.org/abs/2602.06036
- Paper adicional referenciado: https://arxiv.org/abs/2612.10041
- Framework ALLaMo: https://github.com/chrisociepa/allamo
- SpeakLeash: https://speakleash.org/
- ACK Cyfronet AGH: https://www.cyfronet.pl/
