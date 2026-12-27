# sebast242/Muse-Glimmer-1.5-30B-GSQ-RCO-IQ3-S-STRATA

## Resumen
Muse-Glimmer 1.5 30B GSQ-RCO IQ3_S es un paquete de despliegue local para Windows del modelo Muse-Glimmer 1.5 30B de Meta, en su cuantizacion IQ3_S (3,24 bpw) publicada por ISTA-DASLab. El repositorio de sebast242 no contiene pesos: distribuye el instalador y la configuracion del servidor local que descarga los GGUF originales y los ejecuta bajo el runtime Strata 0.2.42 con CUDA 13.

El modelo base es un transformer denso de 30.000 millones de parametros orientado a razonamiento, programacion y conversaciones largas, con una ventana de contexto inicial de 32.768 tokens. La cuantizacion IQ3_S reduce los pesos a 13,44 GB, lo que permite inferencia en GPU NVIDIA de consumo con 16 GB de VRAM y 32 GB de RAM, un requisito habitual en estaciones de trabajo locales.

Es relevante ahora porque demuestra que un modelo de 30B con resultados de razonamiento alto (AIME25 de 99,38 segun la evaluacion upstream de ISTA-DASLab) puede ejecutarse en Windows domestico sobre una sola GPU, a costa de una cuantizacion agresiva de 3,24 bits por peso que conserva el 98,8 % del rendimiento medio frente a BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso, 30B |
| Parametros totales | 30.000 millones (dato del nombre del modelo; cifra exacta no disponible) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens iniciales |
| Tipos de cuantizacion | IQ3_S (3,24 bpw) via GSQ-RCO |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (modelo original y cuantizacion); Strata: MIT |
| Formato de pesos | GGUF |
| Peso de la cuantizacion | 13,44 GB |
| Runtime | Strata 0.2.42, Control / Glimmer 0.1.94, CUDA 13 |
| Entorno soportado | Windows (kit v1.0, solo texto, DFlash-2 Auto) |

## Arquitectura y entrenamiento
La informacion disponible indica que el modelo base es un transformer denso de 30B, sin mezcla de expertos, con una ventana de contexto inicial de 32.768 tokens. No se detallan el numero de capas, la dimension oculta, las cabezas de atencion ni si emplea atencion lineal o alguna variante de atencion eficiente.

Tampoco se publican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF, DPO u otro ajuste por retroalimentacion. La cuantizacion IQ3_S procede de ISTA-DASLab dentro de su familia GSQ-RCO y fija la precision en 3,24 bits por peso; la evaluacion upstream citada se realizo en modo XHigh reasoning, lo que sugiere que el modelo soporta un modo de razonamiento configurable, aunque no se describe su funcionamiento interno.

## Capacidades
- Generacion de texto en modo solo texto (el kit se etiqueta como Text-only).
- Razonamiento de alto nivel: resultados upstream de 99,38 en AIME25 y 88,72 en GPQA-Diamond con razonamiento XHigh.
- Programacion: resultado upstream de 90,29 en LiveCodeBench v6.
- Conversaciones largas gracias a la ventana inicial de 32.768 tokens.
- Modo de razonamiento configurable (XHigh en las mediciones upstream); no disponible el detalle de los niveles.
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio.
- Capacidades multilingues: no disponibles.

## Casos de uso
- Asistente de programacion local en Windows: el modelo puede ejecutarse sobre una RTX con 16 GB de VRAM y responder consultas de codigo con 90,29 en LiveCodeBench v6, sin enviar codigo a servicios externos.
- Razonamiento matematico y cientifico offline: sus resultados en AIME25 y GPQA-Diamond lo hacen util para resolver problemas de competicion y preguntas cientificas en entornos sin conexion.
- Analisis de documentos largos: los 32.768 tokens de contexto permiten procesar informes, manuales o expedientes de varias decenas de paginas en una sola pasada.
- Generacion asistida de codigo en pipelines locales: el servidor expone una API compatible con el endpoint `/v1` en `http://127.0.0.1:8197`, explotable desde scripts o IDEs con cliente compatible con la API de OpenAI.
- Chat interno para equipos con restricciones de datos: al ejecutarse 100 % en local, es adecuado para organizaciones que no pueden enviar informacion a la nube.
- Prototipado de agentes de razonamiento: el modo XHigh permite evaluar cadenas de razonamiento largas en un portatil o estacion con GPU consumer antes de escalar a hardware mayor.
- Banco de pruebas de cuantizacion: sirve para comparar el efecto de IQ3_S (98,8 % del rendimiento BF16) frente a cuantizaciones de mayor precision en el mismo equipo.

