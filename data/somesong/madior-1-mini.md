# SomeSong/Madior-1-Mini

## Resumen
Madior-1-Mini es un checkpoint de tipo sparse Mixture-of-Experts (MoE) publicado por el usuario SomeSong, con 2,716 mil millones de parámetros totales y 899 millones activos por token. Se presenta como la version ejecutable a escala GB de la arquitectura Madior-1, orientada a generacion de texto, codigo y, de forma destacada, generacion de escenas web con Three.js/WebGL y activos de Blender.

El modelo usa 40 bloques con atencion deslizante de ventana 128, 24 expertos enrutados con top-2 y un experto compartido siempre activo, con embeddings ligados de vocabulario 151.936 y hasta 32.768 posiciones. Los pesos se distribuyen en seis shards safetensors en bfloat16 (5,42 GB), lo que facilita su ejecucion en hardware de consumo o servidores modestos.

Su relevancia radica en que no es un stub de arquitectura: el checkpoint se reconstruye a partir del modelo denso entrenado Genix-1.1-looped v2 (80,3M parametros entrenables, 1.904 ejemplos supervisados de HTML completo, perdida de validacion 0,3936) mediante un proceso de warm-start y upcycling a MoE. La similitud coseno medida frente al modelo denso es de 0,9809 con un error L2 relativo de 0,2006, por lo que el modelo parte de una funcion entrenada real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Madior-1 sparse MoE (`modeling_madior1.py`), 40 bloques de atencion deslizante (ventana 128) |
| Parametros totales | 2,715,801,512 (2,716B) |
| Parametros activos | 0,899B por token |
| Longitud de contexto | 32.768 posiciones maximas; cache KV de codigo de 8.192 |
| Tipos de cuantizacion | no disponible (solo pesos bfloat16 en el repositorio) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (6 shards, bfloat16, 5,42 GB) |

Detalles adicionales de arquitectura: hidden size 896, atencion con 14 cabezas query y 2 KV, head dim 64, salida con gating y RoPE con theta 1e6; 24 expertos enrutados con top-2, despacho con capacity batching e intermedio 768; 1 experto compartido siempre activo de intermedio 4.864; enrutamiento con perdida auxiliar de balanceo Switch y z-loss de ST-MoE, con puerta de salida sigmoide; vocabulario de 151.936 con embeddings ligados.

## Arquitectura y entrenamiento
La arquitectura combina atencion deslizante por bloques (ventana de 128 tokens) con una capa MoE dispersa: cada token activa 2 de los 24 expertos enrutados mas el experto compartido siempre activo. El enrutador usa una puerta sigmoide con perdida auxiliar de balanceo Switch y z-loss de ST-MoE para evitar colapso de expertos. La atencion emplea GQA con 14 cabezas query y 2 KV, RoPE con theta de 1e6 y salida con gating.

El proceso de entrenamiento parte de Genix-1.1-looped v2, un modelo denso y "looped" de 80,3M parametros entrenable sobre 1.904 ejemplos supervisados de HTML completo, con perdida de validacion de 0,3936. El script `scripts/build_madior1_mini.py` pliega los deltas LoRA fusionados en cada proyeccion lineal y mapea un bucle completo de 40 bloques densos al layout MoE: los embeddings, layer norms, proyecciones y sesgos de atencion y las escalas residuales ReZero se copian directamente; el experto compartido recibe el FFN denso completo (4.864 unidades intermedias); y los 24 expertos enrutados se inicializan con residuales finos escalonados al 2% de magnitud, con filas de enrutador alineadas a sus direcciones de proyeccion descendente. No se documenta uso de RLHF o DPO.

## Capacidades
- Generacion de texto conversacional en ingles.
- Generacion de codigo, con enfasis declarado en HTML completo, Three.js, WebGL y activos o escenas de Blender.
- Generacion de 3D y escenas web ejecutables (escenas Three.js/WebGL, activos `.blend`/`.glb` en el proyecto asociado).
- Razonamiento multi-paso limitado por el tamano del modelo (0,899B de parametros activos).
- Soporte de tool calling / function calling: no disponible en la informacion.
- Soporte de agentes: no disponible en la informacion.
- Capacidades multilingues: solo ingles.
- Vision y audio: no disponibles.

