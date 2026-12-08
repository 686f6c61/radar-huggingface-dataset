# nepetai/Ivis-N1.2-nano-base

## Resumen

Ivis-N1.2-nano-base es un modelo de lenguaje multimodal desarrollado por la empresa Nepetai, presentado como un modelo fundacional orientado principalmente al arabe, con soporte nativo de ingles y japones. Emplea una arquitectura hibrida que combina capas de atencion Transformer con GQA, capas de espacio de estados selectivo (Mamba Selective SSM) y capas de mezcla de expertos dispersa (Sparse MoE), lo que busca reducir el coste computacional por token manteniendo capacidad de representacion.

El modelo se publica como "nano" dentro de la familia Ivis N1.2, con un tamano declarado de aproximadamente 2.010 millones de parametros totales y 1.305 millones de parametros activos por token (configuracion 2B A1.3B). La model card lo describe como modelo vision-language, con un codificador visual y capacidad de razonamiento, ademas de una ventana de contexto declarada de 128.000 tokens y un vocabulario compacto de 13.752 tokens orientado a arabe, ingles, japones, codigo y matematicas.

Su relevancia actual radica en la escasez de modelos fundacionales abiertos con foco real en arabe y en arquitecturas hibridas eficientes: combina mecanismos de atencion con SSM y MoE, una combinacion poco frecuente en modelos de este tamano. La licencia Apache-2.0 facilita su adopcion comercial, aunque conviene contrastar los datos declarados en la model card con los pesos reales publicados en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida Transformer-Mamba-MoE (18 capas de atencion GQA + 6 capas Mamba SSM + 4 capas MoE) |
| Parametros totales | 2.010.071.296 (~2,01 B) segun model card; 2.824.627.496 segun safetensors |
| Parametros activos | 1.305.370.880 (~1,30 B) |
| Longitud de contexto | 128.000 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Arabe, ingles, japones (etiquetas: ar, en, ja) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (custom_code) |

## Arquitectura y entrenamiento

La arquitectura es hibrida y esta compuesta por 24 capas neuronales: 18 capas de atencion Transformer con Grouped Query Attention (32 cabezas de consulta y 8 de clave/valor), 6 capas Mamba Selective SSM intercaladas (una capa Mamba cada 4 capas) y 4 capas de mezcla de expertos dispersa con 8 expertos por capa y enrutamiento Top-1 (un solo experto activo por token). La dimension oculta es de 2048, la dimension intermedia FFN de 5324 y la dimension de los expertos MoE de 4096. El vocabulario es de 13.752 tokens, deliberadamente compacto para cubrir arabe, ingles, japones, codigo y matematicas.

La model card menciona un codificador visual (componente VL) y capacidad de razonamiento, pero no detalla el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron fases de RLHF, DPO o ajuste por preferencias. Tampoco se documentan innovaciones de decodificacion como decodificacion especulativa ni detalles sobre el preentrenamiento del codificador visual. Toda esta informacion debe considerarse no disponible.

## Capacidades

- Generacion de texto y conversacion multi-turno en arabe, ingles y japones.
- Razonamiento matematico y resolucion de problemas paso a paso (la model card incluye ejemplos de ecuaciones).
- Generacion de codigo, con ejemplos de funciones en Python en la model card.
- Capacidad multimodal de vision (etiqueta vision-language y mencion de codificador visual), aunque sin especificacion tecnica del encoder.
- Razonamiento multi-paso y modo de razonamiento declarado en las etiquetas del modelo.
- Soporte declarado para casos de uso de agentes (etiqueta agent), sin documentacion sobre tool calling o function calling.
- Ventana de contexto larga de 128.000 tokens para documentos extensos.
- Multilinguee limitado a los tres idiomas declarados; no se documenta cobertura adicional.

## Casos de uso

