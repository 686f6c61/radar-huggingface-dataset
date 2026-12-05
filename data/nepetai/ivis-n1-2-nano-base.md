# nepetai/Ivis-N1.2-nano-base

## Resumen

Ivis-N1.2-nano-base es un modelo fundacional multimodal de tipo vision-language desarrollado por Nepetai, empresa que se presenta en su model card como de origen arabe. El modelo se posiciona como un sistema nativo en arabe, ingles y japones, con soporte adicional para codigo y razonamiento matematico, y combina generacion de texto con comprension de imagenes. Su propuesta diferencial es una arquitectura hibrida que mezcla capas de atencion Transformer con capas de espacio de estados (Mamba) y capas de mezcla de expertos (MoE) dispersa, buscando un coste de inferencia bajo manteniendo capacidad de contexto largo.

El identificador tecnico declarado es "2B A1.3B VL", es decir, unos 2.010 millones de parametros totales con aproximadamente 1.305 millones activos por token. No obstante, el recuento real de pesos en formato safetensors asciende a 2.824 millones de parametros, una discrepancia que conviene tener en cuenta al planificar el despliegue. La ventana de contexto declarada alcanza los 128.000 tokens, con un vocabulario reducido de 13.752 tokens.

Es relevante ahora porque ocupa un nicho poco cubierto: modelos multimodales pequenos con contexto muy largo y enfasis explicito en arabe, una lengua infrarrepresentada en el ecosistema open source. Su licencia Apache-2.0 facilita la adopcion comercial, aunque la documentacion disponible es escasa y no se publican resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida Transformer + Mamba SSM + MoE dispersa |
| Parametros totales | 2.010.071.296 declarados; 2.824.627.496 reales en safetensors |
| Parametros activos | 1.305.370.880 (~1,3 B, top-1 routing) |
| Longitud de contexto | 128.000 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | arabe, ingles, japones |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (custom_code) |

## Arquitectura y entrenamiento

La arquitectura es hibrida y consta de 24 capas: 18 capas de atencion Transformer con Grouped Query Attention (32 cabezas de consulta y 8 de clave/valor) intercaladas con 6 capas Mamba Selective SSM, insertadas segun el patron de una capa Mamba cada cuatro capas. Sobre esta base se anaden 4 capas de mezcla de expertos con 8 expertos cada una y enrutamiento top-1, es decir, solo se activa un experto por token. La dimension oculta es 2048, la dimension intermedia de la FFN es 5324 y la de los expertos MoE es 4096. El vocabulario es de 13.752 tokens, deliberadamente compacto para cubrir arabe, ingles, japones, codigo y matematicas.

El modelo incorpora un codificador visual para entrada de imagenes, lo que lo convierte en un sistema vision-language. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o ajuste por instrucciones. Tampoco se documentan innovaciones como decodificacion especulativa. La combinacion de Mamba y MoE sugiere un objetivo de eficiencia en inferencia y de manejo de secuencias largas, pero al no haber datos de entrenamiento publicados no es posible verificar el rendimiento real de estas elecciones.

## Capacidades

- Generacion de texto conversacional multi-turno en arabe, ingles y japones.
- Razonamiento matematico paso a paso, con ejemplos de resolucion de ecuaciones en la model card.
- Generacion de codigo, incluyendo funciones en Python.
- Comprension de imagenes mediante codificador visual (vision-language).
- Razonamiento de multiples pasos orientado a agentes, segun las etiquetas del repositorio.
- Soporte declarado de tool calling y function calling (etiqueta "agent").
- Contexto largo de hasta 128.000 tokens para documentos extensos o conversaciones prolongadas.
- Capacidades multilingues nativas limitadas a los tres idiomas indicados.

## Casos de uso

