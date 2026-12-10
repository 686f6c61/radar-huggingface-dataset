# truonglx558597/app-translate-bergamot-models

## Resumen

Este repositorio no contiene un modelo de lenguaje generativo, sino un espejo (mirror) de 116 pares de modelos de traduccion automatica neuronal del proyecto Firefox Translations de Mozilla, empaquetados para su uso con `bergamot-translator` (version mayor <= 2). Cada par de idiomas es un modelo independiente de tipo Marian NMT, con tamanos que oscilan entre 14,3 MB y 52,2 MB por direccion, sumando un total de 3,7 GB en el repositorio. El autor del espejo es el usuario de Hugging Face `truonglx558597`.

El interes practico reside en la naturaleza offline y ligera del conjunto: los modelos estan disenados para ejecutarse en el navegador o en dispositivos de bajos recursos mediante el motor Bergamot (una compilacion de Marian con optimizaciones para CPU y WebAssembly), sin necesidad de GPU ni de conexion a internet. Esto los hace idoneos para traduccion embebida en aplicaciones de escritorio, extensiones de navegador o entornos con requisitos estrictos de privacidad.

La mayoria de los pares traducen entre una lengua y el ingles en ambas direcciones; no se incluyen pares directos entre lenguas no inglesas. La licencia es MPL-2.0, lo que permite uso comercial y modificacion con obligaciones de compartir el codigo fuente de las modificaciones. La fecha de generacion del espejo es el 10 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Marian NMT (transformer encoder-decoder), optimizada para Bergamot |
| Parametros totales | no disponible (por par; estimado en decenas de millones segun tamano de fichero) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos ya comprimidos para el motor Bergamot) |
| Idiomas soportados | 116 pares de idiomas (ver tabla de la model card); la mayoria con el ingles como origen o destino |
| Licencia | MPL-2.0 |
| Formato de pesos | no especificado en la informacion disponible (ficheros binarios compatibles con `bergamot-translator`; no se indica safetensors ni GGUF) |

## Arquitectura y entrenamiento

Cada par de idiomas es un modelo Marian NMT independiente, es decir, una arquitectura transformer encoder-decoder entrenada especificamente para traduccion. El proyecto Firefox Translations de Mozilla entrena estos modelos con tecnicas de destilacion y quantizacion para reducir su huella y permitir inferencia en CPU, y los distribuye con el motor Bergamot, que es una variante de Marian adaptada a WebAssembly y a ejecucion local.

La informacion proporcionada no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO (no aplicables en NMT clasico). Tampoco se especifican innovaciones como decodificacion especulativa. El dato destacable es la version por par (desde `1.0` hasta `2.3`), que indica iteraciones de entrenamiento o actualizaciones del modelo, y los tamanos, que reflejan variantes mas ligeras (alrededor de 20 MB) y mas grandes (alrededor de 35-52 MB) segun el par.

## Capacidades

- Traduccion automatica neuronal entre 116 pares de idiomas, principalmente con el ingles como pivot.
- Ejecucion totalmente offline mediante `bergamot-translator`, sin dependencia de servicios en la nube.
- Inferencia en CPU y en WebAssembly, adecuada para navegadores y dispositivos de bajos recursos.
- Cobertura de lenguas europeas (aleman, frances, italiano, portugues, neerlandes, polaco, rumano, sueco, etc.), asiaticas (japones, coreano, chino simplificado y tradicional, tailandes, vietnamita) y otras (arabe, hindi, bengali, urdu, turco, etc.).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni generacion de texto libre: es exclusivamente traduccion.
- No dispone de modo thinking, vision ni audio.
- Incluye un `manifest.json` con sumas de verificacion SHA-256 para cada fichero, lo que facilita la integridad en despliegues.

## Casos de uso

