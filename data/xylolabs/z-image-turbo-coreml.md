# Xylolabs/Z-Image-Turbo-CoreML

## Resumen

Z-Image-Turbo-CoreML es una conversion a Core ML de Z-Image-Turbo, un modelo de generacion de imagenes a partir de texto desarrollado originalmente por Tongyi-MAI. La version CoreML, publicada por Xylolabs, empaqueta los pesos en formato nativo de Apple para ejecutar la inferencia en el Neural Engine de los chips Apple Silicon, con pesos cuantizados a 8 bits y un total de 10,6 GB incluyendo el codificador de texto y el decodificador.

El modelo resuelve la ejecucion local de generacion text-to-image en hardware de Apple sin depender de GPU dedicada: un Mac mini con M4 genera una imagen de 512 x 512 en 20,7 segundos y una de 1.024 x 1.024 en 99,7 segundos, con un consumo energetico medido de 177 J y 821 J respectivamente en 8 pasos. La relevancia actual esta en la combinacion de una licencia permisiva (Apache-2.0) con un despliegue plenamente local en macOS 15 o superior, orientado a desarrolladores que quieren integrar generacion de imagenes en aplicaciones de escritorio o flujos sin conexion.

El repo ocupa 10,5 GB y requiere aproximadamente 22 GB de espacio libre en disco, la mitad para la copia que macOS prepara para el Neural Engine. La informacion disponible no detalla la arquitectura interna del modelo base, por lo que los apartados correspondientes se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base Z-Image-Turbo de Tongyi-MAI, detalles no publicados en la informacion disponible) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No aplica / no disponible (modelo text-to-image; ventana de texto no especificada) |
| Tipos de cuantizacion | Pesos a 8 bits (Core ML) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Core ML (.mlpackage / Core ML packages para Neural Engine) |

## Arquitectura y entrenamiento

No se ha proporcionado informacion sobre la arquitectura del modelo base Z-Image-Turbo (tipo de difusion, transformer, etc.), el numero de parametros ni el proceso de entrenamiento (tokens, composicion del dataset, RLHF/DPO u otras tecnicas). La informacion disponible se limita al proceso de conversion: empaquetado de los pesos originales en FP32/BF16 a Core ML con cuantizacion a 8 bits para su ejecucion en el Neural Engine, e inferencia configurada a 8 pasos.

Segun la model card, tras el primer paso de muestreo el resultado es tan cercano al original en FP32 como lo son los propios pesos BF16 del modelo original; las imagenes completas difieren ligeramente en detalles pero muestran la misma escena. Los numeros y condiciones detallados se remiten a BENCHMARKS.md del repositorio.

## Capacidades

- Generacion de imagenes a partir de texto (text-to-image).
- Resoluciones de salida configurables: cualquier multiplo de 16 hasta 1.024 x 1.024 en ancho y alto.
- Control de semilla (--seed) para reproducibilidad o variacion de resultados.
- Ejecucion local en el Neural Engine de Apple Silicon con macOS 15 o superior.
- Inferencia en 8 pasos de muestreo.
- No se documentan capacidades de tool calling, agentes, razonamiento multilingue ni vision de entrada en la informacion disponible.

## Casos de uso

- Aplicaciones de escritorio en macOS que generen ilustraciones o assets visuales de forma local sin conexion a Internet, aprovechando el Neural Engine de un Mac con Apple Silicon.
- Prototipado rapido de imagenes de 512 x 512 en portatiles Mac para bocetos o moodboards, con tiempos de unos 21 segundos por imagen en un Mac mini M4.
- Generacion de imagenes en entornos con requisitos de privacidad, donde los prompts no pueden salir a servicios en la nube: todo el pipeline (codificador de texto, difusion y decodificador) se ejecuta en local.
- Pipelines creativos en lote con resolucion controlada, usando el control de semilla para reproducir o variar resultados de forma determinista.
- Demos y pruebas de concepto en equipos de desarrollo sin GPU NVIDIA, aprovechando el consumo energetico medido (177-821 J por imagen) frente a alternativas en la nube.
- Integracion en flujos de automatizacion de macOS mediante el script generate.py incluido, invocable desde otros procesos o agentes de codigo.
- Evaluacion comparativa de calidad de conversion Core ML frente al modelo original BF16/FP32, usando el propio modelo como referencia en investigacion de cuantizacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible en el sentido de metricas estandar (MMLU, HumanEval, GSM8K, FID, CLIP score). Sin embargo, la model card incluye mediciones de tiempo y energia en un Mac mini con M4, 8 pasos, desde el prompt hasta la imagen:

