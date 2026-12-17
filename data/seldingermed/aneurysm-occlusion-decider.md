# seldingermed/aneurysm-occlusion-decider

## Resumen

`seldingermed/aneurysm-occlusion-decider` es un adaptador LoRA sobre el modelo base `perplexity-ai/pplx-decider-flash-v1.3` (4B parámetros, Apache-2.0) desarrollado por seldingermed para predecir la oclusión angiográfica de aneurismas intracraneales tras tres modalidades de tratamiento: coiling, embolización intrasacular y flow diversion. Dado un perfil clínico del aneurisma y del paciente (tamaño, cuello, localización, circulación, bifurcación, rotura, edad y sexo), devuelve la probabilidad de oclusión completa y de oclusión adecuada (completa o remanente de cuello) a un mes de seguimiento elegido, permitiendo comparar procedimientos para el mismo paciente.

El modelo se entrena con evidencia curada de 2.287 desenlaces de cohortes verificados por citas procedentes de 1.312 publicaciones y 6 resúmenes de ensayos pivotales de la FDA, 1.229 pacientes de tablas de casos publicadas en 206 artículos y efectos multivariables publicados. La adaptación consiste en LoRA de rango 16 y alpha 32 sobre 200 proyecciones del modelo base, con tres semillas por componente promediadas por margen medio y temperatura calibrada en cohortes de validación.

Su relevancia radica en que unifica en un único modelo de decisión la predicción de oclusión para procedimientos habitualmente evaluados con scores separados, y reporta AUC competitivas frente a los mejores scores publicados en oclusión adecuada para coiling (0,82 frente a 0,69 de He) e intrasacular (0,75 frente a 0,41 de Musmar), con validación externa en una cohorte independiente de 156 aneurismas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rank 16, alpha 32) sobre 200 proyecciones del modelo base `perplexity-ai/pplx-decider-flash-v1.3` (revisión `3df8d577c17facbdc995536bfb65785f1582a1e6`) |
| Parametros totales | 4B (modelo base); adaptador LoRA en repo de 0,4 GB |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 16 y alpha 32 aplicado sobre 200 proyecciones del modelo base `perplexity-ai/pplx-decider-flash-v1.3`, un modelo de 4B parámetros con licencia Apache-2.0. La adaptación se organiza en dos componentes: uno para procedimientos de coiling (`coil`, `BAC`, `coiling_unspecified`) y otro para el resto (`FD`, `FD_coil`, `WEB`, `intrasaccular_other`), cada uno con tres semillas. La predicción se calcula como `p = sigmoid(media sobre semillas de (logit_true - logit_false) / temperatura)`, con temperatura calibrada en cohortes de validación. El componente asignado a cada procedimiento se seleccionó dentro de validación cruzada usando solo los folds de entrenamiento.

El entrenamiento se apoya en el dataset `seldingermed/aneurysm-occlusion-evidence`, que reúne 2.287 desenlaces de cohortes verificados por citas de 1.312 publicaciones y 6 resúmenes de ensayos pivotales de la FDA, 1.229 pacientes de tablas de casos de 206 publicaciones y efectos multivariables publicados. La validación se realizó con validación cruzada de cinco folds agrupada por publicación, y se evaluó en cohortes externas (Nambu et al. 2022, Jesser et al. 2021, Feigen 2022, Celik et al. 2022). No se especifica en la información disponible si hubo RLHF, DPO u otras técnicas de alineación.

## Capacidades

- Predicción de probabilidad de oclusión completa y de oclusión adecuada (completa o remanente de cuello) a un mes de seguimiento elegido, para coiling, embolización intrasacular y flow diversion.
- Comparación de procedimientos para un mismo paciente, devolviendo probabilidades por procedimiento.
- Predicción post-tratamiento añadiendo la clase de oclusión inmediata (`immediate_class`, Raymond-Roy 1 a 3).
- Manejo de entradas opcionales: cualquier campo del perfil del aneurisma o del paciente puede omitirse si se desconoce.
- Códigos de procedimiento soportados: `coil`, `BAC`, `SAC`, `coiling_unspecified`, `FD`, `FD_coil`, `WEB`, `intrasaccular_other`.
- Soporte de tool calling, agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: solo inglés (`en`).
- Capacidades especiales: no disponible más allá de la predicción clínica descrita.

## Casos de uso

- Planificación de tratamiento de aneurismas intracraneales: dado el perfil del aneurisma (tamaño, cuello, localización, circulación, bifurcación, rotura) y del paciente (edad, sexo), el modelo devuelve probabilidades de oclusión a 12 meses para coiling, WEB y flow diversion, permitiendo comparar opciones para el mismo caso en consulta multidisciplinar.
- Selección de modalidad en aneurismas de bifurcación: el modelo evalúa simultáneamente `coil`, `WEB` y `FD`, lo que ayuda a decidir entre embolización intrasacular y flow diversion cuando la anatomía es favorable a ambas.
- Predicción post-tratamiento: tras el procedimiento, añadiendo `immediate_class` (Raymond-Roy 1 a 3), el modelo estima la probabilidad de oclusión adecuada en el seguimiento, útil para programar la cadencia de angiografías de control.
- Investigación clínica y análisis de cohortes: el modelo puede aplicarse a tablas de casos publicadas para generar predicciones comparables entre series y explorar factores asociados a fallo de oclusión.
- Apoyo a la decisión en comités de neurointervencionismo: al devolver probabilidades calibradas por procedimiento, sirve como entrada cuantitativa en protocolos de decisión compartida con el paciente.
- Evaluación de riesgo de fallo de oclusión: la probabilidad de oclusión completa (endpoint más exigente) permite identificar pacientes con mayor probabilidad de remanente que requieran seguimiento más estrecho.

