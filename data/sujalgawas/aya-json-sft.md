# sujalgawas/aya-json-sft

## Resumen

aya-json-sft es un adaptador LoRA (QLoRA) de ajuste supervisado (SFT) publicado por el usuario sujalgawas sobre el modelo base CohereLabs/tiny-aya-global. Su objetivo es especializar un modelo pequeno y multilingue en la generacion de salidas JSON conformes a un esquema, es decir, en producir respuestas estructuradas validas para tareas de extraccion de datos, function calling o integracion en pipelines automatizados. El adaptador se ha entrenado con la herramienta AlignTune sobre un dataset propio del mismo autor.

Tecnicamente es un adaptador PEFT de rango 32 y alpha 64, entrenado durante 5 epocas con enmascaramiento de completado (completion masking), lo que significa que la perdida se calcula unicamente sobre la respuesta del asistente y no sobre el prompt. El repositorio pesa 2.0 GB y se distribuye en formato safetensors bajo licencia Apache 2.0.

La relevancia de esta ficha es acotada: se trata de un adaptador experimental de un autor individual, sin benchmarks publicados ni documentacion de evaluacion, pensado para quien quiera experimentar con salidas estructuradas sobre un modelo base pequeno y ligero. No debe confundirse con un modelo completo ni con un lanzamiento oficial de Cohere.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer decoder-only (base: CohereLabs/tiny-aya-global) |
| Parametros totales | No disponible (el adaptador no declara su numero de parametros; el modelo base no se especifica en la informacion disponible) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base, no declarada) |
| Tipos de cuantizacion | No disponible (entrenamiento QLoRA, pero no se documentan cuantizaciones de inferencia) |
| Idiomas soportados | No disponible (el modelo base es multilingue, pero el adaptador no declara idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador se entrena sobre CohereLabs/tiny-aya-global, un modelo de la familia Aya de Cohere Labs orientado a un tamano reducido y cobertura multilingue. El ajuste es un QLoRA con rango 32 y alpha 64, cinco epocas completas y enmascaramiento de completado, de modo que el gradiente solo se propaga por los tokens de la respuesta JSON objetivo. El entrenamiento se realizo con AlignTune (Lexsi-Labs/aligntune) sobre el dataset sujalgawas/aya-json-sft-dataset, tambien del mismo autor.

No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo etapas de RLHF o DPO. La innovacion tecnica declarada es la especializacion en salidas estructuradas conformes a esquema JSON mediante SFT, no una modificacion arquitectonica del modelo base.

## Capacidades

- Generacion de texto y respuestas en formato JSON conforme a un esquema, objetivo principal del ajuste.
- Salidas estructuradas para extraccion de datos y rellenado de campos.
- Soporte potencial de function calling si se formula como generacion de JSON con esquema, aunque no se documenta explicitamente.
- Razonamiento multi-paso: no documentado.
- Capacidades multilingues: heredadas del modelo base tiny-aya-global, no verificadas en el adaptador.
- Modo thinking, vision o audio: no disponibles.

## Casos de uso

- Extraccion de datos estructurados: el adaptador puede recibir texto libre y devolver un JSON con campos definidos por esquema, util para poblar bases de datos a partir de correos o formularios.
- Integracion en pipelines de automatizacion: al producir JSON validable, la salida puede consumirse directamente por un parser sin postprocesado heuristico.
- Prototipado de asistentes con function calling: sirve para experimentar con llamadas a herramientas en entornos de bajo coste gracias al tamano reducido del modelo base.
- Clasificacion con etiquetas estructuradas: generar un JSON con categoria y confianza para tareas de triaje de tickets o mensajes.
- Enriquecimiento de registros: transformar descripciones no estructuradas en objetos JSON normalizados para procesos ETL.
- Educacion y experimentacion: adaptador ligero para estudiar tecnicas de QLoRA, completion masking y ajuste a salidas estructuradas sin requerir hardware de gama alta.
- Generacion de respuestas de API simuladas: util en pruebas de integracion donde se necesita un generador de JSON realista y controlado por esquema.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma exacta; al ser un adaptador sobre un modelo base pequeno, la huella depende del modelo base y de su cuantizacion, no documentadas.
- GPU recomendadas: no disponibles; por el tamano del repositorio (2.0 GB) es plausible su ejecucion en GPU de consumo, pero no se confirma.
- Cabe en GPU de consumo: probable, sin confirmacion documentada.
- Opciones de despliegue: PEFT con transformers; compatible potencialmente con vLLM, llama.cpp u Ollama si se fusiona el adaptador con el modelo base, aunque no se documenta.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sujalgawas/aya-json-sft | No disponible (adaptador) | No disponible | SFT para JSON sobre tiny-aya-global | Apache 2.0 | Hugging Face |
| CohereLabs/tiny-aya-global | No disponible en la informacion | No disponible | Modelo base multilingue | No disponible en la informacion | Hugging Face |
| Alternativas de salida estructurada | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes para una comparativa rigurosa con modelos equivalentes de generacion JSON.

## Limitaciones y advertencias

- Adaptador experimental de un autor individual, sin evaluacion publicada ni validacion independiente.
- Riesgo de alucinacion y de generar JSON sintacticamente valido pero semanticamente incorrecto; se recomienda validacion contra esquema en produccion.
- No se documentan sesgos del adaptador ni del dataset de entrenamiento.
- Idiomas soportados no declarados; el comportamiento multilingue no esta verificado.
- Longitud de contexto no documentada; depende del modelo base.
- Aunque la licencia es Apache 2.0, conviene revisar las condiciones del modelo base CohereLabs/tiny-aya-global antes de uso comercial.
- Sin garantias de mantenimiento ni soporte; creado y actualizado en noviembre de 2026 segun los metadatos.
- No apto como sustituto de un modelo grande para tareas de razonamiento complejo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sujalgawas/aya-json-sft
- Dataset de entrenamiento: https://huggingface.co/datasets/sujalgawas/aya-json-sft-dataset
- Modelo base: https://huggingface.co/CohereLabs/tiny-aya-global
- Herramienta de entrenamiento AlignTune: https://github.com/Lexsi-Labs/aligntune
