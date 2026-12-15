# phanlipo/stable-audio-3-small-sfx-onnx

## Resumen

`phanlipo/stable-audio-3-small-sfx-onnx` es una conversion a ONNX de 4 bits del modelo de generacion de efectos de sonido `stabilityai/stable-audio-3-small-sfx` de Stability AI, empaquetada para ejecutarse en el navegador mediante `onnxruntime-web`. No es un modelo nuevo: es un derivado cuantizado que reutiliza los grafos y buena parte de los pesos del bundle de musica `lsb/stable-audio-3-small-music-onnx`, sustituyendo unicamente el diffusion transformer (DiT) con los pesos de SFX, el grafo del codificador de texto con el embedding de padding especifico de SFX y el acondicionador de duracion.

La relevancia practica es la inferencia local en cliente: al ejecutarse en el dispositivo del usuario no se envia audio ni prompt a ningun servidor, lo que permite integrar generacion de efectos sonoros en aplicaciones web estaticas. El repositorio ocupa 0,4 GB y contiene solo las partes diferenciales respecto al bundle de musica, que debe descargarse por separado.

La arquitectura subyacente es un modelo de difusion text-to-audio con codificador de texto T5Gemma y decodificador SAME-S, cuantizado a int4 con `MatMulNBits` simetrico (block size 16). La licencia es la Stability AI Community License, con los Gemma Terms of Use para el codificador de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion (DiT) para audio con codificador de texto T5Gemma y decodificador SAME-S |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica a modelos de difusion de audio) |
| Tipos de cuantizacion | int4 simetrico con `MatMulNBits`, block size 16, escala = maximo absoluto con signo / -8, redondeo half-to-even |
| Idiomas soportados | no disponible (el prompt de texto se procesa con T5Gemma; no se declaran idiomas) |
| Licencia | Stability AI Community License (`LICENSE.md`) y Gemma Terms of Use (`LICENSE_GEMMA.md`) |
| Formato de pesos | ONNX (grafo `.onnx` + ficheros de datos `.data` en chunks) |

## Arquitectura y entrenamiento

El modelo base es `stabilityai/stable-audio-3-small-sfx`, un modelo de difusion para generacion de efectos de sonido a partir de texto. La conversion mantiene los grafos ONNX del bundle de musica y sustituye exclusivamente los pesos del DiT por los de SFX (`onnx/dit_q4.onnx` junto con `dit_q4_chunk_{0..3}.data`, aproximadamente 380 MB), el grafo del codificador de texto con el embedding de padding de SFX (`onnx/text_encoder_q4.onnx`, cuyos pesos estan en `text_encoder_q4_chunk_{0..2}.data` del bundle de musica) y el acondicionador de duracion (`onnx/number_conditioner.onnx`).

La cuantizacion aplica `MatMulNBits` int4 simetrico con block size 16 en las capas lineales. El autor verifica la fidelidad de la conversion reconstruyendo el DiT de musica con el mismo procedimiento: reproduce el bundle de musica salvo 127 bytes de empates de redondeo en unos 380 MB. Frente a la exportacion float32 oficial de Stability (`stabilityai/stable-audio-3-optimized`, `onnx/sa3-sm-sfx/dit.onnx`), una llamada al DiT muestra una similitud coseno de 0,87 a 0,94, que el autor atribuye al coste de la cuantizacion a 4 bits. No se dispone de datos sobre el entrenamiento del modelo base (tokens, composicion del dataset, RLHF/DPO) en la informacion proporcionada.

## Capacidades

- Generacion de efectos de sonido (SFX) a partir de prompts de texto en ingles, con prefijo recomendado `TrackType: SFX.`.
- Control de duracion mediante el acondicionador de duracion del modelo (`number_conditioner.onnx`); el autor recomienda mantener duraciones cortas.
- Ejecucion local en navegador mediante `onnxruntime-web`, sin envio de datos a servidor.
- Integracion en aplicaciones web estaticas (el autor la usa en su Music Generator en GitHub Pages).
- No se documentan capacidades de tool calling, agentes, vision, audio de entrada, modo thinking ni generacion de voz o musica en este repositorio (la musica corresponde al bundle hermano `lsb/stable-audio-3-small-music-onnx`).
- Capacidades multilingues: no disponibles; el prompt se procesa con T5Gemma, pero no se declara soporte de idiomas.

## Casos de uso