## Casos de uso
- Generacion de escenas Three.js/WebGL: el modelo esta especializado en producir archivos HTML completos con renderizado 3D (por ejemplo, un coche con animacion de camara), adecuado para prototipado rapido de demos interactivas en el navegador.
- Creacion de activos y scripts para Blender: puede generar scripts de Python orientados a construccion de modelos y escenas, utiles para automatizar pipelines de artistas tecnicos.
- Educacion y formacion en graficos 3D: al responder en ingles y generar codigo HTML ejecutable, sirve como asistente de aprendizaje para estudiar WebGL y Three.js en un entorno local sin dependencias de la nube.
- Generacion de componentes web autocontenidos: su vocabulario de 151.936 y el entrenamiento sobre HTML completo permiten producir componentes de una sola pagina listos para pegar en un proyecto.
- Prototipado de interfaces y demos 3D en local: con 5,42 GB en bf16 y 0,899B activos, es viable ejecutarlo en una estacion de trabajo con GPU de gama media para iterar sin coste de API.
- Base para investigacion en MoE y upcycling: al documentarse el proceso de conversion denso-a-MoE y publicarse las herramientas, resulta util como punto de partida para estudiar inicializacion de expertos y balanceo de enrutadores.
- Fine-tuning de tareas especificas de generacion de codigo: el checkpoint admite entrenamiento adicional segun la model card, y su licencia Apache 2.0 permite adaptarlo a dominios concretos.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. Los unicos datos cuantitativos son la similitud coseno de 0,9809 y el error L2 relativo de 0,2006 frente al modelo denso de origen, asi como la perdida de validacion de 0,3936 del modelo denso Genix-1.1-looped v2.

## Requisitos de hardware
- VRAM estimada en bf16: aproximadamente 5,4 GB de pesos mas el coste de la cache KV (contexto maximo de 32.768 posiciones; la model card indica una cache KV de codigo de 8.192).
- GPU recomendadas: cualquier GPU con al menos 8-12 GB de VRAM para inferencia en bf16 o fp16; en el entorno profesional encajan A10G, L4, A100, H100 y RTX 4090/3090.
- GPU de consumo: cabe en tarjetas de 8 GB en bf16 con contexto moderado; con cuantizacion a 4 bits (no proporcionada, pero aplicable mediante herramientas estandar) seria viable en GPUs de 4-6 GB.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (requiere `modeling_madior1.py`); no se documenta soporte nativo para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Madior-1-Mini | 2,716B / 0,899B | 32.768 posiciones (atencion deslizante 128) | Ingles | Apache 2.0 | Modelo MoE derivado por upcycling de un denso de 80,3M; especializado en codigo HTML/Three.js |
| Madior-1 | 40,1B / 12,0B | no disponible | Ingles | Apache 2.0 (segun la model card del proyecto) | Version de referencia a escala completa del mismo autor |
| Genix-1.1-looped | 80,3M entrenables (denso) | no disponible | Ingles | no disponible | Modelo denso de origen, mismo autor; base del warm-start |
| Alternativas publicas de tamano similar (por ejemplo, MoE pequenos abiertos) | no disponible | no disponible | no disponible | no disponible | No se han facilitado datos para comparar |

## Limitaciones y advertencias
- Tamano efectivo pequeno: con 0,899B de parametros activos, la capacidad de razonamiento y de seguir instrucciones complejas es limitada en comparacion con modelos de mayor escala.
- Solo ingles: la model card declara unicamente el idioma ingles, por lo que no cabe esperar calidad en castellano u otros idiomas.
- Entrenamiento sobre un dataset pequeno: 1.904 ejemplos supervisados de HTML completo, lo que restringe la generalizacion fuera de dominios de codigo y 3D web.
- Riesgo de alucinacion en APIs, sintaxis de librerias y datos facticos, habitual en modelos de este tamano y con datos de entrenamiento acotados.
- Requiere `trust_remote_code=True` y la carga de codigo personalizado (`modeling_madior1.py`), lo que implica revisar y auditar el codigo antes de usarlo en produccion.
- Sin datos publicados de benchmarks, cuantizaciones validadas, latencias ni soporte de servidores de inferencia estandar.
- El proyecto tiene 0 descargas y 0 likes en el momento de la consulta, y el checkpoint se ha creado recientemente, por lo que no existe validacion externa de la comunidad.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar los terminos de las herramientas y activos asociados (Blender, Three.js) en los que se apoye el codigo generado.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/SomeSong/Madior-1-Mini
- Proyecto Madior-1 (arquitectura 40B/12B, codigo de entrenamiento, convertidor de upcycling, activos de Blender y demos Three.js/WebGL): https://huggingface.co/SomeSong/Madior-1
- Checkpoint denso de origen y dataset de HTML completo: https://huggingface.co/SomeSong/genix-1.1-looped
