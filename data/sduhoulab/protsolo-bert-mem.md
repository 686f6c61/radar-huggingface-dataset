# sduhoulab/ProtSolo-BERT-Mem

## Resumen

ProtSolo-BERT-Mem es un modelo de clasificación de tokens a nivel de residuo para la predicción de interacciones proteína-proteína (PPI), desarrollado por el grupo sduhoulab. Se trata de un fine-tuning del modelo base Rostlab/prot_bert, un BERT especializado en secuencias de proteínas, sobre una tarea concreta de etiquetado por residuo con dos clases: 0 para residuos no implicados en interacción y 1 para residuos que forman parte de una interfaz de interacción proteína-proteína.

El modelo resuelve un problema clásico de bioinformática estructural: determinar qué posiciones de una secuencia proteica participan en la unión con otra proteína. A diferencia de clasificadores a nivel de secuencia completa, ProtSolo-BERT-Mem produce una probabilidad por residuo, lo que permite localizar los sitios de interfaz con resolución de aminoácido. Esto es relevante para anotación funcional, diseño de mutantes, estudios de docking y priorización de dianas terapéuticas.

Con 418.883.586 parámetros y un tamaño de repositorio de 1,7 GB, el modelo se distribuye en formato safetensors y es compatible con la librería transformers y con endpoints de inferencia estándar. La información pública disponible es muy limitada: no se documentan datos de entrenamiento, licencia ni benchmarks, y el repositorio no registra descargas ni interacciones en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (transformer encoder bidireccional) para token classification, fine-tune de Rostlab/prot_bert |
| Parametros totales | 418.883.586 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el modelo base prot_bert admite secuencias de hasta 512 tokens, dato no confirmado en la model card) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el modelo opera sobre secuencias de aminoácidos, no sobre lenguaje natural) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Pipeline | token-classification |
| Clases de salida | 0 = non-PPI, 1 = PPI |
| Modelo base | Rostlab/prot_bert |
| Tamano del repositorio | 1,7 GB |

## Arquitectura y entrenamiento

La arquitectura corresponde a un transformer encoder de tipo BERT adaptado al dominio proteico. El modelo base Rostlab/prot_bert fue preentrenado sobre secuencias de proteínas mediante objetivos de modelado de lenguaje enmascarado, por lo que su tokenizador opera sobre aminoácidos en lugar de subpalabras de lenguaje natural. Sobre esta base, sduhoulab aplica una cabeza de clasificación de tokens que emite dos logits por posición (non-PPI y PPI), permitiendo obtener una probabilidad de interfaz por residuo tras aplicar softmax.

No se dispone de información sobre el conjunto de datos de fine-tuning, el número de secuencias utilizadas, la composición del dataset, el esquema de etiquetado a nivel de residuo ni si se aplicaron técnicas de regularización, balanceo de clases o ajuste fino con datos de contacto estructural. Tampoco se documentan innovaciones técnicas adicionales como atención lineal, decodificación especulativa o estrategias de entrenamiento multi-tarea. La model card se limita a indicar el modelo base, el orden de clases y un ejemplo de inferencia.

## Capacidades

- Predicción de interacciones proteína-proteína a nivel de residuo: emite una probabilidad por aminoácido de la secuencia de entrada.
- Clasificación binaria por token con orden de clases documentado (0 = non-PPI, 1 = PPI).
- Procesamiento de secuencias proteicas mediante tokenizador específico con `do_lower_case=False`, tal como indica el ejemplo de la model card.
- Integración con `AutoModelForTokenClassification` y `AutoTokenizer` de la librería transformers.
- Compatibilidad con endpoints de inferencia (`endpoints_compatible` en los tags del repositorio).
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.
- No se documentan capacidades multilingües en el sentido habitual; el dominio de entrada son secuencias de aminoácidos.

## Casos de uso

