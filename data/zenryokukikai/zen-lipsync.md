# Zenryokukikai/zen-lipsync

## Resumen

ZEN-LipSync 1.2.0 es un sistema de lip-sync (sincronizacion labial) para avatares talking-head desarrollado por Zenryokukikai (全力機械), un estudio japones. A diferencia de los modelos generativos de proposito general, este repositorio no contiene un modelo unico entrenado para cualquier rostro: es un paquete de avatares especificos (Marine, Hashiro y Kikka) con sus pesos y material asociado, disenado para animar la boca de esos tres personajes en tiempo real a partir de una senal de audio.

El sistema esta pensado para ejecutarse en el navegador mediante WebGPU y en Node.js sobre CPU, lo que lo situa en la categoria de inferencia on-device de muy baja latencia. El repositorio ocupa aproximadamente 0,4 GB e incluye los ficheros de modelo por avatar, las texturas de boca, los videos de espera y los manifiestos de configuracion. La version de los avatares es 1.2.0 y requiere el SDK ZEN-LipSync 1.5.0 o superior (las versiones 1.4.0 y anteriores rechazan la carga del formato de avatar pack 3).

Es relevante ahora porque representa un enfoque de producto cerrado y vertical: no compite en la liga de los grandes modelos multimodales, sino que resuelve un problema concreto (animacion labial fotorrealista de personajes fijos) con un coste computacional minimo y una integracion web directa. Su utilidad depende completamente de que el desarrollador quiera usar esos tres avatares concretos, ya que el modelo no generaliza a otras caras.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo propietario de lip-sync; pesos en formatos `.wgw` y `.lip8`) |
| Parametros totales | no disponible (pesos por avatar: `frame.i8.wgw` 2,7 MB, `frame.lip8` 2,7 MB, `sentence.wgw` 11,8 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo audio-a-video, no de texto) |
| Tipos de cuantizacion | no disponible; los pesos se distribuyen en formatos propietarios `i8` (int8) y `f16` (float16) |
| Idiomas soportados | japones (ja) |
| Licencia | zen-lipsync-license-1.0 (licencia propia, ver LICENSE.md) |
| Formato de pesos | `.wgw`, `.lip8`, `.f16`, `.f32`, `.u8` (formatos propietarios del SDK) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo. Por los nombres de fichero y la estructura del avatar pack se deduce que el sistema opera en dos etapas: un modelo de nivel de frase (`sentence.wgw`, unos 11,8 MB) que probablemente predice la envolvente o el ritmo de apertura de boca a partir del audio, y modelos de nivel de fotograma (`frame.i8.wgw`, `frame.lip8`, unos 2,7 MB cada uno) que traducen esa senal en la animacion concreta de la region labial. El pack incluye ademas `features.f16` (unos 14 MB) con representaciones precalculadas por avatar y `ref_latent.f32` (unos 128 KB) como referencia latente.

El formato de avatar pack 3 indica que el modelo "dibuja la boca" directamente sobre el video de espera, combinando `matte.webm` (mascara), `mouth_alpha.u8` (canal alfa de la boca) y `mouth_open_dir.f32` (vector de direccion de apertura). No se han publicado detalles sobre el dataset de entrenamiento, el numero de horas de video, el proceso de anotacion ni si se empleo alguna fase de ajuste fino con RLHF o DPO. Tampoco hay informacion sobre innovaciones tecnicas como decodificacion especulativa o atencion lineal; el enfasis del autor esta en la eficiencia (ejecucion en WebGPU y CPU) mas que en la arquitectura.

## Capacidades

- Sincronizacion labial en tiempo real de audio con video de avatar fotorrealista.
- Ejecucion en navegador mediante WebGPU y en Node.js sobre CPU, sin GPU dedicada obligatoria.
- Tres avatares incluidos: Zenryoku Marine (estados `normal` y `angry`), Zenryoku Hashiro (`normal` y `angry`) y Zenryoku Kikka (`normal`).
- Gestion de estados de espera (idle) con transicion entre ellos mediante `idle-switch.json` (solo Marine y Hashiro).
- Audio de muestra incluido (`marine/normal/sample.wav`, unos 8 segundos, generado con ZEN-TTS con la voz de Marine).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni generacion de texto: no es un modelo de lenguaje.
- No soporta vision general, audio general ni otros idiomas distintos del japones.
- No generaliza a otras caras: solo funciona con los avatares incluidos.

## Casos de uso