## Benchmarks y rendimiento

| Benchmark | Resultado | Nota |
|---|---:|---|
| AIME25 | 99,38 | Evaluacion upstream ISTA-DASLab, XHigh reasoning |
| GPQA-Diamond | 88,72 | Evaluacion upstream ISTA-DASLab, XHigh reasoning |
| LiveCodeBench v6 | 90,29 | Evaluacion upstream ISTA-DASLab, XHigh reasoning |
| Media relativa frente a BF16 | 98,8 % | Sobre los benchmarks anteriores |

Los datos proceden de la evaluacion publicada por ISTA-DASLab sobre la cuantizacion GSQ-RCO GGUF y no constituyen una medicion de velocidad local.

## Requisitos de hardware
- VRAM recomendada: 16 GB en GPU NVIDIA; los pesos IQ3_S ocupan 13,44 GB, por lo que el margen restante cubre la cache KV de 32.768 tokens y el overhead del runtime.
- RAM del sistema: 32 GB recomendados; 25 GB de espacio libre en SSD para el kit y los pesos.
- GPU compatibles: el kit apunta a CUDA 13, de modo que se espera soporte en RTX 4080/4090 (16-24 GB) y tarjetas de datacenter como A100 o H100; no se especifica una lista cerrada de modelos.
- GPU consumer: si cabe en tarjetas de 16 GB o mas (por ejemplo RTX 4080, 4090 o equivalentes). En GPU de 12 GB o menos no cabria en VRAM y requeriria offload, no documentado.
- Despliegue: runtime Strata 0.2.42 con Control / Glimmer 0.1.94 sobre Windows; el servidor escucha en `http://127.0.0.1:8197/v1` con el ID de modelo `glimmer-gsq-rco-iq3_s`. No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI para este kit concreto.
- Latencia y throughput: no disponibles; la model card advierte explicitamente de que los benchmarks publicados no son una medicion de velocidad local.

## Comparativa con modelos similares
No se dispone de datos suficientes en la informacion proporcionada para comparar con alternativas concretas de la misma categoria: no se conocen parametros exactos, resultados de terceros ni disponibilidad de otros modelos de 30B en este momento. La comparacion queda, por tanto, como no disponible.

## Limitaciones y advertencias
- El repositorio de sebast242 es un kit de integracion independiente para Windows, no un producto oficial de Meta ni de ISTA-DASLab, y no contiene pesos: hay que descargarlos del repositorio de ISTA-DASLab.
- La cuantizacion IQ3_S (3,24 bpw) es agresiva; la propia evaluacion upstream reconoce una perdida media del 1,2 % frente a BF16, que puede ser mayor en tareas fuera de los benchmarks medidos.
- Riesgo de alucinacion no cuantificado; no se han publicado tasas de error ni evaluaciones de seguridad.
- Idiomas soportados y cobertura multilingue no disponibles.
- No se documenta soporte de tool calling, agentes, vision ni audio, lo que limita su uso en flujos que dependan de esas capacidades.
- Licencia: Apache 2.0 para el modelo original y la cuantizacion, MIT para Strata; deben consultarse las politicas de uso upstream antes de un despliegue comercial. La licencia del propio repositorio del kit no consta en la informacion disponible.
- Contexto limitado a 32.768 tokens; no se documenta extension de contexto.
- Requiere Windows y CUDA 13; no hay instrucciones para Linux ni macOS.
- El proyecto tiene 0 descargas y 1 like, por lo que no existe comunidad que haya validado la instalacion en produccion.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/sebast242/Muse-Glimmer-1.5-30B-GSQ-RCO-IQ3-S-STRATA
- Kit para Windows (GitHub): https://github.com/sebast242-creator/Muse-Glimmer-1.5-30B-GSQ-RCO-IQ3_S-Strata-for-Windows
- Descarga de ShaetherLm 1.7.0: https://github.com/sebast242-creator/ShaetherLm/releases/tag/1.7.0
- Space de ShaetherLm: https://huggingface.co/spaces/sebast242/ShaetherLm
- Modelo original de Meta: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Cuantizacion GSQ-RCO GGUF de ISTA-DASLab: https://huggingface.co/ISTA-DASLab/Muse-Glimmer-1.5-30B-GSQ-RCO-GGUF
- Runtime Strata: https://github.com/Niko1221/Strata
