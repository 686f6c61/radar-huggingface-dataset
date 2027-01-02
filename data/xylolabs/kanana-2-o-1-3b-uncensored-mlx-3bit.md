# Xylolabs/kanana-2-o-1.3b-Uncensored-MLX-3bit

## Resumen

`Xylolabs/kanana-2-o-1.3b-Uncensored-MLX-3bit` es una cuantizacion a 3 bits en formato MLX del modelo `kakaocorp/kanana-2-o-1.3b`, un modelo de generacion de texto desarrollado originalmente por Kakao Corp. Publicado por Xylolabs, este derivado elimina las restricciones de contenido del modelo base ("uncensored") y empaqueta los pesos para ejecutarse en el ecosistema MLX de Apple Silicon, lo que permite inferencia local en equipos con memoria unificada.

El modelo base pertenece a la familia Kanana 2, orientada a generacion de texto conversacional con soporte para coreano e ingles. Con 1.300 millones de parametros en su version original, esta cuantizacion de 3 bits reduce el peso del repositorio a 0,8 GB, lo que lo hace adecuado para despliegue en portatiles y estaciones de trabajo con chips M-series de Apple.

Su relevancia radica en dos factores: la cuantizacion agresiva a 3 bits en MLX, que facilita la ejecucion local con requisitos de memoria muy reducidos, y la eliminacion de filtros de contenido, un nicho demandado por desarrolladores que necesitan modelos sin rechazos para investigacion, generacion creativa o analisis de contenido sensible. El acceso al repositorio esta restringido (gated) y requiere aceptar condiciones en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | step3p5 (etiqueta del repositorio); arquitectura detallada no disponible |
| Parametros totales | 1.3B (segun nombre del modelo; no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 3 bits (MLX) |
| Idiomas soportados | coreano (ko), ingles (en) |
| Licencia | kanana-open-license (licencia "other") |
| Formato de pesos | safetensors (formato MLX), libreria mlx |

## Arquitectura y entrenamiento

La etiqueta del repositorio indica `step3p5` como arquitectura, lo que sugiere una variante de la familia de modelos step de Kakao Corp. No se dispone de informacion detallada sobre la arquitectura interna (tipo de atencion, capas, dimensiones) ni sobre el proceso de entrenamiento del modelo base en la informacion proporcionada.

El modelo original `kakaocorp/kanana-2-o-1.3b` fue entrenado por Kakao Corp. para generacion de texto conversacional en coreano e ingles. Este derivado de Xylolabs aplica una cuantizacion uniforme a 3 bits en formato MLX y elimina los mecanismos de rechazo de contenido del modelo base, lo que constituye la unica innovacion documentada de este repositorio. No se especifica el metodo de cuantizacion (group size, escala) ni el proceso de "uncensoring" empleado.

## Capacidades

- Generacion de texto conversacional en coreano e ingles.
- Razonamiento basico y generacion de texto general (el modelo base esta orientado a tareas de texto).
- Modo conversacional multi-turno.
- Sin filtros de contenido por la variante "uncensored": no rechaza peticiones sensibles.
- Soporte de tool calling / function calling: no disponible (no documentado).
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades de vision, audio o thinking mode: no disponibles en la informacion proporcionada.

## Casos de uso

- Investigacion en seguridad y red teaming: el modelo sin filtros permite estudiar el comportamiento de LLMs ante prompts adversarios y generar datasets de evaluacion sin rechazos sistematicos.
- Generacion creativa sin restricciones: escritura de ficcion, guiones o narrativa que requiera contenido sensible (violencia, temas adultos) en local, gracias a su tamano reducido y ejecucion en MLX.
- Prototipado de asistentes conversacionales en coreano: el soporte nativo de coreano y la licencia abierta del modelo base lo hacen apto para experimentar con chatbots en ese idioma.
- Analisis de contenido y moderacion asistida: al no rechazar contenido, puede clasificar o resumir texto sensible que otros modelos rechazan.
- Desarrollo local en Apple Silicon: el formato MLX de 3 bits (0,8 GB) permite iterar rapido en portatiles M1/M2/M3 sin GPU dedicada.
- Sintesis de datos para entrenamiento: generacion masiva de conversaciones en coreano e ingles para aumentar datasets, con la advertencia de revisar la calidad de un modelo de 1.3B.
- Evaluacion comparativa de cuantizaciones: permite medir la degradacion de calidad al pasar de precision completa a 3 bits en MLX.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio pesa 0,8 GB, por lo que la inferencia en MLX requiere en torno a 1-2 GB de memoria unificada (pesos mas overhead de contexto y activaciones no detallado).
- GPU recomendadas: chips Apple M-series (M1, M2, M3, M4) con MLX; no es compatible nativamente con CUDA.
- Consumer GPU: si, en Apple Silicon; en GPUs NVIDIA/AMD no se ejecuta con MLX sin conversion previa.
- Opciones de despliegue: MLX (libreria `mlx` / `mlx-lm`), `mlx-lm` para servidores locales. vLLM, llama.cpp, Ollama y TGI no son compatibles directamente con pesos MLX.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| kanana-2-o-1.3b-Uncensored-MLX-3bit (este) | 1.3B (no verificado) | no disponible | kanana-open-license | MLX safetensors 3 bits | Gated |
| kakaocorp/kanana-2-o-1.3b (base) | 1.3B | no disponible | kanana-open-license | safetensors | Abierto |
| Otros derivados uncensored de 1.3B en MLX | no disponible | no disponible | variable | MLX | variable |

No se dispone de datos de benchmarks ni de especificaciones de referencia de modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo base tiene solo 1.3B parametros: la calidad de razonamiento, codigo y generacion de texto es limitada frente a modelos de mayor tamano, y la cuantizacion a 3 bits agrava la degradacion.
- La variante "uncensored" elimina filtros de contenido: puede generar contenido violento, sexual, ilegal o danino; no es apto para produccion orientada al usuario sin moderacion adicional.
- Riesgo elevado de alucinacion, propio de modelos de este tamano.
- Cobertura de idiomas limitada a coreano e ingles; no se documenta soporte de espanol.
- La licencia "kanana-open-license" impone condiciones que deben revisarse antes de uso comercial; el acceso es gated y requiere aceptar terminos en Hugging Face.
- El proceso de eliminacion de restricciones del autor no esta documentado; los resultados pueden ser impredecibles.
- Los pesos en formato MLX solo son ejecutables de forma nativa en Apple Silicon.
- El recuento de parametros no esta verificado por Hugging Face (aviso del propio repositorio).

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/kanana-2-o-1.3b-Uncensored-MLX-3bit
- Modelo base: https://huggingface.co/kakaocorp/kanana-2-o-1.3b
- Libreria MLX: no disponible en la informacion proporcionada
- Paper, blog o demo: no disponibles en la informacion proporcionada
