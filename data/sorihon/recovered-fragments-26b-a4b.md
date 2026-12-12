# Sorihon/Recovered-Fragments-26B-A4B

## Resumen

Recovered-Fragments-26B-A4B es un modelo de lenguaje multimodal (image-text-to-text) publicado por el usuario Sorihon en Hugging Face. No se trata de un entrenamiento desde cero, sino de una fusión de pesos (merge) realizada con la herramienta mergekit sobre tres modelos derivados de la familia Gemma 4 de Google, todos ellos con una arquitectura de mezcla de expertos (MoE) de aproximadamente 26.000 millones de parámetros totales y unos 4.000 millones activos por token (de ahí el sufijo A4B).

El modelo parte de Naphula/Erebus-RP-Engine-26B-A4B como base y combina pesos de EldritchLabs/FrankenGemma-26B-A4B-v1 y Nimbz/Gemma-4-Irrlicht-Untied-26B-A4B mediante el método DARE TIES, una técnica que poda deltas de pesos redundantes y resuelve conflictos de signo entre modelos. El resultado hereda el pipeline image-text-to-text de la familia Gemma 4, por lo que conserva capacidad de procesar imágenes junto a texto.

Su relevancia es acotada: se publica como experimento de fusión comunitaria, sin model card detallada, sin datos de benchmarks y con cero descargas en el momento de la ficha. Es útil para quienes investigan técnicas de merging de modelos MoE multimodales, pero no constituye una opción recomendable para producción sin una evaluación previa propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), familia Gemma 4; pipeline image-text-to-text |
| Parametros totales | 25.999.063.326 (~26B) |
| Parametros activos | ~4B (deducido del sufijo A4B; no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en bfloat16; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Gemma 4 en su variante MoE, con unos 26.000 millones de parámetros totales y aproximadamente 4.000 millones activos por token, lo que permite un coste de inferencia cercano al de un modelo denso de 4B pese al tamaño total. Al tratarse de un pipeline image-text-to-text, el modelo incorpora un codificador visual que permite entrada conjunta de imágenes y texto.

No hubo entrenamiento adicional: el modelo se genera mediante una fusión DARE TIES con base en Naphula/Erebus-RP-Engine-26B-A4B. La configuración aplica densidades de 0,58, 0,47 y 0,41 y pesos de 0,44, 0,6 y 0,46 a Erebus, FrankenGemma e Irrlicht respectivamente, con `normalize: false` y salida en bfloat16. DARE TIES poda los deltas de pesos de cada modelo donante según su densidad y resuelve los conflictos de signo mediante TIES antes de combinar. No se dispone de información sobre los datos de entrenamiento originales de los modelos base ni sobre procesos de RLHF o DPO aplicados.

## Capacidades

- Generación de texto conversacional, heredada de los modelos base orientados a rol (RP) y conversación.
- Procesamiento de imágenes junto a texto (image-text-to-text) por herencia de la familia Gemma 4.
- Razonamiento general y respuesta a instrucciones, en la medida en que lo conserven los modelos fusionados.
- Capacidades multilingües: presumiblemente las de Gemma 4, aunque no se documentan idiomas concretos.
- Soporte de tool calling y function calling: no documentado.
- Modo de razonamiento extendido (etiquetas think): no documentado.
- Capacidades de agente multi-paso: no documentadas.

## Casos de uso

- Investigación en técnicas de merging: el modelo sirve como caso de estudio de DARE TIES aplicado a arquitecturas MoE multimodales, comparando la degradación o preservación de capacidades respecto a los modelos base.
- Experimentación con modelos de rol y conversación: al derivar de Erebus-RP-Engine, puede emplearse en prototipos de personajes conversacionales, siempre con evaluación previa de coherencia y seguridad.
- Pruebas de inferencia multimodal: permite validar pipelines image-text-to-text con transformers sobre un checkpoint MoE de ~26B en entornos de investigación.
- Base para futuras fusiones: puede servir como punto de partida para nuevos merges comunitarios que ajusten densidades y pesos.
- Evaluación comparativa de cuantizaciones: útil para medir cómo afecta la cuantización a un MoE multimodal de este tamaño, aunque no se publiquen GGUF oficiales.
- Docencia y divulgación: ejemplo práctico de cómo se documenta y publica un merge en Hugging Face con configuración YAML reproducible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en bfloat16: en torno a 52 GB solo para pesos, más overhead de activaciones y caché KV; requiere GPUs de 80 GB (A100, H100) o reparto multi-GPU.
- VRAM estimada en cuantización de 8 bits: aproximadamente 26-30 GB, viable en una RTX 4090 de 24 GB solo con cuantizaciones de 4 bits o con offloading parcial.
- VRAM estimada en 4 bits: alrededor de 13-15 GB de pesos, lo que permitiría su ejecución en GPUs consumer de 16-24 GB, aunque no se publican GGUF oficiales.
- GPUs recomendadas: A100 80 GB o H100 para bfloat16; RTX 4090 o RTX 3090 para cuantizaciones bajas con posibles limitaciones.
- Opciones de despliegue: transformers (soporte nativo declarado); vLLM, llama.cpp, Ollama o TGI no están confirmados para esta arquitectura MoE concreta.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Recovered-Fragments-26B-A4B | ~26B | ~4B | no disponible | no disponible | Hugging Face, 0 descargas |
| Naphula/Erebus-RP-Engine-26B-A4B | ~26B | ~4B | no disponible | no disponible | Hugging Face (base del merge) |
| EldritchLabs/FrankenGemma-26B-A4B-v1 | ~26B | ~4B | no disponible | no disponible | Hugging Face (donante) |
| Nimbz/Gemma-4-Irrlicht-Untied-26B-A4B | ~26B | ~4B | no disponible | no disponible | Hugging Face (donante) |

No se dispone de datos de rendimiento comparativo entre estas variantes.

## Limitaciones y advertencias

- Ausencia total de benchmarks: no hay evidencia publicada de que el merge preserve las capacidades de los modelos base; la fusión puede degradar razonamiento, código o matemáticas.
- Licencia no especificada: no se indica la licencia del modelo, lo que impide confirmar si el uso comercial es posible; además, las condiciones de los modelos Gemma base pueden imponer restricciones adicionales.
- Idiomas no documentados: se desconoce el soporte real multilingüe y la calidad en castellano.
- Riesgo de alucinación: inherente a los modelos de lenguaje; sin evaluación específica en este merge, el riesgo es indeterminado.
- Sesgos: no documentados; los modelos de rol comunitarios suelen arrastrar sesgos de sus datasets de ajuste.
- Contexto desconocido: no se publica la longitud de ventana, lo que complica planificar aplicaciones con documentos largos.
- Madurez: cero descargas y publicación reciente; no hay retroalimentación de la comunidad ni informes de fallos.
- Soporte de herramientas de despliegue incierto: la compatibilidad con vLLM, llama.cpp u Ollama para esta arquitectura MoE concreta no está verificada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sorihon/Recovered-Fragments-26B-A4B
- Modelo base del merge: https://huggingface.co/Naphula/Erebus-RP-Engine-26B-A4B
- Donante FrankenGemma: https://huggingface.co/EldritchLabs/FrankenGemma-26B-A4B-v1
- Donante Irrlicht Untied: https://huggingface.co/Nimbz/Gemma-4-Irrlicht-Untied-26B-A4B
- Repositorio de mergekit: https://github.com/cg123/mergekit
- Paper DARE TIES: https://arxiv.org/abs/2311.03099
