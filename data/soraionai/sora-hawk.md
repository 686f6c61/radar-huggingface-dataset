# SoraionAI/Sora-Hawk

## Resumen

Sora-Hawk es un modelo de lenguaje y vision (vision-language model) publicado por SoraionAI en el Hub de Hugging Face, distribuido en formato GGUF para su uso con llama.cpp. Los metadatos del repositorio indican que deriva de la familia Qwen3.5 y que fue afinado y convertido con Unsloth. El repositorio ocupa 6,8 GB y los metadatos del Hub declaran 9.197.093.888 parametros en los pesos completos, lo que lo situa en la horquilla de los modelos de aproximadamente 9.000 millones de parametros.

El problema que resuelve es el de ofrecer un modelo multimodal (texto e imagen) cuantizado y listo para ejecutarse en local con llama.cpp, con soporte de plantillas Jinja (`--jinja`) y un proyector multimodal separado (`F16-mmproj.gguf`), lo que permite desplegarlo en hardware de consumo sin depender de servicios en la nube.

Es relevante ahora porque la publicacion es muy reciente (creada y actualizada el 24 de diciembre de 2026) y presenta cero descargas y cero likes, por lo que debe tratarse como un modelo de disponibilidad temprana y sin validacion comunitaria. La model card no aporta informacion sobre licencia, idiomas, datos de entrenamiento ni evaluaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (vision-language) derivada de Qwen3.5; detalles internos no disponibles |
| Parametros totales | 9.197.093.888 (metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (archivo principal) y proyector multimodal en F16 (`F16-mmproj.gguf`) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (llama.cpp) |

Otros datos del repositorio: tamano del repo 6,8 GB; archivos listados `Qwen3.5-9B.Q4_K_M.gguf` y `Qwen3.5-9B.F16-mmproj.gguf`; tags `gguf`, `qwen3_5`, `llama.cpp`, `llama-cpp`, `unsloth`, `vision-language-model`, `endpoints_compatible`, `conversational`.

## Arquitectura y entrenamiento

La model card solo indica que el modelo fue afinado y convertido a GGUF con Unsloth, y que existe un proyector multimodal separado en F16, lo que confirma una arquitectura de vision-language con encoder visual conectado a un LLM base de la familia Qwen3.5. No se documenta el tipo exacto de atencion, si hay decodificacion especulativa, ni la composicion de capas.

No hay informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF, DPO u otras tecnicas de alineamiento, ni sobre el proceso de ajuste (full fine-tuning o LoRA) aplicado antes de la fusion a bf16 que menciona la propia tarjeta. Todo ello debe considerarse no disponible.

## Capacidades

- Generacion de texto conversacional en formato chat mediante plantillas Jinja (`--jinja`).
- Comprension de imagen al estilo de un modelo vision-language, usando el proyector multimodal (`llama-mtmd-cli -hf SoraionAI/Sora-Hawk --jinja`).
- Ejecucion local con llama.cpp; el uso de texto puro se realiza con `llama-cli` y el multimodal con `llama-mtmd-cli`.
- Compatibilidad declarada con "endpoints compatible" en los tags del Hub, orientada a servidores compatibles con API de chat.
- Capacidades de tool calling, agentes, razonamiento multi-paso o modo thinking: no disponibles, no se documentan en la informacion proporcionada.
- Soporte de audio: no disponible.
- Cobertura multilingue: no disponible.

## Casos de uso

- Asistente conversacional local de texto: el modelo puede atender dialogos mediante `llama-cli --jinja`, aprovechando el formato de chat de llama.cpp para integrarlo en aplicaciones de escritorio o scripts sin conexion a servicios externos.
- Analisis de imagenes en local: con `llama-mtmd-cli` y el proyector `F16-mmproj.gguf`, se pueden describir capturas, extraer texto de imagenes o responder preguntas sobre fotografias desde un portatil con GPU de consumo.
- Prototipado de aplicaciones multimodales con API compatible: los tags de "endpoints compatible" permiten exponer el modelo detras de un servidor estilo OpenAI y sustituir en desarrollo a APIs de pago antes de validar el flujo de producto.
- Clasificacion y etiquetado de imagenes en lotes reducidos: procesar pequenos conjuntos de imagenes con prompts estructurados para tareas de moderacion o categorizacion, siempre que se valide manualmente la calidad por la ausencia de benchmarks.
- Entorno educativo y de investigacion en cuantizacion: el flujo de Unsloth + GGUF permite estudiar el impacto de la cuantizacion Q4_K_M frente a bf16 en un modelo de unos 9.000 millones de parametros y con rama de vision.
- Evaluacion comparativa de modelos Qwen3.5 afinados: como candidato A/B frente a otras variantes GGUF de la misma familia, midiendo calidad linguistica y multimodal en tareas propias del equipo.
- Integracion en pipelines de llama.cpp para CI: ejecutar pruebas de regresion de prompts con `llama-cli` o `llama-server` como parte de pruebas automatizadas de un producto basado en LLM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el archivo Q4_K_M de un modelo de aproximadamente 9.000 millones de parametros suele ocupar en torno a 5-6 GB, coherente con un repositorio de 6,8 GB que incluye el proyector F16. A ello hay que sumar KV cache y overhead de contexto, cuyo impacto no se puede calcular porque la longitud de contexto no esta documentada.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas de VRAM (por ejemplo RTX 3060 Ti de 8 GB, RTX 4060 Ti de 16 GB, RTX 4070, RTX 4080 y RTX 4090). Con 8 GB el margen es ajustado, especialmente en el modo multimodal.
- GPU recomendadas: RTX 4090 (24 GB) para holgura total y contexto largo; A100 o H100 solo si se necesita servir a varios usuarios o con contextos extensos; tarjetas de 16 GB como RTX 4060 Ti son un punto medio razonable.
- Despliegue: `llama-cli` (texto), `llama-mtmd-cli` (multimodal con `F16-mmproj.gguf`) y `llama-server` para compatibilidad con endpoints de chat. Con Ollama hay una restriccion explicita: no soporta archivos mmproj separados para modelos de vision, por lo que la propia tarjeta indica crear el modelo a partir del bf16 fusionado con un `Modelfile`.
- vLLM, TGI u otros motores: no disponible en la informacion proporcionada; al ser pesos GGUF, el motor de referencia es llama.cpp.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Sora-Hawk (SoraionAI) | 9,20 B | no disponible | Si (mmproj separado) | GGUF (Q4_K_M + F16 mmproj) | no disponible | Hub, 0 descargas, 0 likes |
| Modelos base de la familia Qwen3.5 | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible en la informacion |
| Otras variantes GGUF afinadas con Unsloth | no disponible | no disponible | no disponible | GGUF | no disponible | no disponible en la informacion |

No hay datos suficientes en la informacion proporcionada para comparar rendimiento con alternativas concretas; la unica comparacion fiable es que Sora-Hawk se identifica como derivado de Qwen3.5 y, por tanto, su base de referencia serian los modelos originales de esa familia, cuyos detalles no se incluyen aqui.

## Limitaciones y advertencias

- Licencia no disponible: no se puede asumir uso comercial permitido; conviene contactar con el autor o consultar el repositorio antes de desplegarlo en produccion.
- Cero descargas y cero likes: no existe validacion comunitaria del comportamiento real del modelo.
- Idiomas no declarados: el soporte de castellano u otros idiomas no esta garantizado ni documentado.
- Longitud de contexto no declarada, lo que impide dimensionar el uso de memoria y la idoneidad para conversaciones largas.
- Sin benchmarks publicados; cualquier evaluacion de calidad debe realizarse localmente antes de adoptar el modelo.
- Riesgo de alucinacion y sesgos: inherentes a un LLM de 9.000 millones de parametros sin documentacion de alineamiento; no disponible informacion sobre RLHF o filtros de seguridad.
- Con Ollama no funciona directamente el flujo multimodal por el mmproj separado; requiere reempaquetado con el bf16 fusionado.
- Nomenclatura: los archivos conservan el prefijo `Qwen3.5-9B`, por lo que hay que verificar versiones y fijar el hash del repositorio para evitar cambios inesperados.

## Enlaces

- Hugging Face: https://huggingface.co/SoraionAI/Sora-Hawk
- Unsloth (herramienta usada para el ajuste y la conversion a GGUF): https://github.com/unslothai/unsloth
- llama.cpp (motor de inferencia para GGUF): https://github.com/ggml-org/llama.cpp
- Ollama (nota sobre modelos de vision y llmproj/mmproj): https://ollama.com/
