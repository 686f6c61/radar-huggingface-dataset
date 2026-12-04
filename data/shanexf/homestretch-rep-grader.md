# shanexf/homestretch-rep-grader

## Resumen

Homestretch rep grader es un conjunto de clasificadores tabulares ligeros desarrollados por Shane Xiong y el equipo Homestretch (Lei Xiang, Pakin Kittithanyakorn, Krit Adireksarn, Kanticha Wongnongtaey) en el marco de un curso de posgrado de la Universidad Carnegie Mellon (Special Topics: Designing and Prototyping AI Systems, otono de 2026). El modelo puntua una repeticion individual de un ejercicio de rehabilitacion de rodilla en una escala de 1 a 5, a partir de las medidas que extrae un rastreador de pose por camara: duracion, tiempo de subida, amplitud del movimiento, medidas de forma como la inclinacion del tronco y una curva de 101 puntos de la senal principal.

No es un modelo de lenguaje ni una red neuronal profunda: es un ensamblado de gradient boosting de scikit-learn (80 arboles de profundidad 2) por ejercicio, combinado con una regla de distancia robusta respecto a las repeticiones aprobadas por el fisioterapeuta. Cubre 10 ejercicios domiciliarios posteriores a una protesis de rodilla y se ejecuta integramente en el navegador dentro de la aplicacion de paciente Homestretch, con pesos exportados a JSON y una implementacion de inferencia en JavaScript sin dependencias.

Su relevancia es doble: por un lado, demuestra un patron de despliegue de modelos tabulares en el cliente (sin backend, sin pickle, con pesos legibles); por otro, ejemplifica los retos de validacion en salud digital, ya que el propio autor lo etiqueta explicitamente como prototipo no validado en pacientes y no conforme como dispositivo medico. El modelo es de uso experimental y su licencia no esta declarada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gradient boosting (scikit-learn, 80 arboles de profundidad 2) por ejercicio, combinado con regla de distancia robusta (centro y dispersion) sobre repeticiones aprobadas |
| Parametros totales | No disponible (los pesos se serializan como JSON; no se declara recuento de parametros) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; la entrada es una repeticion con medidas escalares y una curva de 101 puntos |
| Tipos de cuantizacion | No disponible; los pesos son arboles y estadisticos en JSON (sin cuantizacion) |
| Idiomas soportados | Ingles (en) |
| Licencia | No disponible |
| Formato de pesos | JSON (`model.json`), modulo JavaScript equivalente (`ai-model.js`) e inferencia en JS (`ai-grade.js`) |

## Arquitectura y entrenamiento

El sistema combina dos componentes que emiten cada uno una nota y el resultado final es la menor de las dos. El primero es un clasificador de gradient boosting (80 arboles de profundidad 2) que estima la probabilidad de que la repeticion sea incorrecta; los umbrales 0,5, 0,8 y 0,95 asignan notas 4, 3 y 2 respectivamente. El segundo mide la distancia de la repeticion respecto al centro y la dispersion robustos de las repeticiones aprobadas por el fisioterapeuta, contando solo la direccion perjudicial; los cortes 2,5, 3,5, 5 y 7 asignan notas 4, 3, 2 y 1. Ademas, el modelo devuelve la caracteristica mas desviada, que la aplicacion convierte en un consejo textual (por ejemplo, "Stand up tall").

El entrenamiento parte de 136 repeticiones aprobadas por un fisioterapeuta, procedentes de dos personas en una unica sesion. Cada repeticion aprobada se rehace 15 veces simulando variabilidad corporal (2.040 "personas virtuales") y se genera una repeticion incorrecta por cada ejemplo bueno introduciendo uno de los errores definidos por el equipo (2.176), hasta un total de 4.352 filas. La variabilidad de tempo y rango de las personas virtuales (aproximadamente +-50% y +-16%) se calibro con 27 sujetos de las grabaciones publicas UCOPhyRehab++, aunque ninguna repeticion de ese corpus se usa como ejemplo de entrenamiento. Las 4 repeticiones incorrectas del fisioterapeuta nunca se usaron en entrenamiento. Los pesos se exportan a JSON en lugar de pickle por seguridad al cargarse en el navegador.

## Capacidades

