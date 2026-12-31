# SomeSong/Madior-1

## Resumen
Madior-1 es un modelo de lenguaje multimodal disperso (MoE) de unos 40.100 millones de parametros totales, con 12.000 millones activos por token, desarrollado por SomeSong. Se construye mediante "upcycling" disperso sobre el backbone Muse-Glimmer-1.5-30B de Meta Superintelligence Labs (29.600 millones de parametros densos mas un codificador de percepcion ViT-G/14) y esta especializado en graficos 3D en tiempo real: Three.js, WebGL2/GLSL, Python de Blender, ingenieria de software en Python y matematicas.

El repositorio, publicado el 31 de diciembre de 2026, corresponde a la implementacion de referencia v1.0: incluye `config.json`, `modeling_madior1.py` (implementacion PyTorch autocontenida con GQA, atencion con patron local/global, MoE top-2 de 24 expertos y cache KV), el conversor de upcycling y el script de entrenamiento FSDP2. Segun la model card, los pesos completos de 40B se producen en una campana de entrenamiento multi-nodo descrita en la propia ficha.

Su relevancia actual radica en que combina una ventana de contexto de 1M+ tokens con un coste por token cercano al de un modelo denso de tamano medio (12B activos), lo que permite sesiones agenticas largas de generacion de codigo grafico sin activar los 32.000 millones de parametros de feed-forward en cada paso. La licencia Apache 2.0 facilita su reutilizacion comercial, aunque el repositorio declara un tamano de 0,0 GB, por lo que los pesos reales no parecen estar disponibles en este momento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con MoE disperso (upcycling de Muse-Glimmer-1.5-30B), GQA 32:1, atencion con puerta, patron [Local, Local, Local, Global], RoPE theta = 500.000 en capas locales, mas codificador ViT-G/14 |
| Parametros totales | ~40,1B (38,3B de lenguaje + 1,8B de percepcion) |
| Parametros activos | 12,0B por token (6,2B de atencion/embeddings + 5,7B de feed-forward); 11,97B medidos con la configuracion de produccion |
| Longitud de contexto | 1M+ tokens |
| Tipos de cuantizacion | No disponible en la model card (la implementacion usa bfloat16 por defecto) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible (el repositorio incluye configuracion y codigo Python; el tamano declarado es 0,0 GB) |

Datos adicionales de arquitectura: 52 capas, dimension oculta 6656, vocabulario de 202.048 tokens, embedding ligado a `lm_head` (1,345B), atencion 4,906B, expertos compartidos 3,323B (52 x 1), expertos enrutados 28,708B (52 x 24) y pesos de router 8,3M. Modalidades: texto, imagen y video como entrada; texto como salida.

## Arquitectura y entrenamiento
Madior-1 conserva integramente el backbone de lenguaje de Muse-Glimmer-1.5-30B (bloques de atencion, embeddings, capas de normalizacion y el codificador de percepcion ViT-G/14 de 50 capas y anchura 1536) y sustituye las pilas densas de feed-forward por una mezcla dispersa de expertos. Cada una de las 52 capas incorpora 1 experto compartido siempre activo (63,9M de parametros por capa) y 24 expertos enrutados (23,0M por capa), con enrutamiento top-2 por token y una perdida auxiliar de equilibrio de carga. Los pesos del router se inicializan a partir de la proyeccion de salida del FFN denso original, de modo que la capa "upcycleada" arranca cerca del comportamiento de la base. La expansion neta es de +10,3B de parametros dispersos (FFN denso de 19,1B a MoE de 32,0B).

El repositorio incluye el conversor `scripts/upcycle_muse_glimmer.py` (experto compartido = FFN denso; expertos enrutados = copias con jitter; router inicializado desde la proyeccion densa) y `scripts/train_madior1.py`, con un bucle FSDP2 para cuatro etapas de entrenamiento. La implementacion `modeling_madior1.py` se ha verificado de extremo a extremo en CPU con una configuracion reducida: forward, backward, perdida auxiliar, equivalencia de prefill con cache KV (diferencia maxima 0,0), generacion codiciosa identica con y sin cache, gradient checkpointing y carga mediante `AutoModelForCausalLM.from_pretrained(..., trust_remote_code=True)`. No se detalla en la informacion disponible el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO.

## Capacidades
- Generacion de texto y razonamiento, con modo de pensamiento no documentado (no se mencionan etiquetas think en la model card).
- Codigo de graficos 3D en tiempo real: construccion de escenas Three.js (import maps, `WebGLRenderer`, `OrbitControls`, materiales PBR, sombras, post-procesado con `EffectComposer`, `UnrealBloomPass` y `OutputPass`, bucles de animacion con `setAnimationLoop`, carga de activos con `GLTFLoader`).
- Shaders WebGL2 y GLSL: vertex y fragment shaders, materiales personalizados, instancing, render targets y animacion consciente del presupuesto de fotograma.
- Python de Blender: geometria procedural con `bmesh`, modificadores (Bevel, Weighted Normal, Subdivision), materiales Principled BSDF, iluminacion de estudio, camaras, exportacion glTF 2.0 y renders en Cycles.
- Geometria procedural: perfiles extruidos, superficies loft, deformacion tumblehome, ruedas y piezas aerodinamicas parametricas.
- Ingenieria de software en Python, incluyendo empaquetado, codigo asincrono y pipelines de datos (la model card queda truncada en este punto).
- Matematicas como area de especializacion declarada.
- Entrada multimodal: texto, imagen y video entran al modelo mediante el codificador ViT-G/14; la salida es solo texto.
- Capacidad de contexto largo: 1M+ tokens, util para sesiones agenticas extensas.
- Soporte de tool calling, function calling y agentes multi-paso: no documentado de forma explicita en la informacion disponible.