- Traduccion embebida en navegador: integracion de los modelos con `bergamot-translator` compilado a WebAssembly para ofrecer traduccion de paginas web sin enviar contenido a servidores externos, preservando la privacidad del usuario.
- Aplicaciones de escritorio con requisitos de privacidad: procesamiento de documentos confidenciales (contratos, informes medicos) en local, sin salida de datos a la red, gracias a la licencia MPL-2.0 y a la ausencia de dependencias cloud.
- Extensiones y plugins de traduccion: uso de pares concretos como `en-es`, `es-en`, `en-fr` o `fr-en` para traduccion de fragmentos seleccionados en tiempo real dentro de un editor o lector.
- Traduccion en entornos con conectividad limitada: despliegue en dispositivos de campo, kioscos o sistemas industriales aislados donde no hay acceso a internet pero se requiere traduccion multilingue basica.
- Preprocesamiento de corpus multilingues: uso de los pares disponibles para normalizar o alinear textos en ingles antes de tareas posteriores de NLP, con la ventaja de que el procesamiento es reproducible y verificable mediante los checksums del manifest.
- Prototipado rapido de funciones de traduccion: al ser modelos pequenos (20-50 MB por par), se pueden incluir en contenedores ligeros o en pruebas de integracion continua sin necesidad de GPU, reduciendo el coste de infraestructura.
- Traduccion de subtitulos o textos cortos en aplicaciones moviles: la huella reducida de los pares mas ligeros (alrededor de 20 MB) permite empaquetarlos dentro de apps moviles para traduccion offline de cadenas de interfaz o mensajes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas BLEU, COMET ni comparaciones cuantitativas con otros sistemas de traduccion.

## Requisitos de hardware

- VRAM estimada: no aplica; los modelos estan disenados para inferencia en CPU.
- GPU recomendadas: no necesarias; el motor Bergamot esta optimizado para CPU y WebAssembly.
- Cabe en cualquier GPU consumer y en la mayoria de CPUs modernas; cada par ocupa entre 14,3 MB y 52,2 MB en disco.
- Opciones de despliegue: `bergamot-translator` (version mayor <= 2), tal como indica la model card; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son compatibles con este formato.
- Latencia y throughput: no disponibles en la informacion proporcionada; dependen del hardware y del par de idiomas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| App Translate Bergamot (este repo) | no disponible (20-52 MB por par) | no disponible | MPL-2.0 | NMT offline en CPU/WebAssembly, 116 pares |
| Marian NMT (Helsinki-NLP) | variable por par (decenas de millones) | no disponible | MIT / CC-BY-4.0 segun modelo | NMT clasico, amplia coleccion de pares |
| NLLB-200 (Meta) | 600M a 54B | 512 tokens | CC-BY-NC-4.0 | NMT multilingue de gran escala, requiere GPU |
| M2M-100 (Meta) | 418M a 12B | 1024 tokens | MIT | NMT multilingue directo entre 100 idiomas |

La comparativa se ofrece a modo orientativo: los modelos Bergamot priorizan ejecucion local y tamano minimo, mientras que NLLB-200 y M2M-100 ofrecen mayor cobertura y calidad potencial a costa de recursos muy superiores y, en el caso de NLLB-200, de una licencia no comercial.

## Limitaciones y advertencias

- Es un espejo de terceros, no el repositorio oficial de Mozilla; la integridad debe verificarse con los checksums SHA-256 del `manifest.json`.
- Solo traduce entre una lengua y el ingles en la mayoria de los pares; no hay pares directos entre lenguas no inglesas, lo que puede degradar la calidad en traducciones encadenadas.
- No es un modelo generativo: no admite instrucciones, tool calling, agentes ni razonamiento; usarlo fuera de tareas de traduccion no es viable.
- La model card no documenta sesgos, tasas de alucinacion ni limitaciones por idioma; se recomienda evaluar el par concreto antes de usarlo en produccion.
- La licencia MPL-2.0 permite uso comercial, pero obliga a compartir el codigo fuente de las modificaciones de los ficheros cubiertos y a conservar los avisos de licencia.
- La fecha de creacion indicada (2026-12-10) es futura respecto a la redaccion habitual de fichas; conviene confirmar la vigencia del espejo y la compatibilidad con la version de `bergamot-translator` instalada.
- El repositorio tiene 0 descargas y 0 likes, lo que indica que no ha sido validado por la comunidad; la calidad de los pesos no esta contrastada de forma independiente.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/truonglx558597/app-translate-bergamot-models
- Proyecto Firefox Translations de Mozilla: https://github.com/mozilla/translations
- Manifest con checksums: https://huggingface.co/truonglx558597/app-translate-bergamot-models/blob/main/manifest.json
- Licencia MPL-2.0: https://huggingface.co/truonglx558597/app-translate-bergamot-models/blob/main/LICENSE
