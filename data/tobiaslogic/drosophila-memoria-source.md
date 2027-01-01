# TobiasLogic/drosophila-memoria-source

## Resumen

Drosophila Memoria es un experimento de neurociencia computacional publicado por TobiasLogic que simula una mosca de la fruta (*Drosophila*) capaz de mantener conversaciones acotadas en inglés a partir de un connectome real. El sistema se construye sobre una red neuronal de disparo (spiking neural network) de 166.700 neuronas que reproducen el connectome del sistema nervioso central masculino (MaleCNS) de la mosca, y aprende a asociar estímulos con respuestas verbales modificando únicamente grupos de sinapsis, sin alterar los ficheros originales del connectome.

El modelo no es un LLM: no tiene conocimiento conversacional general ni capacidades de razonamiento abiertas. Se trata de un agente supervisado con dos rutas de lenguaje ("Talk", basada en circuitos acotados de diálogo y respuesta, y "Compose", un circuito nativo de predicción de siguiente palabra condicionado por un tema y las dos palabras anteriores). Incluye un adaptador opcional denominado Cagliostro (`bench-labs/cagliostro-v3.5-chat`) que aporta generación de lenguaje abierta a partir del estado interno de la mosca (drives simulados, memoria de turnos recientes y hechos aprendidos).

Su relevancia es principalmente científica y educativa: demuestra que un connectome biológico puede usarse como sustrato de una red de disparo para tareas de comunicación supervisada, con trazabilidad completa de los spikes neuronales por palabra. El repositorio de Hugging Face tiene 0 descargas, 3 likes y un tamaño de 0,0 GB en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de disparo (spiking neural network) basada en connectome de *Drosophila melanogaster* (MaleCNS) |
| Parametros totales | 166.700 neuronas simuladas |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (contexto fijo y corto: tema más las dos palabras anteriores en "Compose") |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (principal) y un conjunto reducido de ejemplos en mandarín (chino simplificado) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador `vocabulary/fly_adapter.safetensors`); ficheros del connectome originales sin modificar |

## Arquitectura y entrenamiento

La arquitectura se apoya en un connectome real del sistema nervioso central masculino de la mosca de la fruta, con 166.700 neuronas simuladas que disparan de forma asíncrona. El aprendizaje se realiza modificando grupos de sinapsis específicos que almacenan los estímulos aprendidos y el habla, manteniendo intactos los ficheros del connectome original. Existen dos rutas de lenguaje diferenciadas: "Talk" (circuitos acotados de diálogo y respuesta, con comportamiento de emparejamiento pregunta-respuesta) y "Compose" (circuito nativo de siguiente palabra condicionado por tema y las dos palabras generadas anteriores, capaz de recombinar transiciones aprendidas en frases no vistas literalmente en las lecciones).

El entrenamiento es supervisado y de ámbito reducido: las lecciones se imparten desde la interfaz "Flytalk Lab" (enseñar respuestas, enseñar colores, ofrecer fruta, mostrar sombra, esperar para decaer una alarma, etc.). No hay constancia de RLHF, DPO ni datos de entrenamiento a gran escala; el modelo no incorpora un corpus masivo. La integración opcional con Cagliostro es un puente unidireccional: la mosca aporta el estado de drives, hechos personales aprendidos, memoria de turnos recientes y metadatos de estado corporal, y el modelo de lenguaje verbaliza la conducta seleccionada. No se ha publicado información sobre el número de tokens de entrenamiento ni sobre la composición del dataset más allá de los ejemplos de inicio (starter course).

## Capacidades

- Generación de texto acotada: frases cortas en inglés dentro de un vocabulario fijo y con contexto corto.
- Diálogo supervisado en modo "Talk": respuestas emparejadas a preguntas aprehendidas (por ejemplo, "Who are you?", "How do you feel?", "What is your name?").
- Composición de siguiente palabra en modo "Compose": recombina transiciones aprendidas para formar frases no vistas literalmente.
- Cambio de estado corporal simulado: respuestas moduladas por drives como "Offer fruit" o "Show shadow", con decaimiento temporal (por ejemplo, "Wait 8s" para que decaiga la alarma).
- Inspección de spikes neuronales: visualización de los spikes asociados al tema, a cada palabra y a la señal de parada aprendida.
- Pruebas de circuito: comparación de la misma pregunta con pesos reseteados o con las 16 neuronas de salida silenciadas.
- Aprendizaje de vocabulario y respuestas en tiempo de ejecución (opción "Teach" y "Teach a color").
- Soporte multilingüe limitado: inglés principal y un conjunto reducido de ejemplos en mandarín simplificado (por ejemplo, "紫" para el color morado).
- Soporte opcional de voz mediante eSpeak NG local (inglés y mandarín), con texto saneado y limitado a 160 caracteres.
- Modo híbrido opcional con Cagliostro (`bench-labs/cagliostro-v3.5-chat`) para lenguaje abierto, manteniendo los pesos del modelo fuera de los checkpoints de la mosca.
- No soporta tool calling, function calling ni razonamiento agéntico multi-paso, ni visión ni audio como entrada.

## Casos de uso

