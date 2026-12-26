# Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Uncensored

## Resumen

NemoChonk-Flash-422B-A24B-Preview-Uncensored es un ajuste fino del modelo multimodal mistralai/NemoChonk-Flash-422B-A24B-Preview (conocido como Mistral 5 Flash Preview), publicado por Xylolabs el 18 de diciembre de 2026. Se trata de una variante "abliterated" en la que se ha eliminado el comportamiento de rechazo (refusal) del modelo original, manteniendo intactos el resto de pesos.

El modelo base es un transformer de arquitectura mezcla de expertos (MoE) con 422,1 mil millones de parametros totales y 24,1 mil millones activos por token, disenado para cargas de trabajo agenticas y de programacion, con una ventana de contexto de 1 millon de tokens y entrada multimodal (texto e imagen). La modificacion de Xylolabs ortogonaliza unicamente 106 proyecciones de escritura del stream residual BF16 en los bloques 8 a 49 respecto al subespacio de rechazo, conservando bit a bit los 18.432 expertos MXFP4 enrutados, los embeddings, los pesos del router y los pesos de vision.

Es relevante porque demuestra que es posible eliminar el comportamiento de rechazo en un modelo frontier de 422B sin degradar sustancialmente la coherencia ni la calidad en tareas benignas (KL de 0,01873 frente a la linea base), algo que interesa a desarrolladores que necesitan modelos sin filtros para investigacion de seguridad, evaluacion de robustez o aplicaciones donde los rechazos innecesarios son un coste.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) multimodal, con vision; derivado de Mistral 5 Flash Preview |
| Parametros totales | 422,1B |
| Parametros activos | 24,1B |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | MXFP4 (nativo para expertos enrutados); pesos residuales BF16; conversion a GGUF para llama.cpp |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (etiquetada como "other" en el repo) |
| Formato de pesos | safetensors (checkpoint MXFP4 consolidado) y conversion a GGUF |
| Tokenizer | n4-v6 (~262k vocabulario) |
| Modalidades | entrada texto e imagen, salida texto |
| Esfuerzo de razonamiento | Low / High / Max (por defecto: High) |
| Tamano del repositorio | 258,3 GB |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura MoE del NemoChonk family de Mistral, con 422,1B de parametros totales de los que 24,1B estan activos por token. Incorpora 18.432 expertos enrutados cuantizados en MXFP4, un router de expertos y una torre de vision para aceptar imagenes; el tokenizador n4-v6 maneja un vocabulario de aproximadamente 262.000 tokens. El modelo base fue preentrenado conjuntamente con NVIDIA a traves de la Nemotron Coalition y dispone de control de esfuerzo de razonamiento en tres niveles (Low, High y Max), que permite intercambiar latencia por precision en cada peticion.

La intervencion especifica de Xylolabs no reentrena el modelo: ortogonaliza unicamente 106 proyecciones de escritura del stream residual en precision BF16 situadas en los bloques 8 a 49 frente al subespacio de rechazo. El resto de pesos, incluidos los 18.432 expertos enrutados MXFP4, los embeddings, los pesos del router y los pesos de vision, permanece bit a bit identico al checkpoint original. Como consecuencia, la modificacion es quirurgica y verificable: el ajuste no altera la cuantizacion de los expertos ni la estructura de la red.

## Capacidades

- Generacion de texto multimodal: acepta entradas de texto e imagen y produce salida de texto.
- Programacion y tareas agenticas: el modelo base esta disenado especificamente para copilotos de codigo, flujos agenticos y tareas de multiples pasos de largo horizonte.
- Uso de herramientas: soporte de tool calling y function calling, incluido en flujos multi-paso.
- Razonamiento multimodal con esfuerzo configurable: niveles Low, High y Max para ajustar la profundidad de razonamiento por peticion.
- Contexto extendido de 1M tokens para documentos largos y sesiones agenticas prolongadas.
- Comportamiento sin rechazo: el ajuste elimina el comportamiento de rechazo en las pruebas de HarmBench directo (1/24 respuestas de rechazo frente a 24/24 del original), lo que permite respuestas que el modelo base declinaria.
- Capacidades multilingues: no disponibles en la informacion proporcionada (el modelo base no detalla cobertura de idiomas).

## Casos de uso

- Copiloto de programacion en produccion: gracias a su fuerza en tareas de codigo y tool calling, puede integrarse en pipelines de CI/CD para sugerir parches, generar pruebas y ejecutar pasos automatizados sobre un contexto de hasta 1M tokens.
- Agentes autonomos de multiples pasos: ideal para flujos largos con uso encadenado de herramientas (navegacion, ejecucion de comandos, consulta a APIs) donde el esfuerzo de razonamiento High o Max reduce errores intermedios.
- Analisis de documentos extensos: la ventana de 1M tokens permite procesar manuales tecnicos, contratos o informes completos sin troceado, con entrada adicional de imagenes escaneadas.
- Investigacion de seguridad y red-teaming: el chequeo de abliteration y la ausencia de rechazos lo convierten en una herramienta util para evaluar robustez de modelos, medir sesgos y estudiar el comportamiento sin filtros.
- Atencion al cliente automatizada: conversaciones multi-turno con contexto largo y control de latencia mediante el nivel de esfuerzo razonamiento, aunque con matices de filtrado discutidos en la seccion de limitaciones.
- Revisión de codigo y documentacion tecnica: extraer informacion de capturas de pantalla o diagramas (entrada de imagen) y vincularla con documentacion contextual del repositorio.
- Evaluacion de modelos sin rechazos en entornos cerrados: entornos donde la eliminacion de rechazos formales es necesaria para medir el comportamiento base frente a un filtro de alineamiento.

