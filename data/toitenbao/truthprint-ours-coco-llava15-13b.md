# ToiTenBao/truthprint-ours-coco-llava15-13b

## Resumen

TruthPrInt (variante COCO para LLaVA-1.5-13B) es una sonda de deteccion de alucinacion de objetos entrenada sobre las activaciones internas del modelo vision-lenguaje LLaVA-1.5-13B. No es un modelo generativo: es un clasificador ligero que, a partir de las representaciones ocultas de las capas 10, 15, 20, 25 y 30 del decoder de LLaVA, estima si un objeto mencionado en una respuesta del modelo aparece realmente en la imagen. Lo publica el usuario ToiTenBao en Hugging Face y esta pensado como componente de auditoria y filtrado para pipelines de VLM.

El artefacto se distribuye con tres semillas de entrenamiento independientes (0, 42 y 1337) y con caches de caracteristicas precalculadas sobre tres corpus: el holdout de COCO test, AMBER y POPE-Adversarial. La model card advierte explicitamente de que no es intercambiable con la version de 7B: la geometria de caracteristicas, las capas seleccionadas y los umbrales son especificos de este backbone de 13B.

Su relevancia actual radica en que ataca uno de los fallos mas persistentes de los VLM en produccion, la alucinacion de objetos, mediante una sonda externa que no requiere reentrenar el modelo base ni modificar su decodificacion. El repositorio ocupa 7,7 GB, coherente con almacenar checkpoints de sonda, caches de caracteristicas y metadatos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sonda sobre decoder transformer de LLaVA-1.5-13B (40 capas, hidden 5120, 40 cabezas); capas de sonda 10, 15, 20, 25, 30; capa TruthPrInt 20 |
| Parametros totales | No disponible para la sonda; modelo base LLaVA-1.5-13B con 13.000 millones de parametros |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (el backbone LLaVA-1.5 es predominantemente ingles, no confirmado en la model card) |
| Licencia | No disponible |
| Formato de pesos | No disponible; el repositorio contiene `checkpoints/`, `cache/` y `metadata/` en formato propio |

## Arquitectura y entrenamiento

La sonda opera sobre las activaciones de un LLaVA-1.5-13B con rejilla de parches visuales de 24 x 24. Se extraen caracteristicas de cinco capas del decoder (10, 15, 20, 25 y 30) y la capa 20 se designa como capa TruthPrInt principal. El entrenamiento se repite con tres semillas independientes, y la model card indica explicitamente que no deben combinarse en ensemble.

El corpus de entrenamiento consta de 10.000 imagenes de COCO train2014 divididas 80/20 por imagen: 8.000 imagenes de entrenamiento con 54.253 spans de objeto y 2.000 de holdout con 13.789 spans. Las captiones se generan con el propio modelo de 13B, de modo que el corpus no coincide con el de la version de 7B. Los umbrales se seleccionan por mejor F1 en el split de validacion de COCO y se congelan antes de evaluar en test, AMBER y POPE, lo que constituye una practica metodologica correcta para evitar fuga de informacion. El repositorio incluye `metadata/model_profile.json` con el identificador de modelo, capas, anchura, cabezas y rejilla visual, y `metadata/manifest.json` con la procedencia del corpus y de los caches.

## Capacidades

- Deteccion de alucinacion de objetos: clasifica pares (imagen, mencion de objeto) como presentes o alucinados a partir de caracteristicas internas del VLM.
- Evaluacion zero-shot sobre AMBER y POPE-Adversarial usando umbrales congelados de COCO.
- Reproducibilidad mediante tres semillas independientes con umbrales por semilla registrados en `metadata/thresholds.json`.
- Reutilizacion de caches de caracteristicas precalculadas para evitar recalcular el forward pass del backbone.
- Verificacion de compatibilidad de perfil mediante `model_workflow.sh show-profile`.
- No es un modelo generativo: no produce texto, no soporta tool calling ni razonamiento multi-paso por si mismo.

## Casos de uso

- Auditoria de pipelines VLM en produccion: interceptar las respuestas de LLaVA-1.5-13B y marcar menciones de objetos con baja puntuacion de la sonda antes de mostrarlas al usuario final.
- Filtrado de datasets de captioning: procesar captiones generadas automaticamente y descartar aquellas con alta tasa de objetos alucinados, usando los caches de caracteristicas para acelerar el proceso.
- Investigacion en interpretabilidad: analizar que capas del decoder concentran la senal de veracidad de objetos, comparando las capas 10, 15, 20, 25 y 30.
- Evaluacion comparativa de VLM: usar la sonda como metrica auxiliar de fidelidad visual junto a POPE o AMBER en estudios de modelos.
- Control de calidad en asistentes de accesibilidad: verificar que las descripciones de imagenes para usuarios con discapacidad visual no incluyan objetos inexistentes.
- Moderacion de contenido visual: detectar afirmaciones sobre objetos en imagenes que no se corresponden con el contenido real en flujos de revision automatizada.
- Baseline metodologico: servir de referencia reproducible (tres semillas, umbrales congelados) para nuevas sondas de alucinacion sobre otros backbones.

