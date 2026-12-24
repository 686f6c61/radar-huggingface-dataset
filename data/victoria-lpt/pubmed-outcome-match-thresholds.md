# victoria-lpt/pubmed-outcome-match-thresholds

## Resumen

`victoria-lpt/pubmed-outcome-match-thresholds` no es un modelo con pesos, sino un pequeno fichero de calibracion (`outcome_thresholds.json`) publicado por Victoria Lopatynska como parte del proyecto `pubmed-appraiser`. Contiene dos umbrales de similitud coseno que deciden si el objetivo primario que un ensayo clinico declara en su articulo de PubMed equivale al objetivo primario que registro en ClinicalTrials.gov.

El fichero esta pensado para usarse junto al modelo de embeddings congelado `NeuML/pubmedbert-base-embeddings-8M`, un PubMedBERT destilado a un modelo estatico Model2Vec de unos 30 MB que se ejecuta solo en CPU. La relevancia practica esta en el nicho: aporta un baseline reutilizable para emparejamiento de textos biomedicos cortos y un componente concreto dentro de flujos de evaluacion de integridad cientifica, con umbrales derivados empiricamente en lugar de elegidos a mano.

Los umbrales se obtuvieron sobre 242 ensayos controlados aleatorizados recientes, separando el objetivo declarado en el abstract del objetivo registrado por el propio ensayo. El autor documenta con bastante honestidad que esta senal discrimina bien pares propios frente a pares aleatorios, pero no detecta cambios reales de objetivo por si sola.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica al repositorio: fichero JSON de calibracion para un modelo de embeddings estatico Model2Vec derivado de PubMedBERT |
| Parametros totales | No disponible (el repositorio no contiene pesos; el modelo base NeuML/pubmedbert-base-embeddings-8M ronda los 30 MB) |
| Parametros activos | No es un modelo MoE |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los embeddings son vectores estaticos; no hay versiones GGUF ni AWQ) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | JSON (`outcome_thresholds.json`), sin tensores |

## Arquitectura y entrenamiento

El repositorio se limita a dos escalares de calibracion sobre similitud coseno. El procedimiento documentado es: expansion de siglas mediante el algoritmo de Schwartz-Hearst usando las definiciones del propio articulo, eliminacion de palabras genericas ("change from baseline", "score", "week 12"), embedding de ambos textos con PubMedBERT-8M y comparacion con los umbrales aprendidos. Los valores son `match = 0.247`, que se corresponde con el percentil 95 de similitud entre objetivos no relacionados, y `switch = 0.058`, que coincide con la mediana de los pares no relacionados.

Las etiquetas no se anotaron a mano: se extrajeron de los propios ensayos. Se seleccionaron registros de PubMed etiquetados como *Randomized Controlled Trial* con enlace a ClinicalTrials.gov entre 2015 y 2025, y se conservaron 242 ensayos cuyo abstract declaraba un objetivo primario y cuya ficha de registro listaba uno. Los pares positivos comparan el objetivo del articulo con el registrado por el mismo ensayo; los pares aleatorios lo emparejan con el objetivo registrado de otro ensayo elegido al azar. Los cortes son, por tanto, cuantiles de la distribucion de similitudes entre pares no relacionados, y estan calibrados despues del preprocesado, por lo que solo son comparables si se aplica el mismo tratamiento previo.

## Capacidades

- Emparejamiento de objetivos primarios entre un abstract de PubMed y un registro de ClinicalTrials.gov.
- Clasificacion en dos niveles: coincidencia plena (similitud por encima de `match`) o coincidencia parcial.
- Expansion de siglas biomedicas explicitas en el articulo mediante Schwartz-Hearst.
- Normalizacion superficial de vocabulario generico (puntuaciones, ventanas temporales, "change from baseline").
- Similitud semantica de textos cortos en ingles biomedico con un modelo estatico ejecutable en CPU.
- Integrable como una senal mas dentro de un pipeline de evaluacion de evidencia, no como decision autonoma.

## Casos de uso