- Atencion al cliente en arabe: el modelo puede gestionar conversaciones multi-turno con historial largo gracias a su ventana de 128.000 tokens, adecuado para soporte regional donde los modelos occidentales rinden peor en dialectos y registro formal arabe.
- Procesamiento de documentos largos con imagenes: al combinar vision y contexto extendido, sirve para extraer informacion de informes escaneados, facturas o contratos en arabe e ingles en un solo paso.
- Generacion de codigo asistida: su soporte de tool calling permite integrarlo en pipelines de CI/CD o en asistentes de IDE para autocompletado y explicacion de funciones.
- Razonamiento matematico educativo: util para tutoria automatica que resuelve y explica problemas paso a paso, con temperatura baja (0,2) recomendada por el autor para respuestas deterministas.
- Asistencia multimodal en japones: nicho para aplicaciones de traduccion o descripcion de imagenes en entornos japoneses, uno de los pocos modelos abiertos que declara este idioma junto al arabe.
- Agentes autonomos de bajo coste: con solo 1,3 B de parametros activos por token, es viable desplegar agentes que encadenan llamadas a herramientas en hardware modesto.
- Moderacion y clasificacion de contenido multilingue: su vocabulario compacto y contexto largo permiten analizar hilos completos de conversacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: en torno a 5,6 GB segun el recuento real de safetensors (2,82 B parametros), o unos 4 GB segun los parametros declarados (2,01 B).
- En cuantizacion de 8 bits: aproximadamente 2,8-3 GB; en 4 bits: alrededor de 1,5-2 GB.
- Cabe en GPU de consumo: si, en tarjetas con 6-8 GB o mas, como RTX 3060, RTX 4060, RTX 4070 o superiores.
- GPU profesionales recomendadas para produccion: A100, H100 o L40S para mayor throughput y contexto largo.
- Opciones de despliegue: al usar custom_code, requiere confiar en el codigo remoto del repositorio; vLLM, TGI o llama.cpp solo si existe soporte para la arquitectura hibrida Mamba-MoE, que no esta confirmado. Alternativa segura: transformers con trust_remote_code.
- Latencia y throughput: no disponible. La activacion de solo 1,3 B parametros por token sugiere latencia baja, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Ivis-N1.2-nano-base | 2,0 B declarados (2,82 B reales), 1,3 B activos | 128.000 | Apache-2.0 | Hibrido Mamba-MoE, vision, arabe/ingles/japones |
| Qwen2-VL-2B | 2 B | 32.768 | Apache-2.0 | Vision-language, multilingue amplio, benchmarks publicos |
| SmolVLM-2B | 2 B | 8.192 | Apache-2.0 | Vision-language compacto, orientado a eficiencia |
| Gemma-2-2B | 2,6 B | 8.192 | Gemma license | Solo texto, sin vision |

La comparativa se limita a parametros, contexto y licencia porque no hay benchmarks publicados de Ivis-N1.2-nano-base que permitan contrastar calidad. Frente a alternativas como Qwen2-VL o SmolVLM, Ivis ofrece contexto mucho mayor y enfoque nativo en arabe, pero carece de evaluaciones verificables.

## Limitaciones y advertencias

- No hay benchmarks publicados, por lo que la calidad real en razonamiento, codigo o vision no puede verificarse.
- Discrepancia entre los parametros declarados (2,01 B) y los reales en safetensors (2,82 B); planificar el hardware con el dato real.
- El repositorio ocupa 140,1 GB, muy superior a lo esperado para un modelo de este tamano, lo que sugiere pesos duplicados o checkpoints adicionales; revisar antes de descargar.
- Requiere custom_code y trust_remote_code, lo que implica ejecutar codigo del autor y supone un riesgo de seguridad en entornos de produccion.
- Idiomas limitados a arabe, ingles y japones; el rendimiento en castellano u otras lenguas no esta documentado y probablemente sea deficiente.
- Riesgo de alucinacion no cuantificado; la model card recomienda temperatura 0,2 y max_new_tokens 256, valores conservadores que limitan la creatividad.
- La licencia Apache-2.0 permite uso comercial, pero el autor reclama derechos de propiedad intelectual sobre el diseno arquitectonico, lo que genera ambiguedad legal.
- Documentacion de entrenamiento inexistente: sin datos de dataset, sesgos o proceso de alineacion, es dificil evaluar sesgos conocidos.
- El modelo tiene solo 1 like y 4615 descargas en el momento de la consulta, senal de adopcion muy limitada y ausencia de validacion por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/nepetai/Ivis-N1.2-nano-base
- No se han encontrado papers, blogs, repositorios o demos adicionales en la informacion proporcionada.
