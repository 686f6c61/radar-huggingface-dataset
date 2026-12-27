# ttsfree/mirror-suarify-kucing-tts-elena-0.2

## Resumen

Mirror (espejo) sin modificaciones del modelo de síntesis de voz `Suarify/kucing-tts-elena-0.2`, publicado por el usuario `ttsfree` para garantizar la disponibilidad de los archivos de inferencia que consume la aplicación TTSFree4U. El repositorio original pertenece a Suarify y todas las licencias y derechos recaen sobre los autores originales; el mirror no añade ni modifica condiciones de licencia.

El artefacto principal es un único archivo ONNX cuantizado de 8.456.419 bytes (aproximadamente 8,5 MB), verificado con SHA-256 contra la revisión fijada del repositorio origen (`0afa424e065480db7a5634d8a6dcfbf2ad5b4350`). Por el nombre y los metadatos de la model card se trata de un modelo TTS ligero orientado a malayo (*Bahasa Melayu*), con un frontend G2P específico para ese idioma.

Su relevancia es acotada: no es un modelo de propósito general ni un lanzamiento con benchmarks, sino un espejo de infraestructura para evitar que un servicio de voz deje de funcionar si el repositorio origen se mueve o desaparece. La información técnica publicada es muy escasa y no incluye arquitectura detallada, parámetros ni resultados de evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo TTS ligero; solo se distribuye un archivo ONNX cuantizado) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (no aplica en el sentido habitual de LLM) |
| Tipos de cuantizacion | ONNX cuantizado (`model_quantized.onnx`); esquema de cuantizacion concreto no disponible |
| Idiomas soportados | malayo (*Bahasa Melayu*), segun los metadatos de licencia del frontend G2P; lista oficial de idiomas no disponible |
| Licencia | Apache 2.0 (pesos de Kucing TTS y G2P malayo, Suarify); léxico G2P malayo embebido bajo CC BY-SA 4.0 (WikiPron/Wiktionary) |
| Formato de pesos | ONNX (`onnx/model_quantized.onnx`, 8.456.419 bytes) |
| Tamano del repositorio | 0,0 GB (declarado en Hugging Face) |
| Revision origen fijada | `0afa424e065480db7a5634d8a6dcfbf2ad5b4350` |
| SHA-256 del archivo | `613547d8a0e889482583f9fe80d949358fed405912454a02730f2dfd67eef5e3` |

## Arquitectura y entrenamiento

La model card disponible no describe la arquitectura interna del modelo: solo documenta que se trata de un mirror de los archivos de runtime de `Suarify/kucing-tts-elena-0.2` y que el artefacto distribuido es un grafo ONNX cuantizado de unos 8,5 MB. El tamaño del archivo sugiere un modelo compacto, pero no permite deducir de forma fiable el número de parámetros ni la topología (por ejemplo, si es un modelo tipo VITS, diffusion o flow-matching).

Los metadatos de atribución indican que los pesos de Kucing TTS y el G2P de malayo son de Suarify bajo Apache 2.0, con audio sintético de profesor (*teacher audio*) procedente de Chatterbox Multilingual (MIT), linaje Paradee/Kokoro (Apache 2.0) y audio de referencia de Kitten TTS empleado solo como referencia. El frontend incorpora un léxico G2P malayo bajo CC BY-SA 4.0 derivado de WikiPron/Wiktionary (véase `src/lib/tts/ms-frontend/NOTICE`). No se publican detalles sobre número de tokens de entrenamiento, composición del dataset, ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Síntesis de voz (text-to-speech) en malayo a partir de texto escrito, mediante un frontend G2P específico para ese idioma.
- Generación de una voz concreta, identificada como "elena" en el nombre del repositorio.
- Ejecución mediante ONNX Runtime, lo que permite desplegar el modelo sin PyTorch.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling ni uso como agente.
- No se documentan capacidades multilingües más allá del malayo.
- No se documenta ningún modo especial (thinking, streaming, control de prosodia, clonación de voz en tiempo de ejecución).

## Casos de uso

