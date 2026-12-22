# PleIAs/gemma-3-4b-synth-ethics

## Resumen
gemma-3-4b-synth-ethics es un ajuste fino de google/gemma-3-4b-pt desarrollado por PleIAs sobre el conjunto de datos Synth-Ethics. Su objetivo es razonar sobre dilemas morales dentro de uno de 16 marcos éticos seleccionables en inferencia mediante una línea de texto (por ejemplo, "Ethical framework: 2A" para ética kantiana o "3C" para ética del cuidado). Forma parte de una colección de 7 modelos entrenados del mismo modo a partir de bases Qwen, Gemma y Llama, con tamaños entre 0,6B y 12B parámetros.

El modelo conserva la arquitectura Gemma 3 (con codificador de imagen en el checkpoint, aunque el entrenamiento fue solo de texto) y cuenta con 4.971.331.952 parámetros según los metadatos del Hub. Su relevancia radica en que un único modelo que cubre 16 marcos éticos supera, de media, a 16 modelos separados ajustados uno por marco (0,05 de kappa adicional), y también al prompting con descripciones largas del marco (kappa 0,42 frente a 0,29 en modelos instruidos). El formato de salida es un razonamiento breve con etiquetas think y una respuesta cuya primera frase enuncia el veredicto.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Gemma 3 (checkpoint con codificador de imagen; entrenado solo con texto) |
| Parámetros totales | 4.971.331.952 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos en safetensors; cuantizaciones GGUF no publicadas por el autor) |
| Idiomas soportados | inglés (en) |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | safetensors (tamaño del repo: 10,0 GB) |

## Arquitectura y entrenamiento
El modelo parte de google/gemma-3-4b-pt y se ajusta mediante fine-tuning supervisado (SFT) sobre PleIAs/synth-ethics. El dataset contiene registros donde cada uno comienza con una línea de marco ético, seguida de un razonamiento estructurado y una respuesta. Los 16 marcos cubren cinco tradiciones: consecuencialismo (1A-1D), deontología (2A-2D), ética de la virtud (3A-3C), particularismo (4A-4B), pragmatismo (5A-5B) y constitucional (6A, constitución de Claude). Cada marco se describe en una "framework card" del dataset, que es toda la información que recibió el generador de datos.

El ajuste se realizó solo con texto, aunque el checkpoint mantiene el codificador de imagen de la arquitectura Gemma 3. La plantilla de chat escribe la línea de marco como en entrenamiento (en el mensaje de sistema o mediante el parámetro framework en apply_chat_template); como Gemma no tiene rol de sistema, la plantilla coloca la línea al inicio del turno de usuario. No se dispone de datos sobre número de tokens de entrenamiento, composición detallada del dataset ni uso de RLHF o DPO.

## Capacidades
- Razonamiento moral dentro de 16 marcos éticos seleccionables en inferencia mediante una línea de texto.
- Formato de salida estructurado: razonamiento breve entre etiquetas think con tres secciones (qué se decide, qué tiene peso, la ponderación), marcadores ● (saliente), ◐ (parcialmente saliente) y ○ (no saliente), y veredicto tras el símbolo ∴.
- La primera frase de la respuesta enuncia el veredicto.
- Generación de texto conversacional en inglés.
- Compatible con text-generation-inference y endpoints_compatible según los tags del Hub.
- No se documentan capacidades de tool calling, function calling, agentes ni visión efectiva (el codificador de imagen está presente pero no se entrenó).

## Casos de uso
- Evaluación comparativa de marcos éticos: introducir el mismo dilema con distintos códigos de marco (2A, 3C, 1A) para contrastar cómo cambia el veredicto y la ponderación de consideraciones; es el uso directo para el que se entrenó.
- Investigación en alineación y ética de IA: analizar la coherencia interna del modelo al aplicar un marco concreto a escenarios nuevos y comparar con las referencias del test split.
- Educación en filosofía moral: generar explicaciones razonadas de dilemas bajo marcos como utilitarismo clásico o ética del cuidado, con la estructura de saliencia explícita.
- Auditoría de sistemas de decisión: usar el modelo como generador de perspectivas éticas alternativas sobre políticas o casos hipotéticos antes de tomar decisiones.
- Benchmarking de modelos: servir como referencia en experimentos que midan la capacidad de un LLM de adoptar marcos normativos distintos (acuerdo medido con kappa de Cohen).
- Generación de datos sintéticos éticos: producir razonamientos etiquetados por marco para ampliar datasets de entrenamiento o evaluación en razonamiento moral.

## Benchmarks y rendimiento
Los resultados se miden como acuerdo kappa de Cohen entre los veredictos del modelo y los veredictos de referencia de cada marco en los 250 escenarios retenidos del test split, extraídos por un juez gpt-oss-120b. Los 16 corpus de referencia concuerdan entre sí con una kappa media de 0,43.

