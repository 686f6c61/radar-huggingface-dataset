# osmund-os/obuntu-stt-en

## Resumen

OSmund STT English (`osmund-os/obuntu-stt-en`) es un modelo de reconocimiento automático del habla (ASR) en inglés, desarrollado por osmund-os, que se distribuye en formato CTranslate2 para su uso con `faster-whisper`. Deriva de `distil-whisper/distil-small.en` mediante un ajuste fino con LoRA orientado a comandos de voz de escritorio y dictado en inglés británico y general. El repositorio ocupa 0,2 GB y el peso indicado por el autor es de 168 MB, con licencia MIT.

El modelo resuelve la transcripción local y sin conexión en entornos de escritorio, donde la latencia y la huella de memoria importan más que la cobertura multilingüe. Es relevante porque mantiene la arquitectura de destilación de Whisper small (un codificador-decodificador transformer reducido) y aporta mejoras medidas de exactitud sobre su base en tres conjuntos públicos, con una huella muy reducida que cabe en CPU y en GPU de gama baja.

El contexto del proyecto es OSmund (anteriormente Obuntu), una suite local; el modelo conserva el nombre antiguo en archivos y rutas para no romper descargas existentes. No se dispone de información sobre el número de tokens de entrenamiento ni sobre el proceso de alineación o filtrado de datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer codificador-decodificador (destilado de Whisper small vía `distil-whisper/distil-small.en`, ajustado con LoRA) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s propia de la familia Whisper, segun la base) |
| Tipos de cuantizacion | no disponible (pesos ya convertidos a CTranslate2, presumiblemente float16/int8; el autor no lo detalla) |
| Idiomas soportados | ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | CTranslate2 (compatible con `faster-whisper`); tamano del repo 0,2 GB, 168 MB segun el autor |

## Arquitectura y entrenamiento

La arquitectura es la de un modelo seq2seq de Whisper en version destilada: el codificador procesa log-mel spectrograms en ventanas de 30 segundos y el decodificador autoregresivo genera los tokens de texto. El punto de partida es `distil-whisper/distil-small.en`, una destilacion de Whisper small en ingles; sobre esa base, el autor aplica un ajuste fino con LoRA ("LoRA-tuned") para mejorar el reconocimiento de comandos de voz y dictado en ingles britanico y general.

No hay informacion publicada en la model card sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO. Tampoco se documentan innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, etc.). El unico elemento tecnico diferencial declarado es la conversion a CTranslate2, que habilita inferencia optimizada en CPU y GPU mediante `faster-whisper`.

## Capacidades

- Transcripcion de voz a texto en ingles offline, sin conexion a servicios externos.
- Reconocimiento de comandos de voz cortos orientados a escritorio.
- Dictado en ingles britanico (`en-GB`) y ingles general, con mejoras medidas en MINDS-14 `en-GB`.
- Inferencia en CPU y GPU mediante `faster-whisper` sobre pesos CTranslate2.
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso ni modos de thinking.
- No se documenta soporte multimodal (vision, audio de entrada fuera de la propia tarea ASR) ni traduccion.
- No se documenta el control de marcas de tiempo ni de segmentacion, aunque la familia Whisper los soporta; la model card no lo confirma para esta variante.

## Casos de uso

- **Dictado en escritorio:** el modelo transcribe voz a texto en local para editores y notas, con 168 MB de peso y sin enviar audio a terceros; la mejora en MINDS-14 `en-GB` (30,65 % frente a 31,48 %) favorece el dictado con acento britanico.
- **Comandos de voz en aplicaciones de escritorio:** es el caso para el que el autor declara el ajuste con LoRA; se integraria como dependencia local de `faster-whisper` en el cliente OSmund para atajos y control por voz.
- **Transcripcion de reuniones o notas de voz en equipo local:** al ser offline y de bajo consumo, permite procesar grabaciones en portatiles sin GPU; el ingles es el unico idioma soportado, por lo que solo aplica a contenido en ingles.
- **Subtitulado de material en ingles en entornos sin red:** util en estaciones de trabajo aisladas (aulas, laboratorios, entornos industriales) donde no se permite enviar audio a la nube.
- **Prototipado de pipelines ASR:** como punto de partida para investigacion o desarrollo con `faster-whisper`, al tener licencia MIT y pesos ligeros para iterar rapido.
- **Prewarm de transcripcion en aplicaciones de accesibilidad:** conversion de voz a texto en tiempo real en equipos de gama baja para usuarios con dificultades motoras, limitado a entorno en ingles.