- Demostración educativa de neurociencia computacional: permite a investigadores y estudiantes inspeccionar los spikes neuronales asociados a cada palabra y comparar el comportamiento del circuito con pesos reseteados o con las neuronas de salida silenciadas, lo que facilita entender cómo un connectome real da soporte a una tarea comunicativa.
- Investigación sobre aprendizaje sináptico en redes de disparo: el sistema modifica únicamente grupos de sinapsis sin tocar los ficheros del connectome original, lo que lo hace adecuado para experimentos reproducibles sobre plasticidad y almacenamiento de memoria en circuitos biológicos.
- Experimentos de condicionamiento supervisado: la opción "Teach" permite impartir lecciones (por ejemplo, "What is your name?" → "My name is Pip"), corregir respuestas con lecciones repetidas y estudiar cómo el circuito incorpora información nueva en tiempo de ejecución.
- Pruebas controladas de estado interno y toma de decisiones: el cambio de "Body state" mediante "Offer fruit" o "Show shadow" y el decaimiento temporal de la alarma permiten diseñar experimentos cuantitativos sobre cómo el estado interno modula la respuesta verbal.
- Composición lingüística acotada como banco de pruebas: el modo "Compose" recombina transiciones aprendidas para generar frases no vistas literalmente, sirviendo como entorno para estudiar generalización composicional en modelos neuronales de lenguaje mínimos.
- Integración híbrida con un LLM para verbalización: mediante el puente uno-a-uno con Cagliostro, la mosca actúa como controlador de drives y memoria reciente mientras el modelo de lenguaje produce lenguaje abierto, útil para prototipos de agentes con estado interno acotado y trazabilidad de las memorias.
- Despliegue de demostración en un Space de Docker: el repositorio incluye un paquete Docker Space listo para subir, con servidor Python (puerto 7860 o configurable) y cliente de terminal, adecuado para presentaciones de laboratorio o clases.
- Accesibilidad mediante voz local: la integración con eSpeak NG permite leer respuestas completas en inglés o mandarín, útil en demostraciones interactivas sin necesidad de infraestructura adicional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio menciona un informe de held-out benchmark (`reports/held-out-final.json`) y un informe de release (`REPORT.md`), pero no se proporcionan cifras concretas (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El modelo se describe como una red de disparo de 166.700 neuronas simulada en CPU mediante servidor Python local; el repositorio pesa 0,0 GB, lo que sugiere que los datos del connectome y el adaptador (`fly_adapter.safetensors`) son ligeros.
- GPU recomendadas: no disponible. No se especifican requisitos de GPU.
- Cabe en GPU consumer: no disponible; por el tamaño del repositorio (0,0 GB) y el enfoque en simulación de connectome, el despliegue documentado es en CPU local con Python (`source activate.sh; python space_server.py`), pero no se confirma soporte ni rendimiento en GPU.
- Opciones de despliegue: servidor Python local (`space_server.py`) en el puerto 7860 (configurable con `--port`), paquete Docker Space listo para subir (`drosophila-memoria-space.zip`), cliente de terminal (`fly.py --talk --temporary`), y modo híbrido opcional con Cagliostro vía worker local persistente (`FRUITFLY_CAGLIOSTRO_LOCAL=1`, `FRUITFLY_CAGLIOSTRO_PATH`) o endpoint compatible OpenAI (`FRUITFLY_CAGLIOSTRO_URL`). No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.
- El servidor mantiene las sesiones en RAM hasta 30 minutos de inactividad y admite hasta 24 sesiones activas simultáneas, con posible reinicio o expulsión.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de benchmarks ni de modelos comparables de la misma categoría (redes de disparo basadas en connectome de insecto conversacional). El único referencia cruzada en la documentación es el modelo opcional `bench-labs/cagliostro-v3.5-chat`, que actúa como generador de lenguaje complementario y no como alternativa directa; no se aportan métricas comparativas entre ambos.

## Limitaciones y advertencias

- No es un LLM: carece de conocimiento conversacional general, de razonamiento abierto y de capacidad de generar frases fuera del vocabulario fijo aprendido.
- Contexto corto y fijo: el modo "Compose" condiciona por tema y las dos palabras anteriores, lo que limita la coherencia más allá de frases breves.
- Idiomas: inglés como lengua principal y solo un conjunto reducido de ejemplos en mandarín simplificado; no hay evidencia de cobertura multilingüe general.
- El propio autor declara que el sistema es un experimento de ingeniería y no una evidencia de conciencia ni de emociones subjetivas; no debe interpretarse como tal.
- Riesgo de interpretación errónea de "respuestas" como razonamiento: el modo "Talk" se comporta como emparejamiento pregunta-respuesta y puede confundirse con comprensión real.
- Licencia Apache-2.0 para el código fuente y el adaptador, pero los términos de datos, código, modelos y fuentes de terceros permanecen en `NOTICE`; conviene revisarlos antes de uso comercial o redistribución.
- El modo híbrido con Cagliostro implica un segundo modelo con sus propias condiciones de uso y requiere descarga manual y rutas configuradas; si el worker falla, el servidor cae a respuestas nativas de la mosca.
- Persistencia y estado de sesión: las sesiones viven en RAM del servidor con expiración por inactividad y límite de sesiones; un reinicio o recarga del navegador puede perder la conversación visible salvo que se guarde explícitamente en el navegador.
- No se documentan sesgos conocidos ni evaluación de robustez frente a entradas fuera de dominio; las respuestas están acotadas al conjunto de lecciones.
- No apto para producción en entornos que exijan alta concurrencia, baja latencia garantizada o cobertura lingüística amplia.

## Enlaces

- Hugging Face: https://huggingface.co/TobiasLogic/drosophila-memoria-source
- Modelo híbrido opcional de lenguaje: https://huggingface.co/bench-labs/cagliostro-v3.5-chat
- Resultado de búsqueda web (no relacionado con el modelo, descartado): https://www.pinkbike.com/forum/listcomments/?threadid=168883
