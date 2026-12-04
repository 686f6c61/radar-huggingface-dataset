# seldingermed/aneurysm-occlusion-decider

## Resumen

El modelo aneurysm-occlusion-decider es un adaptador LoRA especializado en predicción clínica neurointervencionista, desarrollado por el usuario seldingermed. Su función es estimar la probabilidad de oclusión angiográfica de un aneurisma intracraneal tras tres tipos de procedimiento: embolización con coils, embolización intrasacular (dispositivos como WEB) y derivación de flujo (flow diversion). Dado un perfil del aneurisma y del paciente, devuelve la probabilidad de oclusión completa y de oclusión adecuada (completa o con remanente de cuello) en un mes de seguimiento elegido, permitiendo comparar procedimientos para el mismo paciente.

El modelo se construye sobre perplexity-ai/pplx-decider-flash-v1.3, un modelo base de 4.000 millones de parámetros con licencia Apache-2.0, al que se aplica un adaptador LoRA de rango 16 y alpha 32 sobre 200 proyecciones del modelo de lenguaje. La adaptación se entrena con evidencia clínica verificada por citas: 2.287 desenlaces de cohortes procedentes de 1.312 publicaciones y 6 resúmenes de ensayos pivotales de la FDA, además de 1.229 pacientes de tablas de casos publicadas en 206 artículos.

Su relevancia radica en que unifica en un único modelo la predicción de oclusión para tres familias de procedimientos que habitualmente se evalúan con escalas publicadas separadas, y lo hace con un rendimiento que iguala o supera las mejores puntuaciones publicadas en los puntos finales de oclusión adecuada. Está pensado como herramienta de apoyo a la decisión clínica, no como sustituto del criterio médico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre un modelo de lenguaje transformer (base: perplexity-ai/pplx-decider-flash-v1.3) |
| Parametros totales | 4.000 millones (modelo base); el adaptador LoRA es de rango 16 y alpha 32 sobre 200 proyecciones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (adaptadores LoRA por componente y semilla) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 16 y alpha 32 aplicado sobre 200 proyecciones del modelo base pplx-decider-flash-v1.3 (4B parámetros, revisión 3df8d577c17facbdc995536bfb65785f1582a1e6). La adaptación se organiza en dos componentes: uno que responde a las preguntas de coiling (códigos coil, BAC y coiling_unspecified) y otro que responde al resto de procedimientos (FD, FD_coil, WEB e intrasaccular_other). Cada componente se entrena con tres semillas y sus predicciones se promedian por margen medio, con una temperatura calibrada sobre cohortes de validación independientes. La probabilidad final se calcula como sigmoide del promedio entre semillas de (logit_verdadero − logit_falso) dividido por la temperatura.

El entrenamiento utiliza el conjunto de evidencia seldingermed/aneurysm-occlusion-evidence, compuesto por 2.287 desenlaces de cohortes verificados por cita procedentes de 1.312 publicaciones y 6 resúmenes de ensayos pivotales de la FDA, 1.229 pacientes extraídos de tablas de casos publicadas en 206 artículos y efectos multivariables publicados. La selección del componente para cada procedimiento se realizó dentro de validación cruzada usando solo los pliegues de entrenamiento. No se especifica en la información disponible si hubo RLHF o DPO; el entrenamiento se plantea como ajuste supervisado de adaptadores sobre el modelo base.

## Capacidades

- Predicción de probabilidad de oclusión completa y de oclusión adecuada (completa o con remanente de cuello) para aneurismas intracraneales tratados con coiling, embolización intrasacular o derivación de flujo.
- Comparación de varios procedimientos para un mismo paciente en un único paso de inferencia, devolviendo probabilidades por procedimiento y por mes de seguimiento.
- Incorporación opcional de la clasificación de oclusión al final del procedimiento (Raymond-Roy 1 a 3) para predicciones postratamiento.
- Aceptación de entradas parciales: cualquier campo del perfil del aneurisma o del paciente es opcional y puede omitirse si se desconoce.
- Manejo de códigos de procedimiento específicos: coil, BAC, SAC, coiling_unspecified, FD, FD_coil, WEB e intrasaccular_other.
- Predicción condicionada por variables clínicas y anatómicas como tamaño, cuello, localización, circulación, bifurcación, rotura, edad y sexo.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento explícito en la información disponible.

