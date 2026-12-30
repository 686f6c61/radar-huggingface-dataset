# ttsfree/kakara-kalenjin-onnx

## Resumen

`ttsfree/kakara-kalenjin-onnx` es una conversion a ONNX con cuantizacion int8 weight-only del modelo de sintesis de voz **Kakara**, un ajuste fino (*fine-tune*) de Kokoro-82M (hexgrad, licencia Apache-2.0) para el idioma kalenjin, desarrollado originalmente por KalenjinAI. El modelo realiza text-to-speech y esta publicado por el proyecto TTSFree4U con el objetivo de servir una voz en navegador: el archivo, verificado mediante SHA-256, se descarga en el cliente y se ejecuta en CPU o WASM, reservando el grafo fp32 original para WebGPU.

Tecnicamente, se trata de un modelo de 82 millones de parametros (herencia directa de la arquitectura Kokoro-82M) cuantizado a int8 por tensor con nodos `DequantizeLinear` y grafo de computo fp32 sin modificar. El repositorio ocupa 0,1 GB, lo que facilita su despliegue en entornos con recursos limitados, sin GPU dedicada y con arranque rapido en navegador.

Su relevancia actual es doble: por un lado, amplia la cobertura de voces TTS a una lengua de bajos recursos como el kalenjin; por otro, demuestra un patron de distribucion reproducible (conversion int8 + hash verificado) para integrar TTS neuronal en aplicaciones web sin infraestructura de servidor. No obstante, la model card advierte de que la licencia de los datos de entrenamiento subyacentes (ANV Kalenjin) no esta completamente verificada, por lo que el autor trata estas voces como restringidas hasta confirmar los terminos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Kokoro-82M (fine-tune); grafo ONNX fp32 con cuantizacion int8 weight-only |
| Parametros totales | 82 millones (heredados de Kokoro-82M; dato no explicitado en la model card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (TTS, no aplica contexto de texto largo) |
| Tipos de cuantizacion | int8 weight-only (DequantizeLinear por tensor; computo en fp32) |
| Idiomas soportados | kalenjin (idioma objetivo del fine-tune); lista oficial de idiomas no disponible |
| Licencia | apache-2.0 (pesos); datos de entrenamiento con licencia no verificada |
| Formato de pesos | ONNX (repo de 0,1 GB); grafo fp32 original disponible para WebGPU |

## Arquitectura y entrenamiento

El modelo deriva de Kokoro-82M de hexgrad, un modelo TTS de 82 millones de parametros con licencia Apache-2.0. Sobre esa base, KalenjinAI realizo un fine-tune para kalenjin utilizando datos de ANV Kalenjin (la model card de Kakara declara CC BY 4.0, pero la tarjeta del dataset, con acceso restringido, no incluye campo de licencia). No se dispone de informacion sobre el numero de tokens de audio, horas de habla, composicion del dataset ni si se emplearon tecnicas de RLHF o DPO; estos datos no estan disponibles.

La innovacion tecnica de esta version concreta es la conversion: se aplica una cuantizacion int8 weight-only con `DequantizeLinear` por tensor, manteniendo intacto el grafo de computo en fp32. Esto reduce el tamano del artefacto (0,1 GB) y permite inferencia en CPU y WASM para el reproductor web de TTSFree4U, que verifica la integridad del archivo con SHA-256 antes de cargarlo. Para WebGPU se sigue utilizando el grafo fp32 original.

## Capacidades

- Sintesis de voz (text-to-speech) en kalenjin.
- Inferencia en CPU y en navegador via ONNX Runtime (WASM); soporte de WebGPU con el grafo fp32.
- Ejecucion local en cliente con descarga de un unico archivo de 0,1 GB verificado por SHA-256.
- Integracion web sencilla mediante ONNX Runtime Web.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni vision (fuera del ambito de un modelo TTS).
- Gestion de prosodia y estilos vocales: no disponible en la informacion proporcionada.

## Casos de uso

- **Accesibilidad web en kalenjin**: leer en voz alta el contenido de una pagina o aplicacion para hablantes de kalenjin, ejecutando el modelo en el navegador via WASM sin enviar texto a servidores externos.
- **Aprendizaje de idiomas**: generar pronunciaciones de referencia para estudiantes de kalenjin, aprovechando que el modelo es un fine-tune especifico para esa lengua.
- **Locucion de contenido digital**: producir audio para noticias, articulos o boletines comunitarios en kalenjin sin contratar un locutor.
- **Integracion en aplicaciones moviles o de escritorio offline**: el tamano de 0,1 GB y la ejecucion en CPU permiten embarcar el modelo en dispositivos sin GPU dedicada.
- **Prototipado rapido de interfaces de voz**: usar el archivo ONNX con ONNX Runtime Web para validar flujos de lectura de texto en una webapp antes de invertir en infraestructura de servidor.
- **Sistemas de informacion publica para comunidades kalenjin**: anuncios y avisos automatizados generados en lote con un pipeline que invoque el modelo via CPU, dado su bajo coste de inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- **VRAM**: al ser un modelo de 82M con cuantizacion int8 weight-only, la huella de memoria es muy reducida; el artefacto en disco ocupa 0,1 GB. No se proporcionan cifras exactas de VRAM en la informacion disponible.
- **GPU recomendadas**: no se especifican; el caso de uso principal es CPU/WASM y WebGPU. Cualquier GPU compatible con WebGPU o con ONNX Runtime (incluidas integradas en portatiles o GPUs de escritorio modernas) puede ejecutar el grafo fp32.
- **GPU de consumo**: cabe practicamente en cualquier equipo, incluidos dispositivos sin GPU dedicada, dado el tamano del modelo.
- **Opciones de despliegue**: ONNX Runtime (CPU y WASM), ONNX Runtime Web con WebGPU. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo TTS).
- **Latencia y throughput**: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / tarea | Licencia | Disponibilidad |
|---|---|---|---|---|
| ttsfree/kakara-kalenjin-onnx | 82 millones (Kokoro-82M fine-tune) | TTS en kalenjin | Apache-2.0 (pesos); datos con licencia no verificada | Hugging Face, ONNX |
| KalenjinAI/kakara | 82 millones (Kokoro-82M fine-tune) | TTS en kalenjin | Apache-2.0 segun la model card | Hugging Face |
| Kokoro-82M (hexgrad) | 82 millones | TTS multilingue general | Apache-2.0 | Hugging Face |

