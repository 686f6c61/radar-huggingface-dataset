# orcarouter/Hy-MT3-30B-A3B-abliterated-MLX

## Resumen

Hy-MT3-30B-A3B-abliterated-MLX es una conversion a formato MLX del modelo de traduccion automatica Hy-MT3-30B-A3B de Tencent, realizada por el usuario orcarouter. El modelo base es un transformer de arquitectura Mixture-of-Experts (MoE) con 30.000 millones de parametros totales y aproximadamente 3.000 millones de parametros activos por token, disenado especificamente para traduccion multilingue. La variante "abliterated" aplica una modificacion de pesos orientada a eliminar el comportamiento de rechazo (uncensoring), y el sufijo MLX indica que los pesos estan empaquetados para ejecucion en Apple Silicon mediante la libreria mlx-lm.

La relevancia de esta ficha radica en que combina tres dimensiones poco frecuentes: un modelo MoE de gran tamano pero baja activacion (eficiente en inferencia), un alcance de traduccion que cubre mas de 100 idiomas segun los tags del repositorio, y un formato optimizado para hardware de consumo de Apple. El repositorio ocupa 37,4 GB y utiliza cuantizacion de precision mixta con pesos en safetensors. La licencia declarada es Apache 2.0, aunque el acceso al repositorio esta restringido (gated) y requiere aceptar condiciones en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) |
| Parametros totales | 30.000 millones (segun el nombre del modelo) |
| Parametros activos | Aproximadamente 3.000 millones (segun el sufijo A3B) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Precision mixta (mixed-precision) con GPTQ; el repositorio ocupa 37,4 GB |
| Idiomas soportados | Mas de 100 idiomas, incluyendo zh, en, es, fr, de, it, pt, ru, ja, ko, ar, hi, vi, th, tr, nl, pl, uk y muchos otros (lista completa en los tags) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (formato MLX, libreria mlx-lm) |

## Arquitectura y entrenamiento

El modelo base tencent/Hy-MT3-30B-A3B emplea una arquitectura Mixture-of-Experts con 30.000 millones de parametros totales y aproximadamente 3.000 millones activos por token, lo que permite un rendimiento cercano al de un modelo denso de mayor tamano con un coste computacional por token mucho menor. Esta orientado especificamente a la tarea de traduccion automatica multilingue, como indica el pipeline declarado (translation) y la amplia cobertura de idiomas.

La variante aqui descrita es una conversion realizada por orcarouter al formato MLX para Apple Silicon, con cuantizacion de precision mixta y GPTQ, y con una modificacion "abliterated" que altera los pesos para reducir los comportamientos de rechazo del modelo. No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO en el modelo base. Tampoco se documentan innovaciones tecnicas especificas como decodificacion especulativa o atencion lineal en la informacion proporcionada.

## Capacidades

- Traduccion automatica multilingue entre mas de 100 idiomas, con especial cobertura de pares que incluyen chino, ingles, espanol, frances, aleman, arabe, hindi, japones, coreano y lenguas de menor recursos.
- Generacion de texto en el contexto de tareas de traduccion y procesamiento multilingue.
- Comportamiento "uncensored" (abliterated): el modelo ha sido modificado para reducir rechazos, lo que puede ser util en dominios sensibles como traduccion de contenido medico, legal o literario sin filtros excesivos.
- Ejecucion local en Apple Silicon mediante mlx-lm, con soporte para cuantizacion de precision mixta.
- No se documenta soporte explicito de tool calling, function calling, agentes o razonamiento multi-paso en la informacion disponible.
- No se documentan capacidades de vision, audio ni modo de pensamiento (thinking mode) en la informacion disponible.

## Casos de uso

