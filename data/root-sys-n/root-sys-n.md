# root-sys-n/root-sys-n

## Resumen

`root-sys-n/root-sys-n` es una ficha de perfil publicada en Hugging Face por el laboratorio independiente Mima Lab, no un modelo de lenguaje con pesos descargables. El repositorio actúa como indice o pagina de presentacion del proyecto: agrupa en una sola model card la lista de modelos, demos y benchmarks del laboratorio, y se etiqueta con los tags `mima`, `turkish`, `small-language-model` y `profile`. La licencia declarada es Apache 2.0.

El laboratorio se define como un grupo de investigacion independiente centrado en modelos de lenguaje pequenos y rapidos, con enfoque principal en turco, en el rango de 15M a 250M de parametros, junto con motores de inferencia propios para CPU y GPU y evaluacion competitiva abierta. La model card enumera cuatro artefactos: Mima 3.5 25M (chat en turco puro, BPE de 20K en turco, arquitectura SwiGLU "hourglass"), Mima 2 Photon 15M (modelo ligero para navegador y edge, BPE de 16K en turco), Mima 3 C Engine (motor de inferencia en C11 con AVX2 y cuantizacion Q8) y Mima Bilge 9B LoRA (adaptador LoRA de persona y chat sobre un modelo de 9B).

Su relevancia actual es limitada pero concreta: documenta una linea de trabajo poco comun en modelos de menos de 100M orientados a un unico idioma, con infraestructura de evaluacion propia (Mima Arena Bench TR, 80 items verificados en turco, licencia CC-BY-4.0) y un motor de inferencia escrito en C. El repositorio no contiene informacion sobre parametros del propio `root-sys-n` como modelo, ni pesos, ni pipeline de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica: el repositorio es una ficha de perfil, no un modelo |
| Parametros totales | No disponible (el perfil no define un modelo propio) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible para el perfil; el laboratorio menciona Q8 en su motor Mima 3 C Engine |
| Idiomas soportados | Turkisch como foco declarado del laboratorio; no hay lista de idiomas en el perfil |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible (no se publican pesos en este repositorio) |

## Arquitectura y entrenamiento

El repositorio `root-sys-n/root-sys-n` no describe una arquitectura de red neuronal propia ni un proceso de entrenamiento asociado a este ID. Su contenido es una model card de tipo perfil que indexa los proyectos del laboratorio. La informacion arquitectonica disponible corresponde a los modelos referenciados en esa tabla y no a este repositorio:

- Mima 3.5 25M: 25M de parametros, tokenizador BPE de 20K en turco, arquitectura descrita como "hourglass SwiGLU", orientada a chat en turco puro.
- Mima 2 Photon 15M: 15M de parametros, BPE de 16K en turco, orientado a navegador y dispositivos edge.
- Mima 3 C Engine: motor de inferencia en C11 con optimizaciones AVX2 y cuantizacion Q8.
- Mima Bilge 9B LoRA: adaptador LoRA de persona y chat sobre un modelo base de 9B no identificado en la informacion disponible.

La seccion de investigacion activa menciona Mima 4 Omni (TR+EN) con GQA, ShortConv(k=4), "LOTUS Neuralese" y un BPE factorizado y atado de 32K. No se indica numero de tokens de entrenamiento, composicion del dataset ni si se emplearon tecnicas de RLHF o DPO en ninguno de los modelos listados.

## Capacidades

- El repositorio `root-sys-n/root-sys-n` no expone capacidades de inferencia propias: es un indice de perfil.
- Segun la model card, el laboratorio trabaja en generacion de texto y chat en turco con modelos pequenos (15M-250M).
- Mima 3.5 25M se presenta como modelo de chat en turco puro.
- Mima 2 Photon 15M se presenta como modelo ligero para navegador y edge.
- Mima 3 C Engine proporciona inferencia en C11 con AVX2 y Q8, lo que habilita despliegue en CPU.
- Mima Bilge 9B LoRA se presenta como adaptador de persona y chat para un modelo de 9B.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento en la informacion disponible.
- No se documenta capacidad multilingue: el enfoque declarado es turco, con un futuro Mima 4 Omni TR+EN.

## Casos de uso

