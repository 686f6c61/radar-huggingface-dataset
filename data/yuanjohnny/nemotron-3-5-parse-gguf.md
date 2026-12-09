# yuanjohnny/Nemotron-3.5-Parse-GGUF

## Resumen

Nemotron-3.5-Parse es un modelo especializado en el parseo de documentos desarrollado por NVIDIA. Esta ficha describe la conversión a formato GGUF publicada por el usuario yuanjohnny, que permite ejecutar el modelo en llama.cpp a través de un fork específico. El modelo original está diseñado para extraer estructura y contenido de documentos, una tarea que combina comprensión de texto y visión al incluir un codificador visual y un proyector multimodal.

El modelo cuenta con 189.722.624 parámetros totales, lo que lo sitúa en la categoría de modelos pequeños, adecuado para despliegues con requisitos de hardware modestos. La conversión incluye dos ficheros: el decodificador de texto cuantizado en Q8_0 y el codificador visual junto con el proyector en F16, lo que refleja la naturaleza multimodal del modelo original.

La relevancia de esta ficha radica en que la conversión GGUF permite ejecutar un modelo de parseo documental de NVIDIA en entornos locales mediante llama.cpp, aunque con la advertencia de que requiere un fork específico que añade soporte para esta arquitectura, ya que el llama.cpp upstream no la carga. La licencia OpenMDW 1.1 del modelo original condiciona su uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo multimodal con decodificador de texto y codificador visual) |
| Parámetros totales | 189.722.624 |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (el ejemplo de servidor usa -c 12288) |
| Tipos de cuantización | Q8_0 (texto), F16 (vision encoder y proyector) |
| Idiomas soportados | no disponible |
| Licencia | OpenMDW License Agreement 1.1 (tokenizer bajo MIT) |
| Formato de pesos | GGUF (text-q8_0.gguf, mmproj-f16.gguf) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo original más allá de que se trata de un modelo multimodal compuesto por un decodificador de texto y un codificador visual con proyector. La conversión a GGUF separa estos componentes en dos ficheros: el decodificador de texto convertido primero a F16 y luego cuantizado a Q8_0 mediante `llama-quantize`, y el proyector visual (`--mmproj`) mantenido en F16. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

La innovación técnica destacable de esta publicación es la conversión en sí: se realizó con `convert_hf_to_gguf.py` de un fork de llama.cpp (iapp-technology/llama.cpp, rama `nemotron-parse`, commit `1796ec1`) que añade soporte para la arquitectura del modelo. El llama.cpp upstream no carga esta arquitectura, por lo que es necesario usar el `llama-server` del fork. Los ficheros incluyen hashes SHA-256 para verificación de integridad.

## Capacidades

- Parseo de documentos: el modelo está especializado en la extracción de estructura y contenido de documentos, según indican sus tags (`document-parsing`).
- Procesamiento multimodal: incluye un codificador visual y un proyector, lo que permite procesar imágenes de documentos junto con texto.
- Generación conversacional: el tag `conversational` indica soporte para interacción en formato de conversación.
- Compatibilidad con endpoints: el tag `endpoints_compatible` sugiere integración con APIs compatibles.
- Ejecución local mediante llama.cpp con el fork específico.
- Capacidades multilingües: no disponible.
- Tool calling / function calling: no disponible en la información proporcionada.
- Modo thinking: no disponible.

## Casos de uso

- Digitalización de facturas y recibos: el modelo puede procesar imágenes de documentos y extraer campos estructurados (importes, fechas, emisores), aprovechando su codificador visual y su especialización en parseo documental.
- Extracción de datos de formularios escaneados: adecuado para pipelines de automatización documental donde se necesita convertir formularios en datos estructurados, ejecutándose localmente con llama.cpp.
- Procesamiento de documentos en entornos con requisitos de privacidad: al poder ejecutarse en local con llama.cpp, permite tratar documentos sensibles sin enviarlos a servicios en la nube.
- Automatización de la entrada de datos: integración en flujos de trabajo que convierten documentos PDF o imágenes en registros de base de datos, con el modelo actuando como extractor.
- Análisis de contratos y documentos legales: extracción de cláusulas y metadatos de documentos legales escaneados, aunque la longitud de contexto efectiva debe validarse para documentos extensos.
- Prototipado e investigación en parseo documental: al ser un modelo pequeño (189M parámetros) y ejecutable en hardware modesto, es adecuado para experimentación y desarrollo de pipelines de extracción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 1,1 GB, por lo que la inferencia con Q8_0 (texto) y F16 (visión) requiere del orden de 1-2 GB de VRAM, dependiendo del contexto y del backend.
- GPU recomendadas: al ser un modelo pequeño, cabe en GPUs de consumo como RTX 3060, RTX 4060 o superiores; también puede ejecutarse en CPU.
- Cabe en GPU de consumo: sí, con margen amplio.
- Opciones de despliegue: llama.cpp mediante el fork iapp-technology/llama.cpp (rama `nemotron-parse`), usando `llama-server`. El llama.cpp upstream no soporta esta arquitectura.
- Ejemplo de lanzamiento: `llama-server -m text-q8_0.gguf --mmproj mmproj-f16.gguf --jinja -c 12288 -np 1 -ctk q8_0 -ctv q8_0 -ngl 999`, con `temperature 0` y `repeat_penalty 1.1` en los clientes.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (parseo documental multimodal de tamaño similar) con datos verificables de parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- Requiere un fork específico de llama.cpp: el llama.cpp upstream no carga esta arquitectura, lo que limita la portabilidad y obliga a mantener el fork iapp-technology/llama.cpp (rama `nemotron-parse`).
- Licencia OpenMDW 1.1: es una licencia "other" que debe revisarse antes de uso comercial; el tokenizer está bajo MIT. Es necesario consultar los términos completos del acuerdo.
- Esta publicación no está afiliada ni respaldada por NVIDIA; solo cambia el formato de los ficheros.
- Idiomas soportados no documentados: no se puede garantizar el rendimiento en castellano u otros idiomas.
- Longitud de contexto no documentada: el ejemplo usa 12288 tokens, pero no se confirma el máximo del modelo.
- Riesgo de alucinación: no se han publicado evaluaciones de fiabilidad en la información disponible.
- Sesgos: no disponible.
- El modelo está especializado en parseo documental; su uso como modelo conversacional general no está validado.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validación comunitaria.

## Enlaces

- Repositorio GGUF: https://huggingface.co/yuanjohnny/Nemotron-3.5-Parse-GGUF
- Modelo base: https://huggingface.co/nvidia/Nemotron-3.5-Parse
- Fork de llama.cpp con soporte: iapp-technology/llama.cpp, rama `nemotron-parse`, commit `1796ec1`
- Licencia OpenMDW 1.1: fichero LICENSE en el repositorio
- Atribución del tokenizer: fichero TOKENIZER_ATTRIBUTION.md en el repositorio
