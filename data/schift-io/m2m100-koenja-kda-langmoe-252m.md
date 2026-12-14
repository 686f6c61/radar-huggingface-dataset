# schift-io/m2m100-koenja-kda-langmoe-252m

## Resumen

M2M100-KOENJA-KDA-LangMoE-252M es un modelo de traduccion automatica neuronal (NMT) derivado de `facebook/m2m100_418M`, desarrollado por schift-io y orientado a inferencia en dispositivo (on-device), principalmente en moviles. Cubre seis direcciones de traduccion entre coreano (ko), ingles (en) y japones (ja), y su propuesta central es reducir drasticamente el coste computacional y de memoria sin perder calidad respecto al modelo original.

La arquitectura combina un encoder transformer de 12 capas con un decoder de 6 capas basado en KDA (sin cache de auto-atencion en el decoder) y capas FFN de tipo LangMoE determinista, con tres expertos correspondientes a los idiomas ko, en y ja. El vocabulario original de M2M100 se recorta de 128.004 a 25.216 tokens sin perdida de cobertura para estos tres idiomas, lo que elimina unos 105,3 millones de parametros.

El modelo totaliza 252,7 millones de parametros (177,2 millones activos) y ocupa 136,9 MiB en cuantizacion Q4_0. Se distribuye con licencia MIT y esta pensado para despliegue en entornos con recursos muy limitados, como aplicaciones moviles nativas, donde el modelo original resulta demasiado pesado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder con FFN LangMoE determinista y decoder Pure-KDA (12 capas encoder, 6 capas decoder) |
| Parametros totales | 252,7 M |
| Parametros activos | 177,2 M |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_0 (reportada y evaluada); otras no disponibles |
| Idiomas soportados | Coreano (ko), ingles (en), japones (ja) |
| Licencia | MIT |
| Formato de pesos | no disponible (repo de 1,1 GB; se reporta uso en Q4_0) |

## Arquitectura y entrenamiento

El modelo parte de `facebook/m2m100_418M` y aplica dos modificaciones estructurales. En primer lugar, un recorte de vocabulario sin perdida para los tres idiomas objetivo, que pasa de 128.004 a 25.216 tokens y elimina 105,3 millones de parametros. En segundo lugar, sustituye la arquitectura original por un encoder de 12 capas con FFN de tipo LangMoE y un decoder de 6 capas Pure-KDA, tambien con FFN LangMoE. Las capas MoE emplean tres expertos deterministas asociados a ko, en y ja sobre una dimension de 1.024, y el decoder no mantiene cache KV de auto-atencion, lo que reduce el coste de decodificacion.

El entrenamiento incluye una fase de destilacion sobre 750.000 pares limpios y modernos de ambito empresarial y cotidiano en ko/en/ja, complementados con datos de AI-Hub. La model card no detalla el numero total de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO; esos datos figuran como no disponibles. La innovacion destacable es la combinacion de recorte de vocabulario, MoE por idioma y decoder sin cache KV para minimizar huella de memoria en dispositivos moviles.

## Capacidades

- Traduccion neuronal en seis direcciones entre coreano, ingles y japones (ko→en, ko→ja, en→ko, en→ja, ja→ko, ja→en).
- Inferencia en dispositivo con huella de memoria reducida (189-219 MB de RAM pico en iPhone 15 con Q4_0).
- Decodificacion rapida gracias al decoder sin cache KV de auto-atencion (22,8-26,5 tok/s en iPhone 15).
- Traduccion de frases de ambito empresarial y cotidiano, segun la composicion del dataset de destilacion.
- No se reporta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.
- Capacidad multilingue limitada estrictamente a los tres idiomas indicados.

## Casos de uso

- Traduccion en aplicaciones moviles nativas: el modelo cabe en 136,9 MiB en Q4_0 y opera con menos de 220 MB de RAM pico, por lo que puede integrarse en apps iOS o Android para traducir texto sin conexion.
- Traduccion offline en entornos sin red: al ejecutarse en dispositivo, permite traducir conversaciones o documentos en zonas con conectividad limitada o por requisitos de privacidad.
- Traduccion de mensajeria y correo empresarial ko/en/ja: el entrenamiento sobre pares de ambito empresarial y cotidiano lo hace adecuado para asistencia de redaccion y lectura de mensajes entre equipos internacionales.
- Subtitulado o traduccion de textos cortos en tiempo real: la latencia de 420-567 ms por frase en iPhone 15 permite integrarlo en flujos interactivos de traduccion de una sola frase.
- Preprocesado multilingue en pipelines de datos: puede traducir grandes volumenes de texto ko/en/ja en servidores modestos o en el borde, reduciendo coste frente a APIs en la nube.
- Asistencia a la lectura en navegadores o lectores de documentos: integrado como modulo local, traduce parrafos seleccionados sin enviar contenido a servidores externos.
- Prototipado e investigacion en NMT de bajo coste: su licencia MIT y su tamano permiten experimentar con fine-tuning o evaluacion en hardware de gama baja.

