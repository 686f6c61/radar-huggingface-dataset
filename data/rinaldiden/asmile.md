# rinaldiden/asmile

## Resumen

Asmile v1.0 es un sistema de asistencia a la conducción para bicicleta de tracción humana desarrollado por Daniele Rinaldi en el marco del proyecto Moving One Billion People. No se trata de un modelo de lenguaje, sino de un pipeline de percepción y decisión embarcado que combina una red de segmentación semántica DDRNet-23-slim, un módulo de estimación de distancia estéreo con dos cámaras global shutter y un motor de reglas determinista que decide cuándo frenar o corregir la trayectoria. El modelo se distribuye en formato ONNX cuantizado a INT8 para ejecución en CPU, con el objetivo explícito de funcionar en hardware de bajo consumo como una Raspberry Pi.

La red de segmentación procesa imágenes en escala de grises de 512x288 píxeles y produce 61 clases semánticas (personas, bicicletas, vehículos, animales, postes, muros, calzada, acera, líneas de stop, señal de stop, entre otras). El sistema completo se encuentra en estado de prueba en sombra: registra las decisiones que tomaría pero no actúa sobre freno ni manillar, que permanecen bajo control del ciclista. Los pesos publicados corresponden únicamente a la red de segmentación; el resto del pipeline (estéreo, seguimiento, filtros y reglas) se describe en la model card pero no se distribuye como artefacto en el repositorio.

La relevancia actual del proyecto reside en su enfoque de "democratización" de la conducción asistida sobre vehículos de bajo coste, usando destilación desde un modelo grande (SAM 3) para generar etiquetas y un conjunto de reglas explícitas y auditables en lugar de un policy end-to-end opaco. El repositorio ocupa 2,3 GB y no registra descargas ni interacciones en el momento de redactar esta ficha.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | DDRNet-23-slim (red de segmentación semántica CNN) para el módulo de visión; pipeline completo con estéreo, seguimiento y motor de reglas determinista |
| Parámetros totales | no disponible (DDRNet-23-slim es una variante ligera; el número exacto no se indica en la model card) |
| Parámetros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada fija de 512x288 píxeles en escala de grises) |
| Tipos de cuantización | INT8 (ONNX Runtime, CPUExecutionProvider) |
| Idiomas soportados | it, en (etiquetas de la model card; el modelo no procesa texto) |
| Licencia | other (no se especifican los términos concretos en la información disponible) |
| Formato de pesos | ONNX (fichero `asmile_seg_ddrnet23slim_r4_512x288_61cl_c1_guaina_int8.onnx`) |
| Clases de salida | 61 clases semánticas por píxel |
| Resolución de entrada | 512x288, 1 canal (gris), normalización interna |
| Corredor de la bicicleta | 1,30 m de ancho (silueta de 1,10 m más márgenes) |
| Hardware objetivo | CPU (probado en el ordenador de a bordo; etiqueta `raspberry-pi`) |

## Arquitectura y entrenamiento

El módulo de visión es una DDRNet-23-slim que recibe una imagen en gris de 512x288 y devuelve un mapa de 288x512 con el índice de clase (0-60) por píxel. Según la model card, la red se entrenó con etiquetas generadas por un modelo grande (SAM 3) sobre las grabaciones de Daniele y posteriormente se corrigió con sus reglas. No se especifican el número de tokens, el volumen del dataset ni si hubo etapas de ajuste fino supervisado adicionales. El resultado se exportó a ONNX y se cuantizó a INT8 para inferencia en CPU.

El pipeline completo consta de siete compartimentos descritos en la model card: segmentación, estimación de distancia por par estéreo (dos cámaras global shutter, rejilla de 36x64 celdas), construcción de objetos con distancia, anchura y altura físicas, seguimiento temporal con modelo de movimiento, filtros de falsos obstáculos (objetos en el suelo, reflejos, distancias imposibles, el manillar), cálculo del corredor futuro a partir del manillar y la rueda, y un motor de reglas determinista (tabla `TABELLA` en `regole_asmile.py`) que produce las decisiones. Las reglas se organizan en categorías (Z0 para bici parada, F1-F8 para filtros, E1-E2 para emergencia, L1 para stop, P1-P4 y C6 para personas y vehículos, V1-V2 para pasos estrechos, C1 y S7 para curvas, B1-B4 y S8 para correcciones de dirección) y se ejecutan en decenas de microsegundos.

