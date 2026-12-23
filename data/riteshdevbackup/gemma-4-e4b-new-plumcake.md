# riteshdevbackup/gemma-4-e4b-new-plumcake

## Resumen

New Plumcake · Gemma 4 E4B IT es una modificacion experimental e independiente del modelo Google Gemma 4 E4B IT, publicada por el usuario riteshdevbackup en Hugging Face. El autor ha alterado 26 matrices de pesos del decodificador de texto del checkpoint original en BF16 y ha generado una conversion adicional en formato GGUF Q8_0 para uso local con llama.cpp o LM Studio. El modelo base es multimodal (pipeline image-text-to-text), pero la conversion GGUF distribuida es solo de texto y no incluye el proyector multimodal.

La relevancia de esta ficha es mas bien de advertencia que de recomendacion: se trata de un derivado no oficial, sin evaluacion de calidad ni de seguridad, con cero descargas y cero likes en el momento de la consulta, y con un aviso explicito del propio autor de que el modelo puede responder a peticiones inseguras que el original rechazaria. El repositorio ocupa 23,9 GB e incluye cuatro shards de safetensors, indice, tokenizer, configuracion, el GGUF Q8_0 y un fichero SHA256SUMS para verificar integridad.

No hay informacion disponible sobre arquitectura interna, numero de parametros, longitud de contexto ni idiomas soportados en la documentacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base Gemma 4 E4B IT; familia no detallada en la informacion) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 (checkpoint modificado) y Q8_0 (GGUF, solo texto) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (4 shards + indice) y GGUF (Q8_0) |

## Arquitectura y entrenamiento

No se dispone de detalles de la arquitectura del modelo base en la informacion proporcionada. Se sabe que el pipeline declarado es image-text-to-text y que el checkpoint original es google/gemma-4-E4B-it, del que este derivado modifica 26 matrices de pesos del decodificador de texto. No hay datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni sobre si el modelo base empleo RLHF, DPO u otras tecnicas de alineamiento.

El proceso de construccion de este derivado consiste en la exportacion del checkpoint modificado en BF16 junto con indice, configuracion y tokenizer, y una conversion posterior a GGUF Q8_0 realizada con llama.cpp (referencia de commit 7ccfbb8c0393097afe9a23c853d21d49446c2fc7). El autor advierte de que la cuantizacion puede alterar las salidas y de que la conversion Q8_0 carece de benchmark conductual independiente. No se especifica que tipo de modificacion se aplico a las 26 matrices (fine-tuning, edicion de pesos, abliteration u otra), ni que datos se usaron.

## Capacidades

- Generacion de texto y conversacion multi-turno, heredadas del modelo base Gemma 4 E4B IT.
- Capacidad multimodal (image-text-to-text) en el checkpoint safetensors, aunque no se detalla el tipo de entradas visuales soportadas.
- La conversion GGUF Q8_0 es solo de texto y no incluye proyector multimodal, por lo que no admite imagenes.
- No hay informacion disponible sobre tool calling, function calling, soporte de agentes, modo de razonamiento extendido ni capacidades multilingues especificas.
- El autor advierte de que el comportamiento puede diferir del checkpoint original y que puede responder a peticiones inseguras que el original rechazaria.

## Casos de uso

- Evaluacion de investigacion sobre edicion de pesos: el modelo permite estudiar como la modificacion de 26 matrices del decodificador de texto afecta al comportamiento del modelo base, comparando salidas frente al original Gemma 4 E4B IT.
- Pruebas de robustez de filtros de seguridad: dado el aviso del autor sobre respuestas a peticiones inseguras, puede usarse en entornos aislados para medir la degradacion de las barreras de seguridad tras la modificacion.
- Analisis de cuantizacion: la pareja BF16 y Q8_0 permite comparar el impacto de la cuantizacion en las salidas del modelo modificado.
- Prototipado local con llama.cpp o LM Studio: el GGUF Q8_0 se puede cargar directamente en estas herramientas para pruebas de generacion de texto en local, sin componente multimodal.
- Verificacion de integridad de artefactos: el fichero SHA256SUMS permite validar la descarga en pipelines de distribucion de modelos.
- Docencia y divulgacion sobre riesgos de modelos derivados no auditados: sirve como caso practico de por que los derivados de terceros requieren revision antes de su uso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El propio autor indica que la conversion Q8_0 no tiene benchmark conductual independiente y que las comprobaciones realizadas no establecen calidad general en tareas, precision factual ni seguridad.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamano del repo (23,9 GB) incluye safetensors BF16, GGUF Q8_0 y ficheros auxiliares, por lo que no permite inferir el tamano real del modelo ni la VRAM necesaria.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: llama.cpp y LM Studio para el fichero GGUF Q8_0 (solo texto); Transformers para los cuatro shards de safetensors con indice, tokenizer y configuracion.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| riteshdevbackup/gemma-4-e4b-new-plumcake | No disponible | No disponible | Sin benchmarks publicados | Apache 2.0 | Hugging Face, 0 descargas, 0 likes |
| google/gemma-4-E4B-it (modelo base) | No disponible | No disponible | No disponible en la informacion | No disponible en la informacion | Hugging Face, referencia oficial de Google |
| Otras alternativas de la misma categoria | No disponible | No disponible | No disponible | No disponible | No disponible |

La unica comparacion documentada es con el modelo base google/gemma-4-E4B-it, del que este derivado modifica 26 matrices del decodificador de texto. No se dispone de datos de rendimiento de ninguno de los dos en la informacion proporcionada.

## Limitaciones y advertencias

- Derivado no oficial: Google no produjo ni respalda esta modificacion; el comportamiento puede diferir del checkpoint original.
- Seguridad degradada: el autor advierte explicitamente de que el modelo puede responder a peticiones inseguras que el original rechazaria. Debe mantenerse alejado de herramientas no supervisadas y de decisiones criticas para la seguridad.
- Sin evaluacion de calidad: no hay benchmarks de tareas, precision factual ni seguridad; las comprobaciones realizadas no establecen calidad general.
- Cuantizacion no evaluada: el GGUF Q8_0 no tiene benchmark conductual independiente y la cuantizacion puede cambiar las salidas.
- Multimodalidad incompleta en GGUF: la conversion Q8_0 es solo de texto y no incluye proyector multimodal.
- Sesgos conocidos: no disponible.
- Riesgo de alulcinacion: no disponible como dato especifico; el autor recomienda revisar las salidas antes de usarlas.
- Limitaciones de contexto e idioma: no disponible.
- Restricciones de licencia: Apache 2.0, que permite uso comercial con atribucion y sin garantia; no obstante, el uso en produccion no esta recomendado por el propio autor sin revision previa.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta, creado y actualizado el 23 de diciembre de 2026.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/riteshdevbackup/gemma-4-e4b-new-plumcake
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it/tree/4ecc2ba63bcac23ba4a767fc87025b1450f84c9c
- llama.cpp (commit de referencia usado para la conversion): https://github.com/ggml-org/llama.cpp/tree/7ccfbb8c0393097afe9a23c853d21d49446c2fc7
- Fichero de integridad: https://huggingface.co/riteshdevbackup/gemma-4-e4b-new-plumcake/blob/main/SHA256SUMS
- Licencia: https://huggingface.co/riteshdevbackup/gemma-4-e4b-new-plumcake/blob/main/LICENSE
