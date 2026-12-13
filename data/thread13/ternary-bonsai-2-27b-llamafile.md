# thread13/Ternary-Bonsai-2-27B-llamafile

## Resumen

Ternary-Bonsai-2-27B-llamafile es un empaquetado en formato llamafile del modelo Ternary-Bonsai-2-27B, un modelo multimodal (image-text-to-text) de 27.000 millones de parámetros cuantizado en formato ternario de 2 bits (Q2_0). Lo publica el usuario thread13 en Hugging Face a partir del GGUF desarrollado por prism-ml. Un llamafile es un ejecutable único universal en formato APE (Actually Portable Executable) que embebe el modelo y los binarios de llama.cpp, de modo que el usuario puede ejecutar el modelo en local sin instalar dependencias adicionales.

El interés principal de esta ficha es la combinación de tres elementos poco habituales: un modelo de gran tamaño (27B) comprimido a 2 bits ternarios, lo que reduce el repositorio a 8,3 GB, un pipeline multimodal que acepta imagen y texto, y una distribución en un solo fichero ejecutable con interfaz de consola y servidor web integrados.

La model card es fundamentalmente operativa: explica cómo lanzar el binario, qué argumentos de muestreo usar y cómo activar el modo de razonamiento mediante etiquetas think. No incluye información sobre arquitectura interna, datos de entrenamiento, licencia ni idiomas, por lo que buena parte de las especificaciones técnicas figuran como no disponibles.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (hereda la del modelo base prism-ml/Ternary-Bonsai-2-27B-gguf-dev; los tags sugieren linaje qwen35) |
| Parámetros totales | 27B (según el nombre del modelo) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible en la model card; los ejemplos de uso recomiendan `--ctx-size 16384` |
| Tipos de cuantización | ternaria de 2 bits (Q2_0) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | llamafile (APE con GGUF embebido); el GGUF base está disponible por separado |
| Tamaño del repositorio | 8,3 GB |
| Versión de llamafile | 0.10 |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

No se proporciona información sobre la arquitectura interna del modelo en la model card. El nombre y los tags indican que se trata de una cuantización ternaria Q2_0 de un modelo de 27B, y el tag `qwen35` apunta a un linaje basado en la familia Qwen 3.5, aunque este dato no se confirma explícitamente. El pipeline declarado es image-text-to-text, lo que implica que el modelo procesa tanto imágenes como texto, y el repositorio base de prism-ml incluye un fichero `mmproj` separado, habitual en los modelos multimodales de llama.cpp para el proyector de visión.

El empaquetado llamafile se basa en binarios compilados de llama.cpp y sigue el formato APE de Cosmopolitan. El ejecutable incorpora el modelo y ofrece por defecto consola de chat y servidor web; también admite una interfaz de completado por CLI. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto conversacional, con interfaz de chat en consola y servidor web.
- Procesamiento de imagen y texto (pipeline image-text-to-text declarado).
- Modo de razonamiento o thinking, activable con `--chat-template-kwargs '{"enable_thinking":true}'`; la model card lo describe como más lento pero con mejores resultados.
- Ajuste de muestreo específico para código en modo thinking (temperatura 0,6) y para tareas de razonamiento (temperatura 1,0).
- Ejecución local sin dependencias: un único ejecutable universal para Windows, Linux y macOS.
- Interfaz de completado por CLI además de chat y servidor.
- No se documentan tool calling, function calling ni capacidades de agente en la información disponible.

## Casos de uso

