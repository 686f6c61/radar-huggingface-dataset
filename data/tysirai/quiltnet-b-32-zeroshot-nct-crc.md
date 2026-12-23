# tysirai/QuiltNet-B-32-ZeroShot-NCT-CRC

## Resumen

QuiltNet-B-32-ZeroShot-NCT-CRC es un clasificador de imagenes histopatologicas en modo zero-shot para el protocolo histo/crc@v1, publicado por TysirAI sobre el modelo base QuiltNet-B-32 (un CLIP ViT-B/32 entrenado sobre el dataset Quilt-1M de un millon de pares imagen-texto en histopatologia, presentado por Ikezogwo et al. en NeurIPS 2023). El modelo resuelve la clasificacion multiclase de parches de tejido de cancer colorrectal (NCT-CRC-HE) sin reentrenamiento: puntua cada parche de imagen contra una unica embedding de texto por clase.

El paquete distribuido no incluye el codificador de texto: los pesos contienen el codificador de imagen, las embeddings de texto de las nueve clases y la escala de logits, de modo que la inferencia es una comparacion coseno directa. El repositorio ocupa 0,4 GB y declara 87.853.824 parametros en los metadatos del Hub.

Su relevancia practica es acotada: las metricas declaradas por el autor (52,53 % de accuracy y 50,74 % de balanced accuracy sobre CRC-VAL-HE-7K) indican un rendimiento moderado que, segun la propia model card, no debe usarse para diagnostico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CLIP ViT-B/32 (codificador de imagen ViT-B/32 con embeddings de texto precomputadas por clase) |
| Parametros totales | 87.853.824 (metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, entrada de imagen 224x224) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (prompts en ingles) |
| Licencia | MIT (pesos); codigo Apache-2.0; datos de entrenamiento: desconocida |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo deriva de QuiltNet-B-32, un CLIP con codificador de imagen ViT-B/32 entrenado sobre Quilt-1M (un millon de pares imagen-texto de histopatologia). Para la tarea de clasificacion zero-shot, TysirAI sustituye el codificador de texto por embeddings de texto precomputadas por clase, calculadas promediando las embeddings de cuatro plantillas de prompt del paper original ("a histopathology slide showing {c}", "histopathology image of {c}", "pathology tissue showing {c}", "presence of {c} tissue on image") sobre nueve clases: adipose, background, debris, lymphocytes, mucus, smooth muscle, normal colon mucosa, cancer-associated stroma y colorectal adenocarcinoma epithelium. La clase background se anade respecto a los nombres de clase del autor original.

La inferencia consiste en redimensionar (bicubica) y recortar centralmente la imagen a 224x224, normalizar con la media y desviacion tipica de CLIP, calcular la embedding de imagen y compararla con las embeddings de texto de clase, aplicando la escala de logits. La model card declara una fidelidad frente al CLIPModel original (wisdomik/QuiltNet-B-32, commit 8ce77289, con su codificador de texto) de 1,5e-06 en las probabilidades sobre el conjunto de fidelidad. No hubo reentrenamiento sobre los datos del protocolo: es estrictamente zero-shot.

## Capacidades

- Clasificacion multiclase de parches histopatologicos de cancer colorrectal en zero-shot (nueve clases del protocolo NCT-CRC-HE).
- Inferencia por lotes: las salidas `cls:logits` y `cls:probs` tienen forma `Tensor(B, C)`.
- Etiqueta predicha opcional (`cls:label`, int64) ademas de logits y probabilidades.
- No incluye generacion de texto, razonamiento, codigo, matematicas ni vision general.
- Sin soporte de tool calling, function calling ni agentes.
- Sin capacidades multilingues declaradas; los prompts estan en ingles.
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Prototipado de pipelines de analisis histopatologico: el modelo permite obtener una linea base zero-shot sobre parches NCT-CRC-HE sin entrenamiento, util para validar la infraestructura de carga de imagenes, normalizacion y evaluacion antes de invertir en modelos supervisados.
- Filtrado preliminar de parches en conjuntos de investigacion: con 52,53 % de accuracy sobre CRC-VAL-HE-7K, puede usarse como triaje de baja confianza en estudios exploratorios, nunca como criterio diagnostico.
- Comparativa de metodos zero-shot: sirve como referencia reproducible (prompts y pesos fijados) frente a otros clasificadores histopatologicos en estudios academicos.
- Evaluacion de fidelidad de conversiones: los pesos permiten reproducir el comportamiento de QuiltNet-B-32 sin cargar el codificador de texto, con tolerancias declaradas (atol 0,001 en logits, 0,0001 en probabilidades).
- Docencia e investigacion en vision-lenguaje aplicada a patologia: ilustra el mecanismo de clasificacion zero-shot de CLIP con prompts especificos de dominio.
- Integracion en notebooks y demos con la libreria `tysirai`: la interfaz `tysirai.load("hf://tysirai/QuiltNet-B-32-ZeroShot-NCT-CRC@v1")` expone directamente logits, probabilidades y etiqueta.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre el protocolo histo/crc@v1, run c7a00e6166e675c8 del board TysirAI histo-crc 2026.2:

