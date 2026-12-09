# sauceyy909/Scout

## Resumen

Scout es un ajuste fino QLoRA del modelo multimodal Google Gemma 4 12B IT, desarrollado por el usuario independiente sauceyy909. Su propósito es asistir a científicos espaciales y físicos en la lectura de diagramas de Feynman y en la explicación de interacciones cuánticas, añadiendo a cada respuesta una capa de calibración de confianza denominada GRDU-1 que clasifica las afirmaciones según su respaldo probatorio (grounded, recalled, derived o uncertain). No es un modelo oficial de Google, sino una adaptación comunitaria publicada bajo licencia Apache 2.0.

El modelo parte de los 11.960 millones de parámetros de Gemma 4 12B IT y conserva su ventana de contexto nativa de 262.144 tokens, además de sus capacidades multimodales de entrada (texto, imagen y audio) con salida exclusivamente textual. El ajuste entrena únicamente 65,5 millones de parámetros (0,55 % del total) mediante QLoRA con el tower de visión congelado, lo que permite reproducir el entrenamiento en una sola GPU de consumo RTX 5070 de 12 GB en unos 80 minutos.

Su relevancia radica en dos factores: por un lado, aplica un mecanismo estructurado de calibración de confianza (GRDU-1) poco habitual en modelos abiertos, orientado a reducir la presentación de afirmaciones especulativas como hechos; por otro, incorpora seis niveles de esfuerzo (ZoomZoom, low, medium, high, max y ULTRA) que modulan el presupuesto de contexto, la longitud de salida y el número de pasadas del modelo, lo que facilita el despliegue en hardware con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (familia Gemma 4), ajuste QLoRA sobre google/gemma-4-12B-it |
| Parametros totales | 11.959.730.224 (11,96 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens nativos; 131.072 tokens practicos en GPU de 12 GB |
| Tipos de cuantizacion | 4-bit (base durante entrenamiento), Q4_K_M (GGUF publicado), bf16 (checkpoint fusionado) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (checkpoint fusionado 16-bit), GGUF (Q4_K_M y proyector mmproj F16), adaptador PEFT LoRA |

## Arquitectura y entrenamiento

Scout hereda la arquitectura de Gemma 4 12B IT: un transformer multimodal con torre de visión y capacidad de entrada de audio, etiquetado en el repositorio como `gemma4_unified` y con pipeline `image-text-to-text`. El ajuste se realizó con QLoRA de Unsloth sobre la base cuantizada a 4 bits, adaptando únicamente las capas de atención y MLP del lenguaje (r=16, alpha=16) y manteniendo congelada la torre de visión. Los parámetros entrenables ascienden a 65.568.768, un 0,55 % del total.

El conjunto de datos de entrenamiento consta de 2.106 filas: 1.890 tarjetas cortas de diagramas y texto, más 216 filas de síntesis de contexto largo, con 153 filas de evaluación. Las tarjetas cortas se construyeron a partir de resúmenes de arXiv de acceso abierto y un manifiesto de libros con licencia; la semilla pública no ingiere los 500 libros sujetos a derechos de autor del manifiesto. El entrenamiento empleó 200 pasos del optimizador, batch 1 con acumulación de gradiente 8, secuencias de 4.096 tokens, tasa de aprendizaje 5e-5 con decaimiento lineal, y alcanzó una pérdida final de entrenamiento de 1,302 en 4.805 segundos (unos 80 minutos) con un pico de VRAM de 9,83 GB. El stack incluyó Unsloth 2026.12.3, TRL 1.15.0, Transformers 5.17.0 y PEFT 0.22.0.

La innovación técnica más destacable es el footer GRDU-1, que obliga al modelo a clasificar cada afirmación en cuatro rangos (G grounded, R recalled, D derived, U uncertain) y a reportar una confianza de eslabón más débil. El rango D se calcula como el mínimo de la confianza de las premisas multiplicado por la puntuación de derivación, de modo que una sola premisa U contamina el resultado. Los seis niveles de esfuerzo controlan el presupuesto de contexto (de 8.192 a 262.144 tokens), la salida (de 256 a 4.096 tokens), el número de candidatos (1 a 4) y las pasadas de crítica, revisión y verificación, sin relajar nunca la obligación del footer.

## Capacidades

- Lectura e interpretación de diagramas de Feynman: identifica proceso, partículas, vértices y resultado a orden principal.
- Explicación de interacciones cuánticas, entrelazamiento, decoherencia y conceptos de multiverso.
- Separación explícita de afirmaciones en establecidas, dependientes del modelo y especulativas.
- Calibración de confianza mediante el footer GRDU-1 con confianza de eslabón más débil.
- Citación de fuentes suministradas como `[S#]`, preservando las citas a través de map-reduce de contexto largo.
- Entrada multimodal: texto, imagen y audio; salida exclusivamente textual.
- Gestión de contexto largo de hasta 262.144 tokens nativos (131.072 en GPU de 12 GB).
- Niveles de esfuerzo configurables con presupuestos de contexto, salida y pasadas de verificación diferenciados.
- Rechazo a inventar resultados numéricos: las amplitudes, tasas y vidas medias las aportan calculadoras deterministas y el modelo reporta sus salidas.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: parcialmente cubiertas por los niveles high, max y ULTRA, que incluyen crítica, revisión y verificación, aunque no se documenta un marco de agentes formal.
- Capacidades multilingües: limitadas al inglés según la model card.

## Casos de uso

- Interpretación de diagramas de Feynman en investigación: el modelo recibe una imagen del diagrama y devuelve la identificación del proceso, los vértices y el resultado a orden principal, con cada afirmación etiquetada por tipo de evidencia; es adecuado por su entrenamiento específico en tarjetas de diagramas y su footer GRDU-1.
- Revisión de literatura científica con contexto largo: gracias a sus 262.144 tokens nativos puede ingerir varios artículos y preservar las citas `[S#]` mediante map-reduce, lo que permite rastrear qué afirmación procede de qué pasaje.
- Docencia y divulgación de física de partículas: con el nivel de esfuerzo medium o high genera explicaciones de una o dos páginas con separación entre hechos establecidos y conjeturas, útil para material formativo donde la honestidad epistémica es crítica.
- Verificación de afirmaciones en borradores científicos: el footer GRDU-1 señala las afirmaciones con rango U (uncertain) y calcula la confianza de eslabón más débil, lo que ayuda a detectar puntos débiles antes de publicar.
- Asistente de cálculo con derivación trazable: el modelo no inventa amplitudes ni vidas medias, sino que reporta la salida de calculadoras deterministas y etiqueta el resultado como D (derived) con la confianza de sus premisas, lo que encaja en flujos de validación numérica.
- Despliegue en estaciones de trabajo modestas: con el GGUF Q4_K_M y el proyector mmproj F16 puede ejecutarse en llama.cpp u Ollama en una GPU de 12 GB, manteniendo 131.072 tokens de contexto práctico, lo que lo hace viable en entornos de laboratorio sin clúster.
- Exploración de física teórica especulativa: el nivel ULTRA con cuatro candidatos y best-of-4 permite generar alternativas y marcar explícitamente la incertidumbre, adecuado para sesiones de brainstorming donde se quiere distinguir conjetura de resultado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente reporta métricas de entrenamiento: pérdida final de 1,302 tras 200 pasos, 4.805 segundos de entrenamiento en una RTX 5070 de 12 GB y un pico de VRAM de 9,83 GB.

## Requisitos de hardware

- VRAM para inferencia en bf16: aproximadamente 24 GB para el checkpoint fusionado de 16 bits, según indica la model card.
- VRAM para inferencia en Q4_K_M: viable en GPU de 12 GB; el propio entrenamiento se realizó con un pico de 9,83 GB en una RTX 5070.
- GPU recomendadas: RTX 5070 12 GB o superior para Q4_K_M; A100, H100 o RTX 4090 para bf16 con contexto largo.
- Cabe en GPU de consumo: sí, en RTX 5070, RTX 4080, RTX 4090 y tarjetas con al menos 12 GB para la versión cuantizada.
- Opciones de despliegue: Transformers (con `AutoModelForMultimodalLM` y `AutoProcessor`), llama.cpp, Ollama (incluye `Modelfile`), y un bundle listo para Poe en el directorio `poe/`.
- Contexto práctico en GPU de 12 GB: 131.072 tokens; el nivel ULTRA se recorta de 262.144 a 131.072 en ese hardware.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Licencia | Notas |
|---|---|---|---|---|---|
| Scout (sauceyy909) | 11,96 B | 262.144 | texto, imagen, audio → texto | Apache 2.0 | Ajuste QLoRA comunitario con footer GRDU-1 y seis niveles de esfuerzo |
| google/gemma-4-12B-it | 11,96 B | no disponible en la informacion | texto, imagen, audio → texto | Gemma (terminos propios) | Modelo base oficial; sin calibración GRDU-1 ni especialización en física |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos adicionales en la informacion proporcionada |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; al derivar de Gemma 4 12B IT hereda los sesgos del modelo base, no evaluados en esta ficha.
- Riesgo de alucinación: mitigado parcialmente por el footer GRDU-1 y por la regla de no inventar resultados numéricos, pero el modelo puede seguir produciendo afirmaciones con rango R (recalled) no verificadas en contexto.
- Limitación idiomática: solo se declara soporte de inglés; el rendimiento en castellano no está evaluado y probablemente sea inferior.
- Contexto: el límite nativo es de 262.144 tokens, pero en GPU de 12 GB se recorta a 131.072, y el nivel ULTRA pierde parte de su presupuesto en ese hardware.
- Licencia: Apache 2.0 permite uso comercial, pero el modelo base Gemma 4 12B IT tiene sus propios términos que deben revisarse; la model card afirma que la licencia es la misma que la del base.
- Datos de entrenamiento: la semilla pública no incluye los 500 libros con derechos de autor del manifiesto, por lo que la reproducibilidad exacta del ajuste no está garantizada.
- Escala de evaluación reducida: 153 filas de evaluación y 2.106 de entrenamiento son volúmenes pequeños; el rendimiento fuera del dominio de física cuántica y diagramas de Feynman no está caracterizado.
- Madurez: publicación con 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación comunitaria.
- El footer GRDU-1 es una convención de formato entrenada, no un mecanismo formal de verificación; las confianzas reportadas no deben interpretarse como probabilidades calibradas estadísticamente.

## Enlaces

- Hugging Face: https://huggingface.co/sauceyy909/Scout
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
