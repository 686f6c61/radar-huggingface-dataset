# queuedog/Comet_60B_A12B_BF16-oQ4e-mtp

## Resumen

Comet_60B_A12B_BF16-oQ4e-mtp es una cuantizacion mixta en formato MLX del modelo Comet 60B, una variante de la familia Nemotron H Omni (identificada por el tag `nemotron_h_omni`) con arquitectura mixta y 59.729 millones de parametros totales, de los cuales 12B son activos segun el propio nombre del checkpoint. El autor de la cuantizacion es el usuario queuedog, que la ha generado con la herramienta oQ (oMLX v0.7.3) aplicando precision mixta por capas.

El modelo combina un backbone de lenguaje de 59.075B de parametros con un modulo de vision de 0.654B, lo que lo convierte en un modelo multimodal (texto e imagen) orientado a inferencia en hardware Apple Silicon gracias al formato MLX. La cuantizacion reduce el checkpoint a 34,286 GiB con un promedio efectivo de 4,931 bits por peso, manteniendo en BF16 solo el 1,169% de los pesos (0,698B), presumiblemente capas criticas.

Es relevante porque permite ejecutar un modelo de ~60B parametros con 12B activos en equipos con memoria unificada de 64 GB o superior, algo imposible con el checkpoint BF16 original. La ficha se basa exclusivamente en la informacion disponible en Hugging Face; la model card no documenta arquitectura detallada, datos de entrenamiento ni benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Nemotron H Omni (tag del repo); transformer hibrido multimodal con modulo de vision; detalles no disponibles |
| Parametros totales | 59.728.962.566 (59,729B) |
| Parametros activos | 12B (segun nombre del checkpoint; no confirmado en model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta oQ: affine 4-bit grupo 64 (85,390%), 5-bit (4,952%), 6-bit (4,633%), 8-bit (3,855%) y BF16 (1,169%); media efectiva 4,931 bits/peso |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors con cuantizacion MLX (libreria `mlx`), custom_code |

## Arquitectura y entrenamiento

El tag `nemotron_h_omni` sugiere una variante de la familia Nemotron H de NVIDIA con capacidad omni (multimodal). El checkpoint incluye dos componentes claramente separados: un modelo de lenguaje de 59.075B parametros (33.069 GiB en esta cuantizacion) y un codificador de vision de 0.654B parametros (1.217 GiB). El sufijo A12B indica 12B parametros activos, lo que apunta a una arquitectura de mezcla de expertos (MoE) o a un esquema hibrido con activacion dispersa, aunque la model card no lo confirma explicitamente.

No hay informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el proceso de alineacion (RLHF, DPO) ni innovaciones tecnicas del modelo base. La unica informacion tecnica disponible se refiere al proceso de cuantizacion: oMLX v0.7.3 con oQ aplica distintos niveles de precision por tensor, asignando 4 bits a la mayoria de pesos y elevando a 5, 6, 8 bits o BF16 en capas seleccionadas para preservar calidad. El checkpoint fue re-cuantizado el 2026-11-16, por lo que versiones anteriores deben descartarse.

## Capacidades

- Generacion de texto y razonamiento: el backbone de lenguaje de 59B parametros (12B activos) soporta tareas generativas generales.
- Procesamiento de vision: el modulo de vision de 0.654B parametros habilita entrada de imagenes, consistente con la designacion "omni".
- Capacidades multimodales: al combinar lenguaje y vision, puede abordar tareas imagen-texto, aunque la model card no detalla tareas concretas.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles.
- Modo thinking, audio u otras capacidades especiales: no disponibles.

## Casos de uso

- Inferencia local en Apple Silicon: el checkpoint MLX de 34,286 GiB cabe en un Mac con 64 GB de memoria unificada, permitiendo ejecutar un modelo de ~60B en un equipo de sobremesa sin GPU dedicada.
- Prototipado de aplicaciones multimodales: el modulo de vision permite experimentar con pipelines imagen-texto en local antes de migrar a infraestructura cloud.
- Procesamiento de documentos con imagenes: extraccion y resumen de informacion de capturas, diagramas o formularios combinando el codificador visual con el generador de texto.
- Evaluacion de cuantizacion: util como referencia para medir la perdida de calidad de la cuantizacion mixta oQ frente al checkpoint BF16 en tareas de lenguaje y vision.
- Desarrollo offline y privacidad: al ejecutarse integramente en local, es adecuado para entornos con requisitos de confidencialidad donde no se permite enviar datos a APIs externas.
- Investigacion en eficiencia de inferencia: permite estudiar el rendimiento de un modelo con 12B parametros activos sobre 59B totales en hardware consumer, midiendo throughput y latencia reales.
- Fine-tuning ligero o adaptadores: el formato MLX y el tamano reducido facilitan experimentos de ajuste con LoRA en equipos de gama alta de Apple.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 34,286 GiB solo para pesos; con overhead de contexto y cache KV, se recomienda un minimo de 48 GB y preferiblemente 64 GB o mas.
- GPU recomendadas: no aplica directamente, ya que el formato es MLX y esta pensado para Apple Silicon (M1/M2/M3/M4 Max o Ultra). Para versiones alternativas del modelo base en CUDA se requeririan A100 80GB o H100.
- Cabe en consumer GPU: no en GPUs NVIDIA consumer por el formato MLX; en Apple Silicon, si en configuraciones con 64 GB o mas de memoria unificada.
- Opciones de despliegue: mlx-lm y el ecosistema oMLX; no es compatible directamente con vLLM, llama.cpp, Ollama o TGI sin conversion de formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Formato | Licencia |
|---|---|---|---|---|---|
| Comet_60B_A12B-oQ4e (este) | 59,729B | 12B | no disponible | MLX safetensors 4,931 bits | no disponible |
| Modelo base Comet 60B BF16 | 59,729B | 12B | no disponible | safetensors BF16 | no disponible |
| Nemotron H Omni (familia) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento ni de especificaciones de contexto que permitan una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- La cuantizacion a 4,931 bits/peso puede degradar la calidad frente al checkpoint BF16, especialmente en tareas de razonamiento complejo y matematicas.
- La model card no documenta sesgos conocidos, tasas de alucinacion ni evaluaciones de seguridad.
- No hay informacion sobre la licencia: el uso comercial no puede asumirse sin verificar la licencia del modelo base Comet.
- El formato MLX limita el despliegue a hardware Apple Silicon; no es portable a CUDA sin conversion.
- El checkpoint fue re-cuantizado el 2026-11-16; copias anteriores pueden tener distribuciones de bits distintas y peor calidad.
- Requiere `custom_code` en la carga, lo que implica confiar en el codigo remoto del repositorio.
- No se especifican idiomas soportados ni longitud de contexto, lo que impide garantizar su comportamiento en produccion multilingue o con contextos largos.
- El modelo tiene solo 159 descargas y 0 likes: no cuenta con validacion comunitaria significativa.

## Enlaces

- Hugging Face: https://huggingface.co/queuedog/Comet_60B_A12B_BF16-oQ4e-mtp
- Repositorio de la herramienta de cuantizacion oQ (oMLX): https://github.com/jundot/omlx
