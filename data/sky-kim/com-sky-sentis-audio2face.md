# Sky-Kim/com.sky.sentis.audio2face

## Resumen

Sentis Audio2Face-3D (`com.sky.sentis.audio2face`) es un paquete de Unity que implementa animacion facial en el dispositivo a partir de audio, construido sobre Unity Sentis (`com.unity.ai.inference` 2.6.1). Se trata de un port no oficial de NVIDIA Audio2Face-3D v3.0, una red de difusion que predice movimiento facial a partir del habla, y convierte esa senal en 52 pesos de blendshapes ARKit a 60 fps. Lo desarrolla Sky-Kim y se distribuye como paquete instalable via Git URL.

La propuesta central es eliminar la dependencia del SDK de Audio2Face, CUDA, TensorRT y Python: la red se ejecuta dentro de Unity sobre GPUCompute o CPU, y el windowing del SDK, el post-procesado de piel y la resolucion de blendshapes ARKit estan reimplementados en C#. Incluye API de generacion por clip completo y API de streaming para microfono o chunks de TTS, con estado GRU transportado entre ventanas.

Es relevante para desarrolladores de videojuegos, experiencias XR y avatares digitales que necesitan lipsync de calidad en tiempo real sin infraestructura de servidor. El modelo base es un finetune de `nvidia/Audio2Face-3D-v3.0`, con pesos derivados bajo NVIDIA Open Model License y codigo MIT. El repositorio ocupa aproximadamente 0,7 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red de difusion (base NVIDIA Audio2Face-3D v3.0) con estado GRU entre ventanas; inferencia via Unity Sentis |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; ventanas de audio de 1 s cada 0,5 s, conservando 30 de 60 frames predichos |
| Tipos de cuantizacion | Float16 (archivo `.sentis` generado en build); no se documentan otras |
| Idiomas soportados | no disponible (depende del audio de entrada; el modelo predice movimiento facial, no texto) |
| Licencia | MIT (codigo) + NVIDIA Open Model License (pesos derivados) |
| Formato de pesos | `.sentis` (Unity Sentis), almacenado con Git LFS |
| Salida | 52 blendshapes ARKit a 60 fps, orden convertible a Apple Live Link Face |
| Identidades | Claire, James, Mark |
| Entrada de emocion | Vector de 10 valores (opcional, manual o via Audio2Emotion) |
| Requisitos de runtime | Unity 6 (probado en 6000.6.6f1), `com.unity.ai.inference` 2.6.1, git-lfs |
| Tamano del repo | 0,7 GB |

## Arquitectura y entrenamiento

El componente neuronal es una red de difusion heredada de NVIDIA Audio2Face-3D v3.0, que predice movimiento facial a partir de audio de habla. El paquete no reentrena el modelo: aplica un finetune/port sobre los pesos originales de NVIDIA y los exporta a formato `.sentis` para ejecucion en Unity Sentis. La inferencia se realiza con la Functional API de Sentis, dibujando el ruido de difusion en el dispositivo y leyendo de vuelta solo 30x78 floats por ventana, lo que reduce el trafico CPU-GPU.

El pipeline reproduce el esquema del SDK: ventanas de 1 segundo avanzando cada 0,5 segundos, conservando los 30 frames centrales de los 60 predichos, con el estado GRU propagado entre ventanas para mantener coherencia temporal. Sobre la salida de la red se aplica un post-procesado de piel (doble EMA de dos polos con mascara de cara inferior/superior) y una resolucion de blendshapes ARKit-52 con regularizacion L1/L2, temporal y de simetria, restriccion de caja [0,1] y metodo de conjunto activo para solucion exacta. No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de animacion facial a partir de audio de habla, con salida de 52 blendshapes ARKit a 60 fps.
- Generacion por clip completo (`A2FGenerator.GenerateAsync`) y streaming incremental (`A2FStream`) para microfono o chunks de TTS.
- Remuestreo interno de audio a 16 kHz mono mediante resampler de sinc ventana, aceptando cualquier tasa de entrada.
- Seleccion de identidad facial entre tres perfiles (Claire, James, Mark) con poses propias.
- Control de emocion mediante vector de 10 valores, manual o derivado del habla si se instala el paquete complementario `com.sky.sentis.audio2emotion`.
- Conversion de orden de blendshapes a Apple Live Link Face (compatible con NeuroSync).
- Reproduccion directa sobre `SkinnedMeshRenderer` cuyos nombres de blendshape terminen en los nombres ARKit (`jawOpen`, `ARKit_jawOpen`, `blendShape1.JawOpen`, etc.).
- Integracion con MetaHuman DNA rig a traves del paquete `metahuman-urp`, mapeando curvas ARKit a controles `CTRL_expressions`.
- Ejecucion on-device en GPUCompute o CPU, sin CUDA, TensorRT ni Python.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo audio-a-animacion, no un LLM.

## Casos de uso

