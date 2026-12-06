# Phoonnx/vits-fa_ir-gyro

## Resumen

vits-fa_ir-gyro es un modelo de sintesis de voz (text-to-speech) de arquitectura VITS para persa (fa-IR), empaquetado en formato ONNX por Phoonnx para su uso con la libreria phoonnx. El modelo original, entrenado por gyroing bajo el nombre Persian-Piper-Model-gyro, se distribuye ahora como un paquete listo para inferencia dentro del ecosistema phoonnx y del asistente de voz OVOS. El repositorio ocupa unos 0,1 GB y acumula 106 descargas.

La relevancia de este modelo reside en su caracter practico: no es un modelo de proposito general, sino una voz concreta integrada en un pipeline TTS completo (normalizacion de texto, fonemizacion con espeak-ng y sintesis neuronal). Para desarrolladores que necesiten sintesis en persa dentro de asistentes de voz o aplicaciones de lectura, ofrece una ruta de integracion directa mediante Python o configuracion JSON en OVOS, sin necesidad de entrenar ni convertir pesos.

La informacion publicada es limitada: la model card no detalla el numero de parametros, el contexto de entrenamiento ni resultados de benchmarks. La ficha recoge lo disponible y marca explicitamente como "no disponible" todo aquello que el autor no ha documentado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (sintesis de voz neuronal end-to-end, ONNX) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no generativo de texto) |
| Tipos de cuantizacion | no disponible (pesos en ONNX) |
| Idiomas soportados | persa (fa-IR) |
| Licencia | MIT |
| Formato de pesos | ONNX |
| Entrada de texto | fonemas espeak, alfabeto IPA |
| Tamano del repositorio | 0,1 GB |
| Libreria de inferencia | phoonnx (Python), phoonnx.js (navegador) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura VITS, un sistema de sintesis de voz neuronal end-to-end que combina un encoder de texto, un prior y posterior variacional, un decoder basado en flujos normalizadores y un discriminador adversarial durante el entrenamiento. VITS genera audio de forma directa a partir de fonemas, sin necesidad de un vocoder separado en tiempo de inferencia. El modelo se distribuye en formato ONNX, lo que permite ejecutarlo con phoonnx tanto en Python como en el navegador mediante phoonnx.js.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o ajuste fino. El modelo original fue entrenado por gyroing y publicado como Persian-Piper-Model-gyro; Phoonnx lo ha reempaquetado para su integracion en su libreria. La entrada de texto requiere fonemizacion previa mediante espeak-ng (o el port espyak), y los fonemas resultantes se codifican en IPA. La model card advierte de que algunos fonemas de espyak difieren de los de espeak-ng, lo que puede provocar errores de pronunciacion en ciertas palabras.

## Capacidades

- Sintesis de voz en persa (fa-IR) a partir de texto plano.
- Generacion de audio WAV mediante la API `synthesize_wav` de phoonnx.
- Fonemizacion integrada a traves de scriptconv con el fonemizador `EspeakPhonemizer`.
- Integracion con OVOS mediante el plugin `ovos-tts-plugin-phoonnx`, configurable por JSON.
- Ejecucion en navegador mediante phoonnx.js (voces VITS con entrada espeak o unicode).
- Soporte de normalizacion de texto y conversion de escritura mediante scriptconv.
- No dispone de tool calling, razonamiento multi-paso ni capacidades multimodales: es exclusivamente un modelo TTS.

## Casos de uso

- Asistentes de voz en persa: integracion en OVOS mediante el plugin `ovos-tts-plugin-phoonnx` y la voz `piper_community/gyroing/fa-IR_gyro`, configurada en `mycroft.conf`; adecuado por su empaquetado listo para produccion y su licencia MIT.
- Lectura de articulos y documentos en persa: el modelo convierte texto en audio WAV con phoonnx, util para aplicaciones de accesibilidad o de consumo de contenido escrito.
- Generacion de audiolibros y narraciones: sintesis por frases con `synthesize_wav`, concatenables en un pipeline de postproduccion de audio.
- Sistemas de respuesta interactiva por voz (IVR) en persa: integracion en centralitas o bots telefonicos que requieran respuestas habladas en fa-IR.
- Aplicaciones web de demostracion TTS: phoonnx.js permite ejecutar la voz en el navegador sin backend, con la demo publica en tigregotico.pt/demo como referencia.
- Prototipado de interfaces conversacionales en persa: al ser un paquete ONNX ligero (0,1 GB), se puede desplegar en entornos con recursos limitados para pruebas de concepto.
- Localizacion de contenido multimedia: generacion de pistas de voz en persa para videos, tutoriales o presentaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el repositorio ocupa 0,1 GB y el modelo es de tamano reducido, por lo que la inferencia cabe holgadamente en GPU consumer, aunque no se especifica el consumo exacto.
- GPU recomendadas: no disponible. Por el tamano del paquete, cualquier GPU con soporte ONNX Runtime deberia ser suficiente.
- Cabe en GPU consumer: si, previsiblemente en cualquier GPU moderna; no se detallan modelos concretos.
- Opciones de despliegue: phoonnx (Python), phoonnx.js (navegador), plugin `ovos-tts-plugin-phoonnx` para OVOS. Requiere espeak-ng instalado en el sistema o el extra `phoonnx[espeak]`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| vits-fa_ir-gyro (este modelo) | VITS | fa-IR | MIT | ONNX | Hugging Face, phoonnx |
| gyroing/Persian-Piper-Model-gyro | VITS (Piper) | fa-IR | MIT | Piper | Hugging Face (upstream) |
| Otras voces de la coleccion VITS de Phoonnx | VITS | varios | variable | ONNX | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta persa (fa-IR); no es multilingue.
- La fonemizacion depende de espeak-ng; con el port espyak algunos fonemas difieren y pueden producir pronunciaciones incorrectas.
- No se han publicado datos sobre sesgos, calidad de sintesis ni evaluaciones subjetivas (MOS).
- Riesgo de errores de pronunciacion en palabras con fonemas poco frecuentes o prestamos linguisticos.
- La licencia MIT del upstream se declara en la model card de gyroing/Persian-Piper-Model-gyro; conviene verificar los terminos del modelo original antes de uso comercial.
- No es un modelo generativo de texto: no admite tool calling, agentes ni razonamiento; su unico uso es TTS.
- Requiere instalar espeak-ng o el extra `phoonnx[espeak]` para el front-end de texto; sin ello, la inferencia falla.
- El modelo esta empaquetado para phoonnx; su uso fuera de esta libreria requiere conversion o carga manual del ONNX.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/vits-fa_ir-gyro
- Modelo upstream: https://huggingface.co/gyroing/Persian-Piper-Model-gyro
- Libreria phoonnx: https://github.com/TigreGotico/phoonnx
- Libreria scriptconv: https://github.com/TigreGotico/scriptconv
- phoonnx.js: https://github.com/TigreGotico/phoonnx.js
- Demo en navegador: https://tigregotico.pt/demo
- Coleccion VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
