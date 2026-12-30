# ttsfree/mirror-suarify-kecil-tts-1m-firdaus

## Resumen

`ttsfree/mirror-suarify-kecil-tts-1m-firdaus` es un espejo sin modificaciones de los ficheros de runtime del modelo de síntesis de voz (TTS) original `Suarify/kecil-tts-1m-firdaus`. Lo publica la organización `ttsfree` con el único objetivo de mantener operativas las voces que consume la aplicación TTSFree4U (https://ttsfree4u.vercel.app) en caso de que el repositorio de origen se mueva o desaparezca. Todos los derechos pertenecen a los autores originales y el espejo no añade ninguna licencia nueva.

El modelo pertenece a la familia Kecil TTS 1M de Suarify, una línea de voces TTS de muy bajo coste computacional identificada como "Fast tier" en la nota de atribución de TTSFree4U. Según esa misma nota, los pesos derivan de las voces de Kecil-TTS, con audio sintético de entrenamiento generado mediante Chatterbox Multilingual (Resemble AI, MIT), voces de referencia de Kokoro-82M (Apache-2.0) y arquitectura Paradee-8M (Apache-2.0). El nombre del repositorio sugiere una variante concreta de voz ("firdaus") y un tamaño del orden de 1 millón de parámetros, aunque la model card no lo confirma explícitamente.

Es relevante ahora porque el repositorio está fechado el 30 de diciembre de 2026 y contiene un único artefacto ONNX cuantizado de apenas 991.929 bytes (menos de 1 MB), verificable por SHA-256, lo que lo hace desplegable en entornos muy restringidos. No obstante, el repositorio tiene 0 descargas y 0 likes, y el tamaño reportado del repo figura como 0.0 GB, por lo que la información pública disponible es mínima y en gran parte procede de notas de terceros (TTSFree4U) en lugar de la documentación del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (la nota de atribución de TTSFree4U menciona linaje Paradee-8M, Apache-2.0) |
| Parametros totales | no disponible (el identificador del repo indica "1m"; sin confirmar en la model card) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo TTS, sin ventana de contexto de texto publicada) |
| Tipos de cuantizacion | ONNX cuantizado (`onnx/model_quantized.onnx`); no se detalla el esquema de cuantización |
| Idiomas soportados | no disponible (la nota de atribución menciona G2P de malayo en el stack de origen, no como especificación del modelo) |
| Licencia | cc-by-4.0 |
| Formato de pesos | ONNX (fichero único `onnx/model_quantized.onnx`, 991.929 bytes) |

Datos adicionales del artefacto verificado:

| Dato | Valor |
|---|---|
| Revisión de origen fijada | `aab6ffc0047a546a792c2a28e30d66eed0fb79a1` |
| SHA-256 de `onnx/model_quantized.onnx` | `108cded87b350e0d1e353f04f0c58d429ae27075dc7e8d75ff6a0a1b17a94e9c` |
| Tamano del repositorio | 0.0 GB (reportado por Hugging Face) |
| Pipeline declarado | no disponible |
| Etiquetas | onnx, license:cc-by-4.0, region:us |
| Fecha de creación | 2026-12-30 |
| Fecha de actualización | 2026-12-30 |

## Arquitectura y entrenamiento

No hay descripción de arquitectura en la model card del espejo: el README se limita a documentar el propósito del espejo, la revisión fijada, las sumas SHA-256 y la licencia verbatim. La única información técnica sobre el linaje aparece en las notas de atribución de TTSFree4U, que describen el "Fast tier" como las voces Kecil TTS 1M de Suarify bajo CC BY 4.0, adaptadas o destiladas a partir de las voces de Kecil-TTS, con habla sintética de entrenamiento generada con Chatterbox Multilingual (Resemble AI, MIT), voces de referencia de Kokoro-82M (Apache-2.0) y arquitectura Paradee-8M (Apache-2.0).

