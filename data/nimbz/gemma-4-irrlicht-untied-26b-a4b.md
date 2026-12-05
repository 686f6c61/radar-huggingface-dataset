# Nimbz/Gemma-4-Irrlicht-Untied-26B-A4B

## Resumen

Gemma-4-Irrlicht-Untied-26B-A4B es un modelo de lenguaje de tipo mezcla de expertos (MoE) publicado por el usuario Nimbz en Hugging Face. Se trata de un merge de cuatro modelos derivados de la familia Gemma 4 de Google: la versión instruct oficial `google/gemma-4-26B-A4B-it`, `zerofata/G4-MeroMero-26B-A4B`, `SubMaroon/Kitchoon-V2-26B-A4B` y `SubMaroon/Gemma-4-26B-A4B-StyleTune-QK-Heretic`. El resultado es un modelo orientado a roleplay, escritura creativa, narrativa y conversación, con un sesgo explícito hacia un comportamiento de baja negativa a peticiones (low-refusal) y contenido para adultos.

La innovación técnica principal que declara la model card es el destildado de la cabeza de lenguaje (untied lm_head) junto con un ajuste específico de dicha cabeza. En los transformers habituales el embedding de entrada y la proyección de salida comparten pesos; aquí se separan y se afina la matriz de salida, lo que permite modificar la distribución de tokens generada sin tocar el resto de la red. El modelo tiene 26.544.133.710 parámetros totales según los safetensors publicados, y por su naturaleza MoE con etiqueta A4B se infiere un número reducido de parámetros activos por token.

Es relevante ahora porque ejemplifica una tendencia consolidada en la comunidad open source: tomar un modelo base instruct de gran tamaño, aplicar merges de estilo y ajustes quirúrgicos de la cabeza de salida para especializarlo en escritura creativa y personajes, manteniendo la licencia Apache 2.0 del modelo original. No obstante, la información pública es escasa: no hay pipeline declarado, no se listan idiomas y la model card es fundamentalmente una pieza de presentación visual sin datos de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (familia Gemma 4, variante 26B-A4B); cabeza de lenguaje destildada y ajustada |
| Parametros totales | 26.544.133.710 |
| Parametros activos | no disponible (la nomenclatura A4B sugiere aproximadamente 4B activos, sin confirmacion oficial) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (repo solo con safetensors; sin GGUF publicado) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un merge de pesos (merge) de cuatro checkpoints derivados de Gemma 4 26B-A4B. La arquitectura de partida es un transformer con mezcla de expertos, tal como indica la etiqueta `moe` y la nomenclatura A4B del modelo base de Google. Sobre esa base, los modelos intermedios aportan ajustes de estilo conversacional y roleplay: `G4-MeroMero` y `Kitchoon-V2` son variantes de la comunidad orientadas a personajes, mientras que `StyleTune-QK-Heretic` sugiere un ajuste sobre las proyecciones query/key y una reducción deliberada de los filtros de negativa (de ahí el término heretic).

La contribución propia del autor es el destildado de la cabeza de lenguaje: se separa la matriz `lm_head` del embedding de entrada y se afina de forma independiente. Esto permite reajustar la distribución de probabilidad de tokens de salida sin alterar el resto de los pesos, un enfoque de bajo coste computacional que se ha popularizado para corregir sesgos de estilo o de rechazo en modelos ya entrenados. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo etapas de RLHF o DPO en los modelos de origen. Tampoco se documentan innovaciones adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional y narrativo de formato largo, orientada a roleplay y ficción.
- Interpretación de personajes (character-RP) con consistencia de voz y estilo, según las etiquetas del autor.
- Escritura creativa y storytelling: relatos, diálogos y descripciones.
- Comportamiento de baja negativa (low-refusal) ante peticiones que otros modelos rechazarían.
- Generación de contenido para adultos (nsfw), declarada explícitamente en las etiquetas.
- Conversación multi-turno de carácter general heredada del modelo instruct de Google.
- Capacidades de razonamiento, código y matemáticas: no documentadas en la información disponible; se heredan presumiblemente del base instruct, sin garantía.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: no disponibles; no se listan idiomas.

## Casos de uso

