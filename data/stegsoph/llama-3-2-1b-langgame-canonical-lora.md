# stegsoph/llama-3.2-1b-langgame-canonical-lora

## Resumen

`stegsoph/llama-3.2-1b-langgame-canonical-lora` es un adaptador LoRA entrenado sobre el modelo base `meta-llama/Llama-3.2-1B` de Meta. Lo publica el usuario `stegsoph` como artefacto de investigación asociado al artículo arXiv 2604.16037, titulado "Stochasticity in Tokenization Improves Robustness", que estudia el impacto de la tokenización sobre la robustez del modelo.

El adaptador se entrena específicamente sobre la tarea LangGame —un entorno de aprendizaje de lenguajes artificiales o "juegos de lenguaje"— empleando lo que el autor denomina tokenización canónica durante 1.500 pasos de optimizador con semilla 0. El modelo base es un transformer de 1.000 millones de parámetros con una ventana de contexto de 128.000 tokens, y el adaptador se distribuye en formato PEFT/safetensors con un tamaño de repositorio de 0,1 GB.

Su relevancia es fundamentalmente experimental: sirve para reproducir una condición concreta del estudio (tokenización canónica frente a tokenización estocástica) sobre un modelo pequeño y desplegable en hardware de consumo. No es un modelo orientado a producción generalista, sino un punto de comparación dentro de una línea de investigación sobre robustez y tokenización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2 1B) con adaptador LoRA (PEFT) |
| Parametros totales | No disponible (modelo base: 1.000 millones; el adaptador LoRA es de rango bajo y su número exacto de parámetros no se indica) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información del adaptador (el modelo base Llama 3.2 1B soporta 128.000 tokens) |
| Tipos de cuantizacion | No disponible (pesos del adaptador en safetensors; la cuantización dependería del modelo base) |
| Idiomas soportados | No disponible |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors (adaptador LoRA, librería PEFT) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de bajo rango que se inyecta sobre `meta-llama/Llama-3.2-1B`, fijado a la revisión `4e20de362430cd3b72f300e6b0f18e50e7166e08`. La arquitectura subyacente es un transformer decoder-only con atención causal estándar propia de la familia Llama 3.2; el adaptador no modifica la arquitectura, sino que añade matrices de rango reducido en capas seleccionadas que se entrenan con el resto de pesos congelados.

El entrenamiento se realizó sobre la tarea LangGame utilizando "tokenización canónica" durante 1.500 pasos de optimizador con semilla 0. Los detalles concretos del conjunto de datos, la composición del dataset, el rango del LoRA, la tasa de aprendizaje, el tamaño de batch y si hubo fases de RLHF o DPO no se especifican en la model card; el artículo citado (arXiv 2604.16037) es la referencia para el protocolo experimental completo. El nombre del adaptador ("canonical") sugiere que representa la condición de control con tokenización determinista frente a variantes estocásticas estudiadas en el paper.

## Capacidades

- Generación de texto autoregresiva heredada del modelo base Llama 3.2 1B.
- Ejecución de la tarea LangGame bajo el esquema de tokenización canónica para el que fue entrenado.
- Integración con el ecosistema PEFT: carga mediante `PeftModel` combinada con el modelo base.
- Capacidades del modelo base (razonamiento básico, generación de código sencillo, instrucciones): no se documenta en el adaptador en qué medida se preservan tras el ajuste específico.
- Soporte de tool calling, function calling, agentes o razonamiento multi-paso: no disponible en la información del adaptador.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo de razonamiento, visión, audio): no disponible.

## Casos de uso