- Evaluacion de modelos pequenos en turco: el laboratorio publica Mima Arena Bench TR (80 items verificados, CC-BY-4.0) con dos modos de Elo (Speed + Accuracy y Accuracy Only), util para comparar modelos de menos de 100M en ese idioma.
- Despliegue en navegador o dispositivos edge: Mima 2 Photon 15M, con BPE de 16K en turco y 15M de parametros, esta pensado para entornos con memoria muy limitada donde no cabe un modelo de miles de millones de parametros.
- Chat en turco en CPU: Mima 3.5 25M, junto con el motor Mima 3 C Engine en C11 con AVX2 y Q8, permite ejecutar inferencia sin GPU en equipos de escritorio o servidores modestos.
- Personalizacion de un modelo de 9B: Mima Bilge 9B LoRA permite aplicar un adaptador de persona y chat sobre un modelo base de 9B sin reentrenar el modelo completo.
- Investigacion sobre tokenizacion turca: los BPE de 20K y 16K en turco y el BPE factorizado y atado de 32K de Mima 4 Omni son puntos de partida para estudiar el impacto del tokenizador en idiomas de morfologia rica.
- Benchmarking competitivo abierto: Mima Arena Bench TR y Mima Eval TR permiten a terceros reproducir comparativas de modelos pequenos en turco con conjuntos de evaluacion publicos.
- Prototipado de motores de inferencia: Mima 3 C Engine sirve como referencia para implementar kernels AVX2 y cuantizacion Q8 en C11 fuera de los runtimes habituales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card menciona la existencia de Mima Arena Bench TR (v0.1.0, 80 items verificados en turco, CC-BY-4.0) y Mima Eval TR, pero no incluye puntuaciones ni tablas de resultados para ninguno de los modelos listados.

## Requisitos de hardware

- El repositorio `root-sys-n/root-sys-n` no publica pesos, por lo que no tiene requisitos de hardware propios.
- Para los modelos referenciados en la model card, el rango declarado es de 15M a 250M de parametros, lo que en cuantizacion Q8 situa la huella de pesos en el orden de decenas a unos cientos de MB; no se proporcionan cifras exactas de VRAM.
- Mima 2 Photon 15M esta orientado a navegador y edge, lo que sugiere ejecucion en CPU o en GPUs integradas; no se especifican modelos de GPU concretos.
- Mima 3 C Engine soporta AVX2 y Q8, lo que permite despliegue en CPU x86-64 sin GPU.
- Mima Bilge 9B LoRA requiere cargar un modelo base de 9B, cuyo requisito de VRAM no se detalla en la informacion disponible.
- No se indican opciones de despliegue concretas (vLLM, llama.cpp, Ollama, TGI) ni latencias o throughput estimados.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de otros autores ni datos de rendimiento que permitan establecer una comparativa. Dentro del propio laboratorio, la model card lista cuatro artefactos de naturaleza distinta (dos modelos de 25M y 15M, un motor de inferencia en C11 y un adaptador LoRA de 9B), por lo que no son directamente comparables entre si.

## Limitaciones y advertencias

- El repositorio `root-sys-n/root-sys-n` es una ficha de perfil, no un modelo: no contiene pesos, configuracion de inferencia ni pipeline declarado. No debe tratarse como un modelo descargable.
- No hay informacion sobre sesgos del modelo, riesgo de alucinacion ni limitaciones de contexto o idioma, porque no se describe un modelo concreto en este repositorio.
- El enfoque declarado es turco; no se documenta soporte de castellano ni de otros idiomas.
- La licencia Apache 2.0 se aplica al repositorio de perfil; las licencias de los modelos referenciados (Mima 3.5 25M, Mima 2 Photon 15M, Mima 3 C Engine, Mima Bilge 9B LoRA) no se detallan en la informacion disponible y deben verificarse en cada repositorio.
- El modelo base sobre el que se aplica Mima Bilge 9B LoRA no se identifica, lo que impide evaluar sus restricciones de licencia y sus requisitos de hardware.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado el 2026-12-20, lo que indica que no hay validacion externa publicada.
- Los resultados de busqueda web proporcionados no estan relacionados con el modelo (corresponden a una aplicacion de chat llamada Root y a un juego de mesa homonimo); no aportan informacion tecnica utilizable.

## Enlaces

- Repositorio de perfil en Hugging Face: https://huggingface.co/root-sys-n/root-sys-n
- Mima 3.5 25M: https://huggingface.co/root-sys-n/Mima-3.5-25M
- Mima 2 Photon 15M: https://huggingface.co/root-sys-n/Mima-2-Photon-15m
- Mima 3 C Engine: https://huggingface.co/root-sys-n/Mima-3-C-Engine
- Mima Bilge 9B LoRA: https://huggingface.co/root-sys-n/Mima-Bilge-9B-LoRA
- Demo de chat (Space): https://huggingface.co/spaces/root-sys-n/Mima-Chat
- Benchmark Mima Arena Bench TR: https://huggingface.co/datasets/root-sys-n/Mima-Arena-Bench-TR
- Suite de evaluacion Mima Eval TR: https://huggingface.co/datasets/root-sys-n/Mima-Eval-TR
