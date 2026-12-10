# reverie-studio/HeartMuLa-MLX

## Resumen

HeartMuLa-MLX es una conversión a formato MLX de HeartMuLa, un modelo de generación de música completa (con voces) a partir de letras y etiquetas de estilo, junto con su decodificador de audio HeartCodec. Los modelos originales los desarrolla MuLa Labs y se publican bajo licencia Apache 2.0; esta versión la mantiene Reverie Studio para su uso dentro de su propia aplicación. No se trata de un reentrenamiento: los pesos se han convertido desde PyTorch a MLX para ejecutarse de forma nativa en Apple Silicon.

El modelo principal tiene 3B parámetros y se publica en tres precisiones (4 bits, 8 bits y bf16), mientras que el decodificador HeartCodec se ofrece en 8 bits y bf16. La conversión incluye únicamente la ruta de decodificación (el codificador de HeartCodec no está incluido). Según el autor, la decodificación greedy reproduce token a token la salida del modelo PyTorch original, y HeartCodec en fp32 coincide con una tolerancia aproximada de 1e-5.

La relevancia de esta ficha radica en que permite ejecutar un modelo generativo de música de 3B en hardware de consumo Apple (por ejemplo, un M3 Ultra genera una canción de 155 segundos en unos 82 segundos con un pico de memoria de unos 7 GB), algo que con el stack PyTorch habitual resulta menos eficiente en dicha plataforma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo de música) + decodificador de audio HeartCodec; conversión a MLX |
| Parametros totales | 3B (HeartMuLa) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (grupo 64), 8 bits (grupo 64), bf16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (safetensors convertidos); incluye tokenizer.json, gen_config.json y config.json originales |

## Arquitectura y entrenamiento

HeartMuLa es un modelo transformer de 3B parámetros orientado a la generación de audio musical condicionada por letras y etiquetas de estilo. Se acompaña de HeartCodec, un decodificador de audio basado en transformer que convierte las representaciones latentes en forma de onda. La conversión a MLX mantiene la arquitectura original y aplica cuantización por grupos de 64 tanto al modelo principal como a las capas lineales del decodificador.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. El repositorio indica que los pesos son convertidos, no reentrenados, y que se verificó la equivalencia numérica con los modelos PyTorch originales: coincidencia token a token en decodificación greedy para HeartMuLa y una diferencia de aproximadamente 1e-5 en fp32 para HeartCodec. No se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de música completa con voces a partir de letras y etiquetas de estilo.
- Generación de audio condicionada por texto (pipeline text-to-audio).
- Decodificación de audio mediante HeartCodec (solo ruta de decodificación; el codificador no está incluido).
- Ejecución nativa en Apple Silicon mediante MLX.
- Cuantización configurable (4 bits, 8 bits, bf16) para ajustar memoria y calidad.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión ni audio de entrada.

## Casos de uso

- Composición musical asistida: un usuario proporciona letras y etiquetas de estilo para obtener una canción completa con voces, útil en prototipado creativo rápido.
- Generación de bandas sonoras para vídeo o juegos: el modelo produce pistas vocales e instrumentales a partir de descripciones de estilo, integrable en pipelines de producción de contenido.
- Aplicaciones de escritorio en Mac: al ejecutarse con MLX en Apple Silicon, permite incorporar generación musical local en apps macOS sin depender de servicios en la nube.
- Experimentación en investigación musical: la disponibilidad de pesos en 4 bits, 8 bits y bf16 facilita estudios de cuantización y comparación de calidad en hardware de consumo.
- Maquetas y demos para artistas: permite generar versiones preliminares de canciones para evaluar arreglos antes de una producción profesional.
- Educación y divulgación: sirve para demostrar generación de audio condicionada por texto en entornos docentes con equipos Apple.
- Integración en herramientas DAW o apps de creación musical: el formato MLX y los distintos niveles de cuantización permiten adaptar el consumo de memoria a la máquina del usuario final.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El único dato de rendimiento aportado es una medición en un M3 Ultra: un HeartMuLa en 4 bits con decodificador bf16 genera una canción de 155 segundos en aproximadamente 82 segundos, con un pico de memoria de unos 7 GB y la caché de MLX limitada a 2 GB.

## Requisitos de hardware

- Hardware objetivo: Apple Silicon (MLX); no está pensado para GPU NVIDIA ni CPU convencional.
- Memoria estimada: el modelo principal ocupa 2,47 GB (4 bits), 4,35 GB (8 bits) y 7,88 GB (bf16); el decodificador ocupa 1,78 GB (8 bits) y 3,15 GB (bf16). El repositorio completo suma 19,6 GB.
- Pico de memoria medido: unos 7 GB con HeartMuLa 4 bits y decodificador bf16 en M3 Ultra.
- GPU recomendadas: chips Apple de gama alta (M3 Ultra medido); no hay datos para M1, M2, M4 u otros modelos.
- Cabe en equipos Apple con memoria unificada suficiente (al menos 8 GB para la configuración 4 bits más decodificador, con margen adicional recomendable).
- Opciones de despliegue: MLX (librería mlx); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: aproximadamente 82 segundos para 155 segundos de audio en M3 Ultra con la configuración 4 bits/bf16.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HeartMuLa-MLX | 3B | no disponible | MLX | Apache 2.0 | Hugging Face (reverie-studio) |
| HeartMuLa (original) | 3B | no disponible | PyTorch | Apache 2.0 | Hugging Face (HeartMuLa) |
| HeartCodec (original) | no disponible | no disponible | PyTorch | Apache 2.0 | Hugging Face (HeartMuLa) |

No se dispone de datos de benchmarks ni de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Solo incluye la ruta de decodificación: el codificador de HeartCodec no está incluido, por lo que no se puede usar para tareas de codificación de audio.
- Requiere Apple Silicon y la librería MLX; no es portable a otros stacks sin conversión adicional.
- No se documentan sesgos conocidos, pero al ser un modelo generativo de audio puede reproducir sesgos presentes en sus datos de entrenamiento.
- Riesgo de alucinación y de generar audio incoherente o de baja calidad en estilos o letras poco representados; no hay métricas publicadas al respecto.
- No se especifican idiomas soportados ni longitud de contexto, lo que limita la planificación de producción.
- La licencia Apache 2.0 permite uso comercial, pero debe revisarse el archivo NOTICE para conocer las revisiones de origen y los cambios aplicados.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado el mismo día; conviene verificar la integridad mediante SHA256SUMS antes de usarlo en producción.
- No hay benchmarks publicados que permitan comparar calidad frente a alternativas.

## Enlaces

- Hugging Face: https://huggingface.co/reverie-studio/HeartMuLa-MLX
- Repositorio original: https://github.com/HeartMuLa/heartlib
- Modelo base HeartMuLa: https://huggingface.co/HeartMuLa/HeartMuLa-oss-3B-happy-new-year
- Modelo base HeartCodec: https://huggingface.co/HeartMuLa/HeartCodec-oss-20260123
