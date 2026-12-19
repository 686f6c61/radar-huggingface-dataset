# OpenDeaf/OpenDeaf1-VAE-10M

## Resumen

OpenDeaf1-VAE-10M es un autoencoder variacional (VAE) de movimiento 3D de 10 millones de parametros, desarrollado por OpenDeaf, que actua como codec de cinematica de lengua de signos. Comprime y decodifica movimiento expresivo completo entre un espacio latente continuo de 112 dimensiones y animacion de personaje 3D a 30 FPS: rotaciones 6D (rot6d) de un esqueleto de 55 huesos (torso, brazos y cadenas articuladas de dedos), 52 blendshapes faciales ARKit y trayectoria de raiz (root_xyz).

El modelo se exporta como paquete CoreML (`MotionVAEDecode.mlpackage`, 20,5 MB en FLOAT32) y decodifica 90 fotogramas (3,0 segundos a 30 FPS) en 6,17 ms en Apple Silicon. Su relevancia radica en que sirve de pieza de decodificacion dentro de una pipeline mayor de generacion de lengua de signos de Hong Kong (HKSL): el modelo de movimiento OpenDeaf1-Motion-32M-Fast produce los latentes de 112 dimensiones y este VAE los convierte en cinematica reproducible en motores como Blender, VRM o RealityKit.

La validacion perceptual por parte de la comunidad sorda esta explicitamente marcada como pendiente (`human_or_deaf_validation: false`), por lo que la ficha debe leerse como una herramienta tecnica verificada en paridad numerica, no en calidad linguistica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VAE de movimiento 3D con decodificador desacoplado en 6 grupos cinematicos |
| Parametros totales | 9.696.205 (10M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana temporal de 90 fotogramas = 3,0 s a 30 FPS en la verificacion publicada) |
| Tipos de cuantizacion | no disponible; el artefacto CoreML usa FLOAT32 |
| Idiomas soportados | yue (cantonés), zh (chino), en (ingles) |
| Licencia | apache-2.0-code-with-upstream-dataset-provenance (codigo Apache-2.0 con procedencia de datasets upstream) |
| Formato de pesos | CoreML (`MotionVAEDecode.mlpackage`), safetensors en el repo del Hub |

## Arquitectura y entrenamiento

El decodificador se organiza en seis grupos cinematicos desacoplados: (1) trayectoria de raiz (`root_xyz`), (2) orientacion de columna, torso y cabeza, (3) brazo y muneca izquierdos en rot6d, (4) brazo y muneca derechos en rot6d, (5) dedos articulados izquierdo y derecho en rot6d sobre 55 huesos, y (6) 52 blendshapes faciales ARKit (cejas, mirada, articulacion labial). La entrada es un tensor de latentes continuos de forma `(1, T, 112)` y la salida son tres tensores: `root_xyz` de forma `(1, T, 3)`, `rot6d` de forma `(1, T, 55, 6)` y `face_weights` de forma `(1, T, 52)`.

No se detalla en la informacion disponible el numero de tokens de entrenamiento ni si hubo RLHF o DPO; el modelo es un codec generativo, no un modelo de lenguaje, por lo que esos terminos no aplican directamente. Si se documenta que el entrenamiento del codec utiliza datasets upstream de lengua de signos 3D con licencias propias (por ejemplo, CC BY-NC 4.0 para SignVerse-2M).

Dos correcciones tecnicas de ingenieria en la exportacion a CoreML son destacables: el decodificador fuerza computo FLOAT32 para que la ortonormalizacion Gram-Schmidt / Rodrigues de las rotaciones 6D de los dedos no desborde a NaN, y se eliminaron entradas de slice de longitud cero en el grafo FX de PyTorch 2.16 para que el operador MIL `slice_by_index` de CoreML no infle los 52 blendshapes faciales a 53.

## Capacidades

- Codificacion y decodificacion de movimiento 3D expresivo de lengua de signos entre latentes de 112 dimensiones y cinematica de 55 huesos.
- Salida de rotaciones 6D (`rot6d`) por hueso, trayectoria de raiz (`root_xyz`) y 52 blendshapes faciales ARKit con forma exacta `(1, T, 52)`.
- Reproduccion a 30 FPS en formato binario `.od3m`, compatible con rigs de Blender, VRM y RealityKit.
- Ejecucion nativa en Apple Silicon mediante CoreML con computo FLOAT32 y paridad numerica verificada frente a PyTorch.
- Integracion con el modelo de generacion OpenDeaf1-Motion-32M-Fast (CFM) para generacion end-to-end; con ese modelo se reporta autopenetracion de 0,0 mm.
- No es un modelo de lenguaje: no soporta generacion de texto, tool calling, agentes ni razonamiento multi-paso. Los idiomas declarados (yue, zh, en) se refieren al contexto linguistico de los datos de lengua de signos, no a capacidades de texto.

## Casos de uso

