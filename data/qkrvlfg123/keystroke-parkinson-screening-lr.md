# qkrvlfg123/keystroke-parkinson-screening-lr

## Resumen

`keystroke-parkinson-screening-lr` es un modelo de clasificación tabular basado en regresión logística, desarrollado por el usuario de Hugging Face qkrvlfg123, que estima la probabilidad de párkinson a partir de tres características derivadas de la dinámica de pulsación de teclas. No es una red neuronal ni un modelo de lenguaje: es un pipeline de scikit-learn (imputación por mediana, estandarización y regresión logística con regularización L2) entrenado sobre 85 participantes de los conjuntos públicos MIT-CS1PD y MIT-CS2PD de PhysioNet neuroQWERTY.

El modelo convierte la probabilidad en una puntuación de salud de 0 a 100 y la divide en tres tramos (estable, observación necesaria, consulta recomendada). Su relevancia radica en que demuestra que tres variables de temporización de pulsaciones (`hold_std`, `left_cv`, `hold_p90`) separan casos de controles con un AUC de 0,874 en validación cruzada LOOCV, lo que lo hace útil como herramienta de cribado orientativa y como ejemplo reproducible de modelado clínico con datos abiertos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de scikit-learn: `SimpleImputer` (mediana) → `StandardScaler` → `LogisticRegression` (L2, `max_iter=5000`, `random_state=42`) |
| Parametros totales | 3 coeficientes + 1 intercepto (4 parametros entrenables) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo tabular; 3 caracteristicas por instancia) |
| Tipos de cuantizacion | No aplica (pesos en punto flotante de precisión estándar de scikit-learn) |
| Idiomas soportados | ko, en (los datos de entrenamiento provienen de tecleo en inglés; la app prevista es en coreano) |
| Licencia | MIT |
| Formato de pesos | Pickle de joblib (`parkinson_model_3features.pkl`) + `ml_score_thresholds.json`; guardado con scikit-learn 1.7.2 |

## Arquitectura y entrenamiento

El modelo es una regresión logística sobre tres características extraídas de los tiempos de pulsación de teclas: `hold_std` (desviación estándar del tiempo de pulsación), `left_cv` (coeficiente de variación del tiempo de pulsación de la mano izquierda) y `hold_p90` (percentil 90 del tiempo de pulsación). Los coeficientes estandarizados son 0,648 para `hold_std`, 1,475 para `left_cv` y 0,895 para `hold_p90`, con intercepto 0,236. La selección del modelo se hizo comparando seis familias y se eligió la regresión logística por su interpretabilidad y porque puede reimplementarse solo con los coeficientes.

El entrenamiento se realizó sobre 85 participantes (43 controles y 42 con párkinson) de los conjuntos MIT-CS1PD (31 participantes) y MIT-CS2PD (54 participantes) de PhysioNet neuroQWERTY, con 116 sesiones y 167.925 filas tras limpieza de las 177.513 originales. Se excluyeron cuatro variables de metadatos con riesgo de fuga de etiqueta (`updrs108`, `afTap`, `sTap`, `nqScore`). La validación incluye LOOCV (AUC 0,874; IC 95 % 0,789-0,942), validación cruzada anidada que incluye la selección de características y modelo (AUC 0,849 ± 0,105), prueba de permutación de etiquetas (p = 0,005) y validación cruzada entre conjuntos (CS2→CS1: 0,944; CS1→CS2: 0,856).

## Capacidades

- Clasificación binaria tabular de párkinson a partir de tres características de temporización de pulsaciones.
- Cálculo de una puntuación de salud de 0 a 100 (`100 × (1 − probabilidad de párkinson)`).
- Asignación a tres tramos mediante umbrales calibrados: estable (≥ 66,2), observación necesaria (52,2-66,2) y consulta recomendada (≤ 52,2).
- Inferencia determinista y ligera: solo requiere los coeficientes y el intercepto.
- No utiliza el contenido del texto tecleado, solo los tiempos de pulsación.
- No dispone de tool calling, razonamiento multi-paso, capacidades de agente, visión ni audio.

## Casos de uso

