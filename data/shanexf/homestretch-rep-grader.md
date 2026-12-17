# shanexf/homestretch-rep-grader

## Resumen

Homestretch rep grader es un modelo de clasificacion tabular desarrollado por el equipo Homestretch (proyecto de curso en Carnegie Mellon University, otono de 2026) que asigna una nota de 1 a 5 a cada repeticion de un ejercicio de rehabilitacion de rodilla tras una protesis. A diferencia de los modelos de lenguaje, no procesa texto ni imagenes: recibe las medidas numericas que un rastreador de pose por camara extrae de una repeticion (duracion, tiempo de subida, recorrido y metricas de forma como la inclinacion del tronco) junto con una curva de 101 puntos de la senal principal.

El sistema combina dos componentes que puntuan cada repeticion y se queda con la nota mas baja: un clasificador de gradient boosting (scikit-learn, 80 arboles de profundidad 2) que estima la probabilidad de que la repeticion sea incorrecta, y una medida de distancia robusta respecto a las repeticiones aprobadas por el fisioterapeuta. Se despliega un modelo pequeno por ejercicio para 10 ejercicios domiciliarios, exportado a JSON y ejecutado en el navegador dentro de la aplicacion CoRehab (Homestretch) mediante JavaScript sin dependencias.

Su relevancia es practica: demuestra un flujo completo de IA en el borde (entrenamiento en Python, exportacion a JSON, inferencia en cliente) para un caso de uso sanitario de bajo coste, con licencia MIT y datos de entrenamiento abiertos. Es explicitamente un prototipo, no un dispositivo medico, y no ha sido probado con pacientes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gradient boosting (scikit-learn), 80 arboles de profundidad 2 por ejercicio, combinado con distancia robusta a centro y dispersion de repeticiones aprobadas |
| Parametros totales | No disponible (pesos serializados en JSON; 80 arboles de profundidad 2 por ejercicio) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; entrada fija por repeticion: medidas escalares + curva de 101 puntos |
| Tipos de cuantizacion | No disponible (los pesos son JSON; no se documenta cuantizacion) |
| Idiomas soportados | Ingles (en); las salidas son etiquetas y codigos, no texto libre |
| Licencia | MIT (datos de entrenamiento CC BY 4.0) |
| Formato de pesos | JSON (`model.json`) y modulo JavaScript equivalente (`ai-model.js`) |

## Arquitectura y entrenamiento

El modelo no es una red neuronal ni un transformer: es un pipeline de aprendizaje automatico clasico para datos tabulares. Para cada ejercicio se almacenan los nombres de las caracteristicas, el centro y la dispersion robustos de las repeticiones aprobadas por el fisioterapeuta, componentes de la curva de 101 puntos y 80 arboles de profundidad 2. La inferencia (`ai-grade.js`) esta escrita en JavaScript plano sin dependencias para poder ejecutarse en el navegador; los pesos se guardan en JSON en lugar de pickle por seguridad al cargarse en un entorno web.

El entrenamiento parte de 136 repeticiones aprobadas por un fisioterapeuta procedentes de dos personas en una sola sesion. Cada repeticion aprobada se rehace 15 veces simulando variaciones corporales (2.040 "personas virtuales") y se genera una repeticion incorrecta por cada ejemplo bueno introduciendo uno de los errores definidos por el equipo (2.176), lo que da 4.352 filas de entrenamiento. La variabilidad entre personas (aproximadamente ±50% en tempo y ±16% en rango) se calibro con 27 personas de las grabaciones publicas UCOPhyRehab++, aunque ninguna repeticion de ese conjunto se usa como ejemplo de entrenamiento. Las 4 repeticiones incorrectas etiquetadas por el fisioterapeuta se reservaron para evaluacion.

## Capacidades

- Clasificacion tabular de una repeticion de ejercicio en una escala ordinal de 1 a 5.
- Estimacion de probabilidad de repeticion incorrecta (`p_wrong`) mediante gradient boosting.
- Deteccion de desviacion respecto a repeticiones aprobadas (`deviation`, `z`) contando solo la direccion perjudicial.
- Identificacion de la caracteristica mas desviada, que la aplicacion traduce en una recomendacion textual (por ejemplo, "Stand up tall").
- Soporte de 10 ejercicios domiciliarios de rehabilitacion de rodilla, con un modelo independiente por ejercicio.
- Inferencia en navegador con JavaScript sin dependencias, a partir de medidas de un rastreador de pose.
- No soporta generacion de texto, codigo, vision directa, tool calling ni razonamiento multi-paso.

## Casos de uso

