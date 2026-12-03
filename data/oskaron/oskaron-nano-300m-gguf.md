# Oskaron/Oskaron-Nano-300M-GGUF

## Resumen

Oskaron Nano 300M (GGUF) es la distribucion cuantizada en formato GGUF del modelo de chat Oskaron Nano 300M, un transformer de 298.230.016 parametros entrenado desde cero por el desarrollador independiente Oskaron. Esta version esta pensada para ejecutarse en llama.cpp y Ollama sobre hardware modesto, incluidos portatiles sin GPU dedicada, y cubre conversacion multilingue en seis idiomas europeos: ingles, aleman, frances, espanol, italiano y portugues.

El modelo se publica unicamente en bf16 (sin perdida por redondeo), con un unico fichero de 599 MB, y se distribuye bajo licencia Apache 2.0. La model card indica que la tokenizacion coincide con la del modelo original en 120 textos de los seis idiomas y que las respuestas sin muestreo son identicas palabra por palabra en 13 de 14 conversaciones de prueba. La version documentada es la 1.2 (denominada "Oskaron Nano 1.2" hasta diciembre de 2026).

Su relevancia practica es la de un modelo de chat extremadamente ligero y de licencia permisiva: permite desplegar un asistente conversacional local en CPU, sin dependencias de la nube y con un coste de almacenamiento inferior a 1 GB, a cambio de una capacidad de razonamiento y conocimiento muy limitada por su escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (decoder-only) para generacion de texto; detalles internos no disponibles |
| Parametros totales | 298.230.016 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Solo bf16 (sin perdida); no se ofrecen otras cuantizaciones |
| Idiomas soportados | en, de, fr, es, it, pt |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`Oskaron-Nano-1.2-bf16.gguf`, 599 MB); pesos originales en safetensors en el modelo base |

## Arquitectura y entrenamiento

La informacion disponible confirma que se trata de un modelo de generacion de texto tipo transformer decoder-only con 298 millones de parametros, entrenado desde cero ("trained from scratch") por Oskaron. La model card de esta version GGUF no detalla la arquitectura interna (numero de capas, dimensiones ocultas, mecanismo de atencion ni tipo de normalizacion), y remite a la model card del modelo base Oskaron/Oskaron-Nano-300M para descripcion, benchmarks, datos de entrenamiento y limitaciones.

Tampoco se especifican en la informacion proporcionada el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de alineacion como RLHF o DPO. La unica informacion tecnica verificable sobre el proceso de conversion es que el fichero GGUF conserva el tokenizador y la plantilla de chat del original, y que la inferencia sin muestreo reproduce las salidas del modelo base en 13 de 14 conversaciones de prueba.

## Capacidades

- Generacion de texto conversacional multi-turno en seis idiomas europeos (en, de, fr, es, it, pt).
- Chat con plantilla integrada en el fichero GGUF y ajustes recomendados incluidos (temperatura 0.7, top-p 0.95, penalizacion de repeticion 1.1).
- Ejecucion local en CPU mediante llama.cpp y Ollama, sin necesidad de GPU.
- Compatibilidad con endpoints (tag `endpoints_compatible` en Hugging Face).
- Soporte de tool calling / function calling: no disponible.
- Capacidades de agente y razonamiento multi-paso: no disponibles.
- Vision, audio o modo "thinking": no disponibles.
- Capacidades de codigo y matematicas: no documentadas.

## Casos de uso

- Asistente conversacional local en portatil: el modelo se ejecuta en CPU con llama.cpp u Ollama desde un fichero de 599 MB, lo que permite tener un chat privado sin conexion ni GPU dedicada en equipos de gama baja.
- Prototipado rapido de interfaces de chat: al integrarse con Ollama mediante `ollama run hf.co/Oskaron/Oskaron-Nano-300M-GGUF:BF16`, sirve como backend de pruebas para validar plantillas de chat, flujos de UI y formatos de respuesta antes de migrar a modelos mayores.
- Procesamiento de texto multilingue en el borde (edge): al cubrir seis idiomas europeos, puede emplearse para tareas ligeras de reformulacion, respuestas cortas o clasificacion conversacional en aplicaciones de escritorio o dispositivos con recursos limitados.
- Educacion y demostraciones: su tamano y licencia Apache 2.0 lo hacen adecuado para talleres, cursos y demos sobre inferencia local, conversion a GGUF y despliegue con llama.cpp.
- Generacion de respuestas en entornos con requisitos de privacidad: todo el procesamiento ocurre en la maquina del usuario (la app Oskaron instala llama.cpp y la pagina de chat en la carpeta del usuario), lo que evita enviar datos a servicios externos.
- Pruebas de regresion de pipelines de inferencia: la coincidencia documentada de tokenizacion y salidas sin muestreo con el modelo base permite usarlo como referencia ligera para validar conversiones y configuraciones de llama.cpp/Ollama.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card de esta version GGUF remite explicitamente a la model card del modelo base Oskaron/Oskaron-Nano-300M para consultar benchmarks.

## Requisitos de hardware

- VRAM estimada: no requiere GPU; en CPU el fichero bf16 ocupa 599 MB en disco y una huella de memoria del orden de ese tamano mas el overhead del runtime (no se publican cifras exactas de RAM).
- GPU recomendadas: no se especifican; el modelo esta probado en un portatil sin tarjeta grafica.
- Cabe en cualquier GPU de consumo con suficiente memoria libre para 599 MB de pesos y el contexto; no se documentan requisitos minimos concretos.
- Opciones de despliegue: llama.cpp (probado con la build b12864 en Linux, solo CPU), Ollama (probado con la version 0.40.19) y la app Oskaron, que instala llama.cpp y una pagina de chat local con un solo comando en macOS y Windows.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni comparaciones con otros modelos de la misma categoria, por lo que no es posible establecer una comparativa fundamentada.

## Limitaciones y advertencias

- Con 298 millones de parametros, la capacidad de razonamiento, conocimiento factual y coherencia en conversaciones largas es muy limitada en comparacion con modelos de mayor escala; no debe usarse para tareas que exijan precision factual alta.
- Riesgo elevado de alucinacion inherente a su tamano; no se documentan mecanismos de mitigacion.
- La longitud de contexto no esta publicada, lo que impide garantizar el comportamiento en conversaciones o documentos largos.
- Solo se distribuye en bf16; no hay versiones cuantizadas a 8 o 4 bits, por lo que no se puede reducir aun mas el uso de memoria mediante cuantizacion.
- El soporte multilingue se limita a en, de, fr, es, it y pt; no se documenta cobertura de otras lenguas.
- La model card no detalla sesgos conocidos, composicion del dataset de entrenamiento ni evaluaciones de seguridad; se desconoce el impacto de posibles sesgos en produccion.
- Licencia Apache 2.0: permite uso comercial y modificacion con atribucion, pero el autor no ofrece garantias ni soporte; la informacion sobre datos de entrenamiento es insuficiente para evaluaciones de cumplimiento mas estrictas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Oskaron/Oskaron-Nano-300M-GGUF
- Modelo base: https://huggingface.co/Oskaron/Oskaron-Nano-300M
- Sitio web del autor: https://oskaron.com
- Repositorio de la app Oskaron: https://github.com/Oskaron/oskaron-app
