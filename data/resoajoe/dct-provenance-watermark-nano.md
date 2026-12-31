# resoajoe/dct-provenance-watermark-nano

## Resumen
dct-provenance-watermark-nano es un modelo de marca de agua de procedencia orientado a vision desarrollado por el usuario resoajoe. Su funcion es incrustar de forma imperceptible una etiqueta criptografica de procedencia de 32 bits (por ejemplo, una cadena Merkle de `resoa-sframe` o un hash de epoca de clave PQ) en fotogramas de video de 128x128 pixeles, de modo que la marca sobreviva a recodificaciones reales del codec.

El modelo esta pensado para escenarios de trazabilidad y cadena de custodia en pipelines de video (WebRTC, streaming, 4kchat), donde la recompresion con JPEG o con `ffmpeg libx264` suele destruir marcas de agua convencionales. Segun la model card, consigue una PSNR media de 32,26 dB y una extraccion de 0,69 ms por fotograma en CPU con un extractor ONNX de 386,91 KB.

Es relevante ahora por el auge de la verificacion de autenticidad y procedencia de contenido multimedia (C2PA y alternativas de marca de agua robusta). El modelo se distribuye bajo licencia MIT, con pesos en formato ONNX, y no se han publicado datos sobre arquitectura interna, numero de parametros ni idiomas.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo ONNX de vision; el extractor ocupa 386,91 KB) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (opera sobre fotogramas de 128x128) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento
No se ha publicado informacion sobre la arquitectura interna del modelo (capas, attention, backbone de vision) ni sobre el proceso de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO). La model card unicamente indica que se trata de un modelo de vision empaquetado en ONNX, que trabaja sobre fotogramas de 128x128 pixeles y que incrusta una etiqueta criptografica de 32 bits en el dominio DCT, resistente a recodificacion real con JPEG y con `ffmpeg libx264`.

El autor reporta una paridad numerica entre implementaciones de 4,58e-05 y un benchmark de supervivencia a re-encodeo sobre 160 rostros estrictamente no vistos. Los resultados muestran una precision de bits de 96,89 % sin re-encodeo, 95,98 % tras JPEG Q=85, 95,06 % tras JPEG Q=75, 95,78 % tras `libx264` CRF 24 (escenario WebRTC) y 92,71 % tras `libx264` CRF 28. La recuperacion con ECC de hasta 2 bits alcanza el 87,5 % en limpio, 85,6 % con JPEG Q=85, 78,8 % con JPEG Q=75, 83,8 % con CRF 24 y 60,0 % con CRF 28. La coincidencia exacta de las 32 bits fue del 51,2 % en limpio, 39,4 % con JPEG Q=85, 26,9 % con JPEG Q=75, 34,4 % con CRF 24 y 11,2 % con CRF 28.

## Capacidades
- Incrustacion imperceptible de una etiqueta criptografica de 32 bits en fotogramas de video de 128x128 pixeles.
- Extraccion de la etiqueta a 0,69 ms por fotograma en CPU mediante un extractor ONNX de 386,91 KB.
- Robustez frente a recodificacion real: JPEG (Q=85 y Q=75) y `ffmpeg libx264` (CRF 24 y CRF 28).
- Compatibilidad con cadenas de custodia tipo Merkle (`resoa-sframe`) y hashes de epoca de clave PQ.
- Integracion en pipelines de video y comunicacion en tiempo real orientados a WebRTC y 4kchat.
- No se reportan capacidades de generacion de texto, razonamiento, codigo, matematicas, audio ni tool calling.

