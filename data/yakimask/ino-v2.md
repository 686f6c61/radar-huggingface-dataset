# Yakimask/ino-v2

## Resumen

Ino v2 es un modelo de robótica orientado a navegación autónoma y búsqueda visual por lenguaje, desarrollado por el autor independiente Yakimask (やきますく). Se trata de la segunda versión de Ino, un sistema que en su primera iteración construía un mapa de suelo y paredes a partir de una única cámara sin mapa previo, y que en esta versión añade la capacidad de localizar objetos mediante instrucciones en lenguaje natural y desplazarse hasta ellos esquivando personas.

El modelo combina un pipeline de percepción y control con un componente de recuperación texto-imagen basado en SigLIP 2 cuantizado a 8 bits, que convierte las fotografías tomadas durante la exploración en vectores y permite buscar por similitud coseno la imagen que mejor coincide con una descripción textual. Sobre el mapa construido durante una fase de exploración de 480 segundos, el sistema planifica rutas con A* penalizando la proximidad a paredes y ejecuta evitación dinámica de obstáculos móviles.

La relevancia de este modelo reside en su enfoque de bajo coste sensorial (una sola cámara) y en la integración de percepción visual, recuperación multimodal, planificación y control reactivo en un único sistema con licencia Apache 2.0. El repositorio tiene un tamaño de 0,1 GB y el modelo está etiquetado para el pipeline de robótica, con soporte declarado únicamente para japonés.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Sistema híbrido de robótica: percepción visual con SigLIP 2 (8 bits) para recuperación texto-imagen, mapeo de ocupación, planificación A* y control reactivo de evitación |
| Parámetros totales | No disponible (no se especifica el tamaño del componente SigLIP 2 utilizado) |
| Parámetros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | 8 bits (para el componente SigLIP 2) |
| Idiomas soportados | Japonés (ja); las consultas de ejemplo incluyen también inglés ("a table", "a teal wall") |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible |

## Arquitectura y entrenamiento

El sistema se estructura en seis etapas encadenadas: exploración de 480 segundos para construir un mapa de suelo y paredes sin mapa previo, conversión de todas las fotografías tomadas a embeddings mediante SigLIP 2 en 8 bits, búsqueda por lenguaje natural con umbral de similitud coseno de 0,095 (por debajo del cual el sistema declara "no encontrado" y no se mueve), planificación de ruta con A* sobre el mapa propio con coste creciente según proximidad a paredes, evitación reactiva de objetos en movimiento detectados por cámara, y ajuste final de posición y orientación.

El control utiliza exclusivamente la imagen de una cámara, el mapa construido y la odometría estimada por integración de comandos de velocidad y rotación. La posición real del simulador, la disposición de objetos y la posición de las personas se emplean únicamente para la evaluación posterior, según indica la model card. No se detallan en la información disponible el volumen de datos de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO; el sistema parece ser una integración de componentes preentrenados (SigLIP 2) con lógica de control diseñada por el autor, más que un modelo entrenado de extremo a extremo.

## Capacidades

- Navegación autónoma sin mapa previo: construye un mapa de ocupación de suelo y paredes a partir de imágenes de una sola cámara durante una fase de exploración de 480 segundos.
- Recuperación texto-imagen: localiza fotografías tomadas durante la exploración mediante descripciones en lenguaje natural, usando embeddings de SigLIP 2 y similitud coseno con umbral de rechazo de 0,095.
- Planificación de trayectorias: calcula rutas con A* sobre el mapa propio, penalizando el tránsito cerca de paredes.
- Evitación dinámica de obstáculos: detecta y esquiva personas en movimiento (aproximaciones frontales, cruces, adelantamientos y bloqueos de 6 segundos).
- Control de velocidad: alcanza una velocidad máxima de 1 m/s.
- Precisión de posicionamiento final: error de posición de 0,015 m y error de orientación de 0,08 a 0,10 grados respecto a la posición y orientación de la fotografía objetivo.
- Gestión de espera: se detiene ante personas que bloquean el paso y reanuda la marcha cuando se apartan.
- No se declaran capacidades de tool calling, razonamiento multi-paso genérico, visión general, audio ni modo de pensamiento.

## Casos de uso

- Robótica de servicio en interiores: un robot equipado con una sola cámara podría explorar una oficina o vivienda, construir un mapa y desplazarse hasta objetos descritos verbalmente por un usuario ("la mesa", "el estante marrón"), lo que resulta adecuado por su bajo coste sensorial y su umbral de rechazo ante consultas sin coincidencia.
- Logística interna en almacenes: localización de estanterías o cajas descritas por color o tipo mediante recuperación texto-imagen, con planificación A* que evita paredes y pasillos estrechos, útil en entornos donde no se dispone de mapas previos actualizados.
- Asistencia a personas con movilidad reducida: el robot puede ir a buscar un objeto concreto y regresar, con evitación de personas en movimiento que incluye detenerse y esperar cuando alguien bloquea el paso, comportamiento validado en las pruebas de bloqueo de 6 segundos.
- Inspección de instalaciones: exploración autónoma de espacios desconocidos con generación de mapa y registro fotográfico georreferenciado, aprovechando la precisión de posicionamiento final (0,015 m) para volver a puntos fotografiados.
- Investigación en navegación y percepción: el sistema sirve como banco de pruebas reproducible para evaluar recuperación texto-imagen en robótica, planificación sobre mapas ruidosos y evitación reactiva, con resultados por episodio documentados en `results/summary.json`.
- Demostraciones y educación en robótica: la combinación de SigLIP 2 cuantizado a 8 bits, A* y control reactivo con una sola cámara es un ejemplo didáctico de pipeline completo desplegable en simulación.
- Prototipado de interacción por lenguaje natural con robots: permite validar interfaces donde el usuario pide objetos por descripción y el robot decide si puede o no encontrarlos, gracias al umbral de similitud que evita desplazamientos a destinos incorrectos.

