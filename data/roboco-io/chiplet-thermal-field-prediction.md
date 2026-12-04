# roboco-io/chiplet-thermal-field-prediction

## Resumen

Chiplet thermal field prediction es un modelo neuronal desarrollado por roboco-io que predice el campo de temperatura en regimen estacionario de un empaquetado de chiplets (un encapsulado multichip). Dada una densidad de potencia por celda sobre una rejilla de 64×64 y el tamano fisico del paquete en milimetros, el modelo devuelve un mapa de temperaturas de 64×64 en kelvin. Resuelve un problema clasico de diseno termico en integracion heterogenea: estimar rapidamente la distribucion de calor sin ejecutar simulaciones de elementos finitos completas.

El modelo es una U-Net (clase `ThermalUNet`) entrenada desde cero, sin pesos preentrenados, con solo 117.761 parametros. Es, por tanto, un modelo de regresion fisica muy compacto, pensado para inferencia en CPU y para integrarse en bucles de diseno o exploracion de floorplans. Su relevancia actual radica en que los empaquetados con multiples chiplets (2.5D/3D) hacen que la gestion termica sea un cuello de botella critico, y disponer de un surrogate rapido y ligero permite iterar sobre colocaciones y mapas de potencia en segundos.

La ficha se basa exclusivamente en la model card publicada y en los metadatos de Hugging Face; no hay pipeline declarado ni informacion adicional de benchmarks mas alla de la evaluacion reportada por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | U-Net (`ThermalUNet`), entrenada desde cero |
| Parametros totales | 117.761 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (entrada: tensor 1×64×64 de densidad de potencia + vector de tamano en mm) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, inferencia en PyTorch) |
| Idiomas soportados | no aplica (modelo de regresion numerica, sin capacidades linguisticas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors`), cargado con PyTorch |

## Arquitectura y entrenamiento

El modelo es una U-Net que recibe un tensor de densidad de potencia de 1×64×64 (W/mm² por celda) y un vector con las dimensiones del paquete (ancho y alto en milimetros), y produce un campo de temperatura de 64×64 en kelvin, con las filas de la rejilla ordenadas de la parte inferior a la superior del encapsulado. La definicion exacta de capas, canales y funciones de activacion no se detalla en la model card; solo se indica la clase `ThermalUNet` y el uso de `load_state_dict` con safetensors. Con 117.761 parametros, el modelo es extremadamente ligero y apto para CPU.

El entrenamiento se realizo desde cero, sin pesos preentrenados, sobre el dataset HotSpot Chiplet Floorplan Thermal Dataset de ChipTherm (licencia CC BY 4.0). El autor reagrupo los datos por familia de layout en 25 familias de entrenamiento, 5 de desarrollo y 20 de prueba, y rasterizo la potencia de los chiplets mediante solapamiento de huellas (footprint overlap). No se especifican en la informacion disponible el numero de tokens, la composicion detallada del dataset, ni si se aplicaron tecnicas de RLHF/DPO (no aplicables a este tipo de modelo de regresion). No se documentan innovaciones como decodificacion especulativa o atencion lineal, que no tienen sentido en este contexto.

## Capacidades

- Prediccion de campos de temperatura en regimen estacionario sobre una rejilla de 64×64 en kelvin.
- Entrada de densidad de potencia por celda (W/mm²) y dimensiones fisicas del paquete en milimetros.
- Generalizacion a layouts no vistos, segun la evaluacion en familias retenidas.
- Inferencia en CPU con PyTorch y `safetensors`, sin dependencias de GPU.
- Modelo de regresion numerica: no genera texto, no soporta tool calling ni function calling, no tiene modo de razonamiento ni capacidades de agente.
- Sin capacidades multilingues, de vision, audio o thinking mode.
- No se documentan capacidades adicionales mas alla de la prediccion termica.

## Casos de uso

- Exploracion de floorplans de chiplets: durante el diseno de un encapsulado 2.5D/3D, el modelo permite evaluar rapidamente la distribucion de temperatura para distintas colocaciones y mapas de potencia, sustituyendo simulaciones de elementos finitas costosas en las primeras fases.
- Optimizacion de mapas de potencia: dado un layout fijo, se pueden barrer configuraciones de densidad de potencia por chiplet y estimar el campo termico resultante para identificar puntos calientes antes de la validacion fisica.
- Surrogate en bucles de optimizacion automatica: con 117.761 parametros y ejecucion en CPU, el modelo puede integrarse como funcion objetivo en algoritmos de optimizacion de colocacion o de asignacion de potencia, donde se requieren miles de evaluaciones.
- Deteccion temprana de hotspots: el modelo reporta el maximo del campo de temperatura (como en el ejemplo de la model card), util para filtrar disenos que superan umbrales termicos antes de simulaciones detalladas.
- Prototipado y docencia: al ser un modelo pequeno y con ejemplo de inferencia en CPU, sirve para ilustrar tecnicas de surrogate modeling aplicadas a problemas termicos en integracion heterogenea.
- Prefiltrado en pipelines de verificacion termica: usar el modelo como primera etapa para descartar configuraciones inviables y reservar el simulador fisico para los candidatos prometedores.
- Investigacion en metodos de aprendizaje para fisica: el modelo y su dataset asociado permiten reproducir y comparar metodos de regresion sobre campos termicos en chiplets.

## Benchmarks y rendimiento

Evaluacion reportada por el autor en `chiptherm-family-heldout-v1`, medida el 2026-12-03, sobre 4000 pares de potencia y temperatura:

| Metrica | Resultado |
|---|---|
| MAE de rejilla promediado por familia | 3,980314 K |
| MAE de rejilla de la baseline `power-density-ridge-v1` | 14,828797 K |
| MAE de temperatura pico | 9,875163 K |

No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: practicamente nula; el modelo (117.761 parametros) ocupa menos de 1 MB en float32 y esta pensado para ejecutarse en CPU.
- GPU recomendadas: no necesarias; cualquier GPU moderna puede ejecutarlo, pero no aporta ventaja significativa frente a CPU.
- Cabe en cualquier GPU de consumo e incluso en entornos sin GPU.
- Opciones de despliegue: PyTorch con `safetensors` (ejemplo oficial en la model card); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles; por el tamano del modelo, la inferencia en CPU es del orden de milisegundos, aunque no se aportan cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| roboco-io/chiplet-thermal-field-prediction | 117.761 | rejilla 64×64 + tamano en mm | MAE de rejilla 3,98 K en familias retenidas | Apache-2.0 | Hugging Face |
| Baseline `power-density-ridge-v1` | no disponible | misma entrada | MAE de rejilla 14,83 K | no disponible | referenciada en la model card |
| Otros surrogates termicos para chiplets | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre otros modelos comparables de la misma categoria en la documentacion proporcionada.

## Limitaciones y advertencias

- Las mediciones cubren una unica configuracion termica sintetica y layouts no vistos; la precision en encapsulados fisicos, otras condiciones de refrigeracion y densidades de potencia fuera de dominio no se ha medido.
- El modelo predice regimen estacionario; no modela transitorios termicos.
- La rejilla esta fijada a 64×64 y las filas van de la parte inferior a la superior del encapsulado; usos con otra orientacion o resolucion requieren adaptacion.
- El MAE de temperatura pico (9,875163 K) es notablemente superior al MAE de rejilla, por lo que la estimacion de maximos debe tratarse con cautela en decisiones de diseno.
- No se documentan sesgos en el sentido linguistico (no es un modelo de lenguaje), pero si un posible sesgo hacia la distribucion de layouts del dataset de entrenamiento (25 familias).
- Licencia Apache-2.0 para el modelo; el dataset ChipTherm subyacente esta bajo CC BY 4.0, lo que impone obligaciones de atribucion si se redistribuye o se usa para reentrenar.
- No hay informacion sobre cuantizacion ni sobre validacion en produccion; el modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que su madurez y soporte son limitados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/roboco-io/chiplet-thermal-field-prediction
- Dataset HotSpot Chiplet Floorplan Thermal Dataset (ChipTherm): https://huggingface.co/datasets/clanoman/hotspot-chiplet-floorplan-thermal
- Licencia del dataset (CC BY 4.0): https://creativecommons.org/licenses/by/4.0/
- Licencia del modelo (Apache-2.0): https://www.apache.org/licenses/LICENSE-2.0
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion disponible.