## Capacidades

- Segmentación semántica densa en 61 clases sobre imágenes en gris de 512x288, incluyendo personas, bicicletas, vehículos, animales, postes, muros, calzada, acera, líneas de stop y señal de stop.
- Estimación de distancia por par estéreo con dos cámaras global shutter, con rejilla de 36x64 celdas; la distancia nunca se deriva de una sola cámara.
- Construcción de objetos con distancia, anchura, altura física, altura sobre la calzada y contacto con muros.
- Seguimiento temporal de objetos con modelo de movimiento, que evita saltos de distancia y herencia de trazas entre manchas distintas.
- Detección de velocidad propia y velocidad lateral (para identificar quién entra en el corredor).
- Filtrado de falsos obstáculos: objetos en el suelo, reflejos, distancias imposibles y el propio manillar.
- Cálculo del corredor futuro de la bicicleta a partir del manillar y la rueda.
- Motor de reglas determinista con decisiones de frenada suave, frenada de emergencia, retención por stop, adelantamiento con reducción de velocidad y corrección de dirección (esta última solo registrada, no actuada).
- Ejecución en CPU vía ONNX Runtime, orientada a hardware de bajo consumo.
- No soporta tool calling, function calling, agentes multi-paso, razonamiento textual ni capacidades multilingües en sentido lingüístico; las etiquetas `it` y `en` de la model card se refieren a la documentación, no a procesamiento de lenguaje.

## Casos de uso

- Asistencia a la frenada en bicicleta urbana: el pipeline detecta obstáculos confirmados en el corredor y aplica una frenada suave o de emergencia cuando la frenada suave no basta, usando la distancia estéreo para no disparar falsos positivos por objetos en el suelo.
- Retención ante señal de stop: la regla L1 combina la línea de stop en el suelo con el cartel vertical para detener la bici pocos centímetros antes de la línea cuando ambos se confirman desde lejos.
- Gestión de pasos estrechos: las reglas V1-V2 frenan o centran la bici cuando el hueco disponible baja de 1,10 m, usando el corredor de 1,30 m como referencia de seguridad.
- Detección de personas en el corredor: la regla P1 permite adelantar reduciendo la velocidad si hay espacio (nunca por la derecha en calzada) o frenar suavemente si no lo hay, apoyándose en el seguimiento temporal para no confundir una persona con una mancha nueva.
- Anticipación de vehículos que se incorporan lateralmente: las reglas P2-P4 y C6 usan la velocidad lateral estimada por el seguimiento para frenar o reducir la marcha cuando un vehículo entra en el corredor.
- Corrección de trayectoria en curvas y bordes: las reglas C1 y S7 reducen la velocidad por encima de 15 km/h en curva, y B1-B4 y S8 proponen correcciones de dirección cuando hay obstáculo en el borde o muro demasiado cerca (hoy solo registradas).
- Investigación en percepción embarcada de bajo coste: el modelo ONNX INT8 sirve como referencia para experimentos de segmentación semántica en CPU sobre imágenes en gris, con 61 clases y entrada fija de 512x288.
- Docencia y prototipado de sistemas de asistencia: el enfoque de "red que ve + reglas que deciden" es un ejemplo reproducible de separación entre percepción aprendida y política determinista auditable.

## Benchmarks y rendimiento

La model card incluye una comparación entre la versión de a bordo anterior y Asmile v1 sobre 5 vueltas registradas en Tirano (30/11-03/12), 20 minutos en movimiento y 60 frenadas anotadas por Daniele (excluidas 5 marcadas como pruebas o como frenadas del modelo antiguo). No son benchmarks estándar de segmentación (no hay mIoU, MMLU, HumanEval ni GSM8K).

