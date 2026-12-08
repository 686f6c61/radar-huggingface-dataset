# qkrvlfg123/keystroke-parkinson-screening-lr

## Resumen

`keystroke-parkinson-screening-lr` es un modelo de clasificación tabular publicado por el usuario qkrvlfg123 que estima la probabilidad de Parkinson a partir de la dinámica de pulsación de teclas. No es una red neuronal ni un modelo de lenguaje: es un `Pipeline` de scikit-learn compuesto por imputación por mediana, estandarización y regresión logística con regularización L2, entrenado sobre tres características derivadas de los tiempos de pulsación (keydown a keyup) de un teclado físico.

El modelo se entrenó con los conjuntos públicos PhysioNet neuroQWERTY MIT-CS1PD y MIT-CS2PD, que recogen 85 participantes (43 controles y 42 con Parkinson) y 116 sesiones de escritura. La salida se transforma en una puntuación de salud de 0 a 100 (100 menos la probabilidad de Parkinson) y se divide en tres tramos mediante dos umbrales: estable, observación necesaria y consulta recomendada.

Su relevancia es metodológica más que de escala: documenta con detalle el sesgo de selección de características (AUC 0,874 en LOOCV frente a 0,849 en validación anidada), la eliminación de variables con fuga de etiqueta y una validación cruzada entre dos recolecciones independientes. El autor advierte explícitamente de que no es un dispositivo médico y de que el rendimiento no se ha verificado con entradas reales de usuario en coreano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline scikit-learn: `SimpleImputer` (mediana) → `StandardScaler` → `LogisticRegression` (L2, `max_iter=5000`, `random_state=42`) |
| Parametros totales | 3 coeficientes más intercepto (0,648; 1,475; 0,895; intercepto 0,236) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (entrada tabular de 3 características por muestra) |
| Tipos de cuantizacion | No aplica; el artefacto es un `.pkl` de joblib con precisión completa |
| Idiomas soportados | ko, en (según etiquetas del repositorio; los datos de entrenamiento son escritura en inglés con teclado físico) |
| Licencia | MIT |
| Formato de pesos | `.pkl` serializado con joblib (scikit-learn 1.7.2); umbrales en `ml_score_thresholds.json` (UTF-8) |

## Arquitectura y entrenamiento

El modelo es una regresión logística binaria sobre tres características calculadas a partir de los tiempos de pulsación: `hold_std` (desviación típica muestral del tiempo de pulsación, ddof=1), `left_cv` (desviación típica dividida por la media para teclas de la mano izquierda) y `hold_p90` (percentil 90 del tiempo de pulsación con interpolación lineal). El pipeline aplica imputación por mediana y estandarización antes de la regresión, y se serializó con scikit-learn 1.7.2. La selección del modelo se hizo comparando seis alternativas; se eligió la regresión logística, entre otras razones, porque la inferencia puede reproducirse solo con coeficientes e intercepto.

Los datos de entrenamiento proceden de PhysioNet neuroQWERTY MIT-CS1PD (31 participantes, 18 con Parkinson) y MIT-CS2PD (54 participantes, 24 con Parkinson). Se partió de 177.513 filas de pulsaciones crudas, depuradas hasta 167.925, y se agregaron a una fila por participante. El autor excluyó cuatro columnas de metadatos por riesgo de fuga de etiqueta: `updrs108` (puntuación clínica de gravedad), `afTap` y `sTap` (resultados de pruebas de tapping no disponibles en el servicio) y `nqScore` (salida del modelo del artículo original). No se documenta entrenamiento con RLHF ni DPO, lógicamente, al no tratarse de un modelo generativo.

La validación incluye LOOCV (AUC 0,874; IC 95 % 0,789-0,942), validación cruzada anidada que incluye la selección de características y modelo (AUC 0,849 ± 0,105), prueba de permutación de etiquetas (p = 0,005) y validación cruzada entre conjuntos (CS2→CS1: 0,944; CS1→CS2: 0,856). El autor señala que esta última no constituye una validación externa completa porque las tres características se eligieron observando ambos conjuntos. También documenta la corrección de un error en los datos de entrenamiento (una participante con variabilidad de mano izquierda registrada erróneamente como cero por depender la asignación de mano de mayúsculas y minúsculas en el nombre de la tecla), con los valores previos a la corrección (LOOCV 0,860; anidada 0,811) conservados en el repositorio.

