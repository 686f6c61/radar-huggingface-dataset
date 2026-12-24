# TharaneeDanushika/Tharanee-AI-Assistant

## Resumen

Tharanee-AI-Assistant es un adaptador LoRA (PEFT) publicado en Hugging Face por el usuario TharaneeDanushika, construido sobre el modelo base HuggingFaceTB/SmolLM3-3B. Se trata de un ajuste fino ligero orientado a generacion de texto conversacional, distribuido como pesos de adaptador en formato safetensors con un tamano de repositorio de aproximadamente 0,1 GB, lo que confirma que no contiene los pesos completos del modelo base sino unicamente las matrices de bajo rango entrenadas.

El modelo no aporta documentacion tecnica en su model card: todos los campos de descripcion, datos de entrenamiento, hiperparametros, evaluacion y licencia aparecen como "[More Information Needed]". No se declaran idiomas soportados ni resultados de benchmarks. El repositorio registra 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado el 24 de diciembre de 2026.

Su relevancia es limitada y de caracter experimental: sirve como ejemplo de adaptador LoRA sobre SmolLM3-3B, pero carece de la informacion minima necesaria para evaluar su calidad, sus sesgos o su idoneidad en produccion. Cualquier uso deberia partir de la evaluacion independiente del adaptador y de la model card del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer decoder-only (base: SmolLM3-3B) |
| Parametros totales | No disponible (adaptador de ~0,1 GB; el modelo base tiene 3B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base, no declarada) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Libreria | peft (compatible con transformers) |
| Modelo base | HuggingFaceTB/SmolLM3-3B |
| Tag de pipeline | text-generation |
| Tamano del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA (Low-Rank Adaptation) gestionado mediante la libreria PEFT 0.21.2, disenado para cargarse sobre el modelo base SmolLM3-3B. La arquitectura subyacente corresponde, por tanto, al transformer decoder-only de SmolLM3-3B, pero el repositorio no documenta ni la configuracion del adaptador (rango, alpha, modulos objetivo) ni el procedimiento de entrenamiento.

No se proporciona informacion sobre el dataset utilizado, el numero de tokens de entrenamiento, la composicion de los datos, la existencia de RLHF, DPO o SFT, ni los hiperparametros empleados (learning rate, batch size, regimen de precision). Tampoco se indica si el adaptador fue entrenado para una tarea conversacional concreta o si se aplico alguna tecnica adicional como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional: el tag de pipeline es text-generation y la etiqueta del repositorio es conversational, por lo que el adaptador esta orientado a dialogos.
- Razonamiento, codigo y matematicas: no disponible; no hay evidencia documentada de estas capacidades en el adaptador.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible; no se declaran idiomas.
- Capacidades especiales (modo thinking, vision, audio): no disponible.
- Etiquetas think: la model card no menciona su uso.

## Casos de uso

- Prototipado de asistentes conversacionales: el adaptador puede cargarse sobre SmolLM3-3B con PEFT y transformers para experimentar con respuestas conversacionales en entornos de desarrollo, siempre que se valide previamente la calidad del ajuste.
- Investigacion sobre LoRA y PEFT: sirve como caso de estudio de un adaptador de bajo rango sobre un modelo de 3B, util para comparar tecnicas de ajuste fino y reproducir el flujo de carga con la libreria peft.
- Docencia y formacion: permite ilustrar en talleres como se distribuye un adaptador (0,1 GB) frente a los pesos completos del modelo base, y como se combinan ambos en inferencia.
- Experimentos de ajuste sobre SmolLM3-3B: el adaptador puede fusionarse con el modelo base para evaluar el impacto de un ajuste ligero en tareas concretas de generacion de texto.
- Evaluacion comparativa de adaptadores: al ser un artefacto pequeno y aislado, puede integrarse en pipelines de evaluacion que midan la degradacion o mejora respecto al modelo base.
- Integracion en demos de bajo coste: su reducido tamano permite desplegarlo junto al modelo base en entornos con recursos moderados, aunque la ausencia de licencia y de documentacion limita su uso en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma especifica para el adaptador; depende del modelo base SmolLM3-3B y de la precision o cuantizacion empleada. Como referencia general, un modelo de 3B en fp16 requiere del orden de 6-8 GB de VRAM, y en cuantizacion de 4 bits aproximadamente 2-3 GB, pero estos valores no estan confirmados en la documentacion del repositorio.
- GPU recomendadas: no disponible; no se especifican GPU objetivo.
- Cabe en GPU de consumo: previsiblemente si, en funcion del modelo base y de la cuantizacion, aunque no hay datos oficiales.
- Opciones de despliegue: carga mediante peft y transformers; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tharanee-AI-Assistant (adaptador) | Adaptador sobre base de 3B | No disponible | No disponible | No disponible | Hugging Face, 0 descargas |
| SmolLM3-3B (modelo base) | 3B | No disponible en esta ficha | No disponible en esta ficha | No disponible en esta ficha | Hugging Face |
| Otros adaptadores LoRA sobre SmolLM3-3B | Variable | No disponible | No disponible | Variable | Hugging Face |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas de la misma categoria; la informacion proporcionada no incluye benchmarks ni especificaciones del adaptador que permitan establecer diferencias medibles.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; no se documenta ningun analisis de sesgos.
- Riesgo de alucinacion: no evaluado; al ser un ajuste ligero sin evaluacion publicada, el riesgo es desconocido y debe asumirse como el del modelo base.
- Limitaciones de contexto o idioma: no disponible; no se declaran idiomas ni longitud de contexto.
- Restricciones de licencia para uso comercial: la licencia no esta declarada, por lo que no puede asumirse su uso comercial sin consultar al autor y al modelo base.
- Model card sin completar: todos los campos tecnicos aparecen como "[More Information Needed]", lo que impide verificar el proceso de entrenamiento, los datos usados y la calidad del ajuste.
- Sin evaluacion publicada: no hay benchmarks ni resultados de evaluacion que respalden el rendimiento del adaptador.
- Repositorio sin traccion: 0 descargas y 0 likes, sin evidencia de uso o validacion por parte de la comunidad.
- Dependencia del modelo base: el adaptador requiere cargar SmolLM3-3B, con los requisitos de hardware y las limitaciones de licencia que apliquen a dicho modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/TharaneeDanushika/Tharanee-AI-Assistant
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM3-3B
- Paper de referencia citado en los tags (LoRA): https://arxiv.org/abs/1910.09700
- Calculadora de impacto ambiental citada en la model card: https://mlco2.github.io/impact
