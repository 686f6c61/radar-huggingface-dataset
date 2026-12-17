# orcarouter/Qwen3.8-Flash-Next-Uncensored-MLX

## Resumen

Qwen3.8-Flash-Next-Uncensored-MLX es una variante "abliterated" (sin las capas de rechazo habituales) del modelo Qwen/Qwen3.8-Flash-Next, publicada por el usuario orcarouter dentro del ecosistema OrcaRouter. Se trata de un modelo multimodal de tipo imagen-texto-a-texto con arquitectura MoE (mixture of experts), orientado a tareas de razonamiento, function calling y red-teaming, y distribuido en formato MLX cuantizado a 4 bits para Apple Silicon. Los idiomas declarados son ingles y chino.

La relevancia de esta ficha radica en que combina tres elementos poco frecuentes a la vez: una variante sin censura de un modelo Qwen de generacion reciente (etiquetado como qwen4_exp y qwen3.8), soporte de vision y function calling, y un empaquetado especifico para MLX en 4 bits, lo que permite ejecutarlo en equipos con Apple Silicon. El acceso al repositorio esta restringido (gated) y la licencia es qwen-community-1.0, lo que condiciona su uso comercial.

No se dispone de informacion publica sobre el numero de parametros, la longitud de contexto ni los datos de entrenamiento en la informacion proporcionada; estos datos se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) con soporte multimodal imagen-texto-a-texto; etiquetada como qwen4_exp |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (MLX); el modelo base esta etiquetado como quantized |
| Idiomas soportados | en, zh |
| Licencia | qwen-community-1.0 (etiqueta license:other) |
| Formato de pesos | safetensors (libreria transformers) y MLX |
| Modelo base | Qwen/Qwen3.8-Flash-Next |
| Tamano del repositorio | 621.7 GB |
| Acceso | restringido (gated), requiere aceptar condiciones en Hugging Face |
| Pipeline | image-text-to-text |
| Descargas / likes | 314 descargas, 90 likes |

## Arquitectura y entrenamiento

El modelo se presenta como una variante abliterated del modelo base Qwen/Qwen3.8-Flash-Next, con arquitectura MoE y capacidades de vision-lenguaje. Las etiquetas del repositorio indican rasgos tecnicos como MTP (multi-token prediction), reasoning y function-calling, lo que sugiere un diseno orientado a generacion autoregresiva con prediccion multi-token y modos de razonamiento. La etiqueta qwen4_exp apunta a una generacion experimental de la familia Qwen.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre si se aplicaron tecnicas de RLHF, DPO u otras. Tampoco se detalla el procedimiento de abliteration empleado para eliminar las capas de rechazo. Todo ello debe considerarse no disponible en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento multi-paso (etiqueta reasoning).
- Procesamiento de imagenes y texto (pipeline image-text-to-text, vision-language).
- Soporte de function calling / tool calling.
- Capacidades de agentes y razonamiento encadenado.
- Prediccion multi-token (MTP) segun las etiquetas del repositorio.
- Multilingue limitado a ingles y chino.
- Variante uncensored/abliterated orientada a red-teaming y ai-red-team.
- Cuantizacion 4 bits en formato MLX para ejecucion en Apple Silicon.
- No se indica soporte de audio ni modo thinking explicito en la informacion disponible.

## Casos de uso

- Red-teaming y evaluacion de seguridad: el modelo, al estar abliterated, permite generar respuestas sin las capas de rechazo habituales, lo que lo hace util para probar defensas, filtros y politicas de moderacion en pipelines de evaluacion adversarial.
- Atencion al cliente automatizada en ingles y chino: el soporte de function calling y razonamiento multi-paso permite gestionar conversaciones multi-turno con integracion de herramientas, aunque la longitud de contexto no esta documentada y debe verificarse antes de produccion.
- Asistentes multimodales en escritorio Apple Silicon: al estar empaquetado en MLX 4 bits, puede desplegarse localmente en equipos con chip Apple para tareas de descripcion de imagenes, extraccion de informacion de documentos escaneados y问答 sobre capturas.
- Generacion de codigo asistida con tool calling: la combinacion de function calling y razonamiento permite integrarlo en pipelines de CI/CD para sugerencias de parches, explicacion de errores y generacion de tests, siempre que se valide la licencia para uso comercial.
- Analisis de imagenes medicas o tecnicas en entornos controlados: el pipeline image-text-to-text permite extraer texto y describir contenido visual, aunque requiere revision humana por el riesgo de alucinacion.
- Investigacion academica sobre alineacion y censura: la variante uncensored sirve como contrapunto controlado frente al modelo base para estudiar el efecto de la abliteration en benchmarks de seguridad y utilidad.
- Prototipado de agentes multi-paso: el soporte de razonamiento y MTP permite construir agentes que planifican y ejecutan llamadas a herramientas en entornos de laboratorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamano del repositorio es de 621.7 GB, pero no se especifica el tamano de los pesos en 4 bits ni el numero de parametros, por lo que no es posible estimar VRAM con rigor.
- GPU recomendadas: no disponible. El empaquetado MLX 4 bits apunta a Apple Silicon (chips M-series) como plataforma objetivo; no se indican GPU NVIDIA recomendadas.
- Cabe en consumer GPU: no se puede confirmar sin datos de parametros; el formato MLX sugiere ejecucion en equipos Apple con memoria unificada, no en GPU consumer NVIDIA.
- Opciones de despliegue: MLX (formato incluido en el repositorio) y transformers (safetensors). No se confirma soporte de vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3.8-Flash-Next-Uncensored-MLX (este) | no disponible | no disponible | qwen-community-1.0 | gated, MLX 4 bits |
| Qwen/Qwen3.8-Flash-Next (base) | no disponible | no disponible | qwen-community-1.0 | no confirmado en la informacion |
| Otras variantes abliterated de Qwen | no disponible | no disponible | variable | no disponible |

No se dispone de datos suficientes para comparar parametros, contexto ni rendimiento con alternativas concretas; la comparativa queda limitada a la relacion con el modelo base del que deriva.

## Limitaciones y advertencias

- Al ser una variante abliterated, el modelo puede producir contenido que el modelo base rechazaria; no es apto para despliegues orientados a usuarios finales sin filtros adicionales.
- Riesgo de alucinacion no cuantificado; no hay benchmarks publicados que permitan estimarlo.
- Idiomas limitados a ingles y chino; no se garantiza calidad en castellano.
- Licencia qwen-community-1.0 con etiqueta license:other; es necesario revisar las condiciones de uso comercial antes de integrarlo en productos.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que anade una dependencia operativa.
- Longitud de contexto y numero de parametros no disponibles; no se puede planificar capacidad de conversacion multi-turno ni requisitos de memoria con precision.
- El tamano del repositorio (621.7 GB) es muy elevado, lo que implica costes de almacenamiento y descarga considerables.
- El formato MLX 4 bits esta orientado a Apple Silicon; el soporte en otras plataformas no esta confirmado.
- No se documenta el procedimiento de abliteration, por lo que el comportamiento en dominios sensibles es impredecible.

## Enlaces

- Hugging Face: https://huggingface.co/orcarouter/Qwen3.8-Flash-Next-Uncensored-MLX
- OrcaRouter (sitio principal): https://www.orcarouter.ai/
- OrcaRouter (documentacion): https://docs.orcarouter.ai/introduction
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