- Efectos de sonido para videojuegos indie en el navegador: el modelo puede generar SFX bajo demanda en el cliente sin backend, util para prototipos y juegos web donde la latencia de red y el coste de servidor son criticos.
- Diseno de sonido en herramientas de edicion web: integracion en un editor de audio o video basado en navegador para generar efectos (impactos, ambientes, UI sounds) a partir de descripciones textuales, aprovechando que la inferencia ocurre en el dispositivo.
- Aplicaciones de accesibilidad y educacion: generacion de efectos explicativos o de apoyo en contenidos interactivos sin depender de una conexion a servidor, lo que facilita el cumplimiento de requisitos de privacidad.
- Prototipado rapido de SFX en produccion audiovisual: generar variantes de efectos con prompts cortos y duraciones breves para iterar antes de una grabacion o sintesis profesional.
- Demos y portfolios en GitHub Pages: al ser un bundle ONNX de 0,4 GB mas el bundle de musica, permite publicar una demo totalmente estatica de generacion de audio en el navegador.
- Pruebas de concepto de inferencia ONNX Web con modelos de difusion de audio: sirve como referencia tecnica para equipos que quieran portar modelos de audio a `onnxruntime-web` con cuantizacion int4 y `MatMulNBits`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato cuantitativo de calidad es la similitud coseno de 0,87 a 0,94 entre una llamada al DiT cuantizado y la exportacion float32 oficial de Stability, reportada por el autor de la conversion.

## Requisitos de hardware

- El repositorio ocupa 0,4 GB; el DiT cuantizado ronda los 380 MB. El bundle de musica complementario (`lsb/stable-audio-3-small-music-onnx`) aporta el tokenizer, los chunks del codificador de texto y el decodificador, por lo que el espacio total en disco o cache del navegador es mayor que 0,4 GB.
- VRAM estimada para inferencia: no disponible de forma explicita; por el tamano del DiT (unos 380 MB en int4) es plausible ejecutarlo en GPU de consumo, pero no se proporcionan cifras medidas.
- GPU recomendadas: no disponibles. El destino declarado es `onnxruntime-web`, es decir, ejecucion en navegador con WebGPU o WebAssembly segun el backend disponible.
- Cabe en GPU de consumo: no se confirma con datos; el tamano del modelo es compatible con GPUs de gama media, pero no hay mediciones publicadas en la informacion disponible.
- Opciones de despliegue: `onnxruntime-web` (navegador); para escritorio, `onnxruntime` con los mismos grafos ONNX. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de difusion de audio).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Cuantizacion | Formato | Licencia | Uso en navegador |
|---|---|---|---|---|---|
| `phanlipo/stable-audio-3-small-sfx-onnx` | SFX (text-to-audio) | int4 `MatMulNBits` | ONNX | Stability AI Community License + Gemma Terms | Si (`onnxruntime-web`) |
| `lsb/stable-audio-3-small-music-onnx` | Musica (text-to-audio) | int4 `MatMulNBits` | ONNX | Stability AI Community License + Gemma Terms | Si (`onnxruntime-web`) |
| `stabilityai/stable-audio-3-small-sfx` | SFX (text-to-audio) | float (original) | no disponible | Stability AI Community License | No documentado |
| `stabilityai/stable-audio-3-optimized` (`onnx/sa3-sm-sfx/dit.onnx`) | SFX (exportacion float32) | float32 | ONNX | Stability AI Community License | No documentado |

Los dos primeros comparten grafos y difieren solo en los pesos del DiT, el embedding de padding del codificador de texto y el acondicionador de duracion; el bundle de musica es requisito para ejecutar el de SFX. La exportacion float32 oficial sirve como referencia de calidad frente a la version cuantizada.

## Limitaciones y advertencias

- Licencia restrictiva: la Stability AI Community License permite uso gratuito para investigacion, uso no comercial y organizaciones con menos de 1 millon de USD de ingresos anuales; el uso comercial requiere registro con Stability AI. El codificador de texto se rige ademas por los Gemma Terms of Use.
- Dependencia de otro repositorio: este bundle no es autocontenido; requiere `tokenizer/`, `onnx/text_encoder_q4_chunk_*.data` y `onnx/decoder_q4*` de `lsb/stable-audio-3-small-music-onnx`.
- Perdida de calidad por cuantizacion: la similitud coseno frente al float32 oficial cae a 0,87-0,94, lo que puede degradar la fidelidad de los efectos generados.
- Riesgo de alucinacion sonora: como modelo generativo de difusion, puede producir efectos que no correspondan exactamente al prompt; no hay evaluacion objetiva publicada.
- Prompt en ingles y prefijo obligatorio recomendado (`TrackType: SFX.`); no se declara soporte multilingue.
- Duraciones cortas recomendadas por el autor; no se especifica el limite maximo de duracion.
- Sin datos de sesgos, benchmarks ni evaluaciones de seguridad en la informacion disponible.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: es una conversion reciente de un tercero, no una publicacion oficial de Stability AI.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/phanlipo/stable-audio-3-small-sfx-onnx
- Modelo base: https://huggingface.co/stabilityai/stable-audio-3-small-sfx
- Bundle de musica complementario: https://huggingface.co/lsb/stable-audio-3-small-music-onnx
- Exportacion float32 oficial: https://huggingface.co/stabilityai/stable-audio-3-optimized
- Aplicacion de demostracion (Music Generator): https://phanlipo.github.io/music-generator/