## Capacidades

- Clasificación binaria tabular: estima la probabilidad de Parkinson a partir de tres características numéricas de dinámica de tecleo.
- Cálculo de una puntuación de salud de 0 a 100 (100 × (1 − probabilidad de Parkinson)) orientada a presentación al usuario.
- Segmentación en tres tramos mediante umbrales calibrados: estable (≥ 66,2), observación necesaria (52,2-66,2) y consulta recomendada (≤ 52,2).
- Inferencia determinista y reproducible a partir de coeficientes e intercepto, sin dependencia de GPU.
- Serialización ligera (joblib) apta para integrarse en aplicaciones móviles o web vía backend.
- No soporta tool calling, function calling, razonamiento multi-paso, agentes, visión, audio ni modo de pensamiento; no es un modelo generativo.
- Capacidades multilingües limitadas a las etiquetas declaradas (ko, en); el modelo en sí no procesa texto, solo valores numéricos.

## Casos de uso

- Triaje previo en aplicaciones de salud digital: la app recoge tiempos de pulsación y el modelo devuelve una puntuación con tres tramos, derivando a consulta solo los casos por debajo del umbral inferior (especificidad 0,860 en el conjunto de entrenamiento).
- Investigación en biomarcadores digitales: sirve como línea base reproducible (coeficientes públicos, semilla fija) para comparar nuevas características de dinámica de tecleo frente a un modelo logístico sencillo.
- Docencia y reproducción metodológica: el repositorio documenta el sesgo de selección de características y la validación anidada, útil como caso práctico de buenas prácticas en evaluación de modelos clínicos.
- Integración en pipelines de monitorización pasiva: al requerir solo tres estadísticos agregados por sesión, puede calcularse en el dispositivo o en un backend ligero sin GPU.
- Selección de participantes para estudios clínicos: el tramo de "observación necesaria" permite filtrar candidatos con señal intermedia antes de pruebas diagnósticas costosas, siempre como apoyo y no como criterio de inclusión.
- Detección de deriva en cohorts longitudinales: dado que 31 participantes se midieron dos veces con unos nueve días de separación, el modelo puede usarse para estudiar la variabilidad intraindividual de la puntuación a lo largo del tiempo.
- Prototipado rápido de interfaces de cribado: el script de ejemplo con `hf_hub_download` y `joblib.load` permite montar una demo funcional en pocas líneas (el autor publica una demo en Streamlit).

## Benchmarks y rendimiento

| Metrica | Valor | Notas |
|---|---|---|
| LOOCV AUC (3 características, logística) | 0,874 (IC 95 % 0,789-0,942) | Conjunto de 85 participantes |
| Exactitud / sensibilidad / especificidad (umbral 0,5) | 0,812 / 0,762 / 0,860 | — |
| AUC con selección de características y modelo dentro de la CV | 0,849 ± 0,105 | Estimación menos optimista |
| Prueba de permutación de etiquetas | p = 0,005 | — |
| Validación entre conjuntos CS2→CS1 | 0,944 | No equivale a validación externa completa |
| Validación entre conjuntos CS1→CS2 | 0,856 | — |
| Umbrales de puntuación (estable / consulta recomendada) | 66,2 / 52,2 | Calculados sobre probabilidades LOOCV |
| Sensibilidad en umbral superior | 0,857 | — |
| Especificidad en umbral inferior | 0,860 | — |
| Contribución acumulada de características | `hold_std` 0,797 → +`left_cv` 0,858 → +`hold_p90` 0,874 | AUC acumulada |

Comparación por característica individual:

| Caracteristica | Mediana control | Mediana Parkinson | p (Mann-Whitney) | d de Cohen | AUC individual |
|---|---|---|---|---|---|
| `hold_std` | 0,0275 s | 0,0461 s | 7,6 × 10⁻⁷ | 1,27 | 0,812 |
| `left_cv` | 0,215 | 0,286 | 3,9 × 10⁻⁷ | 1,14 | 0,822 |
| `hold_p90` | 0,136 s | 0,190 s | 8,7 × 10⁻⁶ | 1,14 | 0,780 |

No se han publicado comparaciones con otros modelos de cribado por dinámica de tecleo en la información disponible.