- Pruebas locales de un modelo de 27B en hardware de consumo: gracias a la cuantización ternaria de 2 bits, el fichero de 8,3 GB permite evaluar un modelo grande en equipos con recursos limitados, sin instalar llama.cpp ni gestionar dependencias.
- Distribución de demos reproducibles: un único ejecutable con el modelo embebido simplifica compartir una demo funcional con colegas o en entornos aislados, evitando problemas de versiones de librerías.
- Prototipado multimodal en local: el pipeline image-text-to-text permite experimentar con consultas sobre imágenes desde la interfaz web integrada, útil para validar ideas antes de invertir en infraestructura.
- Evaluación de cuantización ternaria: comparar la calidad de un modelo de 27B en Q2_0 frente a cuantizaciones mayores permite medir el impacto real de la compresión agresiva en tareas concretas.
- Entornos con conectividad restringida o air-gapped: al ser un binario autónomo, se puede trasladar y ejecutar en máquinas sin acceso a internet ni gestores de paquetes.
- Experimentación con modo thinking: el ajuste de parámetros de muestreo documentado permite comparar respuestas con y sin razonamiento explícito en tareas de código y matemáticas.
- Uso en Windows sin toolchain: la variante `.exe` publicada el 2026-10-26 simplifica la ejecución en Windows, aunque la propia model card advierte de posibles bloqueos del sistema y recomienda análisis antivirus previos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 8,3 GB, por lo que la inferencia completa requiere del orden de 9-12 GB de memoria considerando el contexto y el proyector multimodal; no se confirma en la model card.
- GPU recomendadas: no disponibles. Por tamaño, una RTX 4090 (24 GB) o superior debería acomodar el modelo con contexto amplio; una GPU de 12 GB podría ser suficiente con contexto reducido.
- Cabe en GPU de consumo: probablemente sí en tarjetas de 12 GB o más, aunque el dato no está confirmado por el autor.
- Opciones de despliegue: llamafile 0.10 (ejecutable único); el GGUF base también puede usarse con llama.cpp u otros runners compatibles con GGUF.
- Latencia y throughput: no disponibles.
- Nota: la model card recomienda `--ctx-size 16384` en sus ejemplos, lo que sugiere que ese contexto es manejable en hardware de consumo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Formato |
|---|---|---|---|---|---|
| Ternary-Bonsai-2-27B-llamafile | 27B | no disponible (ejemplos con 16384) | ternaria 2 bits | no disponible | llamafile / GGUF |
| prism-ml/Ternary-Bonsai-2-27B-gguf-dev | 27B | no disponible | GGUF (incluye Q2_0) | no disponible | GGUF |
| Llamafiles de mozilla-ai (llamafile 0.10) | variable según modelo | variable | variable | variable | llamafile |

No se dispone de datos de rendimiento para establecer una comparación cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- La cuantización ternaria de 2 bits degrada la calidad respecto al modelo original; no hay benchmarks publicados que cuantifiquen esa pérdida.
- Licencia no disponible: no se puede confirmar si el uso comercial está permitido. Verificar la licencia del modelo base antes de cualquier uso en producción.
- Idiomas soportados no documentados; no se puede garantizar un rendimiento aceptable en castellano.
- Riesgo de bucles de generación: la model card recomienda subir `presence_penalty` entre 0,0 y 1,5 si la generación entra en bucle infinito.
- Riesgo de alucinación inherente a los modelos de lenguaje; no hay evaluación publicada que lo acote.
- El binario `.exe` para Windows puede ser bloqueado por el sistema; la model card recomienda análisis antivirus y probarlo primero en una máquina virtual. El autor declina responsabilidad sobre las consecuencias de ejecutarlo.
- Algunos escáneres de seguridad marcan los llamafiles como sospechosos por contener un modelo embebido; la model card indica que Protect AI lo etiqueta como sin problemas.
- En sistemas Unix con wine instalado, el ejecutable puede intentar lanzarse con wine y fallar con el error "File does not contain a valid CIL image"; la solución documentada es ejecutarlo como script de shell (`sh /ruta/al/llamafile`).
- El servidor web ya no escucha en todas las interfaces por defecto según la model card, pero conviene revisar la configuración de red antes de exponerlo.
- Repositorio con 0 descargas y 1 like en el momento de la consulta: ecosistema de validación muy limitado.

## Enlaces

- [Hugging Face: thread13/Ternary-Bonsai-2-27B-llamafile](https://huggingface.co/thread13/Ternary-Bonsai-2-27B-llamafile)
- [Modelo base GGUF: prism-ml/Ternary-Bonsai-2-27B-gguf-dev](https://huggingface.co/prism-ml/Ternary-Bonsai-2-27B-gguf-dev)
- [Fichero mmproj: prism-ml/Ternary-Bonsai-2-27B-gguf](https://huggingface.co/prism-ml/Ternary-Bonsai-2-27B-gguf)
- [Llamafile quickstart](https://github.com/mozilla-ai/llamafile/blob/main/docs/quickstart.md)
- [Cómo ejecutar un llamafile](https://github.com/mozilla-ai/llamafile/blob/main/docs/running_llamafile.md)
- [Cómo crear llamafiles](https://github.com/mozilla-ai/llamafile/blob/main/docs/creating_llamafiles.md)
- [Documentación de llamafile](https://mozilla-ai.github.io/llamafile/)
- [Llamafiles de mozilla-ai 0.10](https://huggingface.co/mozilla-ai/llamafile_0.10/tree/main)
- [Guía de Qwen 3.5 en Unsloth (parámetros de muestreo y thinking)](https://unsloth.ai/docs/models/qwen3.5)
- [Issue de llamafile sobre quirks](https://github.com/mozilla-ai/llamafile/issues/373)
- [Gotchas y troubleshooting de llamafile 0.9.0](https://github.com/mozilla-ai/llamafile/tree/0.9.0?tab=readme-ov-file#gotchas-and-troubleshooting)
- [Especificación del formato APE](https://github.com/jart/cosmopolitan/blob/master/ape/specification.md#3-ape-debug-magic)
- [Repositorio de llama.cpp](https://github.com/ggml-org/llama.cpp/releases)