- Locución de avisos y notificaciones en malayo dentro de aplicaciones web: el modelo se carga con ONNX Runtime y el frontend G2P convierte el texto a fonemas antes de la síntesis, con un peso de 8,5 MB que se puede distribuir como recurso estático.
- Integración en un servicio de TTS gratuito: es exactamente el escenario declarado por el autor del mirror, que mantiene una copia de los archivos para que las voces de TTSFree4U sigan operativas si el repositorio origen se mueve.
- Lectura de contenido web en malayo en el navegador: al ser un ONNX cuantizado de tamaño reducido, puede ejecutarse del lado del cliente sin enviar el texto a un servidor externo.
- Generación de audiolibros o podcast con una voz fija: la voz "elena" es determinista y adecuada para narración extensa en malayo siempre que se trocee el texto en fragmentos y se concatenan las salidas.
- Prototipado de asistentes por voz en malayo: combinado con un ASR y un modelo de lenguaje, permite construir un bucle de conversación local para pruebas de concepto por su bajo coste de recursos.
- Elaboración de material accesible: locución de carteles, formularios o guías de administración pública en malayo para usuarios con discapacidad visual, con despliegue en infraestructura mínima.
- Verificación de integridad de artefactos en cadena de suministro: el repositorio publica el SHA-256 de cada archivo, lo que permite auditar en un pipeline de CI que el binario ONNX no ha sido alterado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card del mirror no incluye métricas de calidad (MOS, WER, MCD) ni comparativas con otros sistemas TTS. Tampoco se publican latencias ni throughput.

## Requisitos de hardware

- VRAM estimada: inferior a 100 MB para el peso cuantizado de 8,5 MB, más las estructuras de activación del grafo ONNX (no cuantificadas en la información disponible). Cabe holgadamente en CPU y en cualquier GPU con 1 GB de memoria.
- GPU recomendadas: no es necesario GPU; funciona en CPU. Si se quiere acelerar, cualquier GPU NVIDIA con soporte CUDA/ONNX Runtime (desde una GTX 1650 o superior) o incluso GPU integradas vía DirectML/WebGPU.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo, y también en CPU sin aceleración dedicada.
- Opciones de despliegue: ONNX Runtime (Python, C++, JS/Web), ejecución en navegador vía onnxruntime-web o WebGPU; no se documenta compatibilidad con vLLM, llama.cpp, TGI ni Ollama, que no son aplicables a un modelo TTS.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tamano | Formato | Licencia | Notas |
|---|---|---|---|---|
| `Suarify/kucing-tts-elena-0.2` (original) | no disponible (mismo archivo ONNX de 8,5 MB) | ONNX cuantizado | Apache 2.0 | Repositorio origen; este mirror es una copia verificada |
| `ttsfree/mirror-suarify-kucing-tts-elena-0.2` (este repo) | 8,5 MB | ONNX cuantizado | Apache 2.0 | Mirror sin modificaciones, con SHA-256 publicado |
| Chatterbox Multilingual | no disponible | no disponible | MIT | Fuente del audio sintético de profesor según la model card |
| Kokoro / Paradee | no disponible | no disponible | Apache 2.0 | Linaje declarado en la atribución del modelo original |

No se dispone de datos de rendimiento comparado entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- El repositorio es un mirror de terceros: no hay un pipeline declarado en Hugging Face y no se publica model card propia del modelo más allá de la información de atribución y los hashes.
- La lista de idiomas soportados no está declarada en los campos de la ficha de Hugging Face; el único indicio es el frontend G2P de malayo mencionado en las notas de licencia.
- El frontend G2P embebe un léxico bajo CC BY-SA 4.0 (WikiPron/Wiktionary): quien redistribuya el modelo con ese componente debe cumplir también las obligaciones de atribución y *share-alike* de esa licencia, además de Apache 2.0.
- No se dispone de información sobre sesgos, calidad de la voz, cobertura fonética o comportamiento ante texto fuera del dominio de entrenamiento.
- Al no haber benchmarks publicados, es necesario evaluar la calidad subjetiva (MOS) antes de usarlo en producción.
- El origen declara dependencia de audio sintético procedente de Chatterbox Multilingual (MIT) y Kokoro (Apache 2.0); conviene verificar las condiciones de esas licencias si se modifica el modelo.
- No hay garantía de que el repositorio origen mantenga su licencia; el mirror copia el texto de Apache 2.0 tal cual, pero no añade ninguna licencia nueva.

## Enlaces

- Mirror en Hugging Face: https://huggingface.co/ttsfree/mirror-suarify-kucing-tts-elena-0.2
- Repositorio origen: https://huggingface.co/Suarify/kucing-tts-elena-0.2
- Aplicación TTSFree4U: https://ttsfree4u.vercel.app
- Revisión fijada del origen: `0afa424e065480db7a5634d8a6dcfbf2ad5b4350`
- Nota de licencia del frontend G2P (ruta declarada): `src/lib/tts/ms-frontend/NOTICE`
- Licencia Apache 2.0: http://www.apache.org/licenses/
