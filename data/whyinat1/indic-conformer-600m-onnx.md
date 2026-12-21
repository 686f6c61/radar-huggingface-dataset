# WhyInat1/indic-conformer-600m-onnx

## Resumen

IndicConformer 600M multilingual en ONNX es un espejo byte a byte de los ficheros ONNX del modelo de reconocimiento automático del habla IndicConformer 600M multilingual desarrollado por AI4Bharat (IIT Madras). El repositorio lo mantiene el autor WhyInat1 para que Sunbol, un motor de voz open source para lenguas indias e inglés, pueda descargar el modelo con un simple `pip install sunbol`, sin cuenta, sin login y sin clave de API.

El modelo resuelve la transcripción de voz a texto en lenguas indias mediante una arquitectura Conformer con decodificador CTC. El repositorio contiene únicamente los ficheros del decodificador CTC exportados a ONNX (373 ficheros: `config.json` más 372 ficheros bajo `assets/`), con un total de 2.496.903.482 bytes (aproximadamente 2,5 GB).

Su relevancia radica en que elimina la fricción de acceso a los pesos originales para desarrolladores que quieren integrar ASR multilingüe indio en aplicaciones locales, y en que publica sumas SHA-256 por fichero para verificar la integridad de cada descarga.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer (encoder convolucional + auto-atención) con decodificador CTC |
| Parametros totales | 600M (segun el nombre del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los ficheros son ONNX sin cuantizar; no se indica cuantizacion) |
| Idiomas soportados | lenguas indias (multilingue) e ingles, segun la descripcion de Sunbol; lista concreta no disponible |
| Licencia | MIT |
| Formato de pesos | ONNX (`config.json` + 372 ficheros bajo `assets/`) |

## Arquitectura y entrenamiento

El modelo base es IndicConformer 600M multilingual de AI4Bharat, una arquitectura Conformer orientada a reconocimiento automático del habla con decodificacion CTC. El repositorio redistribuye exclusivamente los ficheros ONNX del decodificador CTC, sin conversiones, cuantizaciones ni renombrados: cada fichero es byte a byte idéntico a su origen en el espejo público `sunilmahendrakar/indic-conformer-600m-multilingual`, revision `ff6bbf95f1e30b772248f0b2ddb1dd1f0a20b422`.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO, ya que la model card del espejo no los incluye y remite a la pagina upstream de AI4Bharat para los detalles de entradas, salidas y vocabulario.

## Capacidades

- Reconocimiento automatico del habla (voz a texto) mediante decodificacion CTC.
- Soporte multilingue para lenguas indias e ingles, segun la descripcion del proyecto Sunbol.
- Exportacion ONNX ejecutable con ONNX Runtime directamente.
- Verificacion de integridad por fichero mediante SHA-256 publicado en `SHA256SUMS`.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, vision, tool calling ni agentes.

## Casos de uso

- Transcripcion local de audio en lenguas indias: el modelo puede cargarse con ONNX Runtime para convertir voz en texto en aplicaciones de escritorio o servidor sin depender de servicios en la nube.
- Motor de voz open source integrado en aplicaciones: Sunbol usa este repositorio para descargar el modelo con `pip install sunbol` y `sunbol download hi`, lo que simplifica la distribucion a desarrolladores.
- Subtitulado y transcripcion de reuniones o entrevistas en hindi y otras lenguas indias, ejecutando inferencia ONNX en local para preservar la privacidad del audio.
- Procesamiento por lotes de archivos de audio en pipelines de datos, aprovechando la exportacion ONNX para integrarse con ONNX Runtime en entornos de produccion.
- Verificacion de cadena de suministro de modelos: el patron de `SHA256SUMS` por fichero permite auditar que los pesos descargados no han sido alterados antes de usarlos en produccion.
- Prototipado de asistentes de voz para comunidades indias, donde la disponibilidad de un paquete pip sin autenticacion reduce la barrera de entrada frente a los repositorios upstream.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa aproximadamente 2,5 GB en disco (373 ficheros ONNX), por lo que el modelo completo requiere al menos esa cantidad de memoria si se cargan todos los ficheros.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible; al ser un modelo de 600M en ONNX, es plausible que quepa en GPUs de consumo, pero no hay datos confirmados.
- Opciones de despliegue: ONNX Runtime (soporte directo documentado) y Sunbol (`pip install sunbol`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas de modelos comparables en la informacion proporcionada, por lo que la comparativa cuantitativa no esta disponible. Como referencia estructural, el modelo base upstream es `ai4bharat/indic-conformer-600m-multilingual`, del que este repositorio es un espejo ONNX byte a byte con licencia MIT.

## Limitaciones y advertencias

- El repositorio contiene solo los ficheros del decodificador CTC en ONNX; no incluye otros componentes que pudieran existir en el modelo upstream.
- No se detalla la lista concreta de lenguas indias soportadas ni el vocabulario; hay que consultar la pagina upstream de AI4Bharat.
- No hay benchmarks publicados que permitan estimar la calidad de transcripcion (WER) en cada lengua.
- La licencia MIT se hereda del modelo upstream; conviene revisar el texto de licencia y la model card original para obligaciones de atribucion en uso comercial.
- El repositorio es un espejo no oficial, independiente de AI4Bharat y de Hugging Face; los problemas deben reportarse en `WhyInat1/sunbol-models`.
- Riesgo de alucinacion en transcripcion: no hay datos especificos sobre tasas de error o comportamiento en audio ruidoso.
- No se documentan sesgos conocidos ni limitaciones de contexto o de idioma mas alla de las lenguas indias e ingles.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/WhyInat1/indic-conformer-600m-onnx
- Modelo base upstream: https://huggingface.co/ai4bharat/indic-conformer-600m-multilingual
- Espejo de origen: https://huggingface.co/sunilmahendrakar/indic-conformer-600m-multilingual
- Proyecto Sunbol: https://github.com/WhyInat1/sunbol
- Repositorio de sumas SHA-256: https://github.com/WhyInat1/sunbol-models
- Fichero SHA256SUMS: https://github.com/WhyInat1/sunbol-models/blob/main/SHA256SUMS
- AI4Bharat (IIT Madras): https://ai4bharat.iitm.ac.in/
