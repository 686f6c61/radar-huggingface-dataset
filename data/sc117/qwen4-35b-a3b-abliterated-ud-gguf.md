# SC117/Qwen4-35B-A3B-abliterated-UD-GGUF

## Resumen

Qwen4-35B-A3B-abliterated-UD-GGUF es una cuantizacion GGUF de una variante "abliterated" (sin censura) del modelo Qwen4-35B-A3B, publicado por el usuario SC117 sobre el trabajo de cuantizacion de Unsloth. Se trata de un modelo de mezcla de expertos (MoE) de 35B parametros totales con aproximadamente 3B activos por token, derivado del modelo base Qwen/Qwen4-35B-A3B. La modificacion "abliterated" elimina la direccion de rechazo en el flujo residual de las capas intermedias, de modo que el modelo deja de negarse a responder a ciertas peticiones.

El autor aplica una tecnica que denomina "Unsloth Dynamic Tensor Transplant": parte de los pesos BF16 sin perdida, modifica exactamente 78 proyecciones de escritura del flujo residual en las capas L8-L33 y las recuantiza con la imatrix oficial de Unsloth a los mismos tipos GGML por capa. Los 834 tensores restantes de los 912 totales se mantienen byte a byte identicos al modelo oficial, con una auditoria BLAKE2b que reporta cero errores y un delta de tamano de 0 bytes.

El modelo conserva las capacidades multimodales (image-text-to-text), el contexto largo, el modo de razonamiento y el modulo MTP del original, e incorpora segun la model card un componente de 20,5B de n-gramas por capa (PLE). Su relevancia actual reside en ofrecer una version sin rechazos, distribuida en 9 niveles de cuantizacion y con licencia Apache 2.0, orientada a investigacion de seguridad, red-teaming y despliegue local en llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture-of-experts) con vision y MTP; componente n-gram PLE por capa |
| Parametros totales | 34.531.328 (dato de safetensors); etiquetado como 35B en el nombre |
| Parametros activos | ~3B por token (segun nomenclatura A3B) |
| Longitud de contexto | no disponible (la model card menciona "long-context" sin cifra) |
| Tipos de cuantizacion | 9 niveles GGUF dinamicos (tipos GGML por capa); Q5_K referenciado en la auditoria |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (libreria llama-cpp) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 35B parametros totales y unos 3B activos por token, al que se anaden capacidades de vision (pipeline image-text-to-text), un modulo de prediccion multi-token (MTP) y, segun la model card, un componente de n-gramas por capa de 20,5B (PLE). El contexto se describe como de tipo largo, aunque no se especifica la cifra exacta de tokens.

La variante abliterated no reentrena el modelo: aplica una intervencion sobre los pesos. Concretamente, modifica 78 proyecciones de escritura del flujo residual en las capas L8-L33 (26 capas por 3 escritores) partiendo de BF16 sin perdida, y las recuantiza con la imatrix oficial de Unsloth a los tipos GGML originales por capa. Los 834 tensores restantes permanecen identicos al modelo oficial, con auditoria BLAKE2b superada y decaimiento de cuantizacion inferior a 0,0011 en Q5_K. No se documentan detalles sobre el dataset de entrenamiento original, el numero de tokens ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento, incluyendo modo de razonamiento (reasoning) segun las etiquetas del modelo.
- Procesamiento de imagen y texto (pipeline image-text-to-text), con entrada multimodal.
- Generacion de codigo y matematicas, capacidades habituales en la familia Qwen4.
- Soporte de contexto largo, aunque sin cifra publicada.
- Capacidad multilingue limitada a ingles y chino.
- Comportamiento "uncensored": la abliteracion elimina la direccion de rechazo, de modo que el modelo responde a peticiones que el original rechazaria.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Red-teaming y evaluacion de seguridad: el modelo sirve para probar defensas y filtros frente a un modelo que no rechaza peticiones, comparando su comportamiento con el original no abliterado en el mismo pipeline.
- Investigacion sobre alineacion y rechazo: permite estudiar el efecto de eliminar la direccion de rechazo en capas intermedias concretas (L8-L33) manteniendo el resto de pesos identicos, lo que aísla la variable experimental.
- Despliegue local en llama.cpp: al distribuirse en 9 niveles GGUF, se puede ejecutar en estaciones de trabajo con GPU de consumo, sin depender de servicios en la nube.
- Generacion de codigo y asistencia tecnica en ingles o chino: el modelo conserva las capacidades del base para tareas de programacion, con la ventaja de no bloquear peticiones tecnicas sensibles.
- Procesamiento multimodal de documentos: con entrada image-text-to-text, puede extraer y razonar sobre contenido de imagenes y texto combinados en flujos de analisis.
- Experimentacion con cuantizacion dinamica: el repositorio documenta la tecnica de tensor transplant y los tipos GGML por capa, lo que lo hace util como referencia para quien investigue cuantizacion selectiva.
- Escenarios de contenido creativo sin restricciones: util en entornos controlados donde se necesita generar texto que el modelo original rechazaria, siempre con las advertencias legales correspondientes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma exacta. El repo ocupa 265,8 GB e incluye los 9 niveles de cuantizacion; cada nivel individual tendra un tamano distinto. Como referencia, un MoE de 35B en Q4 requiere del orden de 20 GB, pero no se confirma en la informacion.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Cabe en GPU de consumo: no confirmado; depende del nivel de cuantizacion elegido, que no se detalla.
- Opciones de despliegue: llama.cpp (libreria declarada); compatible con el ecosistema GGUF (Ollama, llama-cpp-python) de forma generica, aunque no se confirma explicitamente.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| SC117/Qwen4-35B-A3B-abliterated-UD-GGUF | 35B totales / 3B activos | no disponible | Apache 2.0 | Abliterated, GGUF, multimodal |
| unsloth/Qwen4-35B-A3B-GGUF | 35B totales / 3B activos | no disponible | Apache 2.0 | Base de cuantizacion, sin abliterar |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos | no disponible | Apache 2.0 | Modelo original, con rechazo |

## Limitaciones y advertencias

- La abliteracion elimina el rechazo del modelo, lo que implica riesgo de generar contenido danino, ilegal o inseguro; no es apto para produccion orientada al publico sin filtros externos.
- Riesgo de alucinacion inherente al modelo base, no cuantificado en la informacion disponible.
- Soporte idiomatico limitado a ingles y chino; el rendimiento en castellano no esta documentado.
- La longitud de contexto no se especifica, lo que dificulta planificar despliegues que dependan de ventanas largas.
- Aunque la licencia es Apache 2.0, el uso comercial de una variante sin censura puede contravenir normativas de contenido en distintas jurisdicciones; conviene revision legal.
- El repo de 265,8 GB agrupa multiples niveles de cuantizacion; descargar el conjunto completo consume mucho almacenamiento y ancho de banda.
- Los datos de parametros de safetensors (34.531.328) no cuadran con la etiqueta de 35B del nombre; conviene verificar el conteo real antes de dimensionar infraestructura.

## Enlaces

- Hugging Face: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-UD-GGUF
- Modelo base de cuantizacion: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante GSQ-RCO: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF
- Variante Strata v1.2: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-Strata
- Variante Basalt NVFP4: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-Basalt