## Benchmarks y rendimiento

AUC pre-tratamiento, validación cruzada de cinco folds agrupada por publicación:

| Procedimiento | Endpoint | Aneurismas (fallos) | Modelo de decisión (IC 95%) | Mejor score publicado |
|---|---|---|---|---|
| Coiling | Adecuada | 130 (18) | 0,82 (0,74 a 0,90) | He 0,69 |
| Coiling | Completa | 130 (64) | 0,56 (0,46 a 0,66) | He 0,56 |
| Intrasacular | Adecuada | 49 (10) | 0,75 (0,55 a 0,92) | Musmar 0,41 |
| Intrasacular | Completa | 49 (26) | 0,50 (0,33 a 0,66) | Musmar 0,52 |
| Flow diversion | Adecuada | 372 (47) | 0,55 (0,45 a 0,64) | ABC 0,60 |
| Flow diversion | Completa | 372 (104) | 0,58 (0,51 a 0,65) | ABC 0,58 |

En negrita en la model card original figuran los casos en que el IC 95% de la diferencia emparejada frente al mejor score publicado excluye el cero: coiling (adecuada) e intrasacular (adecuada). En una cohorte independiente de coiling de 156 aneurismas (Nambu et al., 2022), el AUC para oclusión adecuada fue 0,87, igual al mejor score publicado. Los resultados externos de flow diversion y post-tratamiento están en el paper.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el modelo base es de 4B parámetros y el adaptador LoRA ocupa 0,4 GB en disco.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el repositorio del autor proporciona `infer.py` (`pip install -e ".[infer]"`), que descarga el repositorio y el modelo base fijado. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `seldingermed/aneurysm-occlusion-decider` | LoRA sobre LLM 4B | 4B (base) | no disponible | AUC 0,82 coiling adecuada; 0,75 intrasacular adecuada | Apache-2.0 | Hugging Face |
| Score de He (coiling) | Score clínico publicado | no aplica | no aplica | AUC 0,69 (coiling adecuada), 0,56 (completa) | no disponible | Publicación |
| Score de Musmar (intrasacular) | Score clínico publicado | no aplica | no aplica | AUC 0,41 (adecuada), 0,52 (completa) | no disponible | Publicación |
| Score ABC (flow diversion) | Score clínico publicado | no aplica | no aplica | AUC 0,60 (adecuada), 0,58 (completa) | no disponible | Publicación |

No se han identificado en la información disponible otros modelos de lenguaje adaptados a predicción de oclusión de aneurismas intracraneales para comparar directamente.

## Limitaciones y advertencias

- El endpoint de oclusión completa muestra AUC bajas (0,50 a 0,58) en los tres procedimientos, cercanas al azar; la utilidad predictiva se concentra en oclusión adecuada para coiling e intrasacular.
- En flow diversion, el modelo no supera al score ABC publicado en oclusión adecuada (0,55 frente a 0,60) y el IC 95% incluye el cero en la diferencia emparejada.
- El tamaño de las cohortes de intrasacular es reducido (49 aneurismas, 10 fallos), con intervalos de confianza amplios (0,55 a 0,92).
- El modelo solo soporta inglés; no se especifica el comportamiento con entradas en otros idiomas.
- Riesgo de alucinación y sesgos: no se documentan en la información disponible; al tratarse de un modelo clínico de decisión, las predicciones deben interpretarse como apoyo y no como sustituto del juicio clínico.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el modelo base (`perplexity-ai/pplx-decider-flash-v1.3`) también es Apache-2.0 según la model card.
- La reproducibilidad de los logits del paper requiere cargar los pesos con el `infer.py` del repositorio del autor; no se garantiza equivalencia con otras rutas de inferencia.
- No se dispone de información sobre cuantizaciones, longitud de contexto ni requisitos de hardware, lo que limita la planificación de despliegue en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/seldingermed/aneurysm-occlusion-decider
- Modelo base: https://huggingface.co/perplexity-ai/pplx-decider-flash-v1.3
- Dataset de evidencia: https://huggingface.co/datasets/seldingermed/aneurysm-occlusion-evidence
- Código: https://github.com/SeldingerMed/aneurysm-occlusion-decider
- Paper (Research Square, 2026): https://doi.org/10.21203/rs.3.rs-11962054/v1
- Cohorte externa Feigen (Mendeley Data): https://doi.org/10.17632/nzzx92ky6r.2
