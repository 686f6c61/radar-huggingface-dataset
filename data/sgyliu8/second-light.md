# sgyliu8/second-light

## Resumen

Second Light (第二束光) es un conjunto de modelos de investigación orientados a la inspección visual industrial, desarrollados por el autor sgyliu8. El problema que aborda es concreto: determinar si un defecto superficial sobrevive a un cambio de iluminación en fotografías de cámara fija de piezas manufacturadas del dataset público M²AD, donde cada pieza se fotografía bajo diez presets de luz.

La propuesta se divide en dos tareas complementarias: reiluminación (predecir la misma vista bajo presets no fotografiados a partir de una foto en v3 o de cuatro en v2 Edge) y localización de defectos (decidir si lanzar alarma y devolver el píxel más probable del defecto a partir de cuatro fotos reales en v3). Los modelos se construyen sobre el backbone facebook/dinov2-with-registers-base y son deliberadamente pequeños (entre 601.087 y 1.203.986 parámetros en las cabezas publicadas), lo que los hace viables en CPU.

La relevancia actual es metodológica: el autor documenta de forma explícita los fallos de versiones posteriores (v4 y v5) que no superaron los controles de release fijados antes del test, y advierte que los pesos son de uso exclusivamente investigador y no están validados para inspección industrial real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone facebook/dinov2-with-registers-base con cabezas específicas por tarea y categoría |
| Parametros totales | 1.201.846 (reiluminación v3 una foto); 601.087 (reiluminación v2 Edge); 601.425 y 1.203.986 (localización v3) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de imagen, no de texto) |
| Tipos de cuantizacion | No disponible; pesos publicados en float32 safetensors |
| Idiomas soportados | No disponibles (modelo de imagen) |
| Licencia | No disponible en la información proporcionada |
| Formato de pesos | safetensors (float32) |

## Arquitectura y entrenamiento

Los modelos parten del backbone facebook/dinov2-with-registers-base, un Vision Transformer con tokens de registro, sobre el que se añaden cabezas específicas por categoría y tarea. Las entradas son imágenes RGB alineadas de la misma vista en rango [0, 1], con ejemplos a 1024 × 1024. Los pesos son específicos de categoría: `v3/base/` sirve Holder y Cube, mientras que `v3/car/` sirve Car. La calibración sin entrenamiento en Car localizó 0 de 20 defectos de Car, lo que evidencia la dependencia de categoría.

El entrenamiento usa el dataset M²AD (revisión `05abc5d`, licencia Apache 2.0) con particiones supervisadas personalizadas por categoría e ID de objeto: todas las vistas y presets de un mismo objeto permanecen juntos. Los IDs de train/validación/test son Holder 32/22/34 más 11 exhibits sin puntuación, Cube 33/22/45 y Car 33/22/45. El lector bloquea las imágenes de test hasta que se escribe el fichero de decisión y verifica las huellas de los archivos para detectar duplicados. El autor advierte que la identidad física de las piezas y el lote de producción no pudieron verificarse.

En cuanto a innovaciones, destaca el diseño de decisión para localización: las alarmas de Holder usan la mejor media local 32 × 32 del detector nativo, mientras que Cube y Car solo alarman cuando ambos detectores superan sus umbrales y reportan el pico del detector de contexto. Los umbrales finales están en `v3/car/decision.json` y las puntuaciones no son probabilidades.

## Capacidades

- Reiluminación de una foto (v3): predice la misma vista bajo los presets 01–04 y 06–10 a partir del preset 05, para Holder, Cube y Car.
- Reiluminación de cuatro fotos (v2 Edge): predice los presets 02, 04, 06, 08 y 09 a partir de los presets 05, 01, 03 y 07, para Holder, Ring y Tube.
- Localización de defectos (v3): a partir de cuatro fotos reales, decide si lanzar alarma y devuelve el píxel más probable del defecto (x, y).
- Detección de rasguños finos: anotaciones con anchura mediana de 6 píxeles o menos (no es una anchura física).
- El detector lee únicamente fotos reales; nunca ve una imagen reiluminada ni una anotación en inferencia.
- No dispone de capacidades de texto, visión general, tool calling, agentes ni multilingüismo.

## Casos de uso

- Inspección de piezas metálicas (Holder) con cámara fija: usar el detector v3 con cuatro fotos reales para decidir alarma y localizar el píxel del defecto; en la retest de Holder localizó 15/15 con 1/17 falsas alarmas.
- Inspección de piezas de madera (Cube): aplicar la regla de doble detector (ambos deben superar umbral) para reducir falsas alarmas, que pasó de 3/20 a 1/20 a costa de un acierto.
- Inspección de piezas de plástico (Car): usar `v3/car/` con IDs nuevos, donde localizó 7/20 con 0/20 falsas alarmas.
- Aumento de datos para entrenamiento de detectores: generar vistas reiluminadas sintéticas con v3 una foto para ampliar la cobertura de iluminación sin capturar presets adicionales.
- Evaluación de robustez frente a iluminación: medir el error RGB en la anotación del defecto bajo presets ocultos para cuantificar si un defecto sobrevive al cambio de luz.
- Verificación de protocolos de release: reutilizar el esquema de partición por ID de objeto y bloqueo de test para reproducir experimentos de inspección visual.
- Investigación sobre localización débilmente supervisada: emplear el detector de píxel único como baseline para comparar métodos de localización.

## Benchmarks y rendimiento

Reiluminación desde una foto (error absoluto medio RGB 0–255 dentro de la anotación del defecto, sobre nueve presets ocultos, promediado por pieza; *Copy* devuelve la foto de entrada sin cambios):

