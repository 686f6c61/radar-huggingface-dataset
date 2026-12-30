# yossy79/Koyori-TTS-Lite

## Resumen

Koyori-TTS Lite es un modelo de sintesis de voz en japones de codigo abierto desarrollado por el usuario yossy79. Convierte texto japones en audio WAV mono de 24 kHz y 16 bits con la voz del hablante sintetico Koyori, generado a partir de la semilla de diseno de voz 2081. El modelo esta disenado para ejecutarse en local, tanto en escritorio como en navegador, sin enviar el texto a servidores externos.

La version v2.1 se ha obtenido por destilacion completa a partir del modelo mas grande Koyori-TTS-Large v2.1 (32.000 actualizaciones), usando 3.824 frases de ROHAN y 14.000 frases de Tatoeba. El modelo completo ocupa 2.403.088 parametros (2.087.636 del cuerpo y 315.452 de correccion prosodica) y se distribuye en dos archivos ONNX que suman aproximadamente 3,04 MB. Es relevante porque demuestra que es posible conseguir sintesis vocal natural en japones con un modelo de pocos megas ejecutable sin GPU, lo que facilita su integracion en aplicaciones ligeras, extensiones y demos en navegador.

El pipeline combina analisis morfologico y de acento con Mecari, un modelo acustico MR-Pulse (encoder y decoder ONNX) y un vocoder Pulse-DDSP para la generacion de la onda.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo acustico MR-Pulse (encoder y decoder) + vocoder Pulse-DDSP + analizador linguistico Mecari |
| Parametros totales | 2.403.088 (2.087.636 cuerpo + 315.452 correccion prosodica) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (limitado a nivel de frase; el demo en navegador admite hasta 80 caracteres) |
| Tipos de cuantizacion | INT8 parcial en algunos pesos; archivos ONNX de aproximadamente 3,04 MB |
| Idiomas soportados | Japones (ja) |
| Licencia | Koyori Model License 2.0 (etiquetada como "other"), junto con Koyori Voice Terms 1.0 |
| Formato de pesos | ONNX (Lite-enc.onnx y Lite-dec.onnx) |

## Arquitectura y entrenamiento

El sistema es un pipeline TTS en tres etapas. En la primera, Mecari analiza la frase en japones y genera 18 caracteristicas por fonema. En la segunda, el modelo acustico MR-Pulse, con un encoder y un decoder ONNX, predice duracion de fonemas, altura tonal (pitch) y timbre. En la tercera, Pulse-DDSP, un vocoder basado en combinacion de componente periodica y ruido, sintetiza la onda a 24 kHz en formato mono de 16 bits.

Lite v2.1 se ha entrenado por destilacion completa desde el checkpoint de 32.000 actualizaciones de Koyori-TTS-Large v2.1, usando 3.824 frases de ROHAN4600 y 14.000 frases japonesas de Tatoeba. El audio de entrenamiento para ROHAN se sintetizo con Irodori-TTS v5 Small. El modelo mantiene la estructura de Lite y la correccion prosodica, con un total de 2.403.088 parametros.

En cuanto a la mejora tecnica, v2.1 elimina la suavizacion gaussiana en inferencia. El error medio absoluto respecto al profesor pasa de 1,347 a 0,643 semitonos en frecuencia fundamental de segmentos sonoros y de 22,32 a 6,26 ms en duracion de fonemas, medido sobre 128 frases de validacion con el modelo sin cuantizar. Para Python se recomienda la version 2.1.1 del paquete, ya que la 2.1.0 carga el modelo Lite anterior.

## Capacidades

- Sintesis de voz en japones a partir de texto plano, con salida en WAV mono de 24 kHz y 16 bits.
- Generacion de audio en local en Python (paquete koyori_tts 2.1.1) y en navegador mediante ONNX Runtime Web.
- Ejecucion sin GPU y sin Node.js cuando se utiliza el paquete Windows x64 con generacion de onda en C++.
- Sintesis offline, sin envio de texto a servidores externos.
- Modelo de un solo hablante (Koyori), sin seleccion de voz ni clonacion.
- Soporte para procesamiento por lotes reutilizando la misma instancia, lo que evita reinicializar el modelo.
- No dispone de tool calling, razonamiento multi-paso, vision, audio de entrada ni capacidades de agente.

## Casos de uso

- Narracion de articulos y blogs en japones: el modelo puede generar locuciones a partir de parrafos cortos mediante el paquete Python, integrandose en scripts de publicacion que llaman a `tts.save()` por cada frase.
- Aplicaciones de accesibilidad en japones: permite leer en voz alta textos de interfaz y notificaciones en local, sin conexion y sin GPU, lo que reduce requisitos de infraestructura.
- Prototipos de asistentes de voz en navegador: el demo y el servidor local con ONNX Runtime Web permiten incorporar sintesis en una pagina web sin exponer el texto del usuario a un backend externo.
- Generacion de audio para video y juegos: la licencia permite publicar, comercializar y distribuir las obras completas generadas (videos, juegos, narraciones) con atribucion recomendada pero opcional.
- Pruebas de pipeline TTS en investigacion: al ser un modelo de 3 MB en ONNX, es util como referencia ligera para comparar destilacion, cuantizacion INT8 y latencia en entornos controlados.
- Educacion y aprendizaje de japones: puede leer frases de ejemplo en un lector web o aplicacion de escritorio con salida rapida y funcionamiento desconectado.
- Demos multiplataforma: sirve como componente de sintesis embebida en aplicaciones pequeñas de Windows x64 que requieran voz sin dependencias externas.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estandar (MMLU, HumanEval u otros). Los unicos datos cuantitativos disponibles son la fidelidad frente al modelo profesor, evaluada en 128 frases de validacion:

