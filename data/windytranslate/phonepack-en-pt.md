# WindyTranslate/phonepack-en-pt

## Resumen

WindyTranslate/phonepack-en-pt es un paquete de traduccion automatica ingles-portugues disenado para inferencia en dispositivo (on-device), publicado por Windstorm Labs bajo el paraguas del proyecto Windy Translate. Se trata de una conversion a ONNX con cuantizacion int8 de los pesos del modelo WindyTranslate/translate-tc-big-en-pt (commit `a62035c`), que a su vez deriva del modelo OPUS-MT Helsinki-NLP/opus-mt-tc-big-en-pt de la Universidad de Helsinki.

El paquete resuelve el problema de ejecutar traduccion neuronal de calidad en entornos sin conexion, como la funcion de modo offline de Windy Traveler. Incluye todo lo necesario para un runtime: `pack.json` con la lista de ficheros y sus hashes sha256, regla de tokenizacion y ajustes de decodificacion, ademas de `test_vectors.json` con 20 frases del devtest y sus identificadores de token y salidas esperadas para validar implementaciones.

Su relevancia actual radica en el formato compacto (245,2 MB de descarga, repositorio de 0,2 GB) y en las metricas publicadas sobre FLORES-200 devtest: chrF++ de 69,9 y spBLEU de 54,95 con haz de busqueda 4, practicamente identicas al modelo original cuantizado con CTranslate2 int8 (chrF++ 69,95). La licencia CC-BY-4.0 permite uso comercial con atribucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de traduccion automatica neuronal (derivado de OPUS-MT); no se detalla la configuracion interna |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (ONNX) |
| Idiomas soportados | ingles (en) y portugues (pt) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX int8, con embeddings compartidos almacenados una sola vez en `embed.bin`; fichero `pack.json` con hashes sha256, tokenizador y ajustes de decodificacion |

## Arquitectura y entrenamiento

El modelo subyacente es un sistema de traduccion automatica neuronal basado en la familia OPUS-MT de Helsinki-NLP (modelo `opus-mt-tc-big-en-pt`), adaptado posteriormente por Windstorm Labs como `translate-tc-big-en-pt`. Esta ficha corresponde a una version de ese modelo convertida a ONNX y cuantizada a int8 por Windstorm Labs, con los embeddings compartidos almacenados una unica vez en `embed.bin` para reducir el tamano del paquete.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del corpus, el uso de RLHF o DPO ni innovaciones tecnicas del entrenamiento. La model card solo documenta los cambios realizados en la conversion: transformacion a ONNX, cuantizacion int8 y comparticion de embeddings.

## Capacidades

- Traduccion automatica de ingles a portugues (direccion documentada en el titulo del paquete "English → Portuguese").
- Inferencia en dispositivo (on-device) sin conexion de red, pensada para el modo offline de Windy Traveler.
- Decodificacion con haz de busqueda (beam 4 en las mediciones publicadas) configurable mediante `pack.json`.
- Verificacion de portabilidad: `test_vectors.json` contiene 20 frases del devtest con identificadores de token y salidas esperadas, para comprobar la correccion de una implementacion.
- Integracion en runtimes de ONNX mediante los artefactos del paquete (pesos, tokenizador y ajustes de decodificacion en un unico fichero de manifiesto).
- El paquete no documenta soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multimodales.

## Casos de uso

- Traduccion offline en aplicaciones moviles de viaje: el paquete de 245,2 MB puede empaquetarse en una app Android o iOS y traducir textos en ingles a portugues sin conectividad, que es el escenario declarado de Windy Traveler.
- Traduccion de contenido de interfaz o microtextos en dispositivos con recursos limitados: el formato ONNX int8 reduce la huella de memoria y permite ejecucion en CPU sin acelerador.
- Traduccion de correspondencia o documentacion personal en un portatil sin GPU: la inferencia via ONNX Runtime en CPU es viable dado el tamano del modelo.
- Integracion en un navegador mediante ONNX Runtime Web: el formato ONNX y el paquete unico con manifiesto facilitan el despliegue como recurso estatico junto a una aplicacion web.
- Validacion de portado a nuevos runtimes: los `test_vectors.json` permiten a un desarrollador comprobar bit a bit que su implementacion reproduce las salidas de referencia antes de integrar el modelo.
- Traduccion en entornos con restricciones de privacidad, como clinicas o despachos, donde no se permite enviar texto a servicios en la nube; el modelo se ejecuta localmente con licencia CC-BY-4.0.

