# pshetye/Xenova-opus-mt-en-es

## Resumen

`pshetye/Xenova-opus-mt-en-es` es una copia no modificada del modelo `Xenova/opus-mt-en-es`, un modelo de traduccion automatica ingles-castellano derivado de la familia OPUS-MT de Helsinki-NLP y convertido al formato ONNX por Xenova (transformers.js). El repositorio lo mantiene el usuario `pshetye` como espejo estable para que la plataforma TinyBench.Tools pueda descargar los pesos de forma fiable, verificando cada fichero mediante SHA-256.

Se trata de un modelo MarianMT (transformer encoder-decoder) especializado en traduccion unidireccional en→es, con pesos cuantizados en ONNX. El tamano total del repositorio es de aproximadamente 0,1 GB, lo que refleja su orientacion a inferencia ligera en navegador o en CPU. No es un modelo de proposito general: su unica funcion es la traduccion.

La relevancia de esta ficha radica en que documenta un artefacto de despliegue (espejo verificado de un modelo de traduccion ya existente), no un modelo nuevo. Cualquier evaluacion de capacidades, rendimiento o licencia debe remitirse al modelo original de Helsinki-NLP / Xenova.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MarianMT (transformer encoder-decoder) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | pesos ONNX cuantizados (encoder y decoder merged quantized) |
| Idiomas soportados | ingles → castellano (par unico) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (encoder_model_quantized.onnx, decoder_model_merged_quantized.onnx), tokenizer.json, config.json |

## Arquitectura y entrenamiento

El modelo subyacente es MarianMT, una arquitectura transformer encoder-decoder desarrollada en el marco del proyecto OPUS de Helsinki-NLP y entrenada sobre corpus paralelos multilingues. La variante `en-es` esta especializada en la direccion ingles→castellano. Los pesos distribuidos en este repositorio estan en formato ONNX y cuantizados, con dos grafos separados: encoder (52.899.742 bytes) y decoder merged (60.212.804 bytes), mas el tokenizer (6.262.682 bytes) y la configuracion (1.468 bytes).

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si se aplicaron tecnicas de RLHF o ajuste fino adicional en la informacion proporcionada. La model card del espejo indica explicitamente que los ficheros son copia byte a byte del original en la revision `4b002a4c7edd54a7ced58877258b87f7efd3f892`, por lo que las innovaciones tecnicas son las del modelo original de Xenova/opus-mt-en-es y no se documentan en este repositorio.

## Capacidades

- Traduccion automatica unidireccional de ingles a castellano.
- Generacion de texto condicionada a la tarea de traduccion (seq2seq).
- Ejecucion en entornos con ONNX Runtime, incluido el navegador mediante transformers.js.
- Inferencia ligera en CPU gracias a la cuantizacion de los pesos.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento agentico.
- No dispone de modo thinking, vision ni audio.
- Capacidad multilingue limitada al par en→es; no traduce otras combinaciones.

## Casos de uso

- Traduccion de documentacion tecnica: el modelo convierte articulos, READMEs y guias de ingles a castellano en pipelines batch, aprovechando su tamano reducido para procesar grandes volumenes en CPU.
- Localizacion de interfaces web en el navegador: al estar en ONNX, puede cargarse con transformers.js y traducir cadenas de UI en cliente sin enviar datos a un servidor.
- Preprocesado de corpus para investigacion: traduccion masiva de datasets en ingles a castellano antes de tareas de analisis o anotacion posteriores.
- Traduccion de correos y mensajes en aplicaciones de escritorio: integracion en herramientas ofimaticas que requieran traduccion offline sin dependencia de API externa.
- Generacion de subtitulos traducidos: combinado con un ASR, traduce transcripciones en ingles a castellano para subtitulado en tiempo casi real en entornos con recursos limitados.
- Prototipado rapido de sistemas de traduccion: al ser un espejo verificado con SHA-256, sirve como dependencia reproducible en tests y benchmarks (TinyBench.Tools) que necesiten un modelo en→es estable.
- Educacion y demostraciones: ejemplo didactico de despliegue de modelos seq2seq en ONNX con cuantizacion para ensenar pipelines de NLP.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en FP32; los pesos cuantizados ocupan aproximadamente 113 MB en disco (encoder + decoder), por lo que la huella en memoria es muy reducida.
- GPU recomendadas: no requiere GPU; funciona en CPU. Cualquier GPU consumer (GTX 1050, RTX 3060, RTX 4090) puede ejecutarlo con holgura.
- Cabe en cualquier GPU consumer e incluso en dispositivos de gama baja y en el navegador.
- Opciones de despliegue: ONNX Runtime, transformers.js, y cualquier runtime compatible con ONNX. No se distribuyen pesos en safetensors ni GGUF en este repositorio.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| pshetye/Xenova-opus-mt-en-es | no disponible | no disponible | Apache-2.0 | ONNX cuantizado | Hugging Face |
| Helsinki-NLP/opus-mt-en-es | no disponible | no disponible | Apache-2.0 | safetensors/PyTorch | Hugging Face |
| Xenova/opus-mt-en-es | no disponible | no disponible | Apache-2.0 | ONNX | Hugging Face |
| Facebook NLLB-200 (en-es) | no disponible | no disponible | CC-BY-NC-4.0 (no comercial) | safetensors | Hugging Face |

La comparativa se limita a la familia OPUS-MT y a NLLB por ser los modelos de traduccion en→es mas extendidos; los datos de parametros y contexto no estan disponibles en la informacion proporcionada para este espejo concreto.

## Limitaciones y advertencias

- Es una copia espejo, no un modelo entrenado por `pshetye`; cualquier error o sesgo proviene del modelo original.
- Traduccion unidireccional: no soporta es→en ni otros pares.
- Riesgo de alucinacion y de traducciones literales en dominios especializados (medico, legal, tecnico) sin ajuste fino.
- Sesgos inheridos del corpus OPUS, que puede infrarrepresentar variedades dialectales del castellano.
- No apta para traduccion de contextos muy largos: la longitud de contexto no esta documentada y MarianMT suele limitarse a secuencias de pocas centenas de tokens.
- Licencia Apache-2.0 permite uso comercial, pero se recomienda conservar el aviso de licencia y la atribucion al modelo original.
- No usar como sustituto de un traductor profesional en contextos criticos sin revision humana.
- El repositorio tiene 0 descargas y 0 likes, por lo que no hay evidencia de uso en produccion ni validacion comunitaria.

## Enlaces

- Repositorio espejo: https://huggingface.co/pshetye/Xenova-opus-mt-en-es
- Modelo original de Xenova: https://huggingface.co/Xenova/opus-mt-en-es
- Revision original referenciada: https://huggingface.co/Xenova/opus-mt-en-es/tree/4b002a4c7edd54a7ced58877258b87f7efd3f892
- Plataforma TinyBench.Tools: https://tinybench.tools
- Familia OPUS-MT (Helsinki-NLP): https://huggingface.co/Helsinki-NLP