| Dataset | Metrica | Valor |
|---|---|---|
| CRC-VAL-HE-7K (test, revision v1) | balanced_accuracy | 50,74 |
| CRC-VAL-HE-7K (test, revision v1) | accuracy | 52,53 |
| CRC-VAL-HE-7K (test, revision v1) | f1_macro | 46,28 |
| histo/crc@v1 average (revision 2026.2) | accuracy (average) | 52,53 |
| histo/crc@v1 average (revision 2026.2) | balanced_accuracy (average) | 50,74 |
| histo/crc@v1 average (revision 2026.2) | f1_macro (average) | 46,28 |

No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 87,85 M de parametros y pesos en safetensors (repo de 0,4 GB), la huella en memoria es inferior a 1 GB en precision completa y menor aun en fp16/bf16.
- GPU recomendadas: no disponibles; por tamano, cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superior) es suficiente, asi como CPU para lotes pequenos.
- Cabe en GPU consumer: si, por el tamano del modelo (menos de 0,5 GB de pesos).
- Opciones de despliegue: la model card solo documenta la libreria `tysirai` (carga `hf://`); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que ademas no aplican a un clasificador de vision de este tipo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada; la model card no incluye tabla comparativa con otras alternativas zero-shot sobre NCT-CRC-HE.

| Modelo | Parametros | Contexto | Rendimiento (CRC-VAL-HE-7K) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tysirai/QuiltNet-B-32-ZeroShot-NCT-CRC | 87.853.824 | no disponible | accuracy 52,53; balanced_accuracy 50,74; f1_macro 46,28 | MIT (pesos), Apache-2.0 (codigo) | Hugging Face |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La model card del autor original (wisdomik/QuiltNet-B-32) indica que el modelo es solo para investigacion y que cualquier uso en produccion queda fuera de alcance. No es apto para diagnostico.
- Rendimiento moderado: 52,53 % de accuracy y 46,28 de f1_macro en un problema de nueve clases implican una tasa de error alta; no debe usarse como unico criterio en decisiones clinicas o de investigacion sensible.
- Riesgo de alucinacion de clase: al ser zero-shot, puede asignar etiquetas plausibles pero incorrectas a tejidos fuera de distribucion.
- La clase background se anadio por parte de TysirAI y no figura en los nombres de clase originales del autor, lo que introduce una discrepancia respecto al protocolo de referencia.
- Los prompts estan en ingles y las embeddings de texto estan fijas; no hay soporte multilingue ni posibilidad de adaptar prompts sin recalcular embeddings con el codificador de texto original.
- Licencia de los datos de entrenamiento desconocida (Quilt-1M), lo que puede afectar a la redistribucion o al uso comercial de los pesos derivados.
- Las metricas declaradas no estan verificadas (`verified: false` en el model-index).
- No se documentan sesgos especificos ni comportamiento con imagenes de otras modalidades o resoluciones distintas de 224x224.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tysirai/QuiltNet-B-32-ZeroShot-NCT-CRC
- Paper Quilt-1M (arXiv:2306.11207): https://arxiv.org/abs/2306.11207
- Codigo original: https://github.com/wisdomikezogwo/quilt1m
- Pesos originales: https://huggingface.co/wisdomik/QuiltNet-B-32/resolve/8ce77289ce35a90b2f1db1137dfa4bc2df175e33/pytorch_model.bin
- Dataset de resultados del leaderboard: https://huggingface.co/datasets/tysirai/Histopathology-CRC-Leaderboard-results/tree/2026.2
