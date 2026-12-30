# sediment1024/PhysRAG

## Resumen

PhysRAG es un checkpoint de inyeccion fisica para generacion de video imagen-a-video, construido sobre el modelo base Wan2.2 TI2V-5B de Wan-AI. Lo desarrolla el equipo de Kexu Cheng, Zicheng Liu, Mingju Gao, Chunhe Song y Hao Tang, y su objetivo es mejorar la conciencia fisica de los videos generados mediante tecnicas de generacion aumentada por recuperacion (RAG). El modelo incorpora un mecanismo de inyeccion fisica en los bloques DiT 0, 1 y 2, con 128 consultas aprendibles y una dimension de adaptador de 16, que combina caracteristicas recuperadas de una biblioteca de 170 videos fisicos de referencia mediante VideoCLIP-XL.

La propuesta es relevante porque aborda un problema conocido de los modelos de generacion de video: la incoherencia fisica de los resultados (trayectorias, colisiones, fluidos y deformaciones poco realistas). En lugar de reentrenar el modelo base, PhysRAG acopla un modulo de recuperacion y adaptacion ligero sobre Wan2.2 TI2V-5B, lo que reduce el coste de entrenamiento y permite mantener el checkpoint base sin modificaciones. El repositorio solo distribuye el checkpoint de inyeccion fisica, no los pesos del modelo base.

El checkpoint se publica bajo licencia Apache 2.0, con una pipeline `image-to-video` que genera 49 fotogramas a 704 x 480 pixeles. Como el repositorio tiene un tamano de 0.0 GB y no se incluyen los activos necesarios, su uso en produccion exige descargar por separado Wan2.2 TI2V-5B, la biblioteca RAG de 170 videos con su indice FAISS y el retriever VideoCLIP-XL.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusion over transformer (DiT) base Wan2.2 TI2V-5B con modulo de inyeccion fisica en bloques DiT 0, 1 y 2; 128 consultas aprendibles y adaptador de dimension 16 |
| Parametros totales | No disponible (el checkpoint distribuido es un state dict disperso rank-0; el modelo base Wan2.2 TI2V-5B tiene 5B segun su nombre) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No aplica (modelo de generacion de video); 49 fotogramas por generacion a 704 x 480 |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `merged_model.pt` (state dict disperso PyTorch producido con DeepSpeed ZeRO-3 rank-0); carga mediante el loader del repositorio de codigo, no compatible con `load_state_dict` estricto |

## Arquitectura y entrenamiento

PhysRAG parte de Wan2.2 TI2V-5B, un modelo de difusion sobre transformer (DiT) para generacion de video texto-imagen-a-video con 5B parametros. Sobre el se anade un mecanismo de inyeccion fisica en los bloques DiT 0, 1 y 2 consistente en 128 consultas aprendibles con dimension de adaptador 16. La informacion fisica se obtiene mediante recuperacion con VideoCLIP-XL sobre una biblioteca de 170 videos fisicos de referencia, con caracteristicas VideoMAE-V2 precalculadas offline y almacenadas en un indice FAISS. De este modo, las representaciones recuperadas condicionan los bloques iniciales del DiT para sesgar la generacion hacia dinamicas fisicamente plausibles.

El entrenamiento se realizo con DeepSpeed ZeRO-3, y el checkpoint publicado es el estado disperso de rango 0 resultante, en el que los tensores de particion vacios se omiten intencionadamente en el loader de PhyRAG. No se proporcionan en la informacion disponible datos sobre el numero de tokens de video, la composicion del dataset de entrenamiento fisico, ni sobre si se aplico RLHF, DPO u otras tecnicas de ajuste por preferencias. Tampoco se detalla el numero de pasos de entrenamiento ni el coste computacional.

## Capacidades

- Generacion de video imagen-a-video: produce clips de 49 fotogramas a 704 x 480 pixeles a partir de una imagen de entrada.
- Conciencia fisica mejorada: integra informacion recuperada de una biblioteca de 170 videos fisicos para mejorar la plausibilidad de trayectorias, colisiones, fluidos y deformaciones.
- Recuperacion aumentada en generacion: acopla un retriever VideoCLIP-XL y un indice FAISS sobre caracteristicas VideoMAE-V2 precalculadas offline.
- Adaptacion ligera sobre modelo base: solo se distribuye el checkpoint de inyeccion fisica, sin los pesos de Wan2.2 TI2V-5B.
- No se documenta soporte de tool calling ni de function calling.
- No se documenta soporte para agentes ni razonamiento multi-paso.
- No se documentan capacidades multilingues ni idiomas especificos.
- No se documentan modos de pensamiento (etiquetas think), vision ni audio adicionales mas alla de la pipeline imagen-a-video.

## Casos de uso

