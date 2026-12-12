# ordicio/translator

## Resumen

Ordicio Translator es una familia de modelos de traducción automática neuronal disenada para ejecutarse en el dispositivo (on-device) en las aplicaciones de la plataforma Ordicio. El modelo traduce valores de atributos y fichas de datos de articulos de coleccionista entre 17 idiomas, con el ingles como pivote: existen 32 direcciones directas ingles-idioma y idioma-ingles, y el resto de combinaciones pasa por ingles. Lo desarrolla Ordicio y se publica bajo licencia MPL-2.0.

Tecnicamente no es un unico modelo, sino un paquete de modelos Marian derivados de los estudiantes de Firefox Translations (proyecto de Mozilla), con arquitectura transformer encoder mas decodificador SSRU y cuantizacion int8 mediante `intgemm8` del motor bergamot-translator. Cada direccion ocupa unos 23 MB comprimidos (13 MB para sueco, danes, noruego bokmal y turco; 34 MB para japones, coreano y chino), lo que permite su despliegue en navegador via WebAssembly con una latencia de aproximadamente 18 ms por valor en un solo nucleo.

La relevancia actual radica en su enfoque de traduccion local sin conexion, con un detector de idioma propio de 2,4 MB (0,72 MB de descarga) que clasifica 18 etiquetas (17 idiomas mas `zxx` para contenido no traducible) y que supera a Lingua y fastText en valores cortos. El ajuste fino se realizo sobre textos de coleccionismo traducidos por un profesor Gemma 4 31B, con una epoca de cuantizacion consciente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder + decodificador SSRU (Marian), cuantizado int8 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el detector trunca a `maxChars` = 1000 caracteres) |
| Tipos de cuantizacion | int8 (`intgemm8` con alphas, `int8shiftAlphaAll`) |
| Idiomas soportados | en, de, fr, es, it, nl, pt (Brasil), pl, sv, da, nb, fi, tr, ja, ko, zh-Hans, zh-Hant (17 idiomas, 32 direcciones) |
| Licencia | MPL-2.0 |
| Formato de pesos | `.bin` int8 comprimido con gzip para inferencia; `.npz` con pesos float Marian en `source/<version>/` para reentrenamiento |

## Arquitectura y entrenamiento

Cada direccion de traduccion es un modelo Marian independiente con encoder transformer y decodificador SSRU, heredado de los modelos estudiante de Firefox Translations. La inferencia se ejecuta con el motor bergamot-translator en configuracion `beam-size: 1` y `gemm-precision: int8shiftAlphaAll`, sin lista corta lexica (shortlist) porque esta degradaba la calidad en valores cortos. Los pesos float originales se distribuyen en formato `.npz` bajo `source/<version>/<src>-<tgt>.npz`, mientras que las aplicaciones consumen los `.bin` int8 comprimidos.

El ajuste fino se realizo sobre textos de coleccionismo traducidos por un profesor Gemma 4 31B, mas una epoca de cuantizacion consciente (excepto en la direccion en→tr). La direccion tr→en es el modelo int8 original de Mozilla de la ejecucion de entrenamiento `spring-2024_SDD81N6sRu61LOL4xZJc-Q`, sin ajuste fino adicional. El detector de idioma es un modelo lineal sobre n-gramas de caracteres hasheados con FNV-1a de 32 bits, 131.072 buckets, n-gramas de 1 a 4, 18 etiquetas, normalizacion L2 y softmax calibrado mediante temperatura. El preprocesado del detector incluye mapeos especificos (İ a i, sigma final a sigma, digitos a 0, colapso de espacios) para garantizar consistencia entre JavaScript, Python y Dart VM.

## Capacidades

- Traduccion de texto entre 17 idiomas con ingles como pivote (32 direcciones directas).
- Deteccion automatica de idioma con 18 etiquetas, incluida `zxx` para contenido no traducible (nombres, codigos, numeros de modelo).
- Traduccion de valores cortos y atributos (no solo frases completas), optimizada para fichas de datos de coleccionismo.
- Preservacion de valores que no deben traducirse (nombres, titulos, codigos), con una tasa de conservacion del doble que el modelo de Firefox.
- Ejecucion on-device en WebAssembly sin conexion ni dependencia de servidor.
- Soporte de chino simplificado y tradicional como idiomas distintos.
- No dispone de tool calling, capacidades de agente, vision ni audio.

## Casos de uso

- Traduccion de fichas de catalogo de coleccionismo: el modelo traduce atributos, notas de miembros y valores de lista en la propia aplicacion, sin enviar datos a un servidor, gracias al paquete de modelos por direccion y al detector que decide que modelo cargar.
- Aplicaciones moviles y web sin conectividad: al ejecutarse en WebAssembly con ~18 ms por valor en un nucleo, permite traduccion instantanea en dispositivos de gama baja y en escenarios offline.
- Deteccion previa de idioma en pipelines multilingues: el detector de 0,72 MB clasifica valores cortos con 0,90 de exactitud, muy por encima de Lingua (0,83) y fastText (0,74), y puede usarse como paso previo independiente.
- Localizacion de contenido generado por usuarios en marketplaces: traduccion de titulos y descripciones cortas donde la preservacion de nombres propios y codigos es critica, con conservacion mejorada frente al modelo base de Firefox.
- Traduccion de documentacion tecnica breve y etiquetas de producto en 17 idiomas con un coste de almacenamiento reducido (13-34 MB por direccion).
- Integracion en extensiones de navegador o PWA: el formato int8 y el motor bergamot permiten empaquetar el traductor en el cliente sin backend.
- Filtrado y normalizacion de datos multilingues: el detector `zxx` permite descartar contenido no traducible antes de pasarlo a un motor de traduccion mayor.

