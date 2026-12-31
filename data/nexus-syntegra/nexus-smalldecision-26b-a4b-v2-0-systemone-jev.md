# nexus-syntegra/Nexus-SmallDecision-26B-A4B-v2.0-SystemOne-Jev

## Resumen

Nexus SmallDecision 26B-A4B v2.0 SystemOne-Jev es un modelo de clasificacion y toma de decisiones zero-shot desarrollado por nexus-syntegra, fruto de un fine-tuning mediante LoRA sobre nvidia/Gemma-4-26B-A4B-NVFP4. Su particularidad es que no genera texto: en una unica pasada hacia delante lee un estado descrito en texto junto con preguntas tipadas y devuelve una probabilidad por cada respuesta posible (si/no, eleccion entre hasta 255 opciones o una puntuacion ordenada de hasta 10 niveles).

La arquitectura es un transformer de mezcla de expertos (MoE) heredado de Gemma 4 26B-A4B, con pesos cuantizados en NVFP4 en el checkpoint base y cuantizaciones GGUF publicadas (IQ4_XS-dyn de 15,0 GB y Q6_K de 22,6 GB, entre otras). Soporta exclusivamente ingles y se distribuye bajo licencia Apache 2.0, junto con el runtime `nexus_systemone/` necesario para que el modelo responda segun lo previsto.

El modelo destaca por su calibracion: en MMLU-Pro obtiene 60,15 % de acierto frente al 52,51 % de Gemma base, con una ECE de 0,0687 frente a 0,3680. Esta calibracion, unida a la latencia de 55,6 ms por respuesta en produccion (o 42,5 ms con los kernels por defecto) y a un rendimiento de hasta 32,0 req/s en una RTX 5090, lo hace apto para decisiones de software en linea como clasificacion de intenciones o enrutado de herramientas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE) derivado de Gemma 4 26B-A4B, con adaptador LoRA fusionado a fuerza 0,75 |
| Parametros totales | 26B (segun la denominacion del modelo base; recuento no verificado) |
| Parametros activos | A4B, aproximadamente 4000 millones (segun la denominacion del modelo base; recuento no verificado) |
| Longitud de contexto | No disponible de forma explicita. El layout "read twice" aplica a peticiones de hasta 3000 tokens; las peticiones mas largas se escriben una sola vez con el estado primero |
| Tipos de cuantizacion | NVFP4 (checkpoint base), GGUF IQ4_XS-dyn, Q6_K, variantes de 8 bits; las builds `-dyn` mantienen atencion, MLP denso y embeddings a 8 bits y reducen solo los pesos de los expertos |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF, NVFP4 |

## Arquitectura y entrenamiento

El modelo parte de Gemma 4 26B-A4B en formato NVFP4 (modelo base de nvidia) y aplica un adaptador LoRA fusionado a fuerza 0,75. En lugar de generar texto, el modelo responde con probabilidades en los llamados "answer slots": las cuatro ejecuciones de fine-tuning que componen el adaptador entrenan unicamente las posiciones de respuesta, de modo que el texto del estado nunca se entrena como lenguaje. El adaptador final es un "soup" uniforme de esas cuatro ejecuciones.

El entrenamiento combina 165.747 items contados una vez por ejecucion: 165.717 provienen de generadores propios y fuentes publicas sin relacion con los benchmarks evaluados (MASSIVE y MultiDoGO para intenciones, ABCD para dialogos de atencion al cliente, DynaSent para sentimiento, xLAM y Hermes para function calling, y synth-intents-v1 generado por un modelo profesor) y 30 son descripciones de funciones del paquete BFCL sin casos de prueba ni respuestas, lo que hace que el benchmark Decision Index no sea estrictamente zero-shot.

La innovacion tecnica principal es el layout "read twice": para peticiones de hasta 3000 tokens, el estado y la pregunta se escriben dos veces y la respuesta se lee en un token `<ans>` tras la segunda copia, lo que aporta una lectura gramaticalmente mas rica al sondeo. Los resultados de MMLU-Pro (+7,64 puntos sobre Gemma base) mezclan el efecto del adaptador con el layout; con un desplazamiento por posicion eliminado, la mejora es de +5,81 puntos.