- Puntuacion de repeticiones individuales de 10 ejercicios domiciliarios de rehabilitacion de rodilla en escala 1-5.
- Deteccion de repeticiones incorrectas mediante probabilidad calibrada por umbrales (0,5 / 0,8 / 0,95).
- Identificacion de la caracteristica mas desviada de la repeticion, para generar consejos correctivos.
- Inferencia en el navegador sin backend, mediante JavaScript puro sin dependencias (`ai-grade.js`).
- Procesamiento de series temporales cortas (curva de 101 puntos) junto con medidas escalares.
- Soporte de ejecucion reproducible en Node.js (`node example.mjs`) para validacion de los 140 registros etiquetados por el fisioterapeuta.
- Idiomas: unicamente ingles en la interfaz y los consejos.
- No soporta tool calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Rehabilitacion domiciliaria postoperatoria: la aplicacion Homestretch captura la repeticion con la camara del dispositivo y el modelo la puntua en el propio navegador, sin enviar video a un servidor, lo que reduce latencia y riesgos de privacidad.
- Retroalimentacion correctiva inmediata: al devolver la caracteristica mas desviada, la app puede mostrar un consejo concreto ("Stand up tall") tras cada repeticion, en lugar de una nota generica.
- Seguimiento de adherencia y calidad: agregando las notas por sesion se puede construir un historico de calidad de ejecucion que el paciente o el clinico revisen semanalmente.
- Filtrado previo a revision clinica: las repeticiones con nota baja pueden marcarse para que el fisioterapeuta las revise en la siguiente consulta, priorizando el tiempo clinico.
- Prototipado rapido de aplicaciones de salud digital: el patron de pesos JSON e inferencia en JS sin dependencias sirve como plantilla para desplegar modelos tabulares en el cliente en otros dominios.
- Investigacion sobre aumento de datos en series de rehabilitacion: el pipeline de generacion de "personas virtuales" calibrado con UCOPhyRehab++ es reutilizable para estudiar robustez entre sujetos.
- Docencia en sistemas de IA: el repositorio incluye codigo de entrenamiento, datos aumentados y resultados de test, lo que lo hace util como caso de estudio completo de un pipeline con validacion.

## Benchmarks y rendimiento

| Prueba | Resultado |
|---|---|
| Repeticiones aprobadas por el fisioterapeuta puntuadas con 5 por un modelo que no las vio | 135 de 136 (la restante obtuvo 4) |
| Repeticiones incorrectas del fisioterapeuta penalizadas | 3 de 4 (cada una con nota 3); una elevacion de pierna medio grado por encima del limite obtuvo 5 |
| Segunda persona puntuada con 5 por un modelo entrenado con una sola persona | 36 de 39 (35-36 en 4 semillas aleatorias) |
| Las mismas tres pruebas sin aumento de datos | 127 de 136; 2 de 4; 22 de 39 |
| 27 personas de UCOPhyRehab++ no vistas: repeticiones buenas puntuadas con 5 | 93-94% de 534 repeticiones (81-88% con la dispersion de dos personas) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, ya que el modelo no es un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo se ejecuta en CPU en el navegador o en Node.js.
- GPU recomendadas: ninguna; no requiere aceleracion por hardware.
- Cabe en cualquier GPU de consumo y en dispositivos moviles, dado el tamano reducido de los pesos JSON (arboles de profundidad 2 y estadisticos).
- Opciones de despliegue: navegador web mediante `ai-grade.js` (JavaScript sin dependencias), Node.js para validacion, y el codigo Python de entrenamiento en `training/` para reentrenamiento.
- Latencia y throughput estimados: no disponibles de forma numerica; por la naturaleza del modelo (inferencia de arboles y calculo de distancias sobre vectores pequenos) se espera latencia inferior al milisegundo por repeticion en hardware convencional.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Homestretch rep grader | Gradient boosting tabular + regla de distancia | No disponible (JSON) | No aplica | No disponible | Hugging Face, prototipo |
| CoRehab (base de la app) | Aplicacion de rehabilitacion | No aplica | No aplica | No disponible | GitHub |
| Modelos de vision para evaluacion de ejercicio (p. ej. pipelines MediaPipe + clasificador) | Vision + clasificacion | Variable | No aplica | Variable | Ecosistema abierto |

No se dispone de comparativas cuantitativas con alternativas equivalentes en la informacion proporcionada; los modelos de vision para evaluacion de ejercicio no son directamente comparables porque operan sobre video en lugar de medidas preextraidas.

## Limitaciones y advertencias

- Los ejemplos buenos provienen de dos personas jovenes y sanas y de un unico fisioterapeuta; la generalizacion a pacientes reales con patologias distintas no esta demostrada.
- Los ejemplos incorrectos son limites definidos por el equipo y rotos deliberadamente, por lo que el modelo aprende en gran medida las reglas y no errores reales de pacientes.
- Los limites de forma se ajustaron en la misma sesion que los datos de entrenamiento, lo que puede inflar el rendimiento reportado.
- Seis ejercicios se grabaron con una sola persona, de modo que la prueba con sujetos nuevos cubre solo dos ejercicios.
- Los cortes entre notas se fijaron manualmente, no por optimizacion.
- Las medidas deben provenir del mismo rastreador y las mismas definiciones de ejercicio que la app (`frontend/detection/` en el repositorio de GitHub); numeros de otro pipeline de pose no coinciden.
- El modelo es un prototipo, no un dispositivo medico, y no ha sido probado en pacientes.
- Licencia no declarada: no se puede asumir permiso de uso comercial.
- Riesgo de falsos positivos y negativos en la deteccion de repeticiones incorrectas (una repeticion incorrecta del fisioterapeuta obtuvo nota 5).
- Solo soporta ingles en la interfaz y los consejos.
- No apto para decisiones clinicas sin supervision profesional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shanexf/homestretch-rep-grader
- Dataset de entrenamiento: https://huggingface.co/datasets/shanexf/homestretch-knee-rehab-reps
- Repositorio de la aplicacion Homestretch: https://github.com/shanexf1/RehabAI
- Repositorio CoRehab (base de la app): https://github.com/KritAGus/CoRehab
- Paper de UCOPhyRehab++ (Aguilar-Ortega et al., Scientific Data, 2026): doi:10.1038/s41597-026-07362-5