- Cribado orientativo en aplicaciones de salud digital: integrar el pipeline en una app móvil o web que registre tiempos de pulsación y devuelva la puntuación de salud junto con el tramo correspondiente, como señal para consultar a un neurólogo.
- Investigación reproducible en dinámica de tecleo: usar el modelo y los umbrales publicados como línea base para comparar nuevos modelos de cribado sobre los mismos conjuntos de PhysioNet.
- Docencia en machine learning clínico: ejemplo completo de pipeline con imputación, estandarización, exclusión de variables con fuga de etiqueta, validación anidada y prueba de permutación.
- Monitorización longitudinal en estudios piloto: al disponer de dos sesiones separadas unos nueve días en 31 participantes, el modelo puede emplearse para observar cambios en la puntuación entre sesiones.
- Prototipado de demos interactivas: el autor publica una demo en Streamlit que carga el pickle y los umbrales para mostrar la puntuación y el tramo en tiempo real.
- Filtro previo en plataformas de telemedicina: aplicar el modelo como primera capa de triaje que derive a consulta solo los casos en el tramo de consulta recomendada, siempre con supervisión clínica.
- Análisis de sensibilidad de características: gracias a sus tres coeficientes, permite estudiar qué característica (especialmente `left_cv`) domina la decisión en distintos perfiles de usuario.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| LOOCV AUC (3 características, regresión logística) | 0,874 (IC 95 % 0,789-0,942) |
| Exactitud / sensibilidad / especificidad (umbral 0,5) | 0,812 / 0,762 / 0,860 |
| AUC con selección de características y modelo dentro de la validación cruzada | 0,849 ± 0,105 |
| Prueba de permutación de etiquetas | p = 0,005 |
| Validación entre conjuntos CS2→CS1 | 0,944 |
| Validación entre conjuntos CS1→CS2 | 0,856 |
| AUC acumulada por característica | `hold_std` 0,797 → +`left_cv` 0,858 → +`hold_p90` 0,874 |
| AUC individual por característica | `hold_std` 0,812; `left_cv` 0,822; `hold_p90` 0,780 |
| Umbrales de puntuación | 66,2 (límite superior) / 52,2 (límite inferior) |
| Distribución por tramos (control / párkinson) | Estable 26 / 6; observación 11 / 3; consulta 6 / 33 |
| Puntuación media | Control 71,9; párkinson 28,8 |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 MB; el modelo son tres coeficientes, un intercepto y los objetos del pipeline de scikit-learn.
- GPU recomendadas: no requiere GPU; funciona en CPU.
- Cabe en cualquier equipo, incluidos dispositivos móviles y entornos sin aceleración.
- Opciones de despliegue: carga directa con `joblib` y `scikit-learn` 1.7.2; también puede reimplementarse la inferencia con los coeficientes publicados usando la biblioteca estándar; demo en Streamlit.
- Latencia y throughput: no se han publicado mediciones; por la naturaleza del modelo (una multiplicación de tres características), la latencia esperada es de microsegundos a milisegundos en CPU.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `keystroke-parkinson-screening-lr` | Regresión logística tabular (3 características) | 4 | No aplica | AUC LOOCV 0,874; AUC anidada 0,849 | MIT | Hugging Face |
| Modelo del artículo original de neuroQWERTY | Modelo de dinámica de tecleo sobre los mismos conjuntos | No disponible | No aplica | No disponible en la información proporcionada | No disponible | No disponible |
| Otros modelos de cribado de párkinson con datos tabulares | No disponible | No disponible | No aplica | No disponible | No disponible | No disponible |

No se dispone de datos suficientes en la información proporcionada para establecer una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- No es un dispositivo médico y no tiene función diagnóstica; solo produce una puntuación orientativa de cribado.
- El entrenamiento se realizó con 85 participantes, con un intervalo de confianza de 0,15 y una desviación estándar entre pliegues de 0,1; un solo participante puede alterar la interpretación.
- El rendimiento no se ha validado con datos de usuarios reales: el entrenamiento usa teclado físico en inglés y la aplicación prevista usa entrada libre en coreano; el efecto del idioma y del dispositivo no está verificado.
- Los umbrales se calibraron sobre los mismos 85 participantes, por lo que no hay garantía de que la sensibilidad y especificidad del 85 % se mantengan en datos nuevos.
- La validación entre conjuntos no es una validación externa completa, porque las tres características se seleccionaron observando ambos conjuntos.
- `left_cv` tiene el coeficiente más alto; si hay pocas pulsaciones con la mano izquierda y el valor queda en 0, el modelo lo interpreta como una señal fuerte de estabilidad. La app trata como valor faltante los casos con pocas pulsaciones izquierdas.
- El tramo estable incluye 6 casos de párkinson; "estable" no significa ausencia de riesgo.
- El modelo se guardó con scikit-learn 1.7.2; otras versiones pueden generar avisos o errores al cargarlo.
- Se detectó y corrigió un error en los datos de entrenamiento (una participante con variabilidad de mano izquierda registrada erróneamente como 0); los valores anteriores (LOOCV 0,860; anidada 0,811) quedan documentados en el repositorio.
- Licencia MIT: permite uso comercial con atribución, pero el uso clínico real exige validación regulatoria y supervisión médica.

## Enlaces

- Hugging Face: https://huggingface.co/qkrvlfg123/keystroke-parkinson-screening-lr
- Repositorio GitHub: https://github.com/qkrvlfg123/keystroke-dynamics-parkinson-screening
- Demo Streamlit: https://keystroke-dynamics-parkinson-screening.streamlit.app
- Conjunto de datos PhysioNet neuroQWERTY (referencia citada en la model card): no se proporciona URL en la información disponible.