- Animacion de avatares signantes en tiempo real: el decodificador convierte latentes de 112 dimensiones en cinematica de 55 huesos y 52 blendshapes en 6,17 ms para 90 fotogramas, lo que permite renderizar avatares en VRM o RealityKit con latencia inferior a un fotograma a 30 FPS.
- Generacion de clips de lengua de signos de Hong Kong (HKSL) en pipelines de investigacion: acoplado a OpenDeaf1-Motion-32M-Fast, permite sintetizar clips de 3 segundos con movimiento de dedos, torso y gramatica facial para estudios de accesibilidad.
- Prototipado de interfaces de accesibilidad en macOS e iOS: al estar exportado como paquete CoreML, se integra en aplicaciones nativas de Apple Silicon sin dependencias de PyTorch en produccion.
- Evaluacion y comparacion de codecs de movimiento: su espacio latente continuo de 112 dimensiones y su paridad numerica documentada lo hacen util como referencia para medir otros codecs de cinematica signada.
- Reconstruccion de capturas de movimiento en formato `.od3m`: permite almacenar y transmitir clips de lengua de signos como flujos binarios compactos y decodificarlos a cinematica completa.
- Investigacion en gramatica facial de lengua de signos: los 52 canales ARKit con forma exacta permiten aislar y analizar componentes no manuales (cejas, mirada, articulacion labial) en corpus anotados.
- Integracion en herramientas de creacion 3D: exportacion de clips decodificados a Blender para retargeting sobre rigs personalizados de 55 huesos.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index de la model card (tarea: paridad numerica CoreML FP32 en Apple Silicon, 90 fotogramas; todos marcados como `verified: false`):

| Metrica | Valor |
|---|---|
| Root XYZ Max Abs Diff | 0,000058 (5,8e-5) |
| 55-Bone rot6d Max Abs Diff | 0,008 |
| 52 ARKit Blendshapes Max Abs Diff | 0,00039 (3,9e-4) |
| CoreML Decode Latency (90 frames, ms) | 6,17 |
| End-to-End Self-Penetration (con 32M CFM) | 0,0 mm |
| NaN en decodificacion | 0 |

No se han publicado resultados de benchmarks de calidad linguistica o perceptual en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el artefacto CoreML ocupa 20,5 MB en FLOAT32; con 10M de parametros la huella de memoria es minima (del orden de decenas de MB incluyendo buffers de activacion para 90 fotogramas).
- GPU recomendadas: Apple Silicon (M-series) para ejecucion CoreML nativa; el modelo no esta pensado para GPU NVIDIA en su formato publicado.
- Cabe en cualquier GPU consumer moderna y en Apple Silicon de gama base; no requiere aceleradores de datacenter.
- Opciones de despliegue: CoreML (`coremltools`) en macOS/iOS, SDK Python `opendeaf` (`OpenDeafModel.load_vae`), y exportacion a otros runtimes no documentada en la informacion disponible.
- Latencia y throughput: 6,17 ms para decodificar 90 fotogramas (3,0 s de clip a 30 FPS) en Apple Silicon con CoreML FLOAT32, segun el autor.

## Comparativa con modelos similares

No se han identificado en la informacion disponible modelos comparables de codec de movimiento 3D para lengua de signos con espacio latente continuo, esqueleto de 55 huesos y blendshapes ARKit. La comparativa con alternativas queda como no disponible.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| OpenDeaf1-VAE-10M | 10M | no disponible (ventana de 90 fotogramas en la verificacion) | Apache-2.0 con procedencia de datasets upstream | Hugging Face, CoreML |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Validacion humana pendiente: la model card declara explicitamente `human_or_deaf_validation: false`; la paridad numerica esta verificada, pero no la calidad perceptual de las configuraciones de mano y la gramatica facial decodificadas.
- Precision de curvatura de dedos: la precision de la flexion de dedos relativa a la muneca en configuraciones de mano densas sigue en refinamiento con retroalimentacion de signantes nativos de Hong Kong.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero el decodificador puede producir poses plausibles pero linguisticamente incorrectas si los latentes de entrada estan fuera de distribucion.
- Restricciones de licencia: el codigo, el formato `.od3m` y las herramientas de exportacion CoreML son Apache-2.0, pero los pesos preentrenados derivan de datasets upstream con licencias propias (por ejemplo, CC BY-NC 4.0 para SignVerse-2M); es necesario revisar el manifiesto de procedencia por item antes de redistribuir los pesos con fines comerciales.
- Dependencia de plataforma: el artefacto publicado es CoreML FLOAT32 para Apple Silicon; no se documenta soporte para otros runtimes en la informacion disponible.
- Cobertura linguistica: los datos se centran en lengua de signos de Hong Kong (HKSL) con contexto yue, zh y en; no hay evidencia de generalizacion a otras lenguas de signos.
- Metadatos de verificacion: las metricas del model-index figuran como no verificadas (`verified: false`), por lo que deben tratarse como declaraciones del autor.

## Enlaces

- Hugging Face: https://huggingface.co/OpenDeaf/OpenDeaf1-VAE-10M
- Evaluacion abierta de la comunidad sorda: https://opendeaf.ai/eval/
- Guardrails y licencia: https://opendeaf.ai/enterprise/#guardrails
