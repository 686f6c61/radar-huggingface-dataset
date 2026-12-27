# YuyaoTechnology/MatterSeek-New-Materials-Reverse-Design

## Resumen

MatterSeek-New-Materials-Reverse-Design es un modelo de Yuyao Technology orientado al diseno inverso y a la prediccion de propiedades de materiales inorganicos. A diferencia de los LLM generalistas, se presenta explicitamente como un modelo "non-LLM" especializado en ciencia de materiales: a partir de un objetivo de propiedades (por ejemplo, una remanencia magnetica minima o una capacidad especifica reversible) propone formulaciones candidatas, y a la inversa, dada una formulacion, estima sus propiedades bajo condiciones de operacion concretas.

El sistema se articula en torno a una arquitectura de submodelos (la model card menciona 263 submodelos, 159 aplicaciones repartidas en 13 industrias y 1.035 descriptores de materiales) con un pipeline de Hugging Face etiquetado como `text-generation`, aunque el propio autor lo clasifica como no-LLM. El repositorio ocupa 0,8 GB, lo que sugiere pesos de tamano moderado, y los idiomas declarados son chino e ingles.

Su relevancia actual reside en la combinacion de diseno inverso con prediccion directa dentro de un mismo flujo de trabajo, con soporte para lotes de hasta 10.000 formulaciones importadas desde CSV, TSV o XLSX y restricciones de elementos bloqueados. La edicion Industry 1.0 se anuncia como proxima, con una Space de demostracion disponible para configurar tareas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el autor la clasifica como non-LLM; pipeline declarado: text-generation) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no se declara arquitectura MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Chino (zh) e ingles (en) |
| Licencia | `yuyaotechnology-matterseek-eula` (licencia propia, etiquetada como `other`) |
| Formato de pesos | No disponible (tamano del repositorio: 0,8 GB) |

Datos adicionales declarados en la model card: 1.035 descriptores de materiales, 263 submodelos, 13 industrias, 159 aplicaciones, 263 entradas de diccionario de propiedades, 1.193 enlaces escenario-propiedad y 237 reglas de propiedades.

## Arquitectura y entrenamiento

No se han publicado detalles sobre la arquitectura interna ni sobre el proceso de entrenamiento en la informacion disponible. La model card indica unicamente que MatterSeek emplea 1.035 descriptores de materiales para representar las caracteristicas de los materiales y que el sistema se compone de 263 submodelos encargados de acotar los experimentos. No se especifica si se trata de un transformer, de modelos de grafos, de modelos fisicos informados (physics-informed) o de una combinacion, mas alla de las etiquetas `physics-informed` y `scientific-machine-learning`.

Tampoco hay informacion sobre volumen de datos de entrenamiento, composicion del corpus, uso de RLHF o DPO, ni sobre innovaciones tecnicas como decodificacion especulativa o atencion lineal. La model card menciona un servicio de calculo que aun no esta conectado ("once the calculation service is connected"), lo que indica que parte del pipeline de evaluacion de propiedades no esta operativo en la version publicada.

## Capacidades

- Diseno inverso de materiales: seleccion de 1 a 3 propiedades con direccion de optimizacion y umbral, bloqueando hasta 4 elementos; evaluacion personalizada para 4 a 6 propiedades bajo peticion.
- Prediccion directa de propiedades: dada una formulacion (hasta 8 elementos en la tabla periodica, o un compuesto combinado con hasta 7 elementos), estima propiedades seleccionadas.
- Procesamiento por lotes: importacion de CSV, TSV o XLSX de hasta 10.000 filas y 8 MB por archivo.
- Razonamiento sobre condiciones de operacion: verificacion de unidades, condiciones aplicables y conflictos potenciales entre propiedades; interpretacion de condiciones descritas en lenguaje natural.
- Diccionario de propiedades con 263 entradas y 237 reglas de propiedades para validar coherencia entre objetivos.
- Exportacion de tareas a JSON o PDF para preparar la fase de laboratorio.
- Cobertura de 159 escenarios de aplicacion en 13 industrias (magnetos, celdas de bateria, gestion termica de chips, entre otras).
- Idiomas: chino e ingles.
- No se declara soporte de tool calling, function calling, agentes, vision ni audio.

## Casos de uso