## Casos de uso
- Trazabilidad de video en streaming WebRTC: incrustar una marca de 32 bits por fotograma permite verificar el origen de la senal tras las recodificaciones tipicas del pipeline, con una precision de bits del 95,78 % a CRF 24 y una recuperacion con ECC del 83,8 %.
- Cadena de custodia de material audiovisual: asociar cada fotograma a un hash de epoca de clave PQ o a una cadena Merkle permite auditar la procedencia y detectar manipulaciones posteriores en entornos de peritaje.
- Deteccion de contenido sintetico o reutilizado en plataformas 4kchat: la marca sobrevive a JPEG Q=75 (95,06 % de precision de bits) y a recompresiones de mensajeria, lo que permite rastrear la fuente de clips reenviados.
- Verificacion en tiempo real en el borde (edge): al ejecutarse en CPU a 0,69 ms por fotograma con un extractor de 386,91 KB, puede desplegarse en dispositivos sin GPU para extraer la marca durante la decodificacion.
- Monitorizacion de licencias de contenido en distribucion: incrustar un identificador de licencia en cada fotograma y comprobarlo en los puntos de ingesta permite detectar redistribuciones no autorizadas a traves de recompresiones CDN.
- Sellado de grabaciones de videovigilancia o telemedicina: la marca de 32 bits con PSNR de 32,26 dB mantiene la inteligibilidad visual mientras aporta evidencia criptografica verificable tras exportaciones a JPEG o a `libx264`.

## Benchmarks y rendimiento
| Ataque de recodificacion posterior | Precision de bits (%) | Coincidencia exacta de 32 bits (%) | Recuperacion con ECC <=2 bits (%) |
|---|---:|---:|---:|
| Sin re-encodeo (limpio) | 96,89 | 51,2 | 87,5 |
| JPEG Q=85 (PIL) | 95,98 | 39,4 | 85,6 |
| JPEG Q=75 (PIL) | 95,06 | 26,9 | 78,8 |
| `ffmpeg libx264` CRF 24 (WebRTC) | 95,78 | 34,4 | 83,8 |
| `ffmpeg libx264` CRF 28 (comprimido) | 92,71 | 11,2 | 60,0 |

Los resultados corresponden a 160 rostros estrictamente no vistos. La imperceptibilidad media medida como PSNR frente al fotograma original sin marca es de 32,26 dB. No se han publicado comparativas con otros modelos de marca de agua en la informacion disponible.

## Requisitos de hardware
- Inferencia en CPU: el extractor ONNX ocupa 386,91 KB y procesa a 0,69 ms por fotograma, por lo que puede ejecutarse en cualquier CPU moderna sin GPU.
- VRAM estimada para inferencia: no disponible, no se publican requisitos de GPU; por el tamano del artefacto (386,91 KB) no deberia requerir VRAM apreciable.
- GPU recomendadas: no disponible; no se especifican modelos como A100, H100 o RTX 4090.
- Cabe en GPU consumer: no disponible (no se reporta dependencia de GPU; el despliegue indicado es en CPU).
- Opciones de despliegue: ONNX Runtime u otro runtime ONNX; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 0,69 ms por fotograma en CPU para la extraccion; no se reporta throughput agregado ni latencia de insercion por fotograma.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dct-provenance-watermark-nano | no disponible | fotogramas 128x128 | 96,89 % precision de bits en limpio; 95,78 % tras libx264 CRF 24 | MIT | ONNX en Hugging Face |
| Alternativas de marca de agua de video | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de modelos comparables identificados en la informacion proporcionada.

## Limitaciones y advertencias
- No se han publicado detalles sobre sesgos; al trabajar sobre 160 rostros podria existir un sesgo no documentado en la poblacion de evaluacion.
- La coincidencia exacta de las 32 bits cae al 11,2 % tras `libx264` CRF 28, por lo que en compresiones agresivas es imprescindible usar ECC (recuperacion del 60,0 % con <=2 bits).
- El modelo solo procesa fotogramas de 128x128 pixeles; no se indica soporte para resoluciones superiores ni para audio o subtitulos.
- No se especifican idiomas soportados ni capacidades multimodales adicionales.
- La licencia MIT permite uso comercial, pero el autor no documenta garantias de robustez frente a ataques adversariales mas alla de JPEG y `libx264`.
- El repositorio tiene 0 descargas y 0 likes, creado y actualizado el 2026-12-31; se trata de un lanzamiento sin validacion externa ni revision por pares.
- No hay pipeline declarado en Hugging Face, por lo que la integracion debe hacerse manualmente sobre el ONNX.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/resoajoe/dct-provenance-watermark-nano
- No se han encontrado otros enlaces (paper, blog, repositorio o demo) en la informacion proporcionada.
