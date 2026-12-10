# Ruurd/medextractor-liquid-ONNX

## Resumen

MedExtractor Liquid es un modelo de extracción de entidades (token classification) especializado en texto clínico, desarrollado originalmente por lion-ai y exportado a ONNX por el usuario Ruurd para su ejecución nativa en navegador. El modelo parte de la arquitectura Liquid AI (LFM, Liquid Foundation Model) y se ha convertido a formato ONNX con pesos en FP16 y aritmética FP32, pensado para ejecutarse con ONNX Runtime Web y WebGPU directamente en el cliente, sin necesidad de servidor. El repositorio contiene dos grafos nativos (`encoder.onnx` y `ends.onnx`) que exponen puntuaciones de inicio/nulo y puntuaciones de fin condicionales, junto con un decodificador escalar top-5 de puntuación conjunta.

La relevancia de esta ficha radica en su orientación a producción clínica en el navegador: extrae campos estructurados (texto, número, fecha, duración y listas planas de cada tipo) de documentos médicos manteniendo los valores como cadenas literales del texto fuente, con offsets exactos para cada mención. No aplica normalización clínica basada en reglas: las fechas no se convierten a ISO y los valores no se transforman semánticamente. Esto lo hace adecuado para pipelines donde la trazabilidad literal hacia el documento original es un requisito.

El modelo se distribuye bajo licencia LFM Open License (marcada como "other" en Hugging Face) y está pensado para el ecosistema Clinstruct, un proyecto de extracción clínica estructurada. Su tamaño de repositorio es de 2,9 GB, lo que refleja principalmente los pesos en FP16 del encoder y los grafos auxiliares. No se dispone de información pública sobre el número de parámetros, la composición del dataset de entrenamiento ni los idiomas soportados más allá de lo que indique el modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder (base Liquid AI LFM), exportado a ONNX con dos grafos nativos (`encoder.onnx`, `ends.onnx`) y decodificador escalar top-5 |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE según la información disponible) |
| Longitud de contexto | 2048 tokens, incluyendo las definiciones de campos |
| Tipos de cuantización | Pesos en FP16 con aritmética FP32; el repositorio no documenta otras cuantizaciones (INT8, INT4) |
| Idiomas soportados | no disponible |
| Licencia | LFM Open License (etiquetada como "other" en Hugging Face) |
| Formato de pesos | ONNX (FP16 storage, FP32 compute); se conserva un `model.onnx` escalar legacy para consumidores antiguos |

## Arquitectura y entrenamiento

El modelo es un encoder transformer derivado de lion-ai/medextractor-liquid (revisión `07bb5800a96a9626a826d717a326adf65457a21c`), que a su vez se basa en la familia Liquid AI LFM. La exportación a ONNX se realizó sin reentrenamiento: se generaron dos grafos nativos, `encoder.onnx` y `ends.onnx`, que exponen puntuaciones de inicio/nulo y puntuaciones de fin condicionales respectivamente. El decodificador aplicado en el navegador es el mismo que el del modelo original: un decodificador escalar top-5 de puntuación conjunta, seguido de un decodificador de umbral de lista y no solapamiento. Los pesos se almacenan en FP16 y la aritmética se ejecuta en FP32.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset clínico, ni si hubo fases de RLHF o DPO. La model card indica explícitamente que la exportación no incluye reentrenamiento y que la paridad entre el modelo nativo y el de navegador se validó con nueve casos de paridad registrados en `validation.json` y `native-browser-validation.json`. Esa paridad es de comportamiento numérico, no una evaluación de precisión clínica.

## Capacidades

- Extracción de entidades clínicas mediante token classification con etiquetado BIO implícito en las puntuaciones de inicio y fin.
- Soporte de tipos de campo: texto, número, fecha, duración y listas planas de cada uno de estos tipos.
- Decodificación de menciones con offsets exactos hacia el texto fuente, manteniendo los valores como cadenas literales.
- Procesamiento por lotes de hasta 24 campos por lote; conjuntos de campos mayores pueden batchearse en varios lotes.
- Ejecución en navegador mediante ONNX Runtime Web con WebGPU, sin servidor.
- Rechazo explícito de truncamiento de la fuente (Clinstruct no permite truncar el documento de entrada).
- No realiza normalización clínica basada en reglas: las fechas de origen no se convierten a ISO ni se normalizan valores.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multimodalidad en la información disponible.