## Benchmarks y rendimiento

Resultados de la model card, media +/- desviacion tipica sobre las tres semillas.

| Conjunto | n | Positivos | AUROC | AUPRC | ACC | F1 |
|---|---|---|---|---|---|---|
| COCO test holdout (mention view) | 13.787 | 16,19 % | 0,9283 +/- 0,0019 | 0,7195 +/- 0,0057 | 0,8224 +/- 0,0133 | 0,6228 +/- 0,0147 |
| AMBER (zero-shot estricto) | 2.367 filas / 977 imagenes | 5,37 % | 0,8657 +/- 0,0044 | 0,2912 +/- 0,0126 | 0,7350 +/- 0,0314 | 0,2602 +/- 0,0183 |
| POPE-Adversarial (zero-shot) | 3.000 | 18,9 % | 0,5809 +/- 0,0151 | 0,1986 +/- 0,0034 | No disponible | No disponible |

Umbral de mejor F1 en validacion por semilla: -12,675 (semilla 0), -4,2534 (semilla 42) y 1,8123 (semilla 1337). En AMBER solo se puntuan 2.367 de 3.350 pares candidatos, ya que los sustantivos mencionados por el modelo de 13B sin etiqueta humana en AMBER no se evaluan.

## Requisitos de hardware

- La sonda en si es ligera, pero requiere ejecutar el backbone LLaVA-1.5-13B para extraer caracteristicas si no se usan los caches incluidos.
- VRAM para LLaVA-1.5-13B en FP16: aproximadamente 26-28 GB, lo que exige A100 40 GB, H100 o similar.
- En cuantizacion de 8 bits cabe en GPUs de 24 GB (RTX 3090, RTX 4090); en 4 bits podria caber en 16 GB, aunque la cuantizacion puede alterar la geometria de caracteristicas y los umbrales.
- Los caches de caracteristicas incluidos en el repositorio permiten evaluar sin reejecutar el backbone, reduciendo el requisito a CPU y memoria RAM para cargar los ficheros.
- Opciones de despliegue: no disponible en la model card; el flujo se gestiona mediante `model_workflow.sh` y el contrato de `metadata/model_profile.json`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Backbone | Enfoque | Licencia |
|---|---|---|---|---|
| TruthPrInt COCO LLaVA-1.5-13B | Sonda de alucinacion | LLaVA-1.5-13B | Caracteristicas internas, 5 capas, 3 semillas | No disponible |
| TruthPrInt 7B (misma familia) | Sonda de alucinacion | LLaVA-1.5-7B | Misma metodologia, corpus y geometria distintos | No disponible |
| POPE | Benchmark | Multiples VLM | Evaluacion de alucinacion por preguntas | No disponible |
| AMBER | Benchmark | Multiples VLM | Evaluacion de alucinacion y atributos | No disponible |

No se dispone de datos comparativos de rendimiento frente a otras sondas en la informacion proporcionada.

## Limitaciones y advertencias

- La sonda es especifica del backbone LLaVA-1.5-13B; no es intercambiable con la version de 7B ni con otros modelos.
- Cualquier cambio en el perfil del modelo exige reconstruir los caches, segun advierte la model card.
- Las tres semillas son independientes y no deben combinarse en ensemble.
- El rendimiento cae de forma notable en zero-shot: AUROC 0,5809 en POPE-Adversarial, proximo al azar, y AUPRC 0,2912 en AMBER.
- En AMBER solo se evalua el 70,7 % de los pares candidatos (2.367 de 3.350), lo que limita la comparabilidad con otros trabajos.
- El corpus de captiones lo genera el propio modelo de 13B, lo que puede introducir sesgos correlacionados con sus propios patrones de error.
- Licencia no declarada: no hay autorizacion explicita para uso comercial.
- No se especifican idiomas soportados ni sesgos conocidos.
- No es un modelo generativo; no debe presentarse como sustituto de un VLM.

## Enlaces

- Hugging Face: https://huggingface.co/ToiTenBao/truthprint-ours-coco-llava15-13b
- Modelo base: https://huggingface.co/llava-hf/llava-1.5-13b-hf
- No se han encontrado en la informacion disponible enlaces a papers, blogs, repositorios de codigo ni demos adicionales.
