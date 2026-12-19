# otisberg/qwen3.8-27B-jcodeSFT-v1

## Resumen

`otisberg/qwen3.8-27B-jcodeSFT-v1` es un modelo de lenguaje multimodal (imagen-texto-a-texto) publicado por el usuario otisberg en Hugging Face, obtenido mediante ajuste fino supervisado (SFT) sobre el checkpoint intermedio `otisberg/qwen3.8-27B-jcodeCPT-v2`. La nomenclatura del repositorio sugiere una cadena de entrenamiento en dos fases —preentrenamiento continuado (CPT) seguido de SFT— orientada a tareas de codigo, aunque la model card no detalla la composicion del dataset ni el procedimiento exacto.

El modelo declara la arquitectura `qwen3_5` en sus etiquetas y cuenta con 27.781.427.952 parametros (aproximadamente 27,8 mil millones) almacenados en formato safetensors, con un repositorio de 55,6 GB. Esta pensado para generacion de texto e inferencia multimodal, es compatible con Text Generation Inference y se distribuye bajo licencia Apache 2.0, lo que facilita su uso comercial.

Su relevancia es limitada pero practica: se trata de un ajuste comunitario sin descargas ni validacion publica en el momento de la consulta, por lo que debe evaluarse como un checkpoint experimental mas que como un modelo de referencia. Resulta interesante para quien necesite un modelo de ~27B con capacidad de vision y quiera comparar el efecto de un SFT especifico sobre una base Qwen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_5 (transformer multimodal, segun etiquetas del Hub) |
| Parametros totales | 27.781.427.952 (~27,8B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; cuantizaciones GGUF/AWQ no confirmadas) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Pipeline | image-text-to-text |
| Libreria | transformers |
| Modelo base | otisberg/qwen3.8-27B-jcodeCPT-v2 |
| Tamano del repositorio | 55,6 GB |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

La model card es minima y no describe la arquitectura interna mas alla de la etiqueta `qwen3_5` y del pipeline `image-text-to-text`, lo que implica un modelo de lenguaje con modulo de vision para entrada de imagenes y generacion de texto. El nombre del checkpoint base (`jcodeCPT`) sugiere una fase de preentrenamiento continuado sobre datos de codigo, seguida de una fase de SFT (`jcodeSFT`) que da lugar a esta version.

El entrenamiento se realizo, segun la propia model card, con Unsloth y la libreria TRL de Hugging Face, lo que indica un flujo de fine-tuning eficiente en memoria (posiblemente con LoRA o tecnicas de ahorro de VRAM, aunque no se especifica el metodo). No se publican datos sobre numero de tokens de entrenamiento, composicion del dataset, uso de RLHF/DPO, ni innovaciones tecnicas como decodificacion especulativa o atencion lineal. Toda esta informacion debe considerarse no disponible.

## Capacidades

- Generacion de texto conversacional en ingles, con formato de chat (`conversational` en las etiquetas).
- Procesamiento de imagenes junto a texto (pipeline `image-text-to-text`), lo que permite tareas de descripcion, respuesta visual a preguntas o extraccion de informacion de capturas y diagramas.
- Ajuste orientado a codigo segun la nomenclatura del checkpoint (`jcode`), aunque sin evaluacion publicada que lo confirme.
- Compatibilidad con Text Generation Inference y endpoints compatibles, lo que habilita despliegue como API.
- Soporte de tool calling / function calling: no disponible (no se documenta).
- Soporte de agentes y razonamiento multi-paso: no disponible (no se documenta).
- Capacidades multilingues: limitadas al ingles declarado.
- Modo thinking, audio u otras capacidades especiales: no disponible.

## Casos de uso