## Casos de uso

- Extracción de campos estructurados en informes clínicos desde el navegador: el modelo procesa documentos de hasta 2048 tokens (incluyendo definiciones de campo) y devuelve valores literales con offsets, lo que permite construir formularios clínicos sin enviar el texto a un servidor.
- Anonimización asistida y revisión de historiales: al devolver offsets exactos de cada mención, un revisor humano puede localizar y validar cada entidad extraída directamente sobre el documento original.
- Digitalización de notas de consulta en entornos con requisitos de privacidad: al ejecutarse en el cliente con WebGPU, los datos del paciente no salen del navegador, lo que encaja con políticas de minimización de datos.
- Extracción de fechas y duraciones en partes de urgencias: el modelo soporta tipos fecha y duración como cadenas literales, útil para poblar tablas de seguimiento temporal sin imponer un formato rígido.
- Procesamiento por lotes de conjuntos de campos amplios: con hasta 24 campos por lote y batching de conjuntos mayores, se puede adaptar a especialidades con muchas variables (por ejemplo, oncología o cardiología).
- Integración en aplicaciones Clinstruct existentes: los consumidores nuevos deben usar ambos grafos nativos con `config.json` decoder_version 2 y el adaptador de navegador correspondiente; los antiguos pueden seguir usando el `model.onnx` escalar legacy.
- Validación de pipelines de extracción en CI: los casos de paridad registrados en `validation.json` y `native-browser-validation.json` permiten comprobar que una actualización del runtime no altera el comportamiento del decodificador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo documenta nueve casos de paridad nativo/navegador en `validation.json` y `native-browser-validation.json`, que verifican equivalencia de comportamiento entre el modelo original y la exportación ONNX, no precisión clínica ni métricas de calidad de extracción.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 2,9 GB, lo que da una cota superior aproximada del peso de los grafos y pesos en FP16.
- GPU recomendadas: no se especifican; el requisito funcional es un navegador con soporte de ONNX Runtime Web y WebGPU.
- Compatibilidad con GPU de consumo: no confirmada en la información disponible; al ejecutarse en navegador con WebGPU, dependerá del soporte WebGPU del navegador y del driver de la GPU del usuario.
- Opciones de despliegue: ONNX Runtime Web con WebGPU (navegador); el repositorio también conserva `model.onnx` escalar para consumidores fijados a revisiones antiguas. No se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (extracción de entidades clínicas en ONNX para navegador) con parámetros, contexto o licencia verificables.

## Limitaciones y advertencias

- La paridad nativo/navegador no es una evaluación de precisión clínica: el modelo puede omitir menciones y devolver spans incorrectos; se recomienda revisar las salidas antes de cualquier uso.
- Límite de 2048 tokens incluyendo las definiciones de campo; Clinstruct rechaza el truncamiento de la fuente, por lo que documentos más largos deben segmentarse fuera del modelo.
- Límite de 24 campos por lote; conjuntos mayores requieren batching explícito.
- No aplica normalización clínica: las fechas no se convierten a ISO y los valores permanecen como cadenas literales, lo que traslada la normalización al consumidor.
- Idiomas soportados no documentados; no se puede asumir cobertura multilingüe.
- Licencia LFM Open License (etiquetada como "other"): es necesario revisar el archivo LICENSE del repositorio para confirmar las condiciones de uso comercial.
- El `model.onnx` escalar legacy se mantiene solo para consumidores fijados; los nuevos deben usar ambos grafos nativos con decoder_version 2 y el adaptador de navegador correspondiente.
- No se documentan sesgos conocidos, pero al ser un modelo clínico sin información de dataset, no se pueden descartar sesgos de dominio o de subgrupos poblacionales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Ruurd/medextractor-liquid-ONNX
- Modelo base: https://huggingface.co/lion-ai/medextractor-liquid
- Repositorio Clinstruct: https://github.com/RuurdKuiper/clinstruct