- Reproducción de resultados de investigación: cargar el adaptador sobre Llama 3.2 1B en la revisión exacta indicada para replicar la condición canónica del estudio arXiv 2604.16037 y compararla con variantes de tokenización estocástica.
- Línea base en experimentos de tokenización: usar este adaptador como control determinista al evaluar la robustez del modelo frente a cambios en el esquema de tokenización (por ejemplo, vocabularios alternativos o tokenizadores aprendidos).
- Evaluación de robustez ante perturbaciones: servir de referencia para medir cómo varía la precisión en LangGame cuando se introducen ruido o variaciones en la segmentación de tokens.
- Ablaciones de bajo coste: al entrenar solo un LoRA sobre 1B de parámetros durante 1.500 pasos, permite iterar hipótesis de investigación con presupuesto reducido en una única GPU de consumo.
- Investigación sobre generalización en lenguajes artificiales: analizar hasta qué punto el ajuste en LangGame transfiere a tareas lingüísticas estructuradas o a otros juegos de comunicación.
- Estudio de la interacción adaptador-tokenizador: comprobar si un LoRA entrenado con una tokenización concreta degrada su rendimiento cuando se evalúa con una tokenización distinta, un caso de estudio útil para pipelines de despliegue con tokenizadores personalizados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion proporcionada.

## Requisitos de hardware

- VRAM para el adaptador: el repositorio ocupa 0,1 GB, por lo que el LoRA en sí es muy ligero; el requisito dominante es el del modelo base.
- Modelo base en fp16/bf16 (1B parámetros): aproximadamente 2 a 2,5 GB de VRAM, más overhead de activaciones y caché KV.
- Modelo base cuantizado a 8 bits: alrededor de 1,2 a 1,5 GB; a 4 bits (GGUF q4): en torno a 0,8 a 1 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para fp16 con contexto moderado; RTX 3060, RTX 4060, RTX 4090, A100 o H100 funcionan sin problema.
- Cabe en GPU de consumo: sí, en la práctica totalidad de GPU consumer modernas (incluso con cuantización en CPU).
- Opciones de despliegue: carga directa con `transformers` + `peft`; para el modelo base fusionado o adaptado se pueden usar vLLM y TGI, y llama.cpp/Ollama si se convierte el modelo fusionado a GGUF. La fusión del LoRA con el base es el paso previo habitual para estos motores.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| stegsoph/llama-3.2-1b-langgame-canonical-lora | Base 1B + LoRA | No disponible (base: 128K) | Adaptador LoRA para LangGame con tokenización canónica | llama3.2 | Hugging Face (65 descargas, 0 likes) |
| meta-llama/Llama-3.2-1B | 1B | 128.000 tokens | Modelo base generalista | llama3.2 | Hugging Face (oficial) |
| meta-llama/Llama-3.2-1B-Instruct | 1B | 128.000 tokens | Modelo base ajustado con instrucciones | llama3.2 | Hugging Face (oficial) |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada. Los dos modelos de Meta son los comparables naturales por arquitectura y tamaño; el adaptador aquí descrito es un derivado de investigación del primero, no un competidor generalista.

## Limitaciones y advertencias

- El adaptador está entrenado para una tarea muy específica (LangGame con tokenización canónica); su comportamiento fuera de ese dominio no está documentado.
- No hay información sobre idiomas soportados; el modelo base Llama 3.2 1B está orientado principalmente a inglés.
- La model card no documenta sesgos, tasas de alucinación ni evaluaciones de seguridad; al heredar el modelo base, arrastra los sesgos y riesgos de Llama 3.2 1B.
- Licencia llama3.2 (Llama 3.2 Community License): permite uso comercial con condiciones, pero exige cumplir la política de uso aceptable y las cláusulas de atribución de Meta; conviene revisar el texto completo antes de desplegar.
- El adaptador depende de una revisión concreta del modelo base (`4e20de362430cd3b72f300e6b0f18e50e7166e08`); usar otra revisión puede alterar los resultados.
- El repositorio tiene 65 descargas y 0 likes, y no incluye documentación de evaluación ni métricas; su fiabilidad en producción no está contrastada.
- Al ser un LoRA, requiere fusionar o cargar junto con el modelo base; no es un modelo autónomo.
- No se especifican hiperparámetros del LoRA (rango, alpha, capas objetivo) ni el dataset exacto, lo que dificulta la replicación sin consultar el artículo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/stegsoph/llama-3.2-1b-langgame-canonical-lora
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-1B
- Artículo: https://arxiv.org/abs/2604.16037