| Categoría | Material | Piezas marcadas | Copy | v2 | v3 |
|---|---|---:|---:|---:|---:|
| Holder (retest) | metal | 15 | 26.81 | 31.90 | 10.41 |
| Cube (reused) | madera | 22 | 53.04 | 37.26 | 9.59 |
| Car (new IDs) | plástico | 20 | 38.70 | 27.08 | 4.85 |

En Holder el error bajó en 14 de 15 piezas (media 21.49, intervalo bootstrap pareado al 95 % de 14.29 a 29.10). Puede empeorar: en el exhibit `damage_2_015` con preset 08, el error de v3 subió de 67.29 a 77.66.

Reiluminación desde cuatro fotos, v2 Edge (mismo error enmascarado sobre cinco presets ocultos; *Affine* es una mezcla lineal por canal de las cuatro entradas más un offset, ajustada sobre teselas de entrenamiento):

| Categoría | Piezas marcadas | Affine | Edge |
|---|---:|---:|---:|
| Holder | 15 | 9.19 | 2.36 |
| Ring | 20 | 16.59 | 2.16 |
| Tube (categoría nunca vista en entrenamiento) | 44 | 33.56 | 20.70 |

Localización desde cuatro fotos, v3 (una pieza está *localizada* cuando el detector alarma y su píxel de mayor puntuación cae dentro de la anotación; *falsa alarma* es una alarma sobre una pieza intacta):

| Categoría | Evidencia | Localizadas | Falsas alarmas | Rasguños finos localizados |
|---|---|---:|---:|---:|
| Holder | Retest de las piezas de test de v2 | 15/15 (v2: 9/15) | 1/17 (v2: 2/17) | 4/4 (v2: 1/4) |
| Cube | Reutilizada tras fallar el primer test ciego el límite de falsas alarmas | 16/22 | 1/20 | ninguna cumple |
| Car | IDs nuevos, sellados hasta fijar la regla | 7/20 | 0/20 | 2/7 |

En el primer test ciego de Cube, la regla original localizó 17/22 con 3/20 falsas alarmas, por encima del límite del 10 %. Exigir que ambos detectores alarmen redujo las falsas alarmas a 1/20 y costó un acierto; esa regla se fijó antes de abrir Car. El 15/15 tiene un intervalo de Wilson bilateral al 95 % de aproximadamente 80 % a 100 %, que no cubre la variación de semilla ni de lote. El autor indica que estas cifras no son comparables con el benchmark oficial no supervisado de M²AD porque se usaron algunos objetos anotados de la partición de test oficial para entrenamiento.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con 601.087 a 1.203.986 parámetros en float32 y entradas de 1024 × 1024, el consumo dominante es el backbone DINOv2 y las activaciones, no los pesos.
- GPU recomendadas: no disponible; el autor incluye un ejemplo en CPU para v3.
- Cabe en GPU de consumo: no disponible; el ejemplo de CPU sugiere que la inferencia es viable sin GPU dedicada.
- Opciones de despliegue: descarga con `hf download sgyliu8/second-light --include "v3/*" --local-dir second-light` y ejecución con `python second-light/v3/example.py`; requiere Python 3.11+, PyTorch, NumPy, Pillow, safetensors y huggingface_hub. No se indica soporte de vLLM, llama.cpp, Ollama ni TGI (son modelos de imagen, no de texto).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la información disponible. La model card sí incluye comparaciones internas frente a baselines triviales (Copy y Affine) y frente a versiones anteriores del propio modelo (v2 frente a v3), recogidas en la sección de benchmarks.

## Limitaciones y advertencias

- Uso exclusivamente investigador; no validado para inspección industrial.
- Licencia no disponible en la información proporcionada: no puede asumirse permiso de uso comercial.
- Los pesos son específicos de categoría: `v3/base/` sirve Holder y Cube, `v3/car/` sirve Car; la calibración sin entrenamiento en Car localizó 0 de 20 defectos.
- Las puntuaciones no son probabilidades.
- Los resultados no son comparables con el benchmark oficial no supervisado de M²AD por el uso de objetos anotados del test oficial en entrenamiento.
- La identidad física de las piezas y el lote de producción no pudieron verificarse.
- Los intervalos de confianza no cubren la variación de semilla ni de lote.
- Puede empeorar en casos concretos: `damage_2_015` con preset 08 pasó de 67.29 a 77.66 de error.
- Los rasguños finos se definen por anchura mediana de 6 píxeles o menos, que no es una anchura física.
- Las versiones v4 y v5 se entrenaron y probaron, pero fallaron los controles de release fijados antes del test y sus pesos no se publican.
- El detector solo lee fotos reales; no debe alimentarse con imágenes reiluminadas ni con anotaciones en inferencia.
- Los archivos v1 en la raíz del repositorio se conservan solo por registro histórico.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sgyliu8/second-light
- Dataset M²AD: https://huggingface.co/datasets/ChengYuQi99/M2AD/tree/05abc5d03167354a7ef98541236b5c0bd00abadf
- Demo en navegador: https://sgyliu8.github.io/lab/second-light/#ai
- Demo en chino: https://sgyliu8.github.io/lab/second-light/?lang=zh#ai
- Protocolo v3 y evaluación completa: https://huggingface.co/sgyliu8/second-light/blob/main/v3/protocol.md
- Protocolo v2: https://huggingface.co/sgyliu8/second-light/blob/main/v2/protocol.md
- Fichero de decisión de Car: https://huggingface.co/sgyliu8/second-light/blob/main/v3/car/decision.json
- Modelo base: https://huggingface.co/facebook/dinov2-with-registers-base