## Casos de uso

- Planificación de tratamiento de aneurismas intracraneales: dado un perfil anatómico y demográfico, el modelo devuelve la probabilidad de oclusión adecuada a 12 meses para coiling, WEB y derivación de flujo, lo que permite comparar opciones en la misma consulta y apoyar la decisión del comité neurointervencionista.
- Selección de la técnica de embolización: en aneurismas de bifurcación con cuello ancho, el modelo permite contrastar la probabilidad de oclusión completa con coiling frente a embolización intrasacular, usando los códigos BAC y SAC para reflejar el tipo de asistencia con balón o stent.
- Seguimiento postratamiento: al añadir la clasificación Raymond-Roy inmediata, el modelo estima la probabilidad de oclusión adecuada en meses posteriores, útil para decidir la cadencia de angiografías de control.
- Investigación clínica retrospectiva: el modelo puede aplicarse a cohortes publicadas con variables anatómicas y demográficas para generar predicciones comparables y explorar hipótesis sobre factores asociados a fallo de oclusión.
- Docencia y formación en neurointervencionismo: permite ilustrar cómo distintos perfiles de aneurisma modifican la probabilidad esperada de oclusión según la técnica, con una interfaz programática reproducible.
- Auditoría de decisiones: integrado en un pipeline de revisión, el modelo puede señalar casos en los que la técnica elegida tiene una probabilidad de oclusión adecuada baja según la evidencia agregada, para revisión por un segundo especialista.
- Análisis de sensibilidad de guías clínicas: permite cuantificar cómo cambia la probabilidad de oclusión al variar el mes de seguimiento o el tamaño del cuello, útil para construir recomendaciones graduadas.

## Benchmarks y rendimiento

Resultados pretratamiento, AUC en validación cruzada de cinco pliegues agrupada por publicación:

| Procedimiento | Punto final | Aneurismas (fallos) | Modelo de decisión (IC 95%) | Mejor puntuación publicada |
|---|---|---|---|---|
| Coiling | Adecuada | 130 (18) | 0,82 (0,74 a 0,90) | He 0,69 |
| Coiling | Completa | 130 (64) | 0,56 (0,46 a 0,66) | He 0,56 |
| Intrasacular | Adecuada | 49 (10) | 0,75 (0,55 a 0,92) | Musmar 0,41 |
| Intrasacular | Completa | 49 (26) | 0,50 (0,33 a 0,66) | Musmar 0,52 |
| Derivación de flujo | Adecuada | 372 (47) | 0,55 (0,45 a 0,64) | ABC 0,60 |
| Derivación de flujo | Completa | 372 (104) | 0,58 (0,51 a 0,65) | ABC 0,58 |

En negrita en la model card original figuran los casos en que el intervalo de confianza del 95% de la diferencia pareada con la mejor puntuación publicada excluye el cero. En una cohorte independiente de coiling de 156 aneurismas (Nambu et al., 2022), el AUC para oclusión adecuada fue de 0,87, igual a la mejor puntuación publicada. Los resultados externos de derivación de flujo y postratamiento se recogen en el artículo.

## Requisitos de hardware