Tampoco se publican datos sobre volumen de tokens o horas de audio de entrenamiento, composición del dataset, ni si se aplicaron técnicas de alineación como RLHF o DPO. La nota de atribución menciona además que el stack relacionado (Kucing TTS) usa pesos Apache-2.0 y un G2P de malayo con léxico incrustado bajo CC BY-SA 4.0 procedente de WikiPron/Wiktionary, pero esa nota se refiere al frontend del runtime de TTSFree4U y no a este checkpoint concreto. No consta ninguna innovación técnica declarada (decodificación especulativa, atención lineal, etc.).

## Capacidades

- Síntesis de voz (texto a voz) a partir de texto de entrada, inferida por el contexto del repositorio y del runtime TTSFree4U; la model card no enumera capacidades funcionales.
- Variante de voz concreta identificada en el nombre del repositorio como "firdaus"; no se documentan parámetros de control de estilo, tono o velocidad.
- Modelo de un solo dominio (TTS): no se declaran capacidades de generación de texto, razonamiento, código, matemáticas, visión, audio a texto ni diálogo.
- No se documenta soporte de tool calling, function calling, uso agéntico ni razonamiento multi-paso.
- Capacidades multilingües: no disponibles; la model card no lista idiomas.
- Formato de despliegue orientado a ONNX Runtime, sin dependencias declaradas de frameworks adicionales.

## Casos de uso

- Integración en el runtime de TTSFree4U: el espejo existe precisamente para que las voces de la aplicación sigan funcionando si el repositorio de origen se mueve; basta con descargar el único ONNX y verificar su SHA-256 contra el valor publicado.
- Inferencia en el navegador o en el borde con ONNX Runtime Web: al ser un artefacto de menos de 1 MB en ONNX cuantizado, es candidato a ejecutarse en cliente sin backend GPU, reduciendo coste de servidor y latencia de red (siempre que el runtime lo soporte; no se documenta el esquema de entrada/salida en la card).
- Despliegue en contenedores con límite estricto de memoria: un modelo de menos de 1 MB cabe en imágenes mínimas y en plataformas serverless con arranque en frío corto, útil para servicios de lectura de avisos o notificaciones breves.
- Educativo y de prototipado de pipelines TTS: sirve como referencia de bajo coste para probar el flujo completo texto → G2P → ONNX → audio PCM antes de escalar a voces de mayor calidad.
- Auditoría de cadena de custodia de pesos: el repositorio documenta revisión fijada y SHA-256, lo que permite verificar reproducibilidad y procedencia en estudios de licencias y atribución de modelos derivados.
- Generación de locuciones cortas en aplicaciones de accesibilidad: avisos, etiquetas y confirmaciones de interfaz donde el coste por petición debe ser prácticamente nulo y no se requiere voz expresiva.
- Evaluación comparativa de la familia Kecil/Kucing TTS: permite medir el impacto de los distintos tamaños y voces ("firdaus" frente a otras variantes) en inteligibilidad y latencia usando el mismo runtime.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: por debajo de 1 GB en cualquier escenario razonable, dado que el único artefacto pesa 991.929 bytes; la memoria real dependerá del buffer de audio y del runtime ONNX, no del tamaño del modelo.
- GPU recomendadas: no se especifica ninguna; un checkpoint de este tamaño no requiere GPU. Si se ejecuta en GPU, cualquier tarjeta compatible con ONNX Runtime CUDA (RTX 3050, RTX 4090, A100, H100) sería sobredimensionada.
- Cabe en consumer GPU: sí, en cualquier GPU consumer, y también en CPU sin aceleración dedicada; incluso en dispositivos móviles o navegadores con ONNX Runtime Web.
- Opciones de despliegue: ONNX Runtime (Python, C++, JavaScript/WebAssembly) es la vía natural por el formato del artefacto; vLLM, llama.cpp, Ollama y TGI no son aplicables al no ser un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles; no se han publicado mediciones y dependen enteramente del hardware, del esquema de cuantización y del tamaño de las locuciones.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Suarify/kecil-tts-1m-firdaus (origen) | no disponible (nombre sugiere ~1M) | ONNX | no disponible | no disponible | CC BY 4.0 (según la card del espejo) | Repo de origen en Hugging Face, revisión fijada `aab6ffc` |
| ttsfree/mirror-suarify-kecil-tts-1m-firdaus (esta ficha) | no disponible | ONNX cuantizado, 991.929 bytes | no disponible | no disponible | CC BY 4.0 | Público, 0 descargas, 0 likes |
| Kokoro-82M | 82M | no disponible en este contexto | no disponible | no disponible | Apache-2.0 (según nota de atribución de TTSFree4U) | Usado como fuente de voces de referencia |
| Chatterbox Multilingual (Resemble AI) | no disponible | no disponible en este contexto | no disponible | no disponible | MIT (según nota de atribución de TTSFree4U) | Usado como generador de habla sintética de entrenamiento |
| Paradee-8M | 8M (según el nombre) | no disponible | no disponible | no disponible | Apache-2.0 (según nota de atribución de TTSFree4U) | Arquitectura de referencia del linaje Kecil TTS |