| Metrica frente al profesor | Lite v2.0 | Lite v2.1 |
|---|---:|---:|
| Error medio absoluto de frecuencia fundamental (semitonos) | 1,347 | 0,643 |
| Error medio absoluto de duracion de fonemas (ms) | 22,32 | 6,26 |

El autor indica que estos valores miden la capacidad de reproducir las predicciones del profesor y no equivalen a una evaluacion perceptiva de naturalidad.

## Requisitos de hardware

- VRAM: no se requiere GPU; el modelo se ejecuta en CPU con ONNX Runtime.
- GPU recomendadas: no disponible; la arquitectura esta pensada para CPU y WebAssembly en el navegador.
- Compatibilidad con GPU de consumo: si, innecesaria por el tamano (3,04 MB en ONNX y 0,1 GB de repositorio).
- Despliegue: paquete Python `koyori_tts` 2.1.1 (Windows x64 con generacion de onda en C++; version generica con WebAssembly), servidor estatico local `python -m http.server` con ONNX Runtime Web, y demo en Hugging Face Spaces.
- Entorno minimo: Python 3.10 o superior en 64 bits; para el paquete generico haran falta las dependencias compatibles con WebAssembly; Linux y macOS estan sin verificar.
- Latencia y throughput: no disponible.
- Restriccion practica: el input en navegador esta limitado a 80 caracteres y las frases muy largas pueden hacer que la sintesis se detenga; conviene dividir por puntos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Koyori-TTS Lite v2.1 | 2.403.088 | Nivel de frase; 80 caracteres en demo web | Koyori Model License 2.0 + Voice Terms 1.0 | ONNX | Hugging Face, Space y paquete Python |
| Koyori-TTS Large v2.1 | No disponible | No disponible | Koyori Model License 2.0 | No disponible | Hugging Face |
| Irodori-TTS v5 Small | No disponible | No disponible | No disponible | No disponible | Hugging Face (usado como generador de datos) |
| Pulse-DDSP | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes en la informacion proporcionada para establecer comparativas de calidad o rendimiento con otros modelos TTS en japones. Koyori-TTS Large es el modelo profesor de la misma familia y Lite se apresenta como la version ligera optimizada para local y navegador.

## Limitaciones y advertencias

- Riesgo de errores de lectura en nombres propios y cifras; la documentacion recomienda reescribirlos en hiragana.
- Prosodia no siempre coincidente con la intencion del texto; acentos y pausas pueden diferir.
- Posible truncamiento en frases largas; el demo en navegador limita la entrada a 80 caracteres y conviene segmentar por puntos.
- Un solo idioma (japones) y un solo hablante (Koyori); no admite clonacion ni cambio de voz.
- Se permite el uso comercial de las obras acabadas generadas (videos, juegos, narraciones), con atribucion recomendada y opcional. Queda prohibida la distribucion o venta del audio como material de voz, la reutilizacion de la voz por terceros y cualquier uso de suplantacion o fraude.
- La modificacion, redistribucion o venta del modelo se rige por Koyori Model License 2.0 y Koyori Voice Terms 1.0; en la redistribucion deben incluirse los terminos y las atribuciones de terceros y declararse los cambios.
- La version Python 2.1.0 carga el modelo Lite anterior; es necesario instalar 2.1.1 para la v2.1.
- Linux y macOS estan sin verificar en el paquete generico; el rendimiento en esas plataformas no esta documentado.
- En el demo en navegador, editar el texto elimina la salida anterior; hay que guardar el WAV antes.
- El modelo se ha obtenido por destilacion de un profesor entrenado con datos sinteticos, por lo que puede heredar sesgos o artefactos del sistema generador.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/yossy79/Koyori-TTS-Lite
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/yossy79/Koyori-TTS
- Model card de Koyori-TTS Large: https://huggingface.co/yossy79/Koyori-TTS-Large
- Version Large v2.1: https://huggingface.co/yossy79/Koyori-TTS-Large/tree/v2.1.0
- Licencia del modelo: https://huggingface.co/yossy79/Koyori-TTS-Lite/blob/main/LICENSE-model.md
- Terminos de uso de la voz: https://huggingface.co/yossy79/Koyori-TTS-Lite/blob/main/speakers/koyori/NOTICE.md
- Fuente del paquete Python/C++: https://huggingface.co/yossy79/Koyori-TTS-Lite/resolve/main/python/koyori_tts-2.1.1-source.zip
- Muestra de audio: https://huggingface.co/yossy79/Koyori-TTS-Lite/resolve/main/samples/koyori.wav
- Version anterior v2.0.1: https://huggingface.co/yossy79/Koyori-TTS-Lite/tree/v2.0.1
- Corpus ROHAN4600: https://github.com/mmorise/rohan4600
- Tatoeba, terminos de uso: https://tatoeba.org/en/terms_of_use
- Tatoeba CC BY 2.0 FR: https://creativecommons.org/licenses/by/2.0/fr/
- Tatoeba, frases japonesas detalladas: https://downloads.tatoeba.org/exports/per_language/jpn/jpn_sentences_detailed.tsv.bz2
- Irodori-TTS v5 Small: https://huggingface.co/Aratako/Irodori-TTS-v5-Small
- Documentos de licencia y terceros del repositorio (rutas relativas): LICENSING.md, THIRD_PARTY_NOTICES.md, SHA256SUMS, speakers/koyori/tatoeba.tsv