| Métrica | Versión anterior | Asmile v1 |
|---|---|---|
| Frenadas de Daniele anticipadas o acompañadas | 44 / 60 | 33 / 60 |
| Episodios con emergencia | 146 | 9 |
| Frenadas extra sin frenada de Daniele cercana | 116 (5,9/min) | 89 (4,5/min) |
| Emergencias con la bici parada | 23 | 9 |

El propio autor advierte que 4 de las 5 vueltas se usaron para ajustar las reglas y no constituyen una prueba limpia; solo la quinta (30/11) es semi-limpia. No se han publicado resultados de benchmarks estándar de segmentación (mIoU por clase, latencia medida, throughput) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no aplica; el modelo está pensado para inferencia en CPU con ONNX Runtime. El repositorio ocupa 2,3 GB, pero el fichero ONNX INT8 concreto no se detalla en tamaño en la información disponible.
- GPU recomendadas: no se especifican; el diseño apunta a CPU embarcada (etiqueta `raspberry-pi`), no a GPU de datacenter.
- ¿Cabe en GPU de consumo? No aplica como requisito; al ser un modelo de visión pequeño en INT8, cabría en cualquier GPU de consumo, pero no es el objetivo declarado.
- Opciones de despliegue: ONNX Runtime con `CPUExecutionProvider` (ejemplo de código incluido en la model card); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles. La model card solo indica que el motor de reglas se ejecuta en "decenas de microsegundos"; no se da latencia de la red de segmentación ni FPS.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la información proporcionada. Como referencia cualitativa, se puede situar frente a otras redes ligeras de segmentación semántica embarcada, pero sin cifras verificables no es posible establecer una comparación rigurosa.

| Modelo | Tipo | Parámetros | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Asmile v1 (segmentación) | DDRNet-23-slim, 61 clases | no disponible | 512x288 gris | other | Hugging Face (ONNX INT8) |
| Alternativas de segmentación ligera (p. ej. DDRNet, BiSeNet, Fast-SCNN) | CNN de segmentación | no disponible en esta ficha | variable | variable | requieren verificación |
| Modelos de conducción autónoma end-to-end | no disponible | no disponible | no disponible | no disponible | no disponible |

No disponible una comparación cuantitativa con alternativas concretas a partir de la información suministrada.

## Limitaciones y advertencias

- Segmentación "a manchas": los bordes son en bloques y algunas clases cambian entre fotogramas; las reglas y el seguimiento lo compensan parcialmente, pero no del todo.
- Detección de stop débil: las líneas de stop en el suelo se ven tarde o no se ven; el cartel vertical ayuda solo cuando está presente.
- Estado de prueba en sombra: el sistema registra lo que haría pero no actúa sobre freno ni manillar; no es un sistema de seguridad certificado.
- Falta una vuelta de validación limpia: 4 de las 5 vueltas se usaron para ajustar las reglas, por lo que las métricas están sesgadas.
- La dirección solo se propone en el registro, no se acciona.
- Condiciones probadas limitadas: ciudad, de día y a final de jornada, sobre una sola bicicleta; noche, lluvia y nieve no se han probado.
- Sesgos conocidos: no se documentan sesgos demográficos o de otro tipo; el entrenamiento se basa en las grabaciones y correcciones de un único autor, lo que puede introducir sesgo de estilo de conducción y de entorno geográfico (Tirano).
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero sí existe riesgo de falsos positivos y falsos negativos en la detección de obstáculos, como muestran las 89 frenadas extra y las 27 frenadas reales no acompañadas.
- Restricciones de licencia: la licencia es "other" y no se detallan los términos; es imprescindible verificar las condiciones antes de cualquier uso comercial.
- El repositorio solo publica los pesos de segmentación; el resto del pipeline (estéreo, seguimiento, filtros, reglas) se describe pero no se distribuye como artefacto, lo que limita la reproducibilidad completa.
- Idiomas: las etiquetas `it` y `en` se refieren a la documentación; el modelo no procesa lenguaje natural.

## Enlaces

- Hugging Face: https://huggingface.co/rinaldiden/asmile
- Repositorio del proyecto: no disponible en la información proporcionada
- Artículo o blog técnico: no disponible en la información proporcionada
- Paper: no disponible en la información proporcionada
- Demo: no disponible en la información proporcionada
