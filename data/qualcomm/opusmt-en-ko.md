# qualcomm/OpusMT-En-Ko

## Resumen

OpusMT-En-Ko es un modelo de traduccion automatica neuronal (NMT) de ingles a coreano publicado por Qualcomm bajo el identificador `qualcomm/OpusMT-En-Ko`. Se trata de una exportacion optimizada para inferencia en dispositivo (edge) del modelo original Opus-MT de la organizacion Helsinki-NLP, basado en la arquitectura transformer Marian. Qualcomm lo redistribuye dividido en componentes de encoder y decoder con mecanismos de atencion modificados, pensado para ejecutarse en chipsets Snapdragon y plataformas Dragonwing mediante el SDK Qualcomm Voice AI.

El modelo resuelve un caso concreto: traduccion EN-KO de baja latencia y sin conexion en dispositivos moviles, automocion y plataformas IoT de Qualcomm. A diferencia de un LLM generativo, es un traductor secuencial con ventana de entrada de hasta 256 tokens. Su relevancia radica en que permite integrar traduccion neuronal directamente en el dispositivo, sin depender de la nube, con pesos precompilados para chipsets especificos y precisiones float y w8a16.

La ficha se basa en la informacion disponible en Hugging Face y en la model card del autor; los datos no publicados se indican como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Marian (encoder-decoder), optimizado para edge con atencion modificada |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 256 tokens de entrada (secuencia maxima soportada) |
| Tipos de cuantizacion | float y w8a16 (pesos 8 bits, activaciones 16 bits) en los assets pre-exportados |
| Idiomas soportados | ingles y coreano (direccion EN a KO) |
| Licencia | Apache 2.0 |
| Formato de pesos | Assets pre-exportados para Qualcomm Voice AI SDK (runtime VOICE_AI, QAIRT 2.51); libreria PyTorch en el repositorio |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Marian, un transformer encoder-decoder clasico para traduccion automatica neuronal, derivado de la implementacion Opus-MT de Helsinki-NLP. Qualcomm ha modificado la exportacion dividiendo el modelo en encoder y decoder con mecanismos de atencion adaptados para ejecucion en los aceleradores NPU/GPU/DSP de sus chipsets. La model card no detalla el numero de capas, dimensiones de embedding ni cabezas de atencion.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. La model card solo indica que el modelo "exhibe un rendimiento robusto para tareas de traduccion del mundo real" y que puede generar traducciones al coreano con alta precision, sin cifras concretas. La innovacion tecnica destacable es la optimizacion para inferencia en dispositivo: pesos precompilados por chipset, soporte de cuantizacion w8a16 y compatibilidad con el SDK Qualcomm Voice AI.

## Capacidades

- Traduccion automatica de texto de ingles a coreano, con secuencias de hasta 256 tokens.
- Generacion de texto secuencial (pipeline `text-generation` en Hugging Face), orientada a la tarea de traduccion.
- Inferencia en dispositivo (on-device) en chipsets Qualcomm Snapdragon y Dragonwing, sin conexion a la nube.
- Soporte de cuantizacion w8a16 para reducir huella de memoria en dispositivos.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo thinking.
- Capacidades multilingues limitadas a la direccion EN-KO; no hay informacion sobre otras direcciones.

## Casos de uso

- Traduccion en tiempo real en moviles: integrar el modelo en una aplicacion Android mediante el SDK Voice AI para traducir texto en ingles a coreano en el dispositivo, sin latencia de red ni envio de datos a la nube.
- Subtitulado y traduccion de interfaces en automocion: los chipsets SA8295P y SA8775P de Qualcomm son plataformas de cabina de vehiculo; el modelo puede traducir mensajes del sistema o contenidos de infoentretenimiento EN-KO localmente.
- Traduccion en dispositivos IoT y kioscos: en plataformas Dragonwing QCS8550 o IQ-8275 se puede desplegar traduccion de carteles, menus o instrucciones en entornos con conectividad limitada.
- Atencion al cliente en coreano dentro de dispositivos: traducir consultas o respuestas en ingles a coreano en asistentes de voz o chat embebidos, aprovechando la ventana de 256 tokens para frases y parrafos cortos.
- Traduccion de documentacion tecnica breve: procesar cadenas de texto, manuales cortos o mensajes de error de hasta 256 tokens en pipelines de localizacion ejecutados en el propio dispositivo.
- Privacidad y cumplimiento normativo: al ejecutarse en local, permite traducir contenido sensible (mensajes personales, datos medicos) EN-KO sin salida de datos del dispositivo, lo que encaja con requisitos de proteccion de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona "performance summary" y remite a la pagina de Qualcomm AI Hub Models para detalles de rendimiento por dispositivo, pero no incluye cifras concretas (BLEU, MMLU, latencia o throughput) en el contenido proporcionado.