- El repositorio del adaptador ocupa 0,4 GB; el modelo base de 4B parámetros requiere descarga e inferencia adicionales.
- VRAM estimada para inferencia: no disponible en la información proporcionada; depende de la cuantización elegida para el modelo base de 4B.
- GPU recomendadas: no disponibles de forma específica; por el tamaño del modelo base, cabría esperar ejecución en GPU de consumo, pero no se confirma en la documentación.
- Opciones de despliegue: el repositorio oficial proporciona inferencia mediante el paquete Python `outcomes.decider.infer` (clase `OcclusionDecider`), que descarga el repositorio y el modelo base fijado. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| aneurysm-occlusion-decider | LoRA sobre LLM 4B, predicción clínica | 4B (base) | No disponible | AUC 0,82 en oclusión adecuada con coiling; 0,75 en intrasacular | Apache-2.0 | Hugging Face (seldingermed) |
| Escalas publicadas He | Modelo de regresión clínica publicado | No aplica | No aplica | AUC 0,69 en oclusión adecuada con coiling | No disponible | Publicación científica |
| Escalas publicadas Musmar | Modelo de regresión clínica publicado | No aplica | No aplica | AUC 0,41 en oclusión adecuada intrasacular | No disponible | Publicación científica |
| Escalas publicadas ABC | Modelo de regresión clínica publicado | No aplica | No aplica | AUC 0,60 en oclusión adecuada con derivación de flujo | No disponible | Publicación científica |

No se dispone de comparación con otros modelos de lenguaje adaptados a predicción de oclusión de aneurismas en la información proporcionada.

## Limitaciones y advertencias

- Modelo de apoyo a la decisión clínica: no sustituye el criterio de un neurointervencionista ni constituye un dispositivo médico regulado; no se documenta certificación sanitaria.
- Rendimiento desigual por punto final: la discriminación de oclusión completa es baja en coiling (AUC 0,56) e intrasacular (0,50), por lo que las predicciones de oclusión completa deben interpretarse con cautela.
- Rendimiento limitado en derivación de flujo: AUC de 0,55 para oclusión adecuada y 0,58 para completa, por debajo o en línea con la mejor puntuación publicada.
- Tamaño de cohorte reducido en intrasacular: solo 49 aneurismas con 10 fallos, lo que amplía los intervalos de confianza (0,55 a 0,92).
- Idiomas: únicamente inglés; no se documenta soporte multilingüe.
- Riesgo de alucinación: al ser un modelo de lenguaje adaptado, podría generar salidas no calibradas fuera del dominio de entrenamiento o ante entradas atípicas; la calibración de temperatura se realizó sobre cohortes concretas.
- Sesgos: no se documentan análisis de sesgo por sexo, edad, etnia o centro; la evidencia proviene de publicaciones y ensayos pivotales con posible sesgo de selección.
- Licencia Apache-2.0: permite uso comercial, pero el uso clínico real exige validación local y cumplimiento regulatorio específico.
- Dependencia del modelo base: el adaptador requiere la revisión fijada de perplexity-ai/pplx-decider-flash-v1.3; cambios en el modelo base pueden alterar las predicciones.
- No se documentan límites de longitud de contexto ni comportamiento ante entradas incompletas más allá de la opcionalidad de los campos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/seldingermed/aneurysm-occlusion-decider
- Modelo base: https://huggingface.co/perplexity-ai/pplx-decider-flash-v1.3
- Conjunto de datos de evidencia: https://huggingface.co/datasets/seldingermed/aneurysm-occlusion-evidence
- Código: https://github.com/SeldingerMed/aneurysm-occlusion-decider
- Artículo: Son C. *A Single Decision Model Predicts Angiographic Occlusion Across Coiling, Intrasaccular Embolization, and Flow Diversion of Intracranial Aneurysms.* medRxiv (forthcoming).
- Cohorte externa de coiling: Nambu et al., *PLoS One* 2022.
- Cohorte externa: Jesser et al., *Front Neurol* 2021.
- Cohorte externa: Feigen, Mendeley Data 2022, doi:10.17632/nzzx92ky6r.2.
- Cohorte externa: Celik et al., *Sci Rep* 2022.
- Entrenamiento adicional: Umeda et al., *PLoS One* 2017.
- Entrenamiento adicional: U.S. FDA Summaries of Safety and Effectiveness Data.