- Simulacion de fluidos y liquidos en video: el modelo recupera videos fisicos de referencia con movimientos de fluidos para condicionar los bloques DiT iniciales y generar vertidos, olas o chorros con dinamicas mas plausibles que el modelo base.
- Generacion de trayectorias y colisiones de objetos: en escenas con pelotas, vehiculos o piezas mecanicas, la biblioteca de referencia ayuda a sesgar hacia aceleraciones y rebotes fisicamente coherentes.
- Prototipado de contenido para animacion y VFX: se usa para previsualizar planos fisicos (caidas, impactos, deformaciones) antes de pasarlos a un pipeline de produccion, aprovechando la ventana de 49 fotogramas a 704 x 480.
- Aumento de datos sinteticos para entrenamiento de modelos fisicos: los clips generados con inyeccion fisica pueden servir como datos sinteticos para entrenar o evaluar modelos de prediccion de dinamica, aunque con cautela por la ausencia de garantias fisicas formales.
- Investigacion en generacion aumentada por recuperacion: el repositorio permite reproducir el esquema RAG sobre un DiT de video y evaluar el impacto de las 128 consultas aprendibles y del adaptador de dimension 16 en los bloques 0, 1 y 2.
- Generacion de video educativo o divulgativo: clips cortos para ilustrar fenomenos fisicos basicos, con la ventaja de que la recuperacion sobre videos fisicos de referencia reduce artefactos evidentes.
- Integracion en pipelines de investigacion con modelos base: al ser un checkpoint de inyeccion acoplable, puede servir como modulo experimental para estudiar otras tecnicas de condicionamiento fisico sobre Wan2.2.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia, el modelo base Wan2.2 TI2V-5B tiene 5B parametros, por lo que la inferencia en precision 16 bits requiere del orden de 10-12 GB solo para pesos, mas el coste de activaciones y del modulo de recuperacion (VideoCLIP-XL, indice FAISS y caracteristicas VideoMAE-V2). Esta estimacion no procede de la model card y debe verificarse.
- GPU recomendadas: no disponibles en la informacion proporcionada. No se indican modelos concretos (A100, H100, RTX 4090, etc.).
- Compatibilidad con GPU de consumo: no disponible en la informacion proporcionada.
- Opciones de despliegue: no se documentan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de difusion de video). La carga debe hacerse con el loader incluido en el repositorio de codigo (https://github.com/sediment1024/PhysRAG), ya que `load_state_dict` estricto no esta soportado.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.
- Activos adicionales obligatorios: modelo base Wan2.2 TI2V-5B, biblioteca RAG de 170 videos con indice FAISS y checkpoint del retriever VideoCLIP-XL.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / salida | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PhysRAG (este modelo) | No disponible (base 5B) | 49 fotogramas a 704 x 480 | Difusion DiT con inyeccion fisica via RAG | Apache 2.0 | Checkpoint de inyeccion en Hugging Face; requiere modelo base y activos RAG |
| Wan2.2 TI2V-5B | 5B segun nombre | No disponible en la informacion | Modelo base imagen-a-video | No disponible en la informacion | Modelo base referenciado en Hugging Face |
| Alternativas de generacion de video fisica | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable.

## Limitaciones y advertencias

- El repositorio no incluye los pesos del modelo base Wan2.2 TI2V-5B; sin el, el checkpoint no es utilizable.
- Requiere tres activos adicionales no incluidos: biblioteca RAG de 170 videos con indice FAISS, retriever VideoCLIP-XL y caracteristicas VideoMAE-V2 precalculadas.
- La carga directa con `load_state_dict` estricto no esta soportada; hay que usar el loader del repositorio de codigo, que omite los tensores de particion vacios.
- El tamano del repositorio es de 0.0 GB en la informacion disponible, lo que sugiere que el checkpoint puede no estar completamente alojado o que los pesos son de muy baja huella; conviene verificar el SHA-256 (`ae60ae88911560b48b1172e3302586b07a6da1f70fcea32229cacddcb702321d`) tras la descarga.
- No se documentan sesgos conocidos ni evaluaciones de sesgo.
- No se documentan tasas de alucinacion ni metricas de fidelidad fisica.
- No se documentan idiomas soportados ni limitaciones de contexto multilenguaje.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y los activos de terceros pueden tener sus propias condiciones que deben revisarse.
- No se han publicado resultados de benchmarks en la informacion disponible, por lo que las mejoras de conciencia fisica no pueden verificarse de forma cuantitativa a partir de la model card.
- El modelo es experimental y con 0 descargas en el momento de la consulta; no hay evidencia de uso en produccion.
- La salida se limita a 49 fotogramas a 704 x 480, lo que restringe su aplicacion a clips cortos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/sediment1024/PhysRAG
- Pagina del proyecto: https://sediment1024.github.io/PhysRAG/
- Paper (arXiv 2606.26916): https://arxiv.org/abs/2606.26916
- Paper en Hugging Face: https://huggingface.co/papers/2606.26916
- Codigo: https://github.com/sediment1024/PhysRAG
- Dataset: https://huggingface.co/datasets/sediment1024/PhysRAG
- Modelo base: https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B
