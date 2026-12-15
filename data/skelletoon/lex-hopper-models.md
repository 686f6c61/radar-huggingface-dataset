# Skelletoon/lex-hopper-models

## Resumen

Lex Hopper models es un repositorio de modelos de traduccion automatica neuronal bilingue ingles-griego (en-el y el-en) derivados de los modelos OPUS-MT "tc-big" de Helsinki-NLP. El autor, Skelletoon, los publica como versiones optimizadas para ejecucion en telefono movil mediante ONNX Runtime, pensadas para funcionar sin conexion dentro de la aplicacion Lex Hopper.

La relevancia practica del repositorio no esta en la arquitectura original (Marian NMT, un transformer encoder-decoder clasico) sino en las transformaciones aplicadas: exportacion a ONNX con encoder y decoder fusionado con cache, reduccion de vocabularios por lado (solo el vocabulario del idioma fuente en el encoder y del idioma destino en el decoder) y cuantizacion a 8 bits de los pesos. El resultado son ficheros mas pequenos que los originales, adecuados para descarga en dispositivo y traduccion offline.

El repositorio ocupa 3,2 GB e incluye ambos sentidos de traduccion. La licencia es CC-BY-4.0, heredada de los modelos originales, y el credito de los modelos de traduccion corresponde al equipo Helsinki-NLP.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Marian NMT (transformer encoder-decoder) exportado a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (int8) |
| Idiomas soportados | ingles (en), griego (el) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX (encoder + decoder fusionado con cache), vocabularios JSON y modelo SentencePiece `source.spm` |

## Arquitectura y entrenamiento

Los modelos subyacentes son los OPUS-MT "tc-big" de Helsinki-NLP, basados en la arquitectura Marian NMT: un transformer encoder-decoder con atencion estandar, entrenado para traduccion automatica neuronal. El repositorio no aporta informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO; esos detalles pertenecen a las model cards originales de Helsinki-NLP y no se reproducen aqui.

Las modificaciones introducidas por Skelletoon son de despliegue, no de entrenamiento: exportacion a ONNX con encoder y decoder fusionado con cache, separacion de vocabularios por lado (`source_vocab.json` para el encoder y `target_vocab.json` para el decoder, con `</s>`, `<unk>` y `<pad>` mapeados a 0, 1 y 2 en ambos lados) y cuantizacion a 8 bits. El flujo de inferencia documentado consiste en tokenizar con `source.spm`, mapear las piezas a traves de `source_vocab.json`, anadir `</s>` y decodificar de forma greedy desde `decoder_start_token_id` definido en `config.json`.

## Capacidades

- Traduccion automatica bilingue en ambos sentidos: ingles a griego y griego a ingles.
- Ejecucion offline en dispositivo movil mediante ONNX Runtime.
- Inferencia con decoder fusionado y cache, lo que reduce el coste de decodificacion autoregresiva.
- Tokenizacion SentencePiece integrada mediante `source.spm`.
- Decodificacion greedy documentada; no se mencionan estrategias de muestreo ni beam search.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.
- No se documentan capacidades multilingues mas alla del par en-el.

## Casos de uso

- Traduccion offline en aplicacion movil: la aplicacion Lex Hopper descarga estos modelos para traducir entre ingles y griego sin conexion, usando ONNX Runtime y pesos cuantizados a 8 bits para reducir el tamano en dispositivo.
- Traduccion de documentos en entornos sin red: al no requerir llamadas a API, el modelo puede integrarse en flujos de traduccion local para textos cortos y medianos en ingles y griego.
- Asistencia a viajeros: traduccion de frases y menus en griego a ingles (y viceversa) en un telefono, con latencia baja al ejecutarse localmente.
- Preprocesado multilingue en pipelines de datos: traduccion de corpus griegos a ingles para normalizar datos antes de alimentar otros modelos o indices de busqueda.
- Traduccion de contenido de soporte o formularios: conversion de consultas y respuestas entre ambos idiomas en aplicaciones de atencion al cliente que operen en Grecia.
- Integracion en aplicaciones de escritorio o web con ONNX Runtime: al estar exportado a ONNX, el modelo puede ejecutarse en otros entornos con runtime ONNX, no solo en movil.
- Prototipado de sistemas de traduccion sin dependencia de servicios en la nube: util para pruebas de concepto con licencia CC-BY-4.0 y atribucion al equipo Helsinki-NLP.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio completo ocupa 3,2 GB e incluye ambos sentidos de traduccion, por lo que cada sentido cuantizado a 8 bits ocupa una fraccion de ese total.
- GPU recomendadas: no se especifican; el objetivo declarado es la ejecucion en telefono movil con ONNX Runtime, por lo que el modelo esta pensado para CPU y aceleradores moviles.
- Cabe en GPU consumer: si, previsiblemente en cualquier GPU consumer moderna, dado el tamano reducido tras cuantizacion a 8 bits; no se aportan cifras concretas de VRAM.
- Opciones de despliegue: ONNX Runtime (documentado); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato y arquitectura.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Skelletoon/lex-hopper-models | no disponible | no disponible | en, el | CC-BY-4.0 | ONNX int8 |
| Helsinki-NLP/opus-mt-tc-big-en-el | no disponible | no disponible | en, el | CC-BY-4.0 | safetensors/PyTorch |
| Helsinki-NLP/opus-mt-tc-big-el-en | no disponible | no disponible | en, el | CC-BY-4.0 | safetensors/PyTorch |

La diferencia principal frente a los modelos originales de Helsinki-NLP es el formato y la optimizacion para dispositivo: ONNX con decoder fusionado, vocabularios reducidos por lado y cuantizacion a 8 bits. No se dispone de datos de rendimiento comparativo entre ambas versiones.

## Limitaciones y advertencias

- Solo cubre el par de idiomas ingles-griego; no es un modelo multilingue general.
- La cuantizacion a 8 bits puede degradar la calidad de traduccion respecto a los modelos originales en precision completa; no se aportan metricas (BLEU, COMET) que cuantifiquen esa perdida.
- La decodificacion documentada es greedy, lo que puede producir traducciones menos fluidas que beam search.
- No se documentan sesgos conocidos ni evaluaciones de robustez; al derivar de OPUS-MT, hereda las limitaciones de los datos de entrenamiento originales.
- Riesgo de alucinacion en traduccion: como todo modelo NMT, puede producir traducciones plausibles pero incorrectas en textos ambiguos o fuera de dominio.
- La licencia CC-BY-4.0 exige atribucion al equipo Helsinki-NLP (Tiedemann et al.) en usos derivados.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta; es un proyecto pequeno y poco validado por la comunidad.
- No se documenta el proceso de tokenizacion completo para el decoder ni el manejo de textos largos mas alla de la decodificacion greedy descrita.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Skelletoon/lex-hopper-models
- Modelo base (en-el): https://huggingface.co/Helsinki-NLP/opus-mt-tc-big-en-el
- Modelo base (el-en): https://huggingface.co/Helsinki-NLP/opus-mt-tc-big-el-en
- Referencia citada: Tiedemann et al., *Democratizing neural machine translation with OPUS-MT*, Language Resources and Evaluation, 2023
- Referencia citada: Tiedemann & Thottingal, *OPUS-MT — Building open translation services for the World*, EAMT 2020