| Imagen | Tiempo | Energia |
|---|---:|---:|
| 512 x 512 | 20,7 s | 177 J |
| 1.024 x 1.024 | 99,7 s | 821 J |

Adicionalmente, la model card indica que la primera imagen tarda unos dos minutos adicionales mientras macOS prepara la copia para el Neural Engine, y que tras el primer paso el resultado es tan cercano al original FP32 como los pesos BF16 originales.

## Requisitos de hardware

- Apple Silicon con macOS 15 o superior.
- Aproximadamente 22 GB de espacio libre en disco: 10,6 GB de pesos y alrededor de la mitad adicional para la copia que macOS prepara para el Neural Engine.
- Tamano del repo en Hugging Face: 10,5 GB.
- VRAM: no aplica como tal (ejecucion en Neural Engine con memoria unificada de Apple Silicon); no se especifica el requisito minimo de memoria unificada.
- Referencia de rendimiento medidas en Mac mini con M4: 20,7 s para 512 x 512 y 99,7 s para 1.024 x 1.024 en 8 pasos.
- Despliegue: Core ML (coremltools) con Python; el repositorio incluye generate.py y un flujo de descarga via huggingface_hub. No se documentan vLLM, llama.cpp, Ollama ni TGI (son entornos para LLM o GPUs CUDA y no aplican a este formato).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Z-Image-Turbo-CoreML | No disponible | No disponible | 20,7 s (512x512) y 99,7 s (1024x1024) en Mac mini M4, 8 pasos | Apache-2.0 | Hugging Face, pesos Core ML 8 bits, 10,6 GB |
| Tongyi-MAI/Z-Image-Turbo (original) | No disponible | No disponible | Referencia FP32/BF16; la conversion CoreML se aproxima tras el primer paso | Apache-2.0 | Hugging Face |
| Otras alternativas text-to-image | No disponible | No disponible | No disponible | No disponible | No disponible |

No hay datos suficientes en la informacion proporcionada para comparar con modelos de otras familias (por ejemplo, alternativas cuantizadas para hardware Apple); se indica no disponible. La unica comparacion documentada es frente al Z-Image-Turbo original en FP32/BF16.

## Limitaciones y advertencias

- El modelo es una conversion cuantizada a 8 bits: la model card reconoce que las imagenes completas difieren ligeramente del original en detalles, aunque muestran la misma escena.
- Requiere exclusivamente Apple Silicon con macOS 15 o superior; no es ejecutable en Windows, Linux ni macOS con Intel.
- El primer uso incurre en unos dos minutos adicionales de preparacion de la copia para el Neural Engine.
- No se especifican requisitos minimos de memoria unificada ni de versiones concretas de chips M, mas alla de la medicion en un Mac mini M4.
- La licencia Apache-2.0 es permisiva para uso comercial, pero conviene revisar los ficheros LICENSE y NOTICE del repositorio por si incluyen avisos adicionales derivados del modelo base.
- No hay informacion disponible sobre sesgos, riesgos de alucinacion visual, idiomas soportados en los prompts ni politicas de contenido del modelo base.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y las fechas de creacion y actualizacion son muy recientes (2026-12-29), por lo que la comunidad y el soporte son minimos.
- El aviso de la model card sobre prompts para agentes de codigo debe tratarse con cautela en entornos de produccion: conviene revisar manualmente cualquier instruccion automatizada antes de ejecutarla.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Z-Image-Turbo-CoreML
- Modelo base: https://huggingface.co/Tongyi-MAI/Z-Image-Turbo
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Z-Image-Turbo-CoreML/blob/main/BENCHMARKS.md
- LICENCIA: https://huggingface.co/Xylolabs/Z-Image-Turbo-CoreML/blob/main/LICENSE
- NOTICE: https://huggingface.co/Xylolabs/Z-Image-Turbo-CoreML/blob/main/NOTICE
- Recursos de marca y repositorio relacionado: https://raw.githubusercontent.com/XylolabsInc/tensix-bfp-gptq/main/assets/