- VTubers y streamers: el modelo permite animar en tiempo real la boca de un avatar fijo mientras se reproduce audio en directo desde el navegador, con latencia baja gracias a la ejecucion en WebGPU.
- Asistentes conversacionales con personaje: integrado con un TTS japones (por ejemplo ZEN-TTS, del mismo autor), se puede construir un asistente web que hable con voz y labios sincronizados sin servidor GPU.
- Demos de producto en web: un equipo puede incrustar el SDK en una pagina para mostrar un personaje que responde a audio pregrabado, sin depender de infraestructura de inferencia en la nube.
- Prototipado de videojuegos o novelas visuales: los tres avatares y sus estados `normal`/`angry` permiten construir escenas dialogadas con expresiones basicas y sincronizacion labial.
- Kioscos o instalaciones interactivas: al ejecutarse en Node.js sobre CPU, encaja en dispositivos sin GPU dedicada donde se necesite un personaje que hable de forma creible.
- Educacion y formacion: un formador virtual fijo (por ejemplo, un personaje de marca) puede reproducir lecciones pregrabadas con lip-sync en el navegador del alumno, sin instalar nada.
- Investigacion en avatares: sirve como referencia de sistema cerrado y ligero para comparar tecnicas de lip-sync on-device frente a enfoques generativos mas pesados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas objetivas (LSE-C, LSE-D, WER de lip-sync, FPS) ni comparaciones cuantitativas con otros sistemas.

## Requisitos de hardware

- VRAM estimada: no disponible. El sistema esta disenado para ejecutarse en WebGPU (navegador) y en CPU (Node.js), lo que sugiere que no requiere una GPU dedicada.
- GPU recomendadas: cualquier GPU con soporte WebGPU para la ruta de navegador; no se especifican modelos concretos (A100, H100, RTX 4090, etc.).
- Cabe en GPU consumer: si, segun el diseno (WebGPU en navegador), aunque no se detallan minimos.
- Opciones de despliegue: SDK oficial ZEN-LipSync (GitHub `zenryokukikai/zen-lipsync`) en navegador con WebGPU o en Node.js sobre CPU. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ZEN-LipSync 1.2.0 | Lip-sync cerrado para 3 avatares | no disponible (pesos ~17 MB por avatar) | no aplica | zen-lipsync-license-1.0 | Hugging Face + GitHub |
| Alternativas genericas de lip-sync (p. ej. Wav2Lip, SadTalker) | Lip-sync generalista | no disponible en esta ficha | no aplica | varian (MIT, Apache, etc.) | Repos publicos |
| Modelos talking-head generativos (p. ej. familia Hallo/EchoMimic) | Generacion de video hablado | no disponible en esta ficha | no aplica | varian | Repos publicos |

No se dispone de datos comparativos de rendimiento entre ZEN-LipSync y estas alternativas en la informacion proporcionada; la comparacion se limita a categoria, licencia y disponibilidad.

## Limitaciones y advertencias

- El modelo solo funciona con los tres avatares incluidos (Marine, Hashiro, Kikka); no generaliza a otras caras ni a otros videos.
- La creacion de nuevos avatares requiere encargarla directamente a Zenryokukikai; no hay proceso publico documentado.
- Solo soporta japones; no hay soporte multilingue declarado.
- Licencia propia `zen-lipsync-license-1.0`: es necesario revisar `LICENSE.md` antes de cualquier uso comercial, ya que no es una licencia open source estandar.
- Requiere el SDK ZEN-LipSync 1.5.0 o superior; las versiones 1.4.0 y anteriores rechazan la carga del formato de avatar pack 3.
- Riesgo de alucinacion no aplica en el sentido de texto, pero si puede haber artefactos visuales o desincronizacion en audio con ruido, musica o habla no japonesa (no documentado).
- Sesgos conocidos: no documentados; al ser avatares fijos, los sesgos estan incorporados en el diseno de los personajes.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion externa por parte de la comunidad.
- No se han publicado benchmarks, por lo que no hay evidencia objetiva de calidad frente a alternativas.

## Enlaces

- Hugging Face: https://huggingface.co/Zenryokukikai/zen-lipsync
- Repositorio del SDK: https://github.com/zenryokukikai/zen-lipsync
- Repositorio de avatares: https://github.com/zenryokukikai/zen-lipsync-avatars
- Documentacion del formato de avatar pack: https://github.com/zenryokukikai/zen-lipsync/blob/main/docs/AVATAR-PACK.md
- Sitio del autor: https://zenryokukikai.com
- Videos de demostracion: incluidos en la model card (enlaces a `github.com/user-attachments/assets/...` para Marine, Hashiro y Kikka)