- Deteccion asistida de discrepancias de registro: dado un articulo de PubMed y su ficha de ClinicalTrials.gov, calcular la similitud del objetivo primario y revisar manualmente los casos por debajo del umbral de coincidencia.
- Auditoria de integridad cientifica a escala: prefiltrar miles de ensayos aleatorizados para priorizar por revisiones humanas los que muestran una coincidencia debil.
- Construccion de un sistema de evaluacion de evidencia: combinar esta senal con la comprobacion estructural de `pubmed-appraiser` (el objetivo declarado se parece mas a un secundario registrado que a un primario) para aumentar la cobertura de deteccion.
- Baseline de investigacion en NLP biomedico: punto de partida CPU-only y reproducible para tareas de emparejamiento de frases cortas antes de invertir en modelos de embeddings densos.
- Revision de protocolos antes del envio: comprobar que el objetivo primario del manuscrito coincide con el registrado en el ensayo antes de publicar.
- Integracion en una extension de navegador: la documentacion menciona una extension de Chrome que consume esta senal mientras el usuario consulta articulos en PubMed.

## Benchmarks y rendimiento

Resultados publicados por el autor, medidos sobre los mismos 242 ensayos utilizados para elegir los umbrales:

| Metrica | Valor |
|---|---|
| AUC, pares verdaderos frente a pares aleatorios | 0.974 (0.97) |
| Pares verdaderos en o por encima de `match` | 89% |
| Pares aleatorios en o por encima de `match` | 5.4% |
| Pares verdaderos por debajo de `switch` | 1.2% |

Las tres ultimas cifras son in-sample: se miden sobre los mismos pares con los que se seleccionaron los cortes. El propio autor advierte que separar objetivos propios de objetivos de otro ensayo es mucho mas facil que detectar un cambio real de objetivo, donde el nuevo suele estar relacionado con el antiguo. Sobre 59 cambios de objetivo reales confirmados por expertos, la regla de "similitud baja" no detecto ninguno; la deteccion recae en una comprobacion estructural que, sobre 218 ensayos revisados por expertos, captura el 79% de esos cambios con una precision del 46%.

## Requisitos de hardware

- Inferencia en CPU: el modelo base NeuML/pubmedbert-base-embeddings-8M pesa aproximadamente 30 MB y funciona en procesador sin GPU.
- VRAM: no disponible; el flujo documentado no la requiere.
- GPU recomendadas: ninguna en particular; el modelo no necesita aceleracion.
- Despliegue: libreria `model2vec` con el modelo de embeddings y descarga del JSON mediante `huggingface_hub`. El repositorio de `pubmed-appraiser` ofrece los comandos `download-models` y `calibrate-outcomes`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se documentan comparativas con otras librerias de umbrales; el equivalente funcional es el propio paquete `pubmed-appraiser`.

| Solucion | Tipo | Preparacion | Coste de inferencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| victoria-lpt/pubmed-outcome-match-thresholds | Umbrales JSON para embedding estatico | Preprocesado de siglas y palabras genericas | CPU, modelos de ~30 MB | MIT | Hugging Face, extension de Chrome y GitHub |
| pubmed-appraiser (completo) | Pipepline con dos clasificadores mas esta calibracion | Extraccion del objetivo y comprobacion estructural | CPU | MIT | GitHub y Space de demo |
| Uso manual de PubMedBERT-8M sin umbrales | Similitud coseno sin calibracion | Ninguno | CPU | MIT | Hugging Face |

## Limitaciones y advertencias

- Calibrado sobre 242 ensayos aleatorizados recientes que declaran objetivo primario en el abstract y enlazan ClinicalTrials.gov; no se probaron otros registros, ensayos antiguos ni estudios no aleatorizados.
- El objetivo del articulo se extrae automaticamente del abstract y puede corresponder a la oracion equivocada.
- ClinicalTrials.gov no ofrece historial publico de versiones, por lo que solo se ve el estado actual de la ficha.
- Solo ingles.
- Los umbrales pertenecen a este modelo de embeddings; si se cambia de modelo hay que recalibrar con `calibrate-outcomes`.
- Una coincidencia "parcial" suele indicar redaccion distinta, objetivo compuesto o punto temporal diferente, no un cambio de objetivo.
- No debe usarse para decisiones clinicas ni como prueba de mala praxis; exige revision humana.
- Los estadisticos de tasas por encima o por debajo de los umbrales son in-sample.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/victoria-lpt/pubmed-outcome-match-thresholds
- Modelo base: https://huggingface.co/NeuML/pubmedbert-base-embeddings-8M
- Codigo fuente: https://github.com/victoria-lpt/pubmed-appraiser
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/victoria-lpt/pubmed-appraiser
- Extension de Chrome: https://chromewebstore.google.com/detail/pubmed-appraiser/pknfbbcojkoknmnpmkmapdonjdnkflcl