- Asistente de codigo en IDE: el modelo puede integrarse en extensiones tipo Continue o Cline para autocompletado y explicacion de fragmentos, aprovechando su ajuste SFT sobre una base orientada a codigo; requiere validacion previa porque no hay benchmarks publicados.
- Revision de capturas y diagramas tecnicos: al aceptar entrada de imagen, puede describir diagramas de arquitectura, leer mensajes de error en pantalla o extraer texto de capturas en flujos de soporte interno.
- Generacion de documentacion a partir de imagenes: util para convertir diagramas de flujo o esquemas en texto estructurado (Markdown, tablas) en pipelines de documentacion.
- Chat conversacional en ingles para prototipos: su formato conversacional y compatibilidad con TGI permiten montar una API de chat multi-turno en entornos de desarrollo, siempre que se gestione la ventana de contexto (no documentada) en el servidor.
- Evaluacion comparativa de tecnicas de SFT: investigadores pueden usar este checkpoint frente a su base `jcodeCPT-v2` para medir el impacto del ajuste supervisado en tareas de codigo y vision.
- Base para fine-tuning posterior: al estar bajo Apache 2.0 y en safetensors, sirve como punto de partida para ajustes especificos de dominio con Unsloth o TRL, reutilizando el flujo con el que fue entrenado.
- Extraccion de informacion de formularios e imagenes en back-office: combinando entrada visual y generacion de texto estructurado, puede alimentar pipelines de digitalizacion de documentos en ingles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16/FP16: aproximadamente 56 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se recomienda un nodo con 80 GB o repartir entre varias GPU.
- Cuantizacion a 8 bits: ~28 GB de pesos, viable en una A100 40 GB o H100 80 GB con margen.
- Cuantizacion a 4 bits: ~14-16 GB de pesos, lo que permite ejecucion en una RTX 4090 (24 GB) o similar, siempre que exista una conversion GGUF/AWQ (no publicada en el repositorio).
- GPU recomendadas: H100 80 GB, A100 80 GB o A100 40 GB con cuantizacion; para consumer, RTX 4090 24 GB solo con cuantizacion agresiva y contexto reducido.
- Opciones de despliegue: Text Generation Inference (etiqueta oficial), transformers con accelerate, y potencialmente vLLM o llama.cpp si se generan cuantizaciones, aunque no estan confirmadas por el autor.
- Latencia y throughput: no disponible; no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| otisberg/qwen3.8-27B-jcodeSFT-v1 | ~27,8B | no disponible | Apache 2.0 | SFT comunitario sobre base jcodeCPT-v2, multimodal, sin benchmarks |
| otisberg/qwen3.8-27B-jcodeCPT-v2 | ~27,8B (base) | no disponible | Apache 2.0 | Checkpoint base de preentrenamiento continuado; referencia directa para comparar el SFT |
| Modelos Qwen de ~27-32B de la familia oficial | ~27-32B | no disponible en esta ficha | variable segun variante | Alternativa de referencia de la misma familia; no se dispone de datos verificados aqui |

No se dispone de informacion suficiente para comparar rendimiento numerico con alternativas de la misma categoria; la comparativa se limita a parametros, licencia y disponibilidad.

## Limitaciones y advertencias

- Modelo sin descargas ni validacion publica: no hay evidencia externa de calidad ni de que el ajuste SFT haya mejorado respecto a la base.
- Riesgo de alucinacion: al no existir benchmarks ni evaluaciones de seguridad, el comportamiento en dominios sensibles es desconocido.
- Idioma: solo se declara ingles; el rendimiento en castellano no esta garantizado.
- Longitud de contexto no documentada: puede provocar fallos o degradacion en conversaciones largas si se asume una ventana mayor de la real.
- Capacidades de vision y tool calling no verificadas: las etiquetas indican multimodalidad, pero no hay ejemplos ni pruebas publicadas.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones de los datos de entrenamiento de la base Qwen original, que no se detallan en la model card.
- Repositorio de 55,6 GB: la descarga y el almacenamiento requieren infraestructura considerable; no se ofrecen versiones cuantizadas.
- Model card practicamente vacia: sin informacion sobre dataset, tokens de entrenamiento ni hiperparametros, la reproducibilidad es baja.

## Enlaces

- Hugging Face: https://huggingface.co/otisberg/qwen3.8-27B-jcodeSFT-v1
- Modelo base: https://huggingface.co/otisberg/qwen3.8-27B-jcodeCPT-v2
- Unsloth (framework de entrenamiento citado): https://github.com/unslothai/unsloth
- TRL de Hugging Face (libreria citada): https://github.com/huggingface/trl