## Benchmarks y rendimiento

| Benchmark | Metrica | WindyTranslate/phonepack-en-pt | CTranslate2 int8 de translate-tc-big-en-pt |
|---|---|---|---|
| FLORES-200 devtest (1.012 frases, beam 4) | chrF++ | 69,9 | 69,95 |
| FLORES-200 devtest (1.012 frases, beam 4) | spBLEU | 54,95 | no disponible |

No se han publicado resultados de otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no se publica. El paquete de descarga ocupa 245,2 MB en pesos ONNX int8; la memoria de trabajo en inferencia sera superior al tamano de los pesos, pero sin cifra oficial.
- GPU recomendadas: no hay recomendaciones especificas en la informacion disponible; el caso de uso declarado es on-device, lo que apunta a CPU y aceleradores de movil.
- Cabe en GPU de consumo: si, por tamano del paquete (0,2 GB de repositorio) cabe en cualquier GPU actual con varios GB de memoria, aunque no hay benchmarks de inferencia en GPU publicados.
- Opciones de despliegue: ONNX Runtime (la plataforma natural dado el formato), y en general cualquier runtime compatible con ONNX e int8; el paquete incluye el manifiesto y los ajustes de decodificacion necesarios.
- Latencia y throughput: no disponibles. Las mediciones publicadas son solo de calidad de traduccion sobre FLORES-200 con beam 4.

## Comparativa con modelos similares

| Modelo | Idiomas | Formato | Cuantizacion | Contexto | Licencia | chrF++ (FLORES-200 devtest) | Disponibilidad |
|---|---|---|---|---|---|---|---|
| WindyTranslate/phonepack-en-pt | en, pt | ONNX | int8 | no disponible | CC-BY-4.0 | 69,9 | Hugging Face, paquete unico de 245,2 MB |
| WindyTranslate/translate-tc-big-en-pt | en, pt | no disponible en esta ficha | CTranslate2 int8 segun la comparativa de la model card | no disponible | no disponible en esta ficha | 69,95 (CTranslate2 int8) | Hugging Face |
| Helsinki-NLP/opus-mt-tc-big-en-pt | en, pt | no disponible en esta ficha | no disponible | no disponible | CC-BY-4.0 | no disponible | Hugging Face (modelo upstream) |

## Limitaciones y advertencias

- Riesgo de alucinacion y errores: la propia model card advierte que la traduccion automatica requiere revision humana para cualquier contenido importante.
- Cobertura linguistica limitada a ingles y portugues; no hay soporte documentado de otros idiomas.
- La direccion documentada en el titulo es ingles a portugues; no se especifica en la informacion disponible si el modelo tambien traduce en sentido inverso.
- Longitud de contexto no documentada: textos largos pueden requerir fragmentacion manual.
- Cuantizacion int8: la evaluacion publicada solo cubre FLORES-200 devtest; no hay datos sobre degradacion en dominios especializados (tecnico, legal, medico).
- Licencia CC-BY-4.0: permite uso comercial, pero exige atribucion a WindyTranslate/translate-tc-big-en-pt, Windstorm Labs y al modelo original Helsinki-NLP/opus-mt-tc-big-en-pt (Language Technology Research Group, Universidad de Helsinki), y declarar las modificaciones realizadas.
- El paquete depende de un manifiesto y una regla de tokenizacion propios (`pack.json`); un runtime que no los interprete correctamente producira salidas incorrectas, de ahi la utilidad de `test_vectors.json`.
- Sin datos de latencia, throughput ni consumo energetico, por lo que la idoneidad para objetivos de tiempo real debe medirse en destino.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/WindyTranslate/phonepack-en-pt
- Modelo base: https://huggingface.co/WindyTranslate/translate-tc-big-en-pt
- Modelo upstream OPUS-MT: https://huggingface.co/Helsinki-NLP/opus-mt-tc-big-en-pt
- Pagina del proyecto: https://windytranslate.com/models/translate-tc-big-en-pt
- Windstorm Labs: https://windstormlabs.com
- Licencia CC-BY-4.0: https://creativecommons.org/licenses/by/4.0/