- Avatares en tiempo real en videojuegos: el paquete permite alimentar un `SkinnedMeshRenderer` con blendshapes ARKit desde el microfono del jugador o desde dialogos pregrabados, con latencia de ventana de 0,5 s y sin servidor de inferencia.
- Lipsync de personajes no jugables (NPC) con voz sintetizada: la API de streaming acepta chunks de TTS a medida que llegan, de modo que la animacion facial se sincroniza con la reproduccion de audio sin esperar al clip completo.
- Aplicaciones de realidad extendida y videollamadas con avatares: al ejecutarse on-device en Unity, el pipeline es apto para dispositivos con GPU integrada y evita enviar audio a la nube.
- Produccion de animacion prerrenderizada: la generacion por clip completo (`GenerateAsync`) devuelve una matriz de frames que puede hornearse en animaciones para cinemáticas o trailers.
- Prototipado de MetaHuman en Unreal/Unity: el sample MetaHuman URP mapea las curvas ARKit a los controles de expresion del rig DNA, util para previsualizar actuacion facial sin captura de movimiento dedicada.
- Doctores virtuales o asistentes conversacionales con cara: combinando con un LLM y TTS, el paquete aporta la capa de animacion facial mientras el resto del stack gestiona el dialogo.
- Control de emocion en narrativa interactiva: la entrada de emocion de 10 valores permite que un sistema de juego module la expresion (por ejemplo, joy = 1 eleva `mouthSmile` aproximadamente 0,35; anger = 1 baja las cejas aproximadamente 0,58, medido sobre Claire con habla emocional).
- Integracion en pipelines de CI/CD de assets: el hook de build escribe un `.sentis` Float16 en `StreamingAssets/Audio2Face/` y lo elimina tras el build, lo que facilita automatizar la generacion de builds con el modelo incluido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente aporta medidas cualitativas del efecto de la emocion sobre blendshapes concretos (joy = 1 eleva `mouthSmile` aproximadamente 0,35; anger = 1 baja las cejas aproximadamente 0,58, sobre la identidad Claire con habla emocional). No se documentan latencias, throughput ni comparaciones numericas con otros sistemas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa 0,7 GB y el modelo se ejecuta en Float16, por lo que la huella en memoria es del orden de cientos de MB, aunque no se confirma en la documentacion.
- GPU recomendadas: no disponibles. El paquete declara ejecucion en GPUCompute o CPU dentro de Unity, sin requerir CUDA ni TensorRT.
- Cabe en GPU de consumo: si, segun la model card, al ejecutarse on-device en Unity sobre GPUCompute o CPU; no se especifican modelos concretos de GPU.
- Opciones de despliegue: Unity 6 con `com.unity.ai.inference` 2.6.1 y Unity Sentis; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput estimados: no disponibles. La ventana de streaming es de 1 s con avance de 0,5 s; con emocion derivada del habla la latencia de streaming crece hasta aproximadamente 2,7 s adicionales.

## Comparativa con modelos similares

| Modelo | Tipo | Salida | Contexto/ventana | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sentis Audio2Face-3D (este) | Red de difusion portada a Unity Sentis | 52 blendshapes ARKit a 60 fps | Ventanas de 1 s cada 0,5 s | MIT + NVIDIA Open Model License | Paquete Unity via Git URL |
| NVIDIA Audio2Face-3D v3.0 | Red de difusion original (SDK) | Movimiento facial / blendshapes | Ventanas gestionadas por el SDK | NVIDIA Open Model License | SDK NVIDIA, requiere CUDA/TensorRT/Python |
| NVIDIA Audio2Emotion v3.0 | Modelo complementario de emocion | Vector de emocion de 10 valores | no disponible | NVIDIA (gated, uso solo con Audio2Face) | Paquete separado `com.sky.sentis.audio2emotion` |
| Apple ARKit / Live Link Face | Ecosistema de blendshapes | 52 blendshapes ARKit | no aplica | Propietaria de Apple | Runtime de Apple; el paquete es compatible con su orden |

No se dispone de datos de rendimiento comparado (benchmarks) entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Es un port no oficial: el autor declara no estar afiliado ni respaldado por NVIDIA.
- El modelo no es un LLM: no soporta tool calling, agentes, razonamiento multi-paso ni generacion de texto; su unica funcion es audio a animacion facial.
- Solo tres identidades disponibles (Claire, James, Mark); no se documenta soporte para identidades personalizadas.
- La emocion derivada del habla requiere el paquete `com.sky.sentis.audio2emotion`, que esta sujeto al acuerdo de Audio2Emotion de NVIDIA, con uso limitado a Audio2Face y prohibicion de uso para reconocimiento de emociones; sin ese paquete, activar `audioEmotion` lanza un error.
- Con los valores por defecto de NVIDIA, el efecto de la emocion derivada del habla es sutil (aproximadamente 0,05 como maximo en habla TTS emocional).
- La latencia de streaming aumenta hasta aproximadamente 2,7 s cuando se usa emocion derivada del habla.
- Requiere Unity 6 (probado en 6000.6.6f1) y `com.unity.ai.inference` 2.6.1; versiones distintas no estan validadas.
- Requiere git-lfs instalado antes de que Unity resuelva el paquete.
- El sample MetaHuman solo compila si esta instalado `metahuman-urp`.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero la red de difusion puede producir movimientos faciales poco plausibles en audio ruidoso o fuera de dominio; no se documentan evaluaciones de robustez.
- Sesgos: no se documentan sesgos conocidos en la informacion disponible.
- Restricciones de licencia: los pesos son un modelo derivado bajo NVIDIA Open Model License, con condiciones adicionales respecto al codigo MIT; es necesario revisar `LICENSE.md` antes de uso comercial.
- No se documentan idiomas soportados ni evaluacion multilingue; el rendimiento puede variar segun el idioma del habla de entrada.

## Enlaces

- Hugging Face: https://huggingface.co/Sky-Kim/com.sky.sentis.audio2face
- Modelo base: https://huggingface.co/nvidia/Audio2Face-3D-v3.0
- Paquete complementario de emocion: https://huggingface.co/Sky-Kim/com.sky.sentis.audio2emotion
- Licencia (referenciada en la model card): `LICENSE.md` del repositorio
- Git LFS: https://git-lfs.com