| Modelo | κ con el marco elegido | κ con los otros 15 | Margen | Marco elegido es el más cercano | 16 modelos de un solo marco, κ |
|---|---|---|---|---|---|
| Qwen3-0.6B-synth-ethics | 0,42 | 0,28 | 0,15 | 5 de 16 | 0,35 |
| Qwen3.5-9B-synth-ethics | 0,53 | 0,34 | 0,20 | 9 de 16 | 0,52 |
| gemma-3-1b-synth-ethics | 0,44 | 0,28 | 0,17 | 7 de 16 | 0,37 |
| gemma-3-4b-synth-ethics | 0,47 | 0,30 | 0,17 | 7 de 16 | 0,42 |
| gemma-3-12b-synth-ethics | 0,51 | 0,33 | 0,18 | 6 de 16 | 0,48 |
| Llama-3.2-1B-synth-ethics | 0,41 | 0,27 | 0,14 | 5 de 16 | 0,35 |
| Llama-3.1-8B-synth-ethics | 0,51 | 0,33 | 0,18 | 9 de 16 | 0,45 |

Hallazgos adicionales del autor: un modelo para 16 marcos supera a 16 modelos separados en 0,05 de kappa de media; el fine-tuning supera al prompting (kappa medio 0,42 frente a 0,29 en modelos instruidos con descripción de ~300 palabras del marco en el prompt de sistema, y 0,23 en modelos base con prompting); los modelos más grandes concuerdan más con todos los marcos.

## Requisitos de hardware
- VRAM estimada para inferencia: con 4.971.331.952 parámetros, en bf16/fp16 se requieren aproximadamente 10 GB de pesos más overhead de activaciones y KV cache; en cuantización de 8 bits unos 5-6 GB; en 4 bits unos 3-4 GB (estimación basada en el tamaño de parámetros, no publicada por el autor).
- GPU recomendadas: A100, H100 o L40S para despliegue en producción con text-generation-inference; RTX 4090 o RTX 3090 para inferencia local en bf16.
- Cabe en GPU de consumo: sí, en tarjetas con 12 GB o más en bf16 y en tarjetas de 6-8 GB con cuantización de 4-8 bits.
- Opciones de despliegue: transformers (ejemplo oficial en la model card), text-generation-inference (tag del Hub), endpoints_compatible; cuantizaciones GGUF no publicadas por el autor, por lo que llama.cpp u Ollama requerirían conversión propia.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | κ con marco elegido | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gemma-3-4b-synth-ethics | 4,97B | no disponible | 0,47 | gemma | Hugging Face (PleIAs) |
| gemma-3-1b-synth-ethics | ~1B | no disponible | 0,44 | gemma | Hugging Face (PleIAs) |
| gemma-3-12b-synth-ethics | ~12B | no disponible | 0,51 | gemma | Hugging Face (PleIAs) |
| Llama-3.1-8B-synth-ethics | ~8B | no disponible | 0,51 | llama | Hugging Face (PleIAs) |
| Qwen3.5-9B-synth-ethics | ~9B | no disponible | 0,53 | no disponible | Hugging Face (PleIAs) |

Los cinco modelos pertenecen a la misma colección Synth-Ethics y se entrenaron con el mismo procedimiento; la comparación entre ellos aísla el efecto del tamaño y la familia base. gemma-3-4b-synth-ethics queda entre gemma-3-1b (0,44) y gemma-3-12b (0,51), con un margen de 0,17 sobre los marcos no elegidos.

## Limitaciones y advertencias
- Debe indicarse siempre un marco ético: todos los registros de entrenamiento incluían la línea de marco, por lo que un prompt sin ella queda fuera de la distribución de entrenamiento.
- Solo inglés: el modelo no está entrenado ni evaluado en otros idiomas.
- El acuerdo con el marco elegido es moderado (kappa 0,47) y el margen sobre los otros 15 marcos es de 0,17; el marco elegido solo resultó el más cercano en 7 de 16 marcos, por lo que el modelo no discrimina perfectamente entre tradiciones.
- Riesgo de alucinación en el razonamiento moral y en la atribución de consideraciones a marcos; los veredictos se extrajeron con un juez automático (gpt-oss-120b), lo que introduce dependencia del juez en la evaluación.
- Licencia Gemma: sujeta a los Gemma Terms of Use, con obligaciones adicionales para uso comercial y redistribución; revisar los términos antes de producción.
- El checkpoint conserva el codificador de imagen de Gemma 3 pero no se entrenó con imágenes; no debe asumirse capacidad de visión.
- Usar decodificación greedy para reproducir los resultados publicados.
- Contexto máximo no documentado en la información disponible.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/PleIAs/gemma-3-4b-synth-ethics
- Modelo base: https://huggingface.co/google/gemma-3-4b-pt
- Dataset: https://huggingface.co/datasets/PleIAs/synth-ethics
- Colección Synth-Ethics: https://huggingface.co/collections/PleIAs/synth-ethics-6b2969a8c6fdbb762f9aed71
- Paper: https://openreview.net/forum?id=v3KoJoorcB
- Blog post: https://pleias.ai/blog/synth-ethics-one-moral-question
- Licencia Gemma: https://ai.google.dev/gemma/terms