## Capacidades

- Clasificacion zero-shot: preguntas si/no, eleccion entre hasta 255 opciones y puntuacion ordenada con hasta 10 niveles.
- Respuesta en una sola pasada: una lectura del estado y la pregunta devuelve todas las probabilidades; no genera texto ni requiere decodificacion palabra a palabra.
- Calibracion: la confianza reportada correlaciona con la frecuencia de acierto (ECE de 0,0687 en MMLU-Pro; 0,0093 en el conjunto de mantenimiento propio).
- Clasificacion de intenciones y analisis de sentimiento, etiquetados como dominio de entrenamiento y evaluacion.
- Soporte declarado para function calling y enrutado de herramientas, segun los tags y fuentes de entrenamiento (xLAM, Hermes, BFCL).
- Conocimiento general evaluado con MMLU-Pro.
- Solo ingles: el tag de idioma es `en` y no se declaran capacidades multilingues.
- Modo thinking: no disponible. El modelo no escribe texto, por lo que las etiquetas think no aplican.

## Casos de uso

- Clasificacion de intenciones en atencion al cliente: se introduce el mensaje del usuario como estado y se pregunta por la intencion entre hasta 255 etiquetas; la salida probabilistica permite fijar umbrales de confianza y derivar a un humano en los casos dudosos.
- Analisis de sentimiento en reseñas: con una pregunta de puntuacion de hasta 10 niveles se obtiene una escala ordenada de positividad, calibrada gracias a la ECE baja, apta para pipelines de moderacion o analitica.
- Enrutado de herramientas o function calling en agentes: se presenta la descripcion de la herramienta y la peticion del usuario, y el modelo devuelve la probabilidad de cada herramienta candidata, lo que permite construir un selector que desempate con otra logica.
- Filtrado en tiempo real en backend: con 42,5 a 55,6 ms por respuesta y 32,0 req/s por RTX 5090, encaja en endpoints de baja latencia que clasifican eventos, tickets o mensajes sin generacion de texto.
- Clasificacion zero-shot de nuevas taxonomias: al admitir preguntas de hasta 255 opciones, permite anadir categorias nuevas sin reentrenar, util para catalogacion emergente de contenidos.
- Comprobaciones de calidad en CI/CD de modelos: el modelo puede actuar como juez de categorias fijas en tests de despliegue, ya que devuelve probabilidades reproducibles con kernels batch-invariant.
- Seleccion entre opciones en formularios o cuestionarios: con una puntuacion ordenada de hasta 10 niveles y lectura en una pasada, se usa para preasignar respuestas o detectar ambiguedad en encuestas.

## Benchmarks y rendimiento

| Benchmark / metrica | Nexus SmallDecision | Gemma base | Diferencia |
|---|---|---|---|
| MMLU-Pro (acierto) | 60,15 % | 52,51 % | +7,64 puntos |
| MMLU-Pro con desplazamiento por posicion eliminado | No disponible | No disponible | +5,81 puntos |
| MMLU-Pro (ECE, menor es mejor) | 0,0687 | 0,3680 | - |
| Conjunto de mantenimiento propio (ECE) | 0,0093 | 0,1166 | - |
| nibzard banking77 | No disponible | No disponible | +1,95 puntos |
| SST-5 completo | No disponible | No disponible | +1,94 puntos |
| nibzard clinc150 | No disponible | No disponible | +1,51 puntos |
| IMDB polarity-choice | No disponible | No disponible | +0,55 puntos |
| IMDB polarity | No disponible | No disponible | -0,25 puntos |