- Traduccion de documentacion tecnica multilingue: el modelo puede traducir manuales, guias y articulos entre los mas de 100 idiomas soportados, aprovechando su arquitectura MoE para mantener un coste de inferencia bajo por token en un equipo Apple Silicon.
- Localizacion de productos para mercados internacionales: con cobertura de idiomas como chino, japones, coreano, arabe, hindi y lenguas europeas, es adecuado para generar versiones localizadas de interfaces y contenidos de marketing en un flujo de trabajo local sin depender de APIs externas.
- Traduccion de contenido sensible sin filtros: la variante abliterated reduce los rechazos, lo que resulta util para traducir textos medicos, legales o literarios que podrian activar filtros de seguridad en modelos censurados.
- Procesamiento de corpus multilingues en investigacion: investigadores que necesitan traducir grandes volumenes de texto entre idiomas de forma reproducible y local pueden ejecutar el modelo en un Mac con Apple Silicon, evitando el envio de datos a servicios en la nube.
- Atencion al cliente multilingue en entornos con requisitos de privacidad: el modelo puede integrarse en un sistema local de traduccion de conversaciones en tiempo real, manteniendo los datos del cliente en el dispositivo.
- Traduccion de subtitulos y contenido audiovisual: con su amplia cobertura de idiomas y la posibilidad de ejecutarse en hardware de consumo, es viable para pipelines de traduccion de subtitulos en estudios pequenos o proyectos personales.
- Evaluacion comparativa de tecnicas de abliteration: el repositorio sirve como referencia para estudiar el efecto de la modificacion abliterated sobre la calidad de traduccion en un modelo MoE.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 37,4 GB en disco con cuantizacion de precision mixta y GPTQ. En Apple Silicon, la memoria unificada debe ser al menos similar al tamano de los pesos mas el overhead de ejecucion; se recomienda un minimo de 48 GB de memoria unificada para una ejecucion comoda, y 64 GB o mas para contextos largos.
- GPU recomendadas: el formato MLX esta disenado para Apple Silicon (series M1, M2, M3 y M4, especialmente variantes Pro, Max y Ultra con memoria unificada amplia). No es compatible directamente con GPUs NVIDIA en su formato actual, aunque el modelo base podria convertirse a otros formatos.
- Cabe en consumer GPU: si, en equipos Apple Silicon con memoria unificada suficiente (Mac Studio, MacBook Pro de gama alta). No cabe en GPUs de consumo NVIDIA con 24 GB o menos en su configuracion actual de 37,4 GB.
- Opciones de despliegue: mlx-lm (libreria nativa para Apple Silicon). No se documenta soporte para vLLM, llama.cpp, Ollama o TGI en el formato MLX, aunque el modelo base podria adaptarse.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Hy-MT3-30B-A3B-abliterated-MLX | 30B totales / ~3B activos | No disponible | Apache 2.0 | MLX safetensors | Gated en Hugging Face |
| tencent/Hy-MT3-30B-A3B (base) | 30B totales / ~3B activos | No disponible | Apache 2.0 | Safetensors | Publico en Hugging Face |
| Modelos de traduccion dedicados (p. ej. NLLB-200) | Variable (hasta 54B en variante grande) | No disponible | CC-BY-NC (en algunas variantes) | Safetensors / otros | Publico |

La comparativa detallada con alternativas concretas no esta disponible en la informacion proporcionada. El modelo base de Tencent es la referencia directa mas cercana, del que esta variante se diferencia por la conversion a MLX, la cuantizacion de precision mixta y la modificacion abliterated.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; al ser un modelo de traduccion entrenado con datos web, es probable que herede sesgos de genero, culturales y geopoliticos presentes en los corpus de entrenamiento.
- Riesgo de alucinacion: como todo modelo generativo, puede producir traducciones inexactas o inventar contenido, especialmente en idiomas de bajos recursos o en textos tecnicos muy especializados. La modificacion abliterated puede incrementar este riesgo al reducir los mecanismos de rechazo.
- Limitaciones de contexto o idioma: la longitud de contexto no esta documentada. Aunque se declaran mas de 100 idiomas, la calidad variara significativamente entre idiomas de altos y bajos recursos.
- Restricciones de licencia: la licencia Apache 2.0 permite uso comercial, pero el acceso al repositorio esta restringido (gated) y requiere aceptar condiciones en Hugging Face. Es necesario verificar las condiciones del modelo base de Tencent por si imponen restricciones adicionales.
- Caveats para produccion: la modificacion abliterated puede afectar la calidad de la traduccion y la estabilidad del modelo; se recomienda evaluar exhaustivamente antes de desplegarlo en produccion. El formato MLX limita el despliegue a hardware Apple Silicon, lo que restringe la portabilidad a entornos con GPUs NVIDIA o AMD. El repositorio tiene 0 descargas y 0 likes, lo que indica que es una publicacion reciente y poco validada por la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/orcarouter/Hy-MT3-30B-A3B-abliterated-MLX
- Modelo base: https://huggingface.co/tencent/Hy-MT3-30B-A3B
- Libreria mlx-lm: https://github.com/ml-explore/mlx-lm
- Documentacion de MLX: https://ml-explore.github.io/mlx/