## Casos de uso
- Generacion de escenas Three.js para prototipado web: el modelo emite codigo completo con configuracion de renderer, materiales PBR, luces y post-procesado, aprovechando su especializacion en APIs concretas de Three.js y su contexto de 1M+ tokens para mantener coherencia en proyectos con muchos ficheros.
- Autoría de shaders GLSL para aplicaciones WebGL2: generacion de vertex y fragment shaders, materiales personalizados y tecnicas de instancing, con animaciones ajustadas al presupuesto de fotograma.
- Automatizacion de pipelines de Blender: scripts de Python que construyen mallas procedurales con `bmesh`, aplican modificadores, asignan materiales Principled BSDF y exportan a glTF 2.0 para consumo en el navegador.
- Modelado parametrico y geometria procedimental: generacion de perfiles extruidos, superficies loft y piezas mecanicas parametricas (ruedas, componentes aerodinamicos) a partir de parametros numericos.
- Asistencia a desarrollo Python: tareas de empaquetado, codigo asincrono y pipelines de datos en sesiones largas, donde los 12B activos mantienen un coste por token contenido frente a un modelo denso de 40B.
- Tutoria y resolucion de problemas matematicos: la especializacion declarada en matematicas permite apoyar calculos de geometria, transformaciones y algebra necesarios en graficos por ordenador.
- Analisis de material visual de entrada: al aceptar imagenes y video, el modelo puede recibir capturas de una escena renderizada o de un plano de referencia y devolver codigo o ajustes de shader asociados (la calidad concreta en esta tarea no esta documentada).

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explicita. Como referencia de calculo, con 12,0B parametros activos y bfloat16, el peso activado por paso ronda los 24 GB, aunque los 40,1B totales del checkpoint implican del orden de 80 GB en bfloat16 si se cargan completos en memoria; la model card no confirma estas cifras ni el particionado previsto.
- GPU recomendadas: no disponible. Por volumen de memoria del checkpoint completo en bfloat16, el despliegue encaja en nodos multi-GPU de clase A100 80 GB o H100 80 GB; no hay datos oficiales.
- GPU de consumo: no disponible. Con 40,1B totales, una RTX 4090 de 24 GB no podria alojar el modelo en bfloat16; se requeriria cuantizacion agresiva o descarga de expertos, y no hay informacion sobre si existe soporte para ello.
- Opciones de despliegue: la model card solo documenta transformers con `trust_remote_code=True` y `dtype="bfloat16"`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, y el formato de pesos no esta declarado.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros totales | Activos | Contexto | Modalidades | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Madior-1 | ~40,1B | 12,0B | 1M+ | Texto, imagen y video a texto | Apache 2.0 | Codigo y configuracion en HF; repo de 0,0 GB, pesos no presentes |
| Muse-Glimmer-1.5-30B (base) | 29,6B densos + codificador | 29,6B densos | 1M+ (heredado) | Texto, imagen y video a texto | Apache 2.0 | Modelo base de Meta |
| Alternativas de 30-40B MoE de proposito general | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |
| Modelos especializados en Three.js/GLSL | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparacion directa solo es posible frente a su modelo base: Madior-1 amplia la capacidad de feed-forward en 10,3B de parametros dispersos manteniendo 12,0B activos, mientras que el base activa sus 29,6B en cada token. No hay datos de rendimiento comparativo publicado.

## Limitaciones y advertencias
- Estado del artefacto: el repositorio es la implementacion de referencia v1.0; segun la model card, los pesos de 40B se producen en la campana de entrenamiento multi-nodo descrita, y el tamano declarado del repo es 0,0 GB, por lo que no se puede verificar que los pesos esten publicados.
- Ausencia total de benchmarks: no hay resultados de MMLU, HumanEval, GSM8K ni de tareas especificas de Three.js, GLSL o Blender, por lo que las capacidades declaradas no estan cuantificadas.
- Idiomas: no se especifica el conjunto de idiomas soportados; no se puede asumir un rendimiento fiable en castellano.
- Riesgo de alucinacion: como cualquier modelo de lenguaje, puede generar APIs inexistentes de Three.js, funciones de `bpy` erroneas o identidades matematicas falsas; el codigo generado requiere validacion y ejecucion de pruebas.
- Sesgos: no se documenta el dataset de entrenamiento ni analisis de sesgos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base y el codigo personalizado (`trust_remote_code=True`) implican ejecutar codigo del autor; conviene auditar `modeling_madior1.py` antes de desplegarlo en produccion.
- Dependencia de codigo remoto: la carga exige `trust_remote_code=True`, con el riesgo de seguridad asociado.
- Documentacion incompleta: la model card se trunca en la seccion de ingenieria de software y no detalla cuantizaciones, formato de pesos, tool calling ni datos de entrenamiento.
- Ventana de contexto: aunque se declara 1M+ tokens, no hay mediciones publicadas de calidad en contextos largos ni de degradacion con la distancia.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/SomeSong/Madior-1
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Repositorio con implementacion y scripts: `modeling_madior1.py`, `scripts/upcycle_muse_glimmer.py` y `scripts/train_madior1.py` dentro del repositorio de Hugging Face citado arriba
- Paper, blog, demo o repositorio adicionales: no disponibles en la informacion proporcionada
