# WindyTranslate/phonepack-pt-en

## Resumen
WindyTranslate/phonepack-pt-en es un paquete de traduccion automatica portugues-ingles disenado para inferencia en dispositivo (*on-device*), distribuido como pesos ONNX cuantizados a int8. Lo publica WindyTranslate (Windstorm Labs) como derivado del modelo base WindyTranslate/translate-tc-bible-big-roa-en, que a su vez procede del modelo OPUS-MT Helsinki-NLP/opus-mt-tc-bible-big-roa-en de la Universidad de Helsinki. El paquete anade el contexto de uso "Windy Traveler offline mode", es decir, traduccion sin conexion.

El modelo resuelve traduccion textual del portugues al ingles en entornos con recursos limitados: el repositorio ocupa 0,2 GB (246,0 MB de descarga) porque los pesos se cuantizan a int8 y el embedding compartido se almacena una sola vez en `embed.bin`. Incluye `pack.json` con los ficheros, sus sumas SHA-256, la regla de tokenizacion y los ajustes de decodificacion, ademas de `test_vectors.json` con 20 frases de devtest con ids de token y salidas esperadas para validar portabilidades.

Es relevante para desarrolladores que necesiten traduccion offline determinista en aplicaciones moviles o embebidas sin depender de API en la nube, con una licencia permisiva Apache-2.0 y metricas publicadas sobre FLORES-200 devtest.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (OPUS-MT, familia Helsinki-NLP), convertido a ONNX y cuantizado a int8 |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | int8 (ONNX); el modelo original de referencia usa CTranslate2 int8 |
| Idiomas soportados | Portugues (pt) a ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX int8, con embedding compartido en `embed.bin` y metadatos en `pack.json` |

## Arquitectura y entrenamiento
Se trata de una traduccion derivada de OPUS-MT: un transformer encoder-decoder de traduccion automatica neuronal entrenado por el grupo de investigacion de Tecnologia Linguistica de la Universidad de Helsinki, publicado originalmente como Helsinki-NLP/opus-mt-tc-bible-big-roa-en. Pese a la palabra "bible" del nombre original, la model card aclara que no es un modelo especifico de escrituras, sino el modelo general Romance→English de Helsinki-NLP. WindyTranslate lo recoge en el commit `7023d24` y lo convierte a ONNX con cuantizacion int8, almacenando el embedding compartido una seule vez para reducir el tamano del paquete.

No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO; para OPUS-MT, el autor remite a la ficha del modelo base de OPUS-MT. La innovacion tecnica destacable del paquete es el empaquetado reproducible para runtimes en dispositivo: conversion ONNX, cuantizacion int8, manifiesto con hashes, ajustes de decodificacion (beam 4 en la evaluacion) y vectores de prueba para verificar una implementacion.

## Capacidades
- Traduccion de texto de portugues a ingles en modo offline.
- Ejecucion en dispositivo con ONNX Runtime y pesos int8 de baja huella (paquete de 246 MB).
- Decodificacion configurable (la evaluacion publicada usa beam 4).
- Reproducibilidad verificable mediante `pack.json` (sha256, tokenizador, ajustes) y `test_vectors.json` (20 frases con ids y salidas esperadas).
- No se mencionan soporte de tool calling, agentes, vision, audio ni modo de razonamiento extendido.
- Capacidad multilingue limitada al par pt→en indicado en las etiquetas.

