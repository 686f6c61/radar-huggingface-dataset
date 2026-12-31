# reaperdoesntknow/DistilQwen3-1.7B-uncensored

## Resumen
DistilQwen3-1.7B-uncensored es un ajuste fino por supervisión (SFT) del modelo Qwen3-1.7B-Distilled-30B-A3B, publicado por el usuario reaperdoesntknow bajo el sello Convergent Intelligence LLC. La familia se presenta como parte de una cadena de destilación construida sobre un marco matemático propio denominado Discrepancy Calculus (DISC), que descompone la distribución de salida del profesor en componentes suaves, de salto y de Cantor. El modelo resultante declara 2.031.739.904 parámetros totales y está orientado a generación de texto conversacional en entornos de borde (edge).

Su relevancia práctica es limitada pero concreta: se trata de una variante "uncensored" (sin las capas habituales de rechazo de contenido) de un modelo pequeño de 1,7B, pensado para despliegues locales en hardware modesto donde el filtrado editorial de los modelos alineados estándar resulta indeseable. No obstante, la model card está completamente sin rellenar (todos los campos figuran como "[More Information Needed]"), lo que impide verificar número de tokens de entrenamiento, composición del dataset, licencia o idiomas soportados.

La ficha se elabora, por tanto, con los metadatos del Hub y las etiquetas del repositorio; cualquier dato no presente en la información proporcionada se marca como "no disponible".

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de la familia Qwen3; detalles internos no disponibles) |
| Parametros totales | 2.031.739.904 (2,03B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en el repo (tamaño 4,1 GB en safetensors, compatible con cuantización posterior a GGUF/AWQ/GPTQ por su tamaño) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | Safetensors (biblioteca transformers) |

## Arquitectura y entrenamiento
La arquitectura base es un transformer de la familia Qwen3, del que este modelo es un derivado tras dos etapas: una destilación de conocimiento desde un modelo de 30B-A3B (que da lugar al checkpoint intermedio Qwen3-1.7B-Distilled-30B-A3B) y un ajuste fino posterior por supervisión (SFT) que produce la variante "uncensored" aquí descrita. Las etiquetas del repositorio confirman el uso de TRL y SFT, así como las técnicas de destilación de conocimiento y el objetivo de despliegue en edge.

El autor documenta el marco Discrepancy Calculus (DISC) como principio organizador: un operador de discrepancia que mide la masa local de error entre la distribución del profesor y la del estudiante, con descomposición medida-teórica en componentes absolutamente continuas, de salto y de Cantor según la identidad fundamental de Mesh. No se especifican hiperparámetros de entrenamiento, número de tokens, composición del dataset ni si hubo refuerzo por retroalimentación humana (RLHF) o DPO. Todo ello figura como no disponible en la model card.

## Capacidades
- Generación de texto conversacional (pipeline declarado: text-generation).
- Ajuste por SFT con etiqueta "conversational", orientado a diálogo multiturno.
- Capacidad declarada de destilación de conocimiento desde un modelo mayor (30B-A3B) a un estudiante de 1,7B.
- Variante "uncensored": no aplica las capas habituales de rechazo de contenido de los modelos alineados, lo que amplía el rango de respuestas generables pero elimina las salvaguardas estándar.
- Compatible con el ecosistema transformers, text-generation-inference y endpoints compatibles con la API del Hub.
- Razonamiento, matemáticas, código, tool calling, función de agente, multilingüismo y modos "thinking": no consta información verificable en el repositorio.
- Capacidades multimodales (visión, audio): no disponibles.

## Casos de uso
- Inferencia local en hardware de consumo: con 2,03B parámetros en bf16 ocupa aproximadamente 4,1 GB de pesos; en cuantización de 4 bits (Q4) cabría en unos 1,3 GB de VRAM, lo que permite ejecutarlo en una RTX 3060, RTX 4060 o incluso un portátil con GPU integrada de 8 GB. Adecuado para prototipos offline o entornos sin conexión.
- Juegos de rol y narrativa interactiva sin filtrado: la variante uncensored responde sin las restricciones editoriales del modelo base, lo que la hace idónea para ficción interactiva, generadores de personajes o narrativas de terror y mystery donde el filtrado degrada la experiencia.
- Procesamiento por lotes de texto en el broker: para tareas de etiquetado, resumen o reformulación en grandes volúmenes, un modelo de 1,7B en GPU única ofrece coste-eficiencia razonable frente a 7B o 14B; la ausencia de contexto especificado obliga a validar la ventana real antes de confiar en secuencias largas.
- Educación e investigación en destilación de conocimiento: el repositorio documenta explícitamente una cadena de destilación (30B-A3B → 1,7B → SFT) y un marco matemático (DISC), lo que sirve como caso de estudio reproducible para investigadores que quieran analizar el impacto del operador de discrepancia en la calidad del estudiante.
- Despliegue con text-generation-inference o endpoints compatibles: las etiquetas "text-generation-inference" y "endpoints_compatible" permiten integrarlo en un clúster TGI existente sin cambios en la API del cliente, útil para equipos que prueban modelos candidatos en su propia infraestructura.
- Generación asistida en aplicaciones de escritorio y plugins de editor: al no requerir GPU dedicada, puede incrustarse en asistentes de escritura o auto-completado en aplicaciones de escritorio, con la advertencia de que la calidad de razonamiento de un 1,7B destilado es limitada y debe medirse en cada dominio.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de MMLU, HumanEval, GSM8K ni de ninguna otra suite; los campos de evaluación figuran como "[More Information Needed]".

## Requisitos de hardware
- VRAM estimada en bf16/fp16: ~4,1 GB de pesos más overhead de activaciones (estimación práctica: 5-6 GB para secuencias moderadas).
- VRAM estimada en cuantización 4 bits (Q4): ~1,3-1,5 GB de pesos; en Q8: ~2,3-2,6 GB.
- GPU recomendadas: cualquier GPU con ≥6 GB de VRAM (RTX 2060 6GB, RTX 3060 8/12GB, RTX 4060, RTX 4070) para bf16; GPU con ≥4 GB (RTX 3050, GTX 1650 con cuantización Q4) para int8/4 bits; A100, H100 o L40S resultan sobredimensionadas para este tamaño y solo tendrían sentido para servir muchas peticiones en paralelo.
- Cabe en GPU de consumo: sí, en la práctica totalidad de las GPUs discretas de los últimos cinco años, y también en Apple Silicon (M1/M2/M3) vía llama.cpp con cuantización GGUF.
- Opciones de despliegue: transformers (biblioteca nativa), text-generation-inference (etiqueta oficial), endpoints compatibles del Hub, vLLM (compatible con arquitectura Qwen3), llama.cpp y Ollama conversión a GGUF (no se ofrece GGUF en el repo, requiere conversión por el usuario).
- Latencia y throughput estimados: no disponibles (no hay datos publicados); para un modelo de 2B en una RTX 4090 en bf16 se sitúa típicamente en decenas de miles de tokens por segundo por lotes grandes, pero es una estimación genérica no verificada para este checkpoint.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| DistilQwen3-1.7B-uncensored (este) | 2,03B | No disponible | No disponible | SFT sobre checkpoint destilado desde 30B-A3B; orientado a edge; model card vacía |
| Qwen3-1.7B (oficial) | ~1,7B | No disponible | Apache 2.0 (según familia Qwen3; no verificado en este repo) | Modelo base estándar, con alineación y salvaguardas; uso comercial permitido |
| reaperdoesntknow/Qwen3-1.7B-Distilled-30B-A3B (base) | ~1,7B | No disponible | No disponible | Checkpoint intermedio del que deriva esta variante; misma cadena de destilación |
| Llama 3.2 1B Instruct | ~1,2B | 128K (según model card oficial) | Llama 3.2 Community License | Alternativa de referencia para edge con licencia conocida y contexto declarado |

## Limitaciones y advertencias
- La model card está completamente sin rellenar: no se documentan sesgos, riesgos, idiomas, licencia ni uso previsto.
- La licencia figura como no disponible, lo que impide asumir permiso de uso comercial; el uso comercial no está acreditado y requiere confirmación directa con el autor.
- Al ser una variante "uncensored", no aplica las capas de rechazo estándar de los modelos alineados; el riesgo de salidas inapropiadas, violentas, sexuales o ilegales es sensiblemente mayor y la responsabilidad del filtrado recae por completo en la aplicación que la despliega.
- Un modelo de 2B parámetros tiene riesgo intrínseco de alucinación en tareas de razonamiento, matemáticas y hechos verificables; la destilación desde un 30B-A3B puede mitigarlo parcialmente pero no lo elimina.
- No se ha divulgado la longitud de contexto efectiva; aunque el modelo base Qwen3 soporta ventanas amplias, no está verificado que esta destilación las conserve.
- No se ha publicado evaluación alguna: resultado de benchmarks, evaluación de seguridad y comparativa con el modelo base están ausentes.
- La cadena de destilación pasa por dos checkpoints intermedios (Qwen3-1.7B-Distilled-30B-A3B y el SFT final), lo que puede acumular degradaciones en dominios no cubiertos por los datos de destilación.
- El marco DISC y la "Discrepancy Calculus" descritos en el README corresponden al autor; no hay publicación revisada por pares ni demo reproducible que valide su impacto empírico.
- En producción, conviene envolver el modelo con filtros propios, registro de prompts y evaluación A/B frente al Qwen3-1.7B oficial antes de exponerlo a usuarios finales.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/DistilQwen3-1.7B-uncensored
- Modelo base intermedio: https://huggingface.co/reaperdoesntknow/Qwen3-1.7B-Distilled-30B-A3B
- Perfil del autor: https://huggingface.co/reaperdoesntknow
- Repositorio de la serie DistilQwen3 (indicado en la model card): https://huggingface.co/reaperdoesntknow
- Referencia citada en la model card sobre cálculo de impacto ambiental (Lacoste et al., 2019): https://arxiv.org/abs/1910.09700
- Calculadora de impacto ambiental: https://mlco2.github.io/impact
- Paper, blog y demo del modelo: no disponibles.
