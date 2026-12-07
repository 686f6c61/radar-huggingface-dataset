# skyenyg/stepchart

## Resumen

stepchart es un conjunto de modelos de aprendizaje automatico desarrollado por SkyeNygaard (usuario de Hugging Face `skyenyg`) que genera automaticamente tablas de pasos (stepcharts) para juegos de ritmo como Dance Dance Revolution (DDR) y StepMania. El sistema transforma audio de cualquier cancion en secuencias de flechas jugables de niveles 1 a 19, un problema historicamente resuelto de forma manual por disenadores de niveles.

El repositorio contiene cinco "escritores de ritmo" (rhythm writers) entrenados con estilos distintos (Classic, Breather, Steady, Flow, Smooth), un modelo de flechas (`a6s`), una tabla de duraciones de freeze (`h1.npz`) y una copia exportada a ONNX del rastreador de beats "Beat This!" small0. Los pesos se distribuyen tanto en formato PyTorch (`.pt` y `.npz`) para la aplicacion local como en ONNX para la version web.

El modelo se entreno con aproximadamente 11.700 canciones y 38.000 charts provenientes de packs de StepMania Online (DDR arcade y home, ITG y packs comunitarios), con unas 1.150 canciones reservadas para test. El repositorio ocupa 0,3 GB y se distribuye bajo licencia MIT, lo que permite uso comercial y modificacion. Es relevante porque automatiza una tarea creativa costosa y especifica del dominio, con inferencia ligera que cabe en navegador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (redes neuronales especificas por componente; escritores de ritmo y modelo de flechas) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (exportacion ONNX para web, PyTorch nativo para local) |
| Idiomas soportados | no disponible (modelo de audio, independiente del idioma) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`best.pt`, `.npz`) y ONNX (`web/models/`) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna de las redes. El sistema se compone de varios modulos especializados: cinco escritores de ritmo independientes (`f10d` Classic, `f11` Breather, `f13` Steady, `f14` Flow, `f16` Smooth), cada uno con su checkpoint `best.pt` y `writer.npz`; un modelo de generacion de flechas `a6s`; una tabla de longitudes de freeze `h1.npz`; y ficheros de configuracion `meta.json` (uno por escritor). La extraccion de beats se delega en "Beat This!" small0 (Foscarin, Schluter, Widmer, 2024), un rastreador de beats preentrenado del Institute of Computational Perception de la JKU Linz, reexportado a ONNX.

El entrenamiento utilizo aproximadamente 11.700 canciones y 38.000 charts de packs de StepMania Online, incluyendo DDR arcade y home, ITG y packs comunitarios, con unas 1.150 canciones en el conjunto de test. No se especifica el numero de tokens, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO. La innovacion principal es la descomposicion en multiples escritores con estilos diferenciados y la exportacion a ONNX para inferencia en navegador sin instalacion.

## Capacidades

- Generacion automatica de stepcharts para DDR y StepMania a partir de audio de cualquier cancion.
- Cobertura de niveles de dificultad 1 a 19.
- Cinco estilos de escritura diferenciados: Classic, Breather, Steady, Flow y Smooth.
- Generacion de flechas mediante el modelo `a6s` y calculo de duraciones de freeze mediante `h1.npz`.
- Rastreo de beats integrado mediante Beat This! small0 exportado a ONNX.
- Inferencia en navegador mediante ONNX, sin instalacion.
- Ejecucion local mediante aplicacion Python (`src/app.py`, `src/generate.py`).
- No se documentan capacidades de texto, codigo, vision, tool calling, agentes ni multilingues; es un modelo exclusivamente de audio y dominio musical.

## Casos de uso

- Generacion de charts para DDR/StepMania: el modelo convierte cualquier cancion en una tabla de pasos jugable de nivel 1 a 19, adecuado para jugadores que quieren contenido nuevo sin disenar manualmente.
- Prototipado rapido de niveles para disenadores: un disenador puede generar una base con el escritor Classic y refinarla manualmente, reduciendo el tiempo inicial de creacion.
- Creacion de contenido para comunidades de ritmo: los packs comunitarios pueden nutrirse de charts generados automaticamente para canciones sin chart oficial.
- Aplicacion web interactiva: la version ONNX permite probar la generacion en el navegador (stepchart.pages.dev) sin instalar dependencias, util para demos y evaluacion rapida.
- Investigacion en generacion musical condicionada: el modelo sirve como caso de estudio de generacion de secuencias estructuradas a partir de audio, con multiples estilos y niveles de dificultad controlables.
- Personalizacion por estilo: los cinco escritores permiten elegir el caracter del chart (mas clasico, mas fluido, con pausas) segun el tipo de cancion o el publico objetivo.
- Integracion en pipelines locales: mediante la aplicacion Python y los checkpoints PyTorch, se puede automatizar la generacion por lotes de charts para una biblioteca musical.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamano del repo (0,3 GB) sugiere que los pesos completos caben holgadamente en GPU consumer, pero no se especifica.
- GPU recomendadas: no disponible.
- Cabe en GPU consumer: probablemente si, dado el tamano reducido de los pesos, aunque no se confirma.
- Opciones de despliegue: aplicacion Python local (`src/app.py`) con PyTorch; navegador mediante ONNX (`web/models/`); descarga via `huggingface_hub`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables de generacion automatica de stepcharts para DDR/StepMania.

## Limitaciones y advertencias

- Los datos de entrenamiento (canciones y charts) pertenecen a sus autores y no se incluyen en el repositorio; solo se distribuyen los pesos y el codigo.
- La calidad de los charts generados no esta cuantificada con metricas publicas; no hay benchmarks ni evaluacion objetiva disponible.
- El modelo esta especializado exclusivamente en audio y juegos de ritmo; no soporta texto, codigo, vision ni otras tareas.
- No se documentan sesgos, riesgos de alucinacion ni limitaciones de contexto o idioma, aunque al ser un modelo de audio el idioma no aplica directamente.
- La licencia MIT permite uso comercial, pero el uso de los pesos no exime de respetar los derechos de las canciones y charts originales empleados en el entrenamiento.
- El rastreador de beats Beat This! tiene su propia licencia MIT y aviso incluido en `LICENSE-beat_this.txt`; debe conservarse.
- No se especifican requisitos minimos de hardware ni latencias, lo que dificulta planificar despliegues en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/skyenyg/stepchart
- Repositorio GitHub: https://github.com/SkyeNygaard/stepchart
- Demo web: https://stepchart.pages.dev
- Beat This! (rastreador de beats): https://github.com/CPJKU/beat_this