Ademas, la model card reporta las siguientes metricas de rendimiento (sin web server en la ruta): 55,6 ms por respuesta de mediana con un cliente y 24,7 req/s con 16 clientes concurrentes usando kernels batch-invariant, y 42,5 ms y 32,0 req/s con los kernels por defecto (no reproducibles). El benchmark Decision Index no se incluye en las cifras por su relacion con BFCL.

## Requisitos de hardware

- VRAM estimada para inferencia: no se indica un valor explicito, pero las cuantizaciones publicadas ocupan 15,0 GB (IQ4_XS-dyn) y 22,6 GB (Q6_K) en disco; con carga en GPU y margen para KV cache se requiere al menos del orden de esos tamanos.
- GPU recomendadas: la model card reporta mediciones en una RTX 5090; no se mencionan otros modelos.
- Cabe en GPU de consumo: si, en tarjetas con 24 GB o mas (por la build IQ4_XS-dyn de 15,0 GB; la Q6_K de 22,6 GB queda muy justa). No se da detalle para GPUs por debajo de ese rango.
- Opciones de despliegue: vLLM (tag y uso activo segun la card), GGUF con runtime compatible y el runtime incluido `nexus_systemone/`; Ollama, TGI y llama.cpp no se mencionan explicitamente.
- Latencia y throughput estimados: 55,6 ms por respuesta (mediana, un cliente) y 24,7 req/s con 16 clientes usando kernels batch-invariant; 42,5 ms y 32,0 req/s con los kernels por defecto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nexus SmallDecision 26B-A4B v2.0 SystemOne-Jev | 26B totales / A4B activos | No disponible (read twice hasta 3000 tokens) | MMLU-Pro 60,15 %; ECE 0,0687 | Apache 2.0 | Hugging Face (200 descargas) |
| nvidia/Gemma-4-26B-A4B-NVFP4 (Gemma base) | 26B totales / A4B activos | No disponible | MMLU-Pro 52,51 %; ECE 0,3680 | No indicada en la informacion disponible | Hugging Face |
| Jev (System One original) | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos numericos de Jev en la informacion proporcionada; la model card solo indica que es el modelo System One original y que los resultados presentados lo comparan con este.

## Limitaciones y advertencias

- Solo ingles: no se declara soporte multilingue y los benchmarks de idioma distinto del ingles no se cubren.
- El esfuerzo zero-shot no es absoluto: 30 descripciones de funciones de BFCL se usaron en entrenamiento, lo que afecta al benchmark Decision Index, que no se reporta.
- El modelo no escribe texto: requiere un runtime que construya las peticiones y lea las probabilidades (incluido en `nexus_systemone/`); fuera de ese tipo de runtime no responde segun lo previsto.
- Riesgo de alucinacion: las probabilidades no garantizan respuestas correctas; en MMLU-Pro el acierto es del 60,15 %, y los umbrales de confianza deben calibrarse en el dominio de aplicacion.
- Layout "read twice" limitado a 3000 tokens: las peticiones mas largas se escriben una sola vez, con comportamiento distinto y sin evidencia de rendimiento equivalente.
- Los kernels por defecto no son reproducibles (42,5 ms y 32,0 req/s); solo los batch-invariant dan respuestas identicas en cualquier condicion de batch.
- Uso comercial: la licencia Apache 2.0 permite uso y modificacion libres, pero la model card advierte de que el modelo necesita el runtime incluido para comportarse como se documenta.
- El recuento de parametros no esta verificado (26B/A4B proviene de la denominacion del modelo base) y no debe tomarse como base para estimar VRAM.
- Los datos de la busqueda web devuelven resultados no relacionados con este modelo (Nexus Mods, Nexus.fr, Wikipedia); no hay informacion adicional fiable fuera de la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nexus-syntegra/Nexus-SmallDecision-26B-A4B-v2.0-SystemOne-Jev
- Modelo base: https://huggingface.co/nvidia/Gemma-4-26B-A4B-NVFP4
- Articulos citados en los tags: https://arxiv.org/abs/2204.08582 , https://arxiv.org/abs/2012.15349 , https://arxiv.org/abs/2406.18518