## Requisitos de hardware

- VRAM: no requiere GPU; la inferencia es una combinación lineal de tres valores y cabe en cualquier CPU.
- GPU recomendadas: no aplica. Cualquier CPU moderna basta; el cuello de botella es la recogida de datos de pulsación, no el cálculo.
- GPU de consumo: irrelevante para este modelo; puede ejecutarse en un microcontrolador o en el propio dispositivo móvil si se reimplementan los coeficientes.
- Opciones de despliegue: `joblib` + scikit-learn 1.7.2 (versión con la que se serializó; otras versiones pueden emitir avisos o errores), reimplementación directa con los coeficientes publicados, o servicio HTTP ligero (FastAPI, Flask) para centralizar la lógica de umbrales.
- Latencia y throughput: no se documentan mediciones; por la naturaleza del modelo (tres multiplicaciones y una sigmoide) la latencia de cómputo es despreciable frente a la latencia de red o de recogida de datos.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `keystroke-parkinson-screening-lr` (este) | Regresión logística tabular | 3 coeficientes + intercepto | No aplica | LOOCV AUC 0,874; anidada 0,849 | MIT | Hugging Face |
| Modelo del artículo neuroQWERTY original (`nqScore`) | Modelo propietario del estudio | No disponible | No aplica | No disponible en la información proporcionada | No disponible | Referenciado en PhysioNet; el autor lo excluye como característica por fuga |
| Alternativas SVM sobre las mismas características | Clasificador tabular | No disponible | No aplica | El autor menciona que el SVM se seleccionaba con más frecuencia en una versión previa de la revalidación, sin cifras finales | No disponible | No disponible |

No se dispone de datos suficientes para comparar con otros modelos públicos de cribado de Parkinson por dinámica de tecleo.

## Limitaciones y advertencias

- No es un dispositivo médico y no diagnostica: solo produce una puntuación de apoyo al cribado. Ante síntomas, la indicación es acudir a neurología.
- El tamaño muestral es de 85 participantes, con una anchura del intervalo de confianza de 0,15 y una desviación típica entre folds de 0,1; un solo participante puede alterar la interpretación.
- El rendimiento no se ha verificado con entradas de usuarios reales: el entrenamiento usa escritura en inglés con teclado físico, mientras que la app prevé entrada libre en coreano. El efecto de la diferencia de idioma y dispositivo está sin validar.
- Los umbrales se fijaron sobre los mismos 85 participantes; no hay garantía de que la sensibilidad y especificidad del 85 % se mantengan en datos nuevos.
- El tramo "estable" incluye 6 participantes con Parkinson, de modo que la etiqueta no implica ausencia de riesgo.
- `left_cv` tiene el coeficiente más alto (1,475), por lo que una entrada sin teclas de la mano izquierda produce un valor de 0 que el modelo interpreta como señal fuerte de estabilidad. La app trata como ausente la muestra cuando faltan pulsaciones de la mano izquierda; cualquier integración debe replicar esa salvaguarda.
- El modelo se serializó con scikit-learn 1.7.2; otras versiones pueden fallar al cargarlo o emitir avisos.
- La validación entre conjuntos no es una validación externa completa porque las tres características se seleccionaron observando ambos conjuntos.
- Riesgo de alucinación: no aplica (no es un modelo generativo). El riesgo equivalente es la sobreconfianza en puntuaciones altas en poblaciones no representadas en el entrenamiento.
- Sesgos conocidos: no se documentan análisis de sesgo por edad, sexo, origen étnico ni gravedad de la enfermedad; la muestra es pequeña y de dos cohortes concretas.
- Licencia MIT: permite uso comercial y modificación, pero la licencia no exime de las obligaciones regulatorias aplicables a software sanitario en la jurisdicción de despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/qkrvlfg123/keystroke-parkinson-screening-lr
- Repositorio del proyecto (informe completo, lógica de diseño, registro de decisiones y revalidación): https://github.com/qkrvlfg123/keystroke-dynamics-parkinson-screening
- Demo en Streamlit: https://keystroke-dynamics-parkinson-screening.streamlit.app
- PhysioNet neuroQWERTY MIT-CS1PD y MIT-CS2PD: no disponible en la información proporcionada (el autor los cita como origen de los datos sin enlace explícito).