## Benchmarks y rendimiento

Calidad medida con chrF++ en el motor bergamot WebAssembly sin shortlist, frente al modelo de Firefox de la misma direccion, sobre 150 valores en ingles de un catalogo de coleccionismo:

| en → | de | fr | es | pl | fi | tr | ja | ko | zh-Hans |
|---|---|---|---|---|---|---|---|---|---|
| Firefox | 69,1 | 67,5 | 67,8 | 60,0 | 60,7 | 54,4 | 32,5 | 42,5 | 25,1 |
| Ordicio | 70,7 | 70,9 | 69,2 | 64,4 | 65,1 | 58,6 | 40,6 | 51,0 | 36,3 |

| → en (referencias como fuente) | de | fr | es | pl | fi | ja | ko | zh-Hans |
|---|---|---|---|---|---|---|---|---|
| Firefox | 75,0 | 74,4 | 73,6 | 69,3 | 66,0 | 58,2 | 57,9 | 55,0 |
| Ordicio | 76,8 | 74,7 | 75,4 | 69,4 | 67,4 | 61,1 | 61,9 | 59,0 |

Exactitud del detector de idioma:

| Conjunto | Ordicio | Lingua | fastText lid.176 |
|---|---|---|---|
| Valores cortos (7.311, held out) | 0,90 | 0,83 | 0,74 |
| Frases WMT/NTREX (2.735, held out) | 1,00 | 0,99 | 0,98 |

No se han publicado resultados de MMLU, HumanEval ni GSM8K, ya que no es un modelo generativo de proposito general. Las direcciones it, nl, pt, sv, da, nb y zh-Hant no tienen conjunto de referencia publicado.

## Requisitos de hardware

- VRAM: no aplica en el sentido tradicional; el modelo se ejecuta en CPU. El paquete completo ronda los 5 GB en reposo, pero solo se descarga la direccion necesaria (13-34 MB comprimidos).
- Memoria: cada modelo int8 ocupa decenas de MB en RAM tras descomprimir; el detector 2,4 MB.
- GPU: no requiere GPU; funciona en CPU de un solo nucleo con el motor bergamot WebAssembly.
- Dispositivos consumer: cabe en cualquier navegador moderno, movil de gama baja y sistemas embebidos.
- Despliegue: motor bergamot-translator (WebAssembly), con soporte de `intgemm8`. No esta pensado para vLLM, llama.cpp, Ollama ni TGI, que no soportan este formato.
- Latencia: aproximadamente 18 ms por valor en un nucleo; los modelos turcos pequenos tardan un 40 % menos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Enfoque |
|---|---|---|---|---|---|
| Ordicio Translator | no disponible | no disponible | 17 (32 direcciones) | MPL-2.0 | On-device, int8, WebAssembly |
| Firefox Translations (Mozilla) | no disponible | no disponible | multiple | MPL-2.0 | On-device, base de Ordicio |
| Marian NMT (Helsinki-NLP) | variable por par | no disponible | cientos de pares | varía (MIT/Apache en muchos) | Servidor, float/int8 |
| NLLB-200 (Meta) | 600M-54B | 512 tokens | 200 | CC-BY-NC-4.0 | Servidor, multilingue masivo |

La ventaja de Ordicio frente a Firefox Translations es la mejora de chrF++ en todas las direcciones evaluadas y la preservacion de valores no traducibles. Frente a NLLB-200, ofrece mucho menor tamano y ejecucion local, pero con cobertura de solo 17 idiomas y sin capacidades generativas. La licencia MPL-2.0 permite uso comercial con obligacion de compartir modificaciones del codigo.

## Limitaciones y advertencias

- Solo cubre 17 idiomas; el resto de combinaciones pasa por ingles, lo que puede acumular errores en pares no ingleses.
- No es un modelo generativo: no admite instrucciones, tool calling ni razonamiento; solo traduce.
- El detector de idioma puede confundir valores cortos ambiguos (danes/noruego, espanol/portugues, caracteres chinos en japones), aunque el turco se reconoce en el 94 % de los casos.
- Las direcciones it, nl, pt, sv, da, nb y zh-Hant carecen de conjunto de referencia publicado, por lo que su calidad no esta validada externamente.
- El ajuste fino se realizo sobre textos de coleccionismo; el rendimiento en dominios muy distintos (legal, medico, tecnico especializado) no esta documentado.
- La licencia MPL-2.0 exige publicar las modificaciones de los archivos cubiertos si se distribuyen; conviene revisar implicaciones en productos derivados.
- El formato de pesos `.bin` int8 solo es compatible con bergamot-translator; no se puede cargar directamente en frameworks genericos sin conversion desde los `.npz`.
- El modelo tr→en no esta ajustado fino y corresponde al original de Mozilla, por lo que su calidad es la de Firefox en esa direccion.

## Enlaces

- Hugging Face: https://huggingface.co/ordicio/translator
- Firefox Translations (Mozilla): https://github.com/mozilla/translations
- Motor bergamot-translator: no disponible en la informacion proporcionada
- Paper o blog de Ordicio: no disponible en la informacion proporcionada
- Demo: no disponible en la informacion proporcionada