- Anotación de sitios de interfaz en proteínas sin estructura resuelta: dada una secuencia, el modelo devuelve una probabilidad por residuo que permite localizar candidatos a formar parte de una interfaz PPI, útil cuando no hay estructura experimental disponible.
- Priorización de mutantes en estudios de unión: las posiciones con alta probabilidad de PPI pueden orientar el diseño de mutaciones dirigidas a alterar o preservar interacciones, reduciendo el espacio de búsqueda experimental.
- Filtrado previo en pipelines de docking proteína-proteína: las predicciones por residuo pueden restringir las regiones de la superficie a explorar por herramientas de acoplamiento molecular, disminuyendo el coste computacional.
- Anotación funcional de proteomas: el modelo puede aplicarse de forma sistemática sobre secuencias para enriquecer anotaciones existentes con información de propensión a interacción por residuo.
- Análisis de variantes y mutaciones en contexto clínico o de investigación: evaluar si una variante cae en una región predicha como interfaz puede ayudar a priorizar variantes de significado incierto para validación experimental.
- Investigación en biología estructural computacional: como componente de un pipeline que combine predicciones de contacto, estructura y PPI para generar hipótesis sobre complejos proteicos.
- Docencia y prototipado en bioinformática: el ejemplo de inferencia incluido en la model card permite integrar el modelo rápidamente en cuadernos de experimentación con transformers y PyTorch.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (fp32): aproximadamente 1,7 GB solo para pesos, más memoria para activaciones y tokenizador; en la práctica, un entorno con 4-6 GB de VRAM es suficiente para secuencias de longitud moderada.
- VRAM estimada en fp16 o bf16: alrededor de 0,9-1 GB para pesos, con margen adicional para activaciones.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para inferencia en fp32; tarjetas como RTX 3060, RTX 4060, RTX 4090, A100 o H100 son válidas. El modelo es pequeño para los estándares actuales y no requiere hardware de datacenter.
- Cabe en GPU de consumo: sí, en la mayoría de tarjetas consumer con 4 GB o más de VRAM, incluyendo portátiles de gama media.
- Opciones de despliegue: transformers con PyTorch (opción documentada en la model card), endpoints de inferencia compatibles, y potencialmente vLLM o TGI aunque no se documenta soporte explícito. llama.cpp y Ollama no están documentados para este modelo.
- Latencia y throughput: no disponibles. Al tratarse de un BERT base de 418 millones de parámetros, se espera una latencia baja por secuencia en GPU moderna, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sduhoulab/ProtSolo-BERT-Mem | 418.883.586 | no disponible | PPI por residuo | no disponible | Hugging Face |
| Rostlab/prot_bert | no disponible en esta ficha | hasta 512 tokens (modelo base) | Embeddings proteicos | no disponible en esta ficha | Hugging Face |
| Otros clasificadores PPI basados en prot_bert | no disponible | no disponible | PPI por residuo o por secuencia | no disponible | no disponible |

No se dispone de información suficiente para establecer una comparativa cuantitativa con alternativas específicas de la misma tarea. La comparación más directa es con el modelo base Rostlab/prot_bert, del que ProtSolo-BERT-Mem hereda la arquitectura y el tokenizador, y con otros fine-tunes de prot_bert para predicción de PPI, para los que no se aportan datos en la información disponible.

## Limitaciones y advertencias

- No se documenta la licencia, lo que impide confirmar si el uso comercial está permitido; es imprescindible contactar con el autor antes de cualquier despliegue en producción.
- No se documentan los datos de entrenamiento, por lo que se desconoce el sesgo del conjunto (especies representadas, balance de clases, tipo de interacciones) y su posible impacto en dominios distintos al de entrenamiento.
- Riesgo de alucinación en el sentido de falsos positivos: el modelo puede asignar alta probabilidad de PPI a residuos que no participan en interfaces reales, especialmente en proteínas alejadas de la distribución de entrenamiento.
- El modelo base prot_bert tiene una longitud máxima de secuencia limitada (habitualmente 512 tokens); secuencias proteicas más largas requerirán truncamiento o segmentación, con la consiguiente pérdida de contexto.
- No se documenta el rendimiento en proteínas de membrana, proteínas intrínsecamente desordenadas o complejos multiproteicos, dominios donde los clasificadores PPI suelen degradarse.
- El repositorio no registra descargas ni interacciones, lo que sugiere ausencia de validación comunitaria independiente.
- El orden de clases (0 = non-PPI, 1 = PPI) es crítico para interpretar correctamente las salidas; un uso incorrecto del índice puede invertir las predicciones.
- No se documentan cuantizaciones oficiales ni formatos GGUF, por lo que el despliegue en entornos ligeros requerirá conversión manual.
- El modelo no sustituye a la validación experimental: sus predicciones deben tratarse como hipótesis a contrastar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sduhoulab/ProtSolo-BERT-Mem
- Modelo base Rostlab/prot_bert: https://huggingface.co/Rostlab/prot_bert
- Perfil del autor en Hugging Face: https://huggingface.co/sduhoulab