- Atencion al cliente en arabe: el modelo puede gestionar conversaciones multi-turno con historial largo gracias a su ventana de 128.000 tokens, adecuado para soporte en centros de contacto regionales.
- Procesamiento de documentos legales o administrativos en arabe: la ventana larga permite resumir contratos o expedientes completos sin truncamiento agresivo.
- Generacion de codigo asistida en entornos de desarrollo: util para autocompletar funciones, generar tests o explicar fragmentos, integrándose en editores mediante su API de text-generation.
- Tutoria educativa en matematicas: resolucion paso a paso de ecuaciones y problemas, con salida en arabe o ingles para estudiantes de la region.
- Analisis de imagenes con descripcion textual: al disponer de codificador visual, puede emplearse para generar descripciones o responder preguntas sobre imagenes en aplicaciones de accesibilidad.
- Traduccion y localizacion entre arabe, ingles y japones: util en flujos de contenido que cubren esos tres mercados.
- Agentes de automatizacion documental: con contexto largo y razonamiento multi-paso, puede encadenar extraccion, resumen y verificacion sobre lotes de documentos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 5,6 GB solo de pesos (2,82 B parametros segun safetensors), mas overhead de activaciones y cache KV; en la practica, entre 8 y 12 GB para contexto moderado.
- En cuantizacion de 8 bits: alrededor de 3 GB de pesos; en 4 bits, alrededor de 1,5 GB, aunque no se documentan formatos GGUF oficiales.
- GPU recomendadas: A100 o H100 para contexto completo de 128K; RTX 4090 o RTX 3090 para inferencia en FP16 con contexto reducido.
- Cabe en GPU de consumo (RTX 3060 12 GB, RTX 4070, RTX 4090) en FP16 con contexto moderado o en cuantizaciones de 8/4 bits.
- Opciones de despliegue: al usar custom_code y safetensors, requiere transformers con confianza en codigo remoto; no se documenta soporte oficial en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la arquitectura MoE con Top-1 sugiere un coste por token cercano al de un modelo de 1,3 B activos, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Ivis-N1.2-nano-base | 2,01 B (1,30 B activos) | 128.000 | Apache-2.0 | Hibrido Transformer-Mamba-MoE, foco arabe, VL |
| Qwen2.5-1.5B | 1,54 B | 32.768 | Apache-2.0 | Transformer denso, multilingue amplio, sin vision |
| Gemma 2 2B | 2,61 B | 8.192 | Gemma license | Transformer denso, sin vision, contexto corto |
| SmolLM2-1.7B | 1,71 B | 8.192 | Apache-2.0 | Transformer denso, orientado a ingles |

La comparativa es orientativa: no hay benchmarks publicados de Ivis-N1.2-nano-base que permitan contrastar calidad frente a estas alternativas. Su principal diferenciador es la combinacion de contexto largo, arquitectura hibrida y foco en arabe, frente a modelos densos con contextos mas cortos.

## Limitaciones y advertencias

- Existe una discrepancia entre los parametros declarados en la model card (2,01 B) y los del safetensors (2,82 B); conviene verificar los pesos antes de usarlos en produccion.
- No se documentan datos de entrenamiento, composicion del dataset ni procesos de alineacion (RLHF/DPO), lo que impide evaluar sesgos y calidad.
- Riesgo de alucinacion no cuantificado; al no haber benchmarks, no hay evidencia publica de robustez.
- Cobertura limitada a arabe, ingles y japones; el rendimiento fuera de esos idiomas es incierto.
- La capacidad multimodal se declara pero no se especifica el codificador visual ni el formato de entrada de imagenes.
- El uso de custom_code implica ejecutar codigo remoto al cargar el modelo; revisar el codigo antes de desplegarlo.
- Licencia Apache-2.0 permite uso comercial, pero no hay garantias del autor sobre exactitud o idoneidad.
- No se documenta soporte en frameworks de inferencia estandar (vLLM, llama.cpp), lo que complica el despliegue a escala.

## Enlaces

- Hugging Face: https://huggingface.co/nepetai/Ivis-N1.2-nano-base
