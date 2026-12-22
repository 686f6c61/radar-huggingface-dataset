# zzzmahesh/BERT-Mini-WSP-Routes-v2

## Resumen
BERT-Mini-WSP-Routes-v2 es un checkpoint de investigación publicado por el usuario zzzmahesh que parte de google/bert_uncased_L-4_H-256_A-4 y aplica una edición de pesos supervisada (weight-space programming) sobre una única matriz feed-forward interna. El modelo se presenta como un encoder enmascarado orientado a enrutamiento de intenciones en ocho clases derivadas de Banking77, mediante la comparación de logits en la posición [MASK] para ocho palabras verbales fijas.

La relevancia es metodológica más que de producto: el autor documenta que la edición eleva el acierto en un conjunto fijo de 320 ejemplos de 47/320 a 271/320, pero también advierte de que el ganador de vocabulario completo cambia en 4/96 prompts, que un clasificador de n-gramas de caracteres alcanza 301/320 y que reformular el prompt puede revertir la ganancia. Es, por tanto, una pieza para estudiar edición de modelos y sensibilidad a prompts, no un modelo listo para producción.

Con 11.201.594 parámetros y una arquitectura BERT Mini de 4 capas y dimensión oculta 256, el checkpoint es muy ligero y se carga con Transformers en precisión original y modo evaluación, sin hooks ni código remoto adicionales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | BERT (encoder transformer, uncased), L-4 H-256 A-4 |
| Parámetros totales | 11.201.594 |
| Parámetros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible (heredada del base google/bert_uncased_L-4_H-256_A-4, no especificada en la ficha) |
| Tipos de cuantización | no disponible (el autor indica cargar en precisión original) |
| Idiomas soportados | no disponible (el base es uncased en inglés; no se declara lista de idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento
El modelo es un BERT Mini con 4 capas, dimensión oculta 256 y 4 cabezas de atención, tomado del checkpoint google/bert_uncased_L-4_H-256_A-4 en la revisión 387825ce42dbb39b87911cdf8e383ee3b25184f8. Sobre esos pesos se aplicó una modificación supervisada de un único peso feed-forward interno, guiada por etiquetas de soporte y una respuesta de puntuación medida (weight-space programming). El autor indica que el modelo guardado reproduce las 320 predicciones de opción fija registradas tras recargar, y que los cambios y checksums de tensores están documentados en wsp.json.

No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO; el procedimiento descrito es una edición de pesos supervisada, no un reentrenamiento completo. La innovación destacable es precisamente esa edición localizada de un peso interno con verificación de checksums y reproducibilidad de predicciones, junto con la evaluación de estabilidad del ganador de vocabulario completo y de la sensibilidad al fraseo del prompt.

## Capacidades
- Relleno de máscara (fill-mask) sobre texto en inglés no case-sensitive, heredado del encoder base.
- Enrutamiento de intenciones en ocho clases de Banking77 mediante comparación de logits en la posición [MASK] para las palabras apple, cancel, pin, country, phone, close, identity y visa, correspondientes a los índices de etiqueta [2, 8, 21, 24, 42, 55, 69, 73].
- Clasificación de opción fija: el autor reporta 271/320 aciertos frente a 47/320 del encoder sin editar.
- Evaluación de estabilidad de vocabulario completo: el ganador cambia en 4/96 prompts, con una KL media de 0,03089 nats.
- No se declara soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.
- Capacidades multilingües: no disponibles; el modelo base es uncased en inglés.

## Casos de uso
- Estudio de edición de pesos (weight-space programming): usar el checkpoint como referencia reproducible para comparar el encoder original y el editado en la misma tarea de enrutamiento, verificando los checksums de wsp.json.
- Investigación sobre sensibilidad a prompts: evaluar cómo el cambio de fraseo revierte la ganancia reportada, añadiendo la plantilla "The topic is [MASK]." a preguntas de Banking77 y midiendo el acierto en opción fija.
- Análisis de calibración y colapso de vocabulario: medir la KL media (0,03089 nats) y el cambio del ganador de vocabulario completo en 4/96 prompts para estudiar efectos secundarios de la edición.
- Línea base ligera para clasificación de intenciones en prototipos: con 11,2 M de parámetros y carga directa en Transformers, sirve como baseline rápida en experimentos de enrutamiento de ocho clases antes de escalar a modelos mayores.
- Comparación con clasificadores alternativos: contrastar el rendimiento del encoder editado (271/320) frente a un clasificador de n-gramas de caracteres (301/320) para decidir si merece la pena el enfoque de edición de pesos.
- Docencia y divulgación técnica: ilustrar con un caso concreto y verificable los límites de las modificaciones localizadas de pesos y la diferencia entre acierto en opción fija y comportamiento real del modelo.

## Benchmarks y rendimiento

| Medición | Resultado |
|---|---|
| Encoder sin editar, opción fija (8 clases) | 47/320 |
| Checkpoint editado, opción fija (8 clases) | 271/320 |
| Cambio del ganador de vocabulario completo | 4/96 prompts |
| KL media | 0,03089 nats |
| Acierto con verbalizador correcto sin restricción | 0/320 |
| Clasificador de n-gramas de caracteres | 301/320 |
| Reproducibilidad tras recarga | 320/320 predicciones de opción fija |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible; las cifras anteriores son mediciones locales de investigación bajo las reglas de puntuación declaradas por el autor.

## Requisitos de hardware
- VRAM estimada para inferencia: inferior a 1 GB en fp32 para 11,2 M de parámetros (aproximadamente 45 MB de pesos más activaciones y overhead del runtime); no se proporcionan cifras oficiales.
- GPU recomendadas: no disponible; por tamaño, cualquier GPU consumer reciente es suficiente y también es viable en CPU.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos unos cientos de MB libres; no se especifican modelos concretos.
- Opciones de despliegue: Transformers (AutoModelForMaskedLM y AutoTokenizer) en precisión original y modo evaluación; el autor indica que no se requieren hooks de inferencia ni código remoto. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BERT-Mini-WSP-Routes-v2 | 11,2 M | no disponible | 271/320 en opción fija (8 clases) | Apache 2.0 | Hugging Face, transformers |
| google/bert_uncased_L-4_H-256_A-4 | 11,2 M (aprox.) | no disponible | 47/320 en opción fija (8 clases) | Apache 2.0 | Hugging Face, transformers |
| Clasificador de n-gramas de caracteres (referencia del autor) | no aplica | no aplica | 301/320 | no disponible | no disponible |

No se dispone de datos para comparar con otros modelos de la misma categoría fuera de las referencias incluidas en la model card.

## Limitaciones y advertencias
- Sesgos conocidos: no se documentan sesgos específicos; el modelo base es uncased en inglés y los datos de Banking77 son de atención al cliente bancaria, con posibles sesgos de dominio.
- Riesgo de alucinación: el modelo es un encoder de relleno de máscara, no un generador; el riesgo se traslada a la interpretación de los logits y a la elección de verbalizadores.
- Limitación de contexto e idioma: no se especifica la longitud de contexto; el base está entrenado en inglés no case-sensitive.
- Restricción de licencia: Apache 2.0 permite uso comercial, pero el autor aclara que la modificación independiente no implica respaldo de los autores originales.
- Caveat de producción: el autor advierte de que las comparaciones son mediciones locales de investigación, no establecen habilidad general de código ni fiabilidad financiera, y que el cambio de fraseo del prompt puede revertir la ganancia; recomienda probar con entradas propias y conservar el checkpoint original para rollback.
- El acierto con verbalizador correcto sin restricción es 0/320, lo que indica que el modelo no resuelve la tarea fuera del conjunto restringido de ocho palabras.
- La model card indica que no se automatizan decisiones sobre clientes.
- Los datos de Banking77 se adaptaron de PolyAI Banking77 (Casanueva et al., 2020, CC BY 4.0) con filtrado de clases, eliminación de duplicados, selección de subconjunto y etiquetas cortas.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/zzzmahesh/BERT-Mini-WSP-Routes-v2
- Modelo base: https://huggingface.co/google/bert_uncased_L-4_H-256_A-4
- Revisión del modelo base: https://huggingface.co/google/bert_uncased_L-4_H-256_A-4/tree/387825ce42dbb39b87911cdf8e383ee3b25184f8
- Dataset Banking77: https://huggingface.co/datasets/PolyAI/banking77
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
- Documentación de cambios y checksums: wsp.json (incluido en el repositorio del modelo)
