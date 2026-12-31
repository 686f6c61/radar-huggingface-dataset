# Xylolabs/granite-4.2-8b-NPU40

## Resumen

Granite-4.2-8b-NPU40 es una versión cuantizada y compilada de `ibm-granite/granite-4.2-8b` preparada por Xylolabs Inc. para ejecutarse en tarjetas aceleradoras NPU conectadas por PCIe. El modelo original es un transformer denso decoder-only de 8B parámetros publicado por IBM Granite el 25 de agosto de 2026, con soporte nativo de razonamiento (etiquetas think), ventana de contexto de 128K ampliable a 512K y 12 idiomas probados.

El problema que resuelve es la ejecución local de un LLM de tamaño medio con razonamiento incorporado en hardware de inferencia especializado distinto de la GPU convencional, mediante el formato propietario `n40pack` y el compilador `xylo-npu-compiler`. Los ficheros publicados son extracciones del decoder de texto cuantizadas en W8A16 (Global8, 9,28 GB) y W6A16 GPTQ (Global8, 7,21 GB).

Es relevante ahora para equipos que integran accelerators NPU en servidores de inferencia y necesitan pesos ya empaquetados y reducidos de un modelo con función de tool calling y contexto largo. Conviene advertir que la model card indica que los ficheros usan un layout de contenedor antiguo y que `npu40-rt` solo podrá cargarlos tras sustituirlos por copias convertidas, por lo que el repositorio no es directamente consumible en producción a fecha de 31 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso decoder-only (GraniteForCausalLM) con Grouped Query Attention (32 cabezas de atención, 8 de KV), RoPE con theta = 10.000.000, MLP SwiGLU (hidden 12800) y RMSNorm (epsilon 1e-5); embeddings de entrada y salida no compartidos |
| Parametros totales | 8B |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 128K nativos, con extensión de contexto largo hasta 512K |
| Tipos de cuantizacion | W8A16 (Global8) y W6A16 GPTQ (Global8), en formato n40pack |
| Idiomas soportados | Inglés, alemán, español, francés, japonés, portugués, árabe, checo, italiano, coreano, neerlandés y chino (otros idiomas pueden funcionar pero no están plenamente probados) |
| Licencia | Xylolabs Proprietary License 1.0 para los ficheros compilados; el modelo base conserva Apache 2.0 |
| Formato de pesos | `n40pack` (fichero `granite42_8b_w8a16o16_global8.n40pack` de 9,28 GB y `granite42_8b_w6a16o16_global8.n40pack` de 7,21 GB); modelo original en bfloat16/safetensors |

## Arquitectura y entrenamiento

El modelo base sigue una arquitectura de transformer denso solo decoder con atención de consulta agrupada (32 cabezas de consulta y 8 de clave/valor), RoPE con theta de 10.000.000, activación SwiGLU con tamaño oculto de 12.800 y normalización RMSNorm. Incluye un modo de razonamiento nativo basado en etiquetas think, con tres niveles de esfuerzo: razonamiento completo (por defecto), sin razonamiento y esfuerzo bajo, seleccionables por consulta.

El modelo base parte de Granite-4.1-8B-Base. No se dispone en la información proporcionada del número de tokens de entrenamiento, la composición del dataset ni la existencia de fases de RLHF o DPO. La versión NPU40 no reentrena el modelo: aplica cuantización W8A16 y W6A16 con el esquema Global8 y empaqueta los tensores con `xylo-npu-compiler` para ejecución en NPU PCIe; la cuantización y el empaquetado fueron realizados por Jiyong Youn (hletrd) en Xylolabs Inc.

## Capacidades

- Generación de texto en modo decoder causal en 12 idiomas probados.
- Razonamiento en cadena de pensamiento con etiquetas think, con modos de esfuerzo completo, nulo y bajo.
- Generación de código y resolución de problemas matemáticos y de lógica multi-paso.
- Tool calling y function calling aumentados con razonamiento: el modelo decide qué herramientas invocar y por qué.
- Flujos agénticos multi-paso y conversaciones multi-turno sobre documentos extensos gracias a la ventana de 128K ampliable a 512K.
- Especialización en despliegue sobre NPU PCIe mediante los paquetes `n40pack` compilados.
- No se documentan capacidades de visión ni de audio en la información disponible.

## Casos de uso

