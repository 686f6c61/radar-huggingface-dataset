# zeekay/zen5

## Resumen
Zen 5 (9B) en version MLX 4-bit es una bifurcacion de investigacion personal (edicion de Zach Kelling, zeekay) del checkpoint canonico `zenlm/zen5`, un modelo de lenguaje multimodal de 9.000 millones de parametros en arquitectura densa desarrollado por Hanzo AI, Inc. y la Zoo Labs Foundation. El modelo combina texto y vision sobre una arquitectura denominada Hybrid Gated DeltaNet Transformer, con 32 capas, un tamano oculto de 4.096 y una ventana de contexto de hasta 262.144 tokens.

Esta ficha concreta corresponde a la cuantizacion afin 4-bit para Apple Silicon MLX (`group_size=64`), distribuida en 4 shards `.safetensors` que suman 9,36 GB. El objetivo de la publicacion es facilitar la inferencia local en equipos con chip Apple (serie M) reduciendo la huella de pesos desde los 16 bits BF16 del checkpoint original.

Su relevancia actual reside en la combinacion de contexto muy largo (262K tokens), modalidad vision-texto y licencia Apache 2.0 en un modelo de 9B denso, lo que permite ejecutarlo en hardware de consumo con memoria unificada. No obstante, el repositorio presenta 0 descargas y 0 likes en el momento de la consulta, y no incluye resultados de benchmarks publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zen 5 Multimodal Hybrid Gated DeltaNet Transformer |
| Parametros totales | 9B (denso, texto + vision) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | Hasta 262.144 tokens |
| Tipos de cuantizacion | MLX affine 4-bit (`group_size=64`); checkpoint base en BF16 de 16 bits |
| Idiomas soportados | Ingles (en), chino (zh), multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (4 shards `.safetensors`, 9,36 GB) |
| Capas / tamano oculto | 32 capas / 4.096 |
| Libreria de inferencia | MLX (`mlx-lm`, `hanzo-engine`) |

## Arquitectura y entrenamiento
El modelo emplea una arquitectura hibrida basada en Gated DeltaNet combinada con mecanismos de atencion tipo transformer, segun la model card. La variante es multimodal (procesa texto e imagen) y densa, con 32 capas y dimension oculta de 4.096. El checkpoint publicado no es el modelo original entrenado desde cero, sino un fine-tuning de `zenlm/zen5` (relacion `base_model: finetune`) reconvertido a cuantizacion MLX 4-bit con `group_size=64`.

No se dispone en la informacion proporcionada de detalles sobre el volumen de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni innovaciones tecnicas adicionales mas alla de la propia arquitectura Gated DeltaNet hibrida. Tampoco se documenta si el proceso de cuantizacion incluyo calibracion especifica o evaluacion de degradacion respecto al checkpoint BF16.

## Capacidades
- Generacion de texto y conversacion multi-turno (pipeline `text-generation`, etiqueta `conversational`).
- Comprension multimodal texto + vision, segun la descripcion del modelo ("multimodal text + vision").
- Contexto muy largo de hasta 262.144 tokens, adecuado para tareas de recuperacion y analisis sobre documentos extensos.
- Soporte multilingue con enfasis en ingles y chino.
- Ejecucion local en Apple Silicon mediante MLX.
- No se documenta en la informacion disponible soporte explicito de tool calling, function calling, modo thinking ni agentes multi-paso.
- No se documenta soporte de audio.

## Casos de uso
- Analisis de repositorios extensos en local: con 262K tokens de contexto, el modelo puede cargar varios ficheros de codigo y responder preguntas sobre dependencias o arquitectura sin recuperacion externa, ejecutandose en un Mac con memoria unificada.
- Asistente de documentacion tecnica en espanol/ingles/chino: generacion de resumenes y respuestas sobre manuales largos aprovechando la ventana de contexto y el soporte multilingue.
- Procesamiento de imagenes con descripcion textual: al ser multimodal, permite tareas como extraccion de texto de capturas o descripcion de diagramas tecnicos acompanados de preguntas en texto.
- Prototipado de investigacion en Apple Silicon: el formato MLX 4-bit reduce la huella a 9,36 GB, lo que facilita experimentar con un modelo de 9B en portatiles y equipos de sobremesa con chip M.
- Generacion de codigo asistida sin conexion: el ejemplo de la model card (busqueda binaria determinista en Rust con tests) indica uso para tareas de programacion en entornos aislados.
- Evaluacion comparativa de cuantizaciones: util como referencia para medir la perdida de calidad entre BF16 y 4-bit en tareas de contexto largo.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM/memoria unificada estimada: 9,36 GB solo para pesos en 4-bit; con KV cache para contexto muy largo la memoria requerida crece de forma significativa (no se proporciona cifra concreta).
- Hardware objetivo: Apple Silicon (MLX); no es un formato directamente ejecutable en GPU NVIDIA sin conversion.
- GPU de consumo: adecuado para equipos Apple con al menos 16 GB de memoria unificada; no se especifican modelos concretos (M1/M2/M3/M4) en la informacion disponible.
- GPU de datacenter recomendadas: no disponible (el formato MLX no esta pensado para A100/H100 sin reconversion).
- Opciones de despliegue: `hanzo-engine serve --model zeekay/zen5` y `mlx_lm.generate --model zeekay/zen5`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Formato / disponibilidad |
|---|---|---|---|---|---|
| zeekay/zen5 (MLX 4-bit) | 9B denso | 262.144 tokens | Si (texto + vision) | Apache 2.0 | Safetensors MLX, 9,36 GB |
| zenlm/zen5 (base BF16) | 9B denso | 262.144 tokens | Si (texto + vision) | Apache 2.0 | Safetensors BF16, repo canonico |
| Alternativas de 9B comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de datos de modelos comparables de terceros con los que contrastar rendimiento, contexto o licencia.

## Limitaciones y advertencias
- Es una bifurcacion personal de investigacion ("Personal research fork"), no la publicacion oficial de Hanzo AI; conviene validar su comportamiento frente al checkpoint canonico `zenlm/zen5`.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que implica ausencia de validacion comunitaria.
- No hay benchmarks publicados: el rendimiento real y la degradacion por cuantizacion 4-bit no estan verificados.
- La cuantizacion 4-bit puede introducir perdida de precision, especialmente en tareas de razonamiento y contexto largo; el grado de impacto no esta documentado.
- El formato MLX limita el despliegue a Apple Silicon; no es portable a stacks CUDA sin conversion previa.
- Riesgo de alucinacion inherente a modelos de lenguaje; no se documentan mitigaciones.
- El soporte multilingue se declara de forma generica ("multilingual") con enfasis en ingles y chino; el rendimiento en espanol no esta verificado.
- No se documenta soporte de tool calling ni de agentes, por lo que no se recomienda su uso en pipelines que dependan de estas capacidades sin evaluacion previa.
- Licencia Apache 2.0 permite uso comercial, pero debe conservarse el aviso NOTICE y las atribuciones de terceros del repositorio base.

## Enlaces
- Hugging Face (este repositorio): https://huggingface.co/zeekay/zen5
- Modelo base canonical: https://huggingface.co/zenlm/zen5
- Licencia: https://huggingface.co/zenlm/zen5/raw/main/LICENSE
- NOTICE: https://huggingface.co/zenlm/zen5/raw/main/NOTICE
- Sitio del autor: https://zeekay.io
- Blog del autor: https://blog.zeekay.io
- Hanzo AI: https://hanzo.ai
- Zen LM: https://zenlm.io
- Zoo Labs Foundation: https://zoo.ngo
- Zoo Network: https://zoo.network