## Benchmarks y rendimiento

Resultados en FLEURS (BF16, decodificacion greedy con temperatura 0,0), comparados con Hy-MT3-1.8B y M2M100-418M:

| Direccion | M2M100-KDA-LangMoE | Hy-MT3-1.8B | M2M100-418M |
|---|---|---|---|
| ko → en | 52,56 | 59,63 (88,1 %) | 51,94 (101,2 %) |
| ja → ko | 31,70 | 36,04 (88,0 %) | 33,35 (95,1 %) |
| en → ko | 34,14 | 42,15 (81,0 %) | 38,80 (88,0 %) |
| ko → ja | 24,99 | 31,12 (80,3 %) | 25,73 (97,1 %) |
| ja → en | 47,42 | 59,42 (79,8 %) | 52,02 (91,2 %) |
| en → ja | 23,13 | 34,00 (68,0 %) | 27,72 (83,4 %) |
| Media 6 direcciones | 35,66 | 43,73 (81,5 %) | 38,26 (93,2 %) |

Rendimiento en dispositivo (iPhone 15, Q4_0):

| Modelo (Q4_0) | Tamano en disco | Carga en frio | Latencia por frase | Velocidad | RAM pico |
|---|---|---|---|---|---|
| M2M100-KOENJA-KDA-LangMoE-252M | 136,9 MiB | 903 ms | 420-567 ms | 22,8-26,5 tok/s | 189-219 MB |
| facebook/m2m100_418M (vocab 25K) | 204,4 MiB | 1.566 ms | 827-1.119 ms | 10,8-12,7 tok/s | 259 MB (pico de carga 463 MB) |

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: aproximadamente 137 MiB en disco y 189-219 MB de RAM pico en Q4_0 en iPhone 15; en otros entornos, el consumo dependera del runtime y del backend.
- GPU recomendadas: no se especifican; el modelo esta orientado a CPU y aceleradores moviles. En servidor puede ejecutarse en cualquier GPU moderna, pero no se aportan datos de rendimiento.
- Cabe en GPU de consumo: si, por su tamano (252,7 M de parametros) es apto para GPUs de consumo, aunque no se publican cifras de rendimiento en ellas.
- Opciones de despliegue: no se detallan en la model card; no se confirma soporte explicito de vLLM, llama.cpp, Ollama o TGI. El modelo se ha evaluado en un runtime movil propio del autor.
- Latencia y throughput: 420-567 ms por frase y 22,8-26,5 tok/s en iPhone 15 con Q4_0; 903 ms de carga en frio.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Contexto | FLEURS media 6 dir. | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| M2M100-KOENJA-KDA-LangMoE-252M | 252,7 M totales / 177,2 M activos | ko, en, ja | no disponible | 35,66 | MIT | Hugging Face (schift-io) |
| facebook/m2m100_418M | 418 M | 100 idiomas | no disponible | 38,26 (sobre las mismas 6 direcciones) | MIT | Hugging Face (Meta) |
| Hy-MT3-1.8B | 1.800 M | no disponible (evaluado en ko/en/ja) | no disponible | 43,73 | no disponible | no disponible |

El modelo sacrifica entre el 7 % y el 32 % de calidad FLEURS frente a M2M100-418M segun la direccion, a cambio de un tamano aproximadamente un 40 % menor, el doble de velocidad y una huella de memoria notablemente inferior. Frente a Hy-MT3-1.8B, que es unas siete veces mayor, queda en torno al 81,5 % de su calidad media.

## Limitaciones y advertencias

- Cobertura linguistica restringida a coreano, ingles y japones; no traduce otros idiomas aunque el modelo base M2M100 los soporte.
- Calidad inferior al modelo original en varias direcciones: la media FLEURS cae de 38,26 a 35,66, con perdidas especialmente marcadas en en→ja (23,13 frente a 27,72) y ja→en (47,42 frente a 52,02).
- Riesgo de alucinacion y de traducciones inexactas en dominios no cubiertos por el dataset de destilacion (750.000 pares empresariales y cotidianos).
- No se documentan sesgos especificos ni evaluaciones de robustez; el recorte de vocabulario podria afectar a terminos poco frecuentes o fuera de dominio.
- La longitud de contexto no esta publicada, lo que dificulta planificar su uso con documentos largos.
- No se confirma soporte en frameworks de despliegue habituales (vLLM, llama.cpp, TGI); la integracion en produccion requeriria validacion adicional.
- La licencia MIT permite uso comercial, pero el autor no ofrece garantias ni datos de rendimiento fuera del dispositivo evaluado.
- El modelo tiene 0 descargas y 0 likes en Hugging Face en el momento de la consulta, por lo que carece de validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/schift-io/m2m100-koenja-kda-langmoe-252m
- Modelo base: https://huggingface.co/facebook/m2m100_418M
- No se han encontrado en la informacion disponible papers, blogs, repositorios ni demos adicionales.