- Atención al cliente multi-turno: con 128K de contexto nativo el modelo puede mantener el historial completo de una sesión y documentos de soporte sin truncar, y el modo de esfuerzo bajo permite responder consultas simples con menor latencia.
- Asistente de código en pipelines de CI/CD: el soporte de tool calling y el razonamiento nativo permiten que el modelo elija acciones (leer ficheros, lanzar tests) y justifique la llamada antes de ejecutarla.
- Análisis de documentos legales o contractuales largos: la extensión hasta 512K tokens permite procesar expedientes completos y responder preguntas con razonamiento explícito en el modo de pensamiento completo.
- Automatización de agentes internos sobre NPU: en servidores con tarjeta NPU PCIe y `npu40-rt` (tras la conversión de formato indicada por el autor) se puede servir el modelo W6A16 de 7,21 GB con menor huella de memoria que el W8A16 de 9,28 GB.
- Soporte multilingüe en el mercado europeo: cubre español, alemán, francés, italiano y neerlandés, además de inglés, lo que permite una única instancia para atención en varios idiomas.
- Generación de informes técnicos con trazabilidad del razonamiento: el modo think expone la cadena de razonamiento, útil para revisión interna antes de publicar la respuesta final.
- Clasificación y extracción estructurada con function calling: el modelo puede devolver llamadas a herramientas con parámetros tipados para integrarse en backends de automatización.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Ejecución en tarjeta NPU PCIe compatible con el formato `n40pack` y el runtime `npu40-rt`; no está documentado en la información disponible el modelo concreto de NPU ni su capacidad de memoria.
- Huella de los ficheros de pesos: 9,28 GB para W8A16 (Global8) y 7,21 GB para W6A16 GPTQ (Global8); el repositorio completo ocupa 16,5 GB.
- No hay datos publicados sobre si el modelo cabe en GPU de consumo ni sobre equivalencias con RTX 4090, A100 o H100 al no estar en formato estándar safetensors/GGUF.
- Opciones de despliegue documentadas: `npu40-rt` con `xylo-npu-compiler`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en el repositorio.
- Latencia y throughput: no disponible.
- Advertencia operativa: la model card indica que los ficheros usan el layout de contenedor antiguo y que `npu40-rt` solo puede cargarlos después de sustituirlos por copias convertidas en el propio repositorio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / disponibilidad |
|---|---|---|---|---|
| Xylolabs/granite-4.2-8b-NPU40 | 8B | 128K (extension a 512K) | Xylolabs Proprietary 1.0 (derivado bajo Apache 2.0) | n40pack, compilado para NPU PCIe; descargas 0 y likes 0 a fecha de actualización |
| ibm-granite/granite-4.2-8b | 8B | 128K (extension a 512K) | Apache 2.0 | bfloat16 / safetensors en Hugging Face, disponible públicamente |
| ibm-granite/granite-4.1-8b-base | 8B | No disponible | Apache 2.0 | Base del modelo 4.2; safetensors |
| Alternativas de 8B de otros proveedores | No disponible | No disponible | No disponible | No se han incluido en la información proporcionada |

## Limitaciones y advertencias

- La licencia de los ficheros compilados es propietaria (Xylolabs Proprietary License 1.0), no Apache 2.0; cualquier uso comercial depende de los términos de esa licencia y del fichero LICENSE del repositorio, que no está resumido en la información disponible.
- Los ficheros no son directamente cargables por `npu40-rt` porque usan un layout de contenedor anterior; el autor indica que solo funcionarán tras sustituirlos por copias convertidas, lo que impide usarlos hoy en producción.
- El repositorio tiene 0 descargas y 0 likes, por lo que no hay evidencia pública de uso en producción.
- La cuantización W6A16 GPTQ y W8A16 Global8 introduce degradación de precisión respecto al modelo bfloat16; no se han publicado evaluaciones de esa degradación.
- Riesgo de alucinación típico de modelos de 8B con razonamiento extendido: el modo de pensamiento completo aumenta la latencia y no garantiza corrección; conviene validar salidas en tareas críticas.
- El modelo está probado en 12 idiomas; otros idiomas pueden funcionar pero no se han validado.
- El contexto de 512K es una extensión de contexto largo; la calidad en ventanas muy superiores a 128K no está cuantificada en la información disponible.
- Solo se distribuye el decoder de texto; no hay soporte de visión ni audio documentado.
- No se documentan sesgos conocidos del modelo base en la información proporcionada.

## Enlaces

- Repositorio Hugging Face de la versión NPU: https://huggingface.co/Xylolabs/granite-4.2-8b-NPU40
- Modelo base en Hugging Face: https://huggingface.co/ibm-granite/granite-4.2-8b
- Revisión concreta del modelo base usada: https://huggingface.co/ibm-granite/granite-4.2-8b/tree/a7042144125ce5ae64f89610e8289647fc000b9a
- Repositorio del compilador NPU: https://github.com/XylolabsInc/xylo-npu-compiler
- Repositorio de utilidades bfp/GPTQ: https://github.com/XylolabsInc/tensix-bfp-gptq
- Colección Granite 4.2 Language Models: https://huggingface.co/collections/ibm-granite/granite-42-language-models
- Blog técnico de Granite 4.2: https://huggingface.co/blog/ibm-granite/granite-4-2
- Repositorio GitHub de Granite 4.2: https://github.com/ibm-granite/granite-4.2-language-models
- Licencia Apache 2.0 del modelo original: https://www.apache.org/licenses/LICENSE-2.0
- Modelo base previo Granite-4.1-8B-Base: https://huggingface.co/ibm-granite/granite-4.1-8b-base