No se dispone de mas modelos comparables en la informacion proporcionada. En cuanto a rendimiento, esta version es una conversion del modelo base y no se han publicado benchmarks que comparen su calidad frente a Kakara original.

## Limitaciones y advertencias

- **Licencia de datos incierta**: aunque la model card de Kakara declara CC BY 4.0 en los datos ANV Kalenjin, la tarjeta del dataset no contiene campo de licencia, por lo que TTSFree4U marca estas voces como restringidas hasta verificar los terminos. Para uso comercial conviene comprobar esta cuestion antes de desplegar el modelo.
- **Conversion sin validacion publicada**: no hay metricas de calidad (MOS, WER de transcripcion) que confirmen que la cuantizacion int8 no degrada la naturalidad de la voz.
- **Cobertura linguistica**: el modelo esta orientado a kalenjin; no se documenta su calidad en otros idiomas.
- **Alcance TTS**: no es un LLM; no soporta razonamiento, tool calling ni generacion de texto. Cualquier otra tarea queda fuera de su dominio.
- **Riesgo de alucinacion**: no aplica en el sentido habitual, pero un modelo TTS puede producir pronunciaciones incorrectas o artefactos audibles en palabras fuera del dominio de entrenamiento.
- **Datos de benchmarks ausentes**: no hay resultados de evaluacion disponibles, por lo que la idoneidad en produccion no esta respaldada por cifras.
- **Version recien publicada**: el repositorio data de 2026-12-30 y cuenta con 0 descargas y 0 likes en el momento de esta ficha; carece de validacion por la comunidad.

## Enlaces

- [Hugging Face: ttsfree/kakara-kalenjin-onnx](https://huggingface.co/ttsfree/kakara-kalenjin-onnx)
- [Modelo original: KalenjinAI/kakara](https://huggingface.co/KalenjinAI/kakara)
- [Kokoro-82M (hexgrad)](https://huggingface.co/hexgrad/Kokoro-82M)
- [Proyecto TTSFree4U](https://ttsfree4u.vercel.app)