- Seguimiento domiciliario de rehabilitacion de rodilla: la aplicacion del paciente captura la pose con la camara, extrae las medidas de cada repeticion y llama al modelo para obtener una nota de 1 a 5, permitiendo corregir la tecnica sin supervision presencial.
- Retroalimentacion inmediata al paciente: el modelo devuelve la caracteristica mas desviada y la aplicacion la convierte en una indicacion concreta, lo que cierra el bucle de correccion durante la sesion.
- Triaje remoto para el fisioterapeuta: las notas y probabilidades de error por repeticion permiten priorizar que sesiones revisar, reduciendo el volumen de video que el profesional debe inspeccionar.
- Investigacion en protesis de rodilla: el pipeline reproducible (entrenamiento en Python, exportacion a JSON, evaluacion con `example.mjs`) sirve de base para estudios piloto con cohortes mayores y para comparar protocolos de ejercicios.
- Prototipado rapido de IA en el borde: el patron de entrenar con scikit-learn y exportar a JSON para inferencia en cliente es reutilizable en otras tareas de clasificacion tabular con requisitos de privacidad (los datos no salen del dispositivo).
- Educacion y docencia: al incluir codigo de entrenamiento, datos aumentados y resultados de test en `report.json`, el repositorio funciona como ejemplo completo de evaluacion con fuga de datos controlada y pruebas de generalizacion entre personas.

## Benchmarks y rendimiento

| Prueba | Resultado |
|---|---|
| Repeticiones aprobadas por el fisioterapeuta calificadas con 5 por un modelo que no las vio | 135 de 136 (la restante recibio un 4) |
| Repeticiones incorrectas del fisioterapeuta penalizadas | 3 de 4, cada una con nota 3; una elevacion de pierna medio grado por encima del limite recibio un 5 |
| Otra persona calificada con 5 por un modelo entrenado con una sola persona | 36 de 39 (35 a 36 en 4 semillas aleatorias) |
| Las mismas tres pruebas sin aumento de datos | 127 de 136, 2 de 4 y 22 de 39 |
| 27 personas no vistas de UCOPhyRehab++: repeticiones buenas con nota 5 | 93 a 94% de 534 repeticiones (81 a 88% con la dispersion de dos personas) |

## Requisitos de hardware

- Inferencia en CPU del cliente: el modelo se ejecuta en el navegador con JavaScript plano, sin GPU ni dependencias; el coste por repeticion es el de evaluar 80 arboles de profundidad 2 y una distancia sobre un vector de caracteristicas.
- VRAM: no aplica; no requiere aceleracion grafica.
- GPU recomendadas: ninguna; cualquier dispositivo capaz de ejecutar un navegador moderno es suficiente.
- Cabe en cualquier equipo de consumo, incluidos moviles y portatiles sin GPU dedicada.
- Opciones de despliegue: modulo JavaScript (`ai-grade.js`) importado en la aplicacion web; los pesos (`model.json`) se cargan como JSON; el entrenamiento y la evaluacion se ejecutan con Python y Node (`node example.mjs`).
- Latencia y throughput: no disponibles de forma explicita; por la naturaleza del modelo (80 arboles de profundidad 2) la inferencia es del orden de microsegundos a milisegundos por repeticion en un navegador.

## Comparativa con modelos similares

No se dispone de comparativas publicadas frente a otros modelos de la misma categoria en la informacion proporcionada. Como referencia estructural, el enfoque es equiparable a clasificadores tabulares de gradient boosting (por ejemplo, XGBoost o LightGBM) desplegados en cliente, pero no hay datos de rendimiento de esos sistemas en esta tarea concreta.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Homestretch rep grader | 80 arboles de profundidad 2 por ejercicio | No aplica (entrada fija) | 135/136 aprobadas con nota 5; 93-94% en 534 repeticiones no vistas | MIT | Hugging Face y GitHub |
| Alternativas de gradient boosting tabular | No disponible | No aplica | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Los ejemplos buenos provienen de dos personas jovenes y sanas y de un unico fisioterapeuta en una sola sesion.
- Los ejemplos incorrectos son limites del equipo roto a proposito, por lo que el modelo aprende en gran medida las reglas definidas; no ha visto errores reales de pacientes.
- Los limites aprendidos se ajustaron en la misma sesion que los datos de entrenamiento.
- Seis ejercicios se grabaron con una sola persona, de modo que la prueba de generalizacion a personas nuevas cubre solo dos ejercicios.
- Los umbrales entre notas se fijaron manualmente.
- Las medidas deben provenir del mismo rastreador de pose y de las mismas definiciones de ejercicio que la aplicacion (`frontend/detection/` en el repositorio); numeros de otro pipeline de pose no coinciden.
- Es un prototipo: no es un dispositivo medico y no se ha probado con pacientes; no debe usarse para decisiones clinicas.
- Riesgo de alucinacion no aplica en el sentido habitual (no genera texto libre), pero las notas pueden ser erroneas fuera de la distribucion de entrenamiento.
- La licencia MIT permite uso comercial, pero el aviso de prototipo y la ausencia de validacion clinica desaconsejan su uso en produccion sanitaria sin evaluacion adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shanexf/homestretch-rep-grader
- Dataset de entrenamiento: https://huggingface.co/datasets/shanexf/homestretch-knee-rehab-reps
- Codigo fuente (CoRehab): https://github.com/KritAGus/CoRehab
- Referencia UCOPhyRehab++: Aguilar-Ortega et al., Scientific Data, 2026, doi:10.1038/s41597-026-07362-5