## Casos de uso
- Traduccion offline en aplicaciones de viaje: la app "Windy Traveler" puede incorporar el paquete para traducir textos de interfaz o mensajes en portugues a ingles sin conexion, gracias a que todo el runtime y los pesos caben en 246 MB.
- Modo avion en dispositivos moviles: su huella reducida y la cuantizacion int8 permiten cargar el modelo en memoria en telefonos o tabletas sin GPU dedicada.
- Procesado por lotes de bajo coste en servidores pequenos: con ONNX Runtime en CPU se pueden traducir documentos cortos portugueses con latencia aceptable en entornos sin acelerador.
- Verificacion de portabilidades a nuevos lenguajes o runtimes: `test_vectors.json` permite comprobar que una integracion (por ejemplo, en Kotlin, Swift o Rust) produce exactamente los mismos ids y salidas que la implementacion de referencia.
- Preprocesamiento de datos para pipelines de NLP: traduccion rapida de corpus portugueses a ingles antes de alimentar modelos de analisis, clasificacion o indexado en busqueda.
- Aplicaciones con requisitos de privacidad: al ejecutarse en dispositivo, el texto del usuario no sale del terminal, lo que encaja en escenarios con datos sensibles que no pueden enviarse a servicios en la nube.

## Benchmarks y rendimiento
El autor publica una unica medicion sobre FLORES-200 devtest (1.012 frases, beam 4):

| Metrica | Resultado | Referencia |
|---|---|---|
| chrF++ | 70,81 | 70,91 (CTranslate2 int8 del mismo modelo) |
| spBLEU | 54,08 | No disponible |

No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware
- Huella en disco y descarga: 246,0 MB (repositorio de 0,2 GB); el embedding compartido se almacena una sola vez.
- VRAM/ RAM estimada: no disponible de forma explicita; por el tamano del paquete int8 es adecuado para dispositivos con poca memoria, aunque no se publica una cifra de consumo.
- GPU recomendadas: no se indican; el paquete esta pensado para inferencia en dispositivo con ONNX Runtime, sin requerir GPU.
- Compatibilidad con GPU de consumo: no se especifica, pero el diseno offline y la cuantizacion sugieren ejecucion en CPU.
- Opciones de despliegue: ONNX Runtime (formato de pesos ONNX int8); la model card no menciona vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la evaluacion usa beam 4 sobre FLORES-200 sin detallar tiempos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Resultado pt-en | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WindyTranslate/phonepack-pt-en | No disponible | No disponible | chrF++ 70,81; spBLEU 54,08 (FLORES-200 devtest, beam 4) | Apache-2.0 | Hugging Face (ONNX int8, on-device) |
| WindyTranslate/translate-tc-bible-big-roa-en | No disponible | No disponible | No disponible | Apache-2.0 | Hugging Face (modelo base) |
| Helsinki-NLP/opus-mt-tc-bible-big-roa-en | No disponible | No disponible | No disponible en la informacion proporcionada | Apache-2.0 | Hugging Face (modelo original OPUS-MT) |

No se dispone de datos de otros modelos comparables en la informacion suministrada.

## Limitaciones y advertencias
- Solo cubre la direccion portugues→ingles; no incluye ingles→portugues ni otros idiomas pese al nombre generico "roa-en" del modelo original.
- La model card advierte explicitamente de que la traduccion automatica necesita revision humana para cualquier contenido importante.
- Riesgo de alucinacion y errores de traduccion inherente a un modelo NMT de OPUS-MT; no se documentan sesgos especificos en la informacion disponible.
- La longitud de contexto no se publica, lo que dificulta planificar textos largos.
- No se documenta el uso comercial mas alla de la licencia Apache-2.0; hay que conservar la atribucion exigida en la model card (WindyTranslate, Windstorm Labs y Helsinki-NLP).
- No hay datos de parametros totales ni de consumo de memoria, por lo que las estimaciones de rendimiento en produccion deben medirse en el dispositivo objetivo.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que la validacion comunitaria es practicamente inexistente.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/WindyTranslate/phonepack-pt-en
- Modelo base: https://huggingface.co/WindyTranslate/translate-tc-bible-big-roa-en
- Modelo original OPUS-MT: https://huggingface.co/Helsinki-NLP/opus-mt-tc-bible-big-roa-en
- Pagina del modelo en WindyTranslate: https://windytranslate.com/models/translate-tc-bible-big-roa-en
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Windstorm Labs: https://windstormlabs.com