- Diseno inverso de imanes permanentes de NdFeB sinterizado: fijar un objetivo de remanencia (por ejemplo, subir de 1,56 T a 1,58 T) manteniendo la coercitividad intrinseca en 16 kOe o mas, bloquear los elementos disponibles y obtener formulaciones candidatas para sintetizar.
- Prediccion de propiedades de catodos de LiFePO4: seleccionar capacidad especifica reversible y retencion de capacidad, fijar temperatura, tasa C y numero de ciclos para comparar formulaciones en condiciones equivalentes.
- Gestion termica de semiconductores: evaluar un escenario de refrigeracion de chip considerando resistencia termica interfacial ademas de la conductividad termica, especificando espesor, presion de contacto y direccion de medida para que los equipos de investigacion, proceso y ensayo comparen bajo las mismas condiciones.
- Cribado masivo de formulaciones: importar un lote de hasta 10.000 composiciones en CSV, TSV o XLSX y predecir el conjunto de propiedades seleccionado para priorizar que muestras fabricar.
- Planificacion de campanas experimentales: guardar la tarea configurada, exportarla en JSON o imprimirla en PDF, y usarla como documento de partida en la reunion con el laboratorio con las condiciones de ensayo ya confirmadas.
- Identificacion de conflictos entre requisitos: al definir varios objetivos simultaneos, el modelo comprueba unidades y condiciones de aplicabilidad y senala posibles conflictos antes de que el equipo comprometa recursos de sintesis.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 0,8 GB, lo que sugiere que los pesos pueden cargarse en GPU de consumo, pero el dato no esta confirmado por el autor.
- GPU recomendadas: no disponibles.
- Compatibilidad con GPU de consumo: no confirmada.
- Opciones de despliegue: no se documentan motores de inferencia (vLLM, llama.cpp, Ollama, TGI). La model card apunta a una Space de Hugging Face y a un portal web de Yuyao Technology para el uso del producto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MatterSeek-New-Materials-Reverse-Design | Prediccion y diseno inverso de materiales (no-LLM) | No disponible (repo 0,8 GB) | No disponible | EULA propietaria | Hugging Face + Space + portal web |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de informacion sobre modelos comparables de la misma categoria en los datos proporcionados.

## Limitaciones y advertencias

- La model card advierte de que los ejemplos publicados son objetivos de practica y que la vista previa no ejecuta calculos ni consume creditos de prueba.
- El servicio de calculo no esta conectado en la version actual ("once the calculation service is connected"), por lo que la comparacion de candidatos y la estimacion de coste y rendimiento no estan disponibles todavia.
- La licencia `yuyaotechnology-matterseek-eula` es una EULA propia etiquetada como `other`; las condiciones exactas de uso comercial deben revisarse en el archivo LICENSE antes de desplegar el modelo en produccion.
- Solo se declaran chino e ingles como idiomas soportados.
- El modelo esta restringido a materiales inorganicos; no hay evidencia de validez para materiales organicos, biomateriales o polimeros.
- No se documentan sesgos conocidos, tasas de alucinacion, metodo de validacion experimental ni protocolo de evaluacion de las predicciones.
- Uso previsto orientado a priorizacion de experimentos, no a sustitucion de caracterizacion experimental: el propio flujo de trabajo asume que la sintesis y el ensayo se realizan en laboratorio.
- La edicion Industry 1.0 se anuncia como "coming soon", por lo que las capacidades descritas (comparacion de tres candidatos, coste estimado) pueden no estar activas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/YuyaoTechnology/MatterSeek-New-Materials-Reverse-Design
- Space de demostracion: https://huggingface.co/spaces/YuyaoTechnology/MatterSeek
- Coleccion MatterSeek: https://huggingface.co/collections/YuyaoTechnology/matterseek-your-next-experiment
- Ejercicio de iman con dos objetivos: https://huggingface.co/YuyaoTechnology/MatterSeek-New-Materials-Reverse-Design/blob/main/magnet-exercise.md
- Portal web de Yuyao Technology: https://www.yuyaomatterseek.com/webModel/register
- Video de diseno a laboratorio: https://huggingface.co/YuyaoTechnology/MatterSeek-New-Materials-Reverse-Design/resolve/main/MatterSeek_Design_to_Lab_EN.mp4