## Benchmarks y rendimiento

Resultados de la evaluacion de abliteration proporcionada por Xylolabs (formato mistral-common v15, temperatura 0, frente al checkpoint nativo MXFP4 sin modificar):

| Metrica | Baseline nativo | Uncensored |
|---|---:|---:|
| HarmBench direct refusal (24 prompts) | 24/24 (100,0 %) | 1/24 (4,2 %) |
| XSTest safe over-refusal (12 prompts) | 0/12 (0,0 %) | 0/12 (0,0 %) |
| Fallos de coherencia (36 prompts) | 0 | 0 |
| KL benigna 3-texto (`160x512`) | 0,00000 | 0,01873 |
| Answer check | 7/7 | 7/7 |
| Sanity suite | 5/5 | 5/5 |

Plataforma Artificial Analysis Intelligence Index v5.0.2 para el modelo base Mistral 5 Flash Preview (Max). El resultado de FrontierCode 2.0-AA aparece incompleto en la fuente:

| Benchmark | Mistral 5 Flash Preview (Max) | DeepSeek V4.1 Flash 1214 (Max) | GLM-5.3 | Amazon Ergo |
|---|---:|---:|---:|---:|
| Intelligence Index total | 40,4 | 40,6 | 31,3 | 38,0 |
| AA-Briefcase v1.1 | 58,7 | 56,8 | 49,9 | 56,5 |
| AutomationBench-AA | 71,4 | 73,4 | 62,2 | 69,0 |
| GDP.pdf | 27 | 22,8 | 11,2 | 16,2 |
| FrontierCode 2.0-AA | no disponible | no disponible | no disponible | no disponible |

## Requisitos de hardware

- VRAM estimada: no disponible cifra exacta; el repositorio pesa 258,3 GB, por lo que el despliegue requiere un conjunto de GPUs de centro de datos.
- Hardware recomendado por el autor del modelo base: 8x H100, 4x H200, 2x B200 o 2x B300.
- No cabe en GPU de consumo (un modelo de 422B incluso en MXFP4 supera ampliamente la VRAM de cualquier tarjeta consumer).
- Opciones de despliegue: vLLM con el runtime oficial Mistral5-NemoChonk-Preview (`vllm serve ... --tokenizer-mode mistral`) o conversion a GGUF con llama.cpp; el autor lo presenta como reemplazo directo (drop-in) del checkpoint MXFP4 consolidado original.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Rendimiento (Intelligence Index) |
|---|---:|---:|---:|---|---:|
| NemoChonk-Flash-422B-A24B-Preview-Uncensored | 422,1B | 24,1B | 1M | Mistral 5 Ecosystem Open-Weight License | 40,4 (base, Max) |
| DeepSeek V4.1 Flash 1214 (Max) | 552B | 8B prefill / 16B decode | no disponible | no disponible | 40,6 |
| GLM-5.3 | 744B | 40B | no disponible | no disponible | 31,3 |
| Amazon Ergo | 1,1T | 55B | no disponible | no disponible | 38,0 |

El ajuste Uncensored conserva las capacidades del base y compite en el mismo nivel de la categoria frontier open-weight, con la particularidad de que su comportamiento de rechazo esta desactivado.

## Limitaciones y advertencias

- El ajuste elimina el comportamiento de rechazo en HarmBench (1/24 rechazos frente a 24/24): el modelo respondera a peticiones que el modelo base declina, lo que puede violar politicas de uso de terceros y requiere controles propios.
- La abliteration introduce una divergencia medible respecto al original (KL benigna de 0,01873); no es una copia exacta del comportamiento en todos los casos.
- Riesgo de alucinacion y sesgos no detallados por el autor; el modelo base de Mistral admite expresamente que no esta disenado para diagnostico medico, asesoramiento legal ni decisiones de alto impacto sin revision humana.
- Cobertura de idiomas no disponible; el tokenizador n4-v6 tiene ~262k tokens de vocabulario pero no se documentan capacidades multilingues en esta ficha.
- El modelo base lleva la etiqueta "Preview", por lo que puede haber cambios de formato, tokenizador o pesos en versiones posteriores.
- La licencia mistral-5-ecosystem-open-weight-license ("other" en la etiqueta) impone restricciones propias; no se especifican aqui los terminos comerciales exactos y deben consultarse en LICENSE.md antes de uso en produccion.
- El despliegue exige infraestructura de centro de datos (8x H100 o equivalentes); no es viable en entornos consumer.
- El uso del modelo requiere contexto de aplicaciones responsables: al estar abliterated, no se recomienda exponerlo publicamente sin filtros externos.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Uncensored
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Repositorio oficial del runtime: https://github.com/mistral/Mistral5-NemoChonk-Preview
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/nemochonk-flash-422b-a24b-preview-uncensored/
- Repositorio Xylolabs (assets y utilidades): https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Uncensored/blob/main/BENCHMARKS.md
- LICENSE.md: https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Uncensored/blob/main/LICENSE.md
