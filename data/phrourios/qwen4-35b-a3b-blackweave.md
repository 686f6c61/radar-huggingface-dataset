# Phrourios/Qwen4-35B-A3B-Blackweave

## Resumen

Qwen4-35B-A3B-Blackweave es una cuantizacion GGUF de baja precision del modelo sergiogmn/Qwen4-35B-A3B-Cyber, publicada por el usuario Phrourios en Hugging Face. Se trata de una variante "abliterated" (con las capas de rechazo atenuadas) orientada a ciberseguridad y red-teaming, construida sobre una arquitectura MoE de la familia Qwen4. El modelo conserva el pipeline image-text-to-text del modelo base, por lo que admite entradas multimodales de imagen y texto.

La relevancia de esta ficha es doble: por un lado, documenta una publicacion de cuantizacion GGUF lista para llama.cpp con calibracion imatrix, pensada para ejecucion local en hardware de consumo; por otro, ejemplifica el ecosistema de derivados especializados en seguridad ofensiva que proliferan alrededor de los modelos abiertos. El modelo esta restringido (gated) y requiere aceptar condiciones en Hugging Face antes de la descarga.

La informacion publica disponible es escasa: el repositorio no incluye model card detallada con benchmarks, y los datos de arquitectura y entrenamiento deben inferirse del modelo base y de los tags. Esta ficha refleja unicamente lo verificable y marca explicitamente como "no disponible" todo aquello que no consta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) tipo transformer, familia Qwen4; pipeline image-text-to-text |
| Parametros totales | 56.376.690.560 (~56,4 B, segun safetensors del modelo base) |
| Parametros activos | ~3 B (indicado por el sufijo A3B del nombre; no confirmado en model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF de baja precision (low-bit) con calibracion imatrix; niveles concretos no disponibles |
| Idiomas soportados | en, es, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (para llama.cpp) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del checkpoint sergiogmn/Qwen4-35B-A3B-Cyber, que a su vez deriva de la familia Qwen4 con arquitectura MoE. El nombre sugiere aproximadamente 35 B de parametros con unos 3 B activos por token, aunque el recuento real de safetensors del modelo base asciende a 56,4 B, lo que apunta a una discrepancia entre el nombre comercial y el conteo efectivo de pesos (posiblemente por incluir capas de vision o embeddings adicionales). La variante "abliterated" implica que se han modificado las direcciones de rechazo en el espacio de activaciones para reducir las negativas del modelo ante peticiones sensibles, una tecnica habitual en derivados de red-teaming.

La cuantizacion emplea calibracion imatrix, que ajusta los factores de escala por capa usando estadisticas de activacion de un corpus de calibracion, mejorando la fidelidad respecto a cuantizaciones uniformes a igual tamano. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF o DPO en el modelo base. Tampoco consta el corpus de calibracion usado para la imatrix.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles, espanol y chino.
- Entrada multimodal imagen-texto (pipeline image-text-to-text heredado del modelo base).
- Razonamiento y generacion de codigo, orientados por el ajuste del modelo base a ciberseguridad.
- Capacidades de red-teaming y analisis de seguridad ofensiva derivadas del fine-tuning Cyber del modelo base.
- Comportamiento "abliterated": menor tendencia a rechazar peticiones que el modelo original rechazaria.
- Compatibilidad con endpoints (tag endpoints_compatible) y con llama.cpp.
- Soporte de tool calling: no disponible en la informacion proporcionada.
- Modo thinking explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Analisis de vulnerabilidades en entornos controlados: el modelo puede asistir en la revision de codigo y la identificacion de patrones de fallo de seguridad, aprovechando el ajuste Cyber del modelo base.
- Ejercicios de red-team autorizados: generacion de escenarios de ataque y payloads de prueba en laboratorios de seguridad con autorizacion explicita, gracias a la atenuacion de rechazos de la variante abliterated.
- Formacion y concienciacion en seguridad: simulacion de conversaciones de ingenieria social para entrenar a equipos defensivos, en un entorno aislado.
- Despliegue local en hardware de consumo: la cuantizacion GGUF low-bit con imatrix permite ejecutar el modelo en estaciones de trabajo con GPU consumer mediante llama.cpp, sin depender de APIs externas.
- Procesamiento de capturas y documentacion tecnica: al conservar el pipeline image-text-to-text, puede analizar imagenes de paneles, diagramas de red o capturas de terminal junto con texto.
- Investigacion sobre alineacion y seguridad: estudio comparativo del comportamiento de modelos abliterated frente a sus originales, midiendo tasas de rechazo y derivas.
- Asistencia multilingue tecnica: consultas en espanol, ingles y chino sobre configuracion de sistemas y buenas practicas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precision al no constar los niveles de cuantizacion concretos; un GGUF de baja precision de un modelo de ~56 B puede oscilar entre aproximadamente 20 GB (4 bits agresivo) y 40 GB o mas segun el nivel.
- GPU recomendadas: no disponible en la informacion proporcionada; por tamano, cabria esperar A100 40/80 GB o H100 para precisiones mayores.
- GPU consumer: plausible en RTX 4090 (24 GB) solo con cuantizaciones muy agresivas y posible offload a RAM; no confirmado.
- Opciones de despliegue: llama.cpp (formato nativo GGUF); otras opciones como vLLM, Ollama o TGI no estan confirmadas para este artefacto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Blackweave | ~56,4 B (MoE, ~3 B activos) | no disponible | Ciberseguridad, abliterated, GGUF | apache-2.0 | Gated en HF |
| sergiogmn/Qwen4-35B-A3B-Cyber (base) | ~56,4 B (MoE) | no disponible | Ciberseguridad | no disponible | HF |
| Familia Qwen4 original | ~35 B (MoE) | no disponible | Proposito general | no disponible | HF |

No se dispone de datos de rendimiento comparado para establecer diferencias cuantitativas con alternativas.

## Limitaciones y advertencias

- Modelo gated: requiere aceptar condiciones en Hugging Face; el uso comercial queda sujeto a la licencia apache-2.0 del artefacto y a las condiciones del modelo base.
- La naturaleza abliterated elimina salvaguardas de rechazo, lo que incrementa el riesgo de generar contenido danino si se usa sin supervision; no apto para despliegues publicos sin filtros externos.
- Riesgo elevado de alucinacion en dominios tecnicos especializados, agravado por la falta de benchmarks publicados.
- La cuantizacion low-bit puede degradar la coherencia y la fidelidad en tareas de razonamiento largo respecto al modelo original.
- Cobertura linguistica limitada a ingles, espanol y chino; rendimiento en otros idiomas no garantizado.
- Longitud de contexto no documentada: no planificar aplicaciones que dependan de ventanas largas sin verificacion previa.
- Sin model card detallada ni evaluaciones de sesgo; se desconoce el comportamiento en dominios sensibles.
- Uso previsto exclusivamente en entornos autorizados de seguridad; el uso ofensivo no autorizado puede infringir legislacion aplicable.

## Enlaces

- Hugging Face: https://huggingface.co/Phrourios/Qwen4-35B-A3B-Blackweave
- Modelo base: https://huggingface.co/sergiogmn/Qwen4-35B-A3B-Cyber