No se dispone de cifras de benchmarks para ninguno de estos modelos en la información proporcionada, por lo que la comparación cualitativa se limita a linaje, formato y licencia.

## Limitaciones y advertencias

- Sesgos conocidos: no hay documentación sobre sesgos de voz (género, acento, edad) ni sobre la representatividad del audio sintético empleado en el entrenamiento.
- Riesgo de alucinación: no es aplicable en el sentido de un LLM, pero un TTS puede producir pronunciaciones incorrectas, prosodia incorrecta o artefactos en texto fuera del dominio de entrenamiento; no se ha evaluado.
- Limitaciones de contexto o idioma: no disponibles; no se declaran idiomas soportados y la nota de atribución apunta a un stack orientado a malayo, lo que puede implicar cobertura limitada fuera de ese idioma.
- Restricciones de licencia: CC BY 4.0 exige atribución, enlace a la licencia e indicación de cambios, incluso en uso comercial. La nota de TTSFree4U describe un léxico de G2P incrustado bajo CC BY-SA 4.0 (WikiPron/Wiktionary) y pesos Apache-2.0 de Kucing TTS; si se reutiliza el runtime completo, hay que cumplir ambas licencias adicionalmente.
- El espejo no añade licencia nueva: todos los derechos permanecen en los autores de origen; cualquier redistribución debe conservar la modelo card y la cadena de atribución.
- Es un repo de terceros con 0 descargas, 0 likes, creado y actualizado en el mismo minuto y con tamaño de repo reportado de 0.0 GB, lo que sugiere un artefacto mínimo sin tests ni demo; conviene verificar el SHA-256 antes de integrarlo.
- No se documenta el contrato de entrada/salida del ONNX (tokens, fonemas, sample rate), por lo que la integración requiere inspeccionar el grafo o el código del runtime de TTSFree4U.
- La model card del espejo es íntegramente legal/administrativa: no hay versión, changelog, hoja de ruta ni soporte; el mantenimiento depende de los autores originales.
- Al ser un modelo de tamaño extremo (~1 MB), es esperable un techo de calidad por debajo de modelos TTS de 80M-500M parámetros, aunque no hay mediciones que lo cuantifiquen.

## Enlaces

- Espejo en Hugging Face: https://huggingface.co/ttsfree/mirror-suarify-kecil-tts-1m-firdaus
- Repositorio de origen: https://huggingface.co/Suarify/kecil-tts-1m-firdaus
- Revisión de origen fijada: `aab6ffc0047a546a792c2a28e30d66eed0fb79a1`
- Aplicación consumidora: https://ttsfree4u.vercel.app
- Licencia CC BY 4.0 (texto legal): https://creativecommons.org/licenses/by/4.0/legalcode
- Fichero de pesos: `onnx/model_quantized.onnx` (SHA-256 `108cded87b350e0d1e353f04f0c58d429ae27075dc7e8d75ff6a0a1b17a94e9c`)