- Roleplay conversacional con personajes: el modelo está ajustado específicamente para mantener una voz de personaje coherente a lo largo de sesiones multi-turno, lo que lo hace adecuado para aplicaciones de entretenimiento interactivo y chat con personajes.
- Escritura de ficción asistida: generación de relatos, diálogos y descripciones con un estilo narrativo pulido, aprovechando el ajuste de estilo de los merges intermedios.
- Prototipado de narrativa interactiva: motores de aventuras de texto o videojuegos narrativos donde se requiere generar respuestas variadas y con tono consistente.
- Generación de contenido creativo sin restricciones temáticas: útil en entornos controlados de investigación sobre filtrado y seguridad, donde se necesita un modelo con baja tasa de negativa para estudiar comportamiento.
- Fine-tuning posterior sobre estilos de autor o franquicias: al estar en safetensors y con licencia Apache 2.0, sirve como punto de partida para ajustes específicos de dominio creativo.
- Evaluación comparativa de merges: como caso de estudio de cómo el destildado y ajuste de `lm_head` altera la distribución de salida sin reentrenar el cuerpo del modelo.
- Experimentación con cuantización: al no haber GGUF publicado, un caso de uso técnico es generar cuantizaciones propias para desplegar el modelo en hardware limitado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (BF16): aproximadamente 53 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica requiere GPUs de 80 GB (A100, H100) o múltiples GPUs.
- Cuantización a 8 bits: en torno a 27-30 GB, viable en una RTX 4090 de 24 GB solo con cuantizaciones más agresivas o con offload parcial.
- Cuantización a 4 bits: alrededor de 14-16 GB, lo que permitiría ejecución en GPUs consumer de 16-24 GB (RTX 4080, 4090, 3090) siempre que se generen los pesos cuantizados, que no están publicados.
- Al ser un MoE, la VRAM necesaria para cargar todos los expertos es alta aunque los parámetros activos por token sean menores; el ahorro se produce en cómputo, no en memoria.
- Opciones de despliegue: al no haber GGUF ni cuantizaciones publicadas, el despliegue directo requiere transformers con aceleración (vLLM, TGI) y conversión manual; llama.cpp y Ollama requerirían generar primero los ficheros GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-Irrlicht-Untied-26B-A4B | 26,5B totales (MoE) | no disponible | Roleplay, creativo, low-refusal | Apache 2.0 | Safetensors en HF |
| google/gemma-4-26B-A4B-it | 26B (MoE) | no disponible | Instruct general | Gemma (terminos propios) | Pesos oficiales en HF |
| SubMaroon/Kitchoon-V2-26B-A4B | 26B (MoE) | no disponible | Roleplay y personajes | no disponible | Safetensors en HF |
| zerofata/G4-MeroMero-26B-A4B | 26B (MoE) | no disponible | Estilo conversacional | no disponible | Safetensors en HF |

La comparativa se limita a los modelos de origen del merge, ya que no se dispone de datos de benchmarks ni de especificaciones detalladas de alternativas de la misma categoría. El modelo oficial de Google se distingue por su licencia Gemma con términos de uso, mientras que este merge adopta Apache 2.0.

## Limitaciones y advertencias

- La model card no documenta datos de entrenamiento, composición del dataset ni proceso de alineación, lo que impide evaluar sesgos de forma rigurosa.
- El ajuste low-refusal y la orientación a contenido para adultos implican un riesgo elevado de generar contenido inapropiado en entornos no controlados; requiere filtrado y moderación en producción.
- Riesgo de alucinación: al ser un modelo de escritura creativa, prioriza la coherencia narrativa sobre la veracidad factual; no es adecuado para tareas que exijan exactitud.
- No se declaran idiomas soportados; el rendimiento multilingüe es incierto y probablemente inferior al del base instruct en idiomas distintos del inglés.
- Longitud de contexto no disponible: no se puede planificar su uso en tareas de contexto largo sin verificarla empíricamente.
- La licencia Apache 2.0 se declara en el repo, pero al derivar de Gemma 4 conviene revisar los términos del modelo original de Google antes de un uso comercial.
- No hay cuantizaciones publicadas, lo que limita el despliegue en hardware consumer sin trabajo previo de conversión.
- El modelo está marcado como no apto para todas las audiencias (not-for-all-audiences); no debe exponerse a menores ni a usuarios no advertidos.
- Al ser un merge de merges, la calidad puede degradarse en tareas no creativas respecto al base instruct; conviene validar en el caso de uso concreto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nimbz/Gemma-4-Irrlicht-Untied-26B-A4B
- Modelo base oficial: https://huggingface.co/google/gemma-4-26B-A4B-it
- Modelo intermedio MeroMero: https://huggingface.co/zerofata/G4-MeroMero-26B-A4B
- Modelo intermedio Kitchoon-V2: https://huggingface.co/SubMaroon/Kitchoon-V2-26B-A4B
- Modelo intermedio StyleTune-QK-Heretic: https://huggingface.co/SubMaroon/Gemma-4-26B-A4B-StyleTune-QK-Heretic