## Benchmarks y rendimiento

La model card no presenta benchmarks estándar (MMLU, HumanEval, GSM8K), pero sí una evaluación propia de 18 episodios en dos habitaciones simuladas. Se resumen los resultados agregados:

| Métrica | Resultado |
|---|---|
| Episodios completados (llegada al destino) | 18 de 18 |
| Tiempo de llegada | 8,8 a 18,7 segundos |
| Velocidad máxima | 1 m/s |
| Episodios con contacto con personas | 1 de 18 (34 pasos de 0,01 s, a 0,05 m/s) |
| Episodios con contacto con objetos | 0 de 18 |
| Error de posición final | 0,015 m en todos los episodios |
| Error de orientación final | 0,08 a 0,10 grados |
| Aciertos de recuperación texto-imagen | 14 de 18 (criterio: objeto presente en al menos el 5 % de la imagen seleccionada) |
| Rotación total en el episodio | 0 a 187 grados (varios episodios con rotación elevada en el ajuste final o la espera) |
| Distancia recorrida | 2,5 a 11,7 m |

No se han publicado resultados de benchmarks estándar de lenguaje o visión en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el componente SigLIP 2 en 8 bits y el repositorio de 0,1 GB sugieren un consumo moderado, pero no se especifica el tamaño del modelo de visión empleado.
- GPU recomendadas: no disponibles; el sistema está diseñado para ejecutarse junto a un simulador de robótica, por lo que se requiere una GPU capaz de ejecutar tanto la simulación como el modelo de visión.
- Compatibilidad con GPU de consumo: probablemente sí para el componente SigLIP 2 cuantizado a 8 bits, aunque no se confirma en la información proporcionada.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI; el sistema se presenta como un pipeline de robótica ejecutado en simulación con resultados en `results/` y vídeos en `media/`.
- Latencia y throughput: no disponibles; los tiempos de episodio (8,8 a 18,7 s) incluyen exploración previa de 480 s y no son comparables a latencias de inferencia de un LLM.

## Comparativa con modelos similares

No se dispone de información sobre modelos directamente comparables en la documentación proporcionada. Los sistemas de navegación visual y recuperación texto-imagen para robótica (por ejemplo, integraciones de CLIP o SigLIP con planificadores clásicos) no se detallan en la model card, por lo que no es posible establecer una comparativa con parámetros, contexto, rendimiento y licencia verificables.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ino v2 | No disponible | No disponible | 18/18 llegadas, 1 contacto con persona, error 0,015 m | Apache 2.0 | Hugging Face |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Contacto con personas: en 1 de 18 episodios (habitación 2, pared rosa) el robot tocó a una persona durante 0,34 s mientras giraba fuerte a velocidad casi nula (0,05 m/s); no hay garantía de evitación perfecta.
- Rotación excesiva en el ajuste final: en varios episodios el robot gira entre 60 y 187 grados al aproximarse al destino o al esperar a una persona; el autor probó cinco variantes de aproximación sin mejora y mantuvo la versión actual.
- Dependencia de la fase de exploración: el mapa se construye en 480 segundos y cualquier cambio del entorno posterior no se refleja; la navegación se realiza exclusivamente sobre ese mapa.
- Umbral de recuperación fijo: con similitud coseno inferior a 0,095 el sistema declara "no encontrado"; en 4 de 18 episodios la imagen seleccionada no contenía el objeto solicitado, aunque el robot llegó correctamente a la posición de la foto elegida.
- Idiomas: soporte declarado únicamente para japonés, aunque los ejemplos incluyen consultas en inglés; no se documenta cobertura multilingüe adicional.
- Sesgos: no se documentan sesgos conocidos, pero la recuperación texto-imagen hereda los sesgos del componente SigLIP 2 subyacente, no evaluados en la model card.
- Alucinación: el riesgo se traslada a la recuperación visual (selección de una foto que no contiene el objeto pedido), mitigado parcialmente por el umbral de rechazo.
- Licencia: Apache 2.0 permite uso comercial, pero el componente SigLIP 2 puede tener condiciones propias que deben verificarse antes de producción.
- Validación limitada: los resultados provienen de dos habitaciones simuladas con personas modeladas como cajas de 0,45 × 0,45 × 1,7 m que no esquivan al robot; no hay validación en entorno real.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso comunitario ni de mantenimiento continuado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Yakimask/ino-v2
- Resultados por episodio: `results/summary.json` y `results/<episodio>/person-report.json` (incluidos en el repositorio)
- Vídeos de los 18 episodios: `results/<episodio>/person.mp4` (incluidos en el repositorio)
- Imágenes y mapas: carpeta `media/` del repositorio
- No se han encontrado en la información proporcionada enlaces a papers, blogs, repositorios de código o demos adicionales.