## Requisitos de hardware

- VRAM estimada: no disponible. El modelo esta disenado para ejecutarse en NPU/GPU/DSP de chipsets moviles, no en GPU de escritorio; el tamano exacto de pesos no se publica.
- GPU recomendadas: no aplica en el sentido habitual. Los destinos son chipsets Qualcomm: Snapdragon 8 Elite Gen 5, Snapdragon 8 Elite, Snapdragon X2 Elite, Snapdragon X Elite, Snapdragon X Plus 8-Core, Snapdragon 8 Gen 1, Dragonwing IQ-8275, QCS8550, SA8775P, IQ-9075, SA7255P, SA8295P, Snapdragon 8 Elite Extreme Gen 6 y Snapdragon 8 Elite Gen 6.
- Cabe en consumer GPU: no es el objetivo del modelo; no hay informacion sobre ejecucion en RTX 4090 u otras GPU de consumo.
- Opciones de despliegue: Qualcomm Voice AI SDK (runtime VOICE_AI, QAIRT 2.51) y la libreria Qualcomm AI Hub Models para exportar con configuraciones personalizadas. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qualcomm/OpusMT-En-Ko | no disponible | 256 tokens | EN a KO | Apache 2.0 | Hugging Face, assets para Voice AI SDK |
| Helsinki-NLP/Opus-MT (EN-KO original) | no disponible | no disponible | EN a KO | Apache 2.0 (segun proyecto Opus-MT) | Hugging Face, GitHub |
| Marian NMT generico | no disponible | no disponible | multiples pares | Apache 2.0 | Hugging Face |

La comparativa se limita al modelo original de Helsinki-NLP y a variantes Marian, ya que no se dispone de datos de parametros ni rendimiento para una comparacion numerica rigurosa. La diferencia principal de la version de Qualcomm es la optimizacion para inferencia en dispositivo y la disponibilidad de assets precompilados por chipset.

## Limitaciones y advertencias

- Solo traduce en la direccion ingles a coreano; no soporta la direccion inversa ni otros pares de idiomas.
- Ventana de entrada limitada a 256 tokens, lo que restringe la traduccion a frases y parrafos cortos; textos largos requieren segmentacion previa.
- No se han publicado metricas de calidad (BLEU, COMET) en la informacion disponible, por lo que el rendimiento real no puede verificarse con datos.
- Riesgo de alucinacion y errores de traduccion inherente a los modelos NMT, especialmente en terminologia tecnica, nombres propios y contextos ambiguos.
- Los assets pre-exportados estan ligados a chipsets y versiones de QAIRT concretas (QAIRT 2.51); el despliegue en hardware no listado requiere reexportacion con Qualcomm AI Hub Models.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del SDK Voice AI y de Qualcomm AI Hub Workbench para el despliegue en produccion.
- El repositorio figura con 0 descargas y 0 likes en el momento de la consulta, lo que indica una adopcion muy limitada y poca validacion comunitaria.
- No hay informacion sobre sesgos linguisticos ni sobre el dataset de entrenamiento del modelo original.

## Enlaces

- Hugging Face: https://huggingface.co/qualcomm/OpusMT-En-Ko
- Repositorio Opus-MT (Helsinki-NLP): https://github.com/Helsinki-NLP/Opus-MT
- Libreria Qualcomm AI Hub Models: https://github.com/qualcomm/ai-hub-models/blob/v0.70.0/src/qai_hub_models/models/opus_mt_en_ko
- Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com
- Qualcomm Package Manager (SDK Voice AI Translation): https://qpm.qualcomm.com/#/main/tools/details/VoiceAI_Translation
- Web de Qualcomm: https://www.qualcomm.com/
- Qualcomm Software Center: https://softwarecenter.qualcomm.com/
