# ziyc/Swivel

## Resumen

Swivel es un modelo de investigacion para generacion de video con control de movimiento 6-DoF, desarrollado por autores de Eyeline Labs y presentado en un paper de ICLR 2027 (arXiv:2612.36404). El modelo parte de Wan2.2-Fun-A14B-Control, de Alibaba PAI, y se ha afinado para medir como se mueven y rotan las partes de un video real, representar cada parte como un cubo y generar un video a partir de un primer fotograma que sigue esos cubos. El mismo checkpoint tambien realiza inpainting de regiones enmascaradas de un video.

El repositorio contiene dos expertos (uno de alto ruido y otro de bajo ruido), ambos afinados desde el checkpoint base, con un tamano total de 57,2 GB. Se publica bajo licencia Apache 2.0, con el pipeline image-to-video. El autor lo describe explicitamente como una exploracion de investigacion destinada a demostracion e inspiracion, no como un producto listo para produccion.

Su relevancia reside en el control de movimiento con rotacion a partir de videos reales, una capacidad poco cubierta por los modelos de generacion de video condicionados solo por prompt o por trayectoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusion video a partir de imagen base Wan2.2-Fun-A14B-Control, con dos expertos (alto y bajo ruido) |
| Parametros totales | No disponible en la model card (el nombre del modelo base sugiere ~14B, sin confirmar) |
| Parametros activos | No disponible |
| Longitud de contexto | No aplicable (generacion de video; longitud de clip no disponible) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible (repo de 57,2 GB con carpeta ckpt/) |

## Arquitectura y entrenamiento

Swivel se construye sobre Wan2.2-Fun-A14B-Control y mantiene la estructura de dos expertos de Wan2.2: un experto de alto ruido y otro de bajo ruido, que se combinan durante la denoising. El modelo aprende a estimar el movimiento y la rotacion 6-DoF de las partes de un video real, a codificarlas como cubos y a condicionar la generacion del video para que el movimiento siga esos cubos a partir del primer fotograma.

La model card no detalla la composicion del dataset de entrenamiento, el numero de tokens o fotogramas, ni si se aplicaron tecnicas de preferencia como RLHF o DPO. Los datos de entrenamiento provienen, segun el titulo del paper, de videos reales del mundo real, pero no se publican cifras concretas. Tampoco se describen innovaciones tecnicas adicionales fuera del control rotacional 6-DoF y el soporte de inpainting.

## Capacidades

- Generacion de video condicionada por imagen (image-to-video) a partir de un primer fotograma.
- Control de movimiento 6-DoF: el modelo estima el movimiento y la rotacion de las partes del video y genera siguiendo los cubos de control.
- Inpainting de regiones enmascaradas de un video con el mismo checkpoint.
- Dos variantes de ruido (alto y bajo) integradas en el conjunto de checkpoints.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision de entrada mas alla del primer fotograma, audio o modo thinking.

## Casos de uso

- Prototipado de control de camara y movimiento para animacion: el modelo permite especificar el giro y desplazamiento de partes de una escena mediante cubos y obtener un clip que respete esas rotaciones, lo que sirve para previsualizar movimientos complejos antes de produccion.
- Reconstruccion de movimiento en investigacion de vision: al medir el movimiento y la rotacion de un video real y representarlo con cubos, se puede usar para estudiar estimacion de pose 6-DoF y comparar la generacion condicionada frente al video original.
- Inpainting de video para limpieza de fondo o sustitucion de objetos: el mismo checkpoint rellena regiones enmascaradas en un clip manteniendo la coherencia temporal del resto del fotograma.
- Generacion de variaciones a partir de un fotograma y una trayectoria: dado un primer fotograma y una secuencia de cubos, se producen clips alternativos que exploran distintos movimientos sin volver a rodar.
- Prueba de concepto en pipelines de investigacion en generacion de video: se integra como modulo de control en experimentos de difusion de video para evaluar la influencia del control rotacional en la calidad del resultado.
- Demostraciones academicas y de inspiracion visual: al ser un modelo de investigacion, su uso principal previsto es ilustrar tecnicas de control de movimiento y servir de base para estudios comparativos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la model card. El repo ocupa 57,2 GB y el checkpoint base tiene un nombre que sugiere ~14B parametros en dos expertos; la inferencia completa requiere VRAM alta, pero no se publica una cifra oficial ni cuantizaciones soportadas.
- GPU recomendadas: no disponible. Por el tamano del modelo, el despliegue completo previsiblemente necesita GPUs de datacenter (A100, H100) o, en su defecto, cuantizacion, pero no hay datos confirmados.
- Encaje en GPU de consumo: no disponible. No se documenta soporte ni ocupacion en tarjetas como RTX 4090.
- Opciones de despliegue: el proyecto publica codigo en GitHub (repo Eyeline-Labs/Swivel) y checkpoints en la carpeta ckpt/; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / largo de clip | Control | Licencia |
|---|---|---|---|---|
| ziyc/Swivel | No disponible (base ~14B segun nombre) | No disponible | 6-DoF y inpainting | Apache 2.0 |
| alibaba-pai/Wan2.2-Fun-A14B-Control | ~14B (segun nombre, sin confirmar) | No disponible | Control sin rotacion 6-DoF especifica | No disponible en esta informacion |

No se han encontrado en la informacion proporcionada otros modelos comparables con control 6-DoF de video; la comparacion se limita al modelo base.

## Limitaciones y advertencias

- Modelo de investigacion: el autor indica explicitamente que Swivel es una exploracion para demostracion e inspiracion, sin garantias de robustez para produccion.
- No se documentan datos de entrenamiento, sesgos conocidos, evaluaciones de idioma ni de calibracion.
- Riesgo de alucinacion visual: al ser un generador de difusion de video, puede producir contenido que no corresponde al primer fotograma o a los cubos de control.
- Sin cifras de cuantizacion ni requisitos de hardware publicados, el despliegue es dificil de planificar.
- Licencia Apache 2.0 permite uso comercial, pero al derivar de Wan2.2-Fun-A14B-Control conviene verificar las condiciones de la cadena de modelos base.
- No se detallan limitaciones de duracion de clip, resolucion o idioma de prompts; deben considerarse no disponibles hasta que se publiquen.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ziyc/Swivel
- Project Page: https://eyeline-labs.github.io/Swivel
- Paper: https://arxiv.org/abs/2612.36404
- Codigo: https://github.com/Eyeline-Labs/Swivel