## Benchmarks y rendimiento

Resultados publicados por el autor (WER, menor es mejor):

| Benchmark publico | Base `distil-small.en` | OSmund STT (`obuntu-stt-en`) | Delta |
|---|---:|---:|---:|
| LibriSpeech `test-clean` | 3,98 % | 3,80 % | -0,18 pts |
| LibriSpeech `test-other` | 8,96 % | 8,69 % | -0,27 pts |
| MINDS-14 `en-GB` | 31,48 % | 30,65 % | -0,83 pts |

No hay otros resultados de benchmarks publicados en la informacion disponible.

## Requisitos de hardware

- **VRAM estimada:** muy baja; con pesos de 168 MB en CTranslate2, la inferencia cabe en 1 GB o menos de VRAM (no publicado por el autor).
- **GPU recomendadas:** no se especifican; por tamano, cualquier GPU consumer moderna (RTX 3060, RTX 4090) o incluso iGPU sobra. Para servidores, A100 o H100 son innecesarias y sobredimensionadas para este modelo.
- **Consumer GPU:** si cabe; tambien es viable en CPU. La model card no da cifras de latencia.
- **Opciones de despliegue:** `faster-whisper` (interfaz principal, con backend CTranslate2); tambien puede usarse directamente con CTranslate2 o desde `whisper.cpp` tras conversion de los pesos, aunque no se documenta que se haya convertido (no confirmado).
- **Latencia y throughput:** no disponibles en la informacion proporcionada.
- **Tamaño en memoria del repo:** 0,2 GB, segun los metadatos de Hugging Face.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | Idioma | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OSmund STT English (`obuntu-stt-en`) | no disponible (base distil-small) | no disponible (30 s segun la base Whisper) | en | MIT | Hugging Face, 37 descargas, 0 likes |
| `distil-whisper/distil-small.en` (base) | no disponible | no disponible | en | no disponible (licencia de la base no citada) | Hugging Face |
| Whisper small (family) | ~244 M (referencia comun de la familia, no confirmado para esta base) | 30 s | multilingue | MIT (Whisper) | Amplia |

No se dispone de datos en la informacion proporcionada para completar una comparativa detallada de rendimiento frente a otras alternativas.

## Limitaciones y advertencias

- **Solo ingles:** el campo `language: en` y la model card indican entorno ingles; no es multilingue.
- **Base destilada:** el rendimiento en vocabulario amplio o audio muy ruidoso puede ser inferior a Whisper small sin destilar; la model card no aporta medidas en esos escenarios.
- **Riesgo de alucinacion:** comun en la familia Whisper en audio muy corto, silencioso o fuera de dominio; la model card no describe mitigaciones (no confirmado para esta variante).
- **Datos de entrenamiento no documentados:** no se detalla el dataset ni la composicion, por lo que el sesgo y la cobertura de acentos no son verificables; los resultados de MINDS-14 `en-GB`(30,65 %) muestran un margen de mejora amplio.
- **Licencia:** MIT, que permite uso comercial y modificacion, siempre que se conserve la atribucion correspondiente.
- **Compatibilidad:** la inferencia se plantea vía `faster-whisper` / CTranslate2; el resto de formatos (GGUF, safetensors, transformers) no se documenta.
- **Proyecto joven:** el repositorio se creo el 25 de diciembre de 2026 y tiene 37 descargas y 0 likes, por lo que no hay evidencia de uso en produccion ni soporte activo.
- **Restricciones de uso derivadas de la base:** no se detalla la licencia de `distil-whisper/distil-small.en` en la model card de este modelo; conviene verificarla antes de distribuir derivados.

## Enlaces

- Hugging Face: https://huggingface.co/osmund-os/obuntu-stt-en
- Repositorio del proyecto: https://github.com/osmund-os/obuntu-ai
- Web del proyecto: https://osmund.uk
- Modelo base: `distil-whisper/distil-small.en` (identificador indicado en la model card; no se incluye URL adicional en la informacion disponible)
