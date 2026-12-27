# YuyaoTechnology/MatterSeek

## Resumen

MatterSeek es un modelo de predicción y diseño inverso de propiedades para materiales inorgánicos desarrollado por Yuyao Technology. A diferencia de un LLM convencional, la model card se etiqueta explícitamente como "non-LLM" y como pipeline de `text-generation`, lo que indica que sus tarjetas se exponen en el Hub con esa interfaz aunque el propósito real es el diseño de nuevos materiales.

El modelo reparte su función en 263 submodelos que cubren 13 industrias, 159 aplicaciones, 1.193 enlaces escenario–propiedad y 237 reglas de propiedades, según los datos declarados en la model card. Emplea 1.035 descriptores de materiales para representar la composición química y abordar dos tareas principales: diseño inverso (se fijan propiedades objetivo y se obtiene una formulación) y predicción directa de propiedades a partir de una composición existente.

Su relevancia actual reside en el enfoque de "laboratorio sin intervención" para ciencia de materiales: permite seleccionar elementos y variables de proceso, y cribar lotes de formulaciones de hasta 10.000 filas mediante ficheros CSV, TSV o XLSX. El modelo se distribuye en un repo de 0,8 GB, soporta chino e inglés y se publica bajo licencia EULA propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (etiquetado como "non-LLM" y `pipeline_tag: text-generation`) |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | zh, en |
| Licencia | `yuyaotechnology-matterseek-eula` (licencia "other" con EULA propio) |
| Formato de pesos | No disponible (reportado "repo de 0,8 GB", sin detallar safetensors/GGUF) |

## Arquitectura y entrenamiento

La model card no publica la arquitectura del modelo ni el número de parámetros, ni los datos de entrenamiento (volumen de tokens, composición del dataset, uso de RLHF o DPO). Lo que sí está documentado es que el sistema se estructura como una batería de **263 submodelos**, con **1.035 descriptores de materiales** como representación de entrada, cubriendo 13 industrias y 159 aplicaciones, con 1.193 vínculos escenario–propiedad y 237 reglas de propiedades.

El flujo de trabajo del sistema contempla dos modos: *forward prediction* (dada una formulación, predecir propiedades) e *inverse design* (dados umbrales de 1 a 3 propiedades, obtener una composición). Admite bloquear hasta 4 elementos en diseño inverso y combinar un compuesto con hasta 7 elementos en el cribado de formulaciones. La model card no especifica innovaciones técnicas concretas (decodificación especulativa, atención lineal, physics-informed layers, etc.), más allá de la propia arquitectura orientada a ciencia de materiales.

## Capacidades

- Predicción directa de propiedades para formulaciones inorgánicas introducidas por composición química.
- Diseño inverso: dados umbrales de propiedades (p. ej. remanencia de un imán de NdFeB o capacidad específica reversible de una cátodo LiFePO₄), devuelve formulaciones candidatas.
- Cribado masivo de lotes: importación de ficheros CSV, TSV o XLSX de hasta 10.000 filas y 8 MB por fichero.
- Selección de elementos desde una tabla periódica codificada por colores (hasta 8 elementos) o de un compuesto más hasta 7 elementos.
- Configuración de condiciones de proceso (temperatura, C-rate, número de ciclos, presión de contacto, dirección de medida) para asegurar comparabilidad.
- Gestión de conflictos entre propiedades y comprobación de unidades y condiciones de aplicabilidad.
- Bilingüe: inglés y chino.
- Catálogo de propiedades con 263 entradas, más un diccionario de propiedades y reglas que asisten al usuario en la definición del problema.

## Casos de uso

- **Diseño inverso de imanes sinterizados de NdFeB**: fijar un objetivo de remanencia (por ejemplo, subir de 1,56 T a 1,58 T) manteniendo la coercitividad intrínseca en 16 kOe o más, con bloqueo de elementos disponibles, y obtener composiciones candidatas para validación experimental.
- **Predicción de propiedades de cátodos**: para formulaciones tipo LiFePO₄, predecir capacidad específica reversible y retención de capacidad bajo condiciones definidas (temperatura, C-rate y ciclos), permitiendo comparar formulaciones homogéneamente.
- **Cribado de bibliotecas de formulaciones**: carga de lotes de miles de composiciones desde CSV/TSV/XLSX y cribado automático frente a las propiedades seleccionadas, acelerando la priorización antes de sintetizar.
- **Gestión térmica de semiconductores**: abrir el escenario de refrigeración de chips con resistencia térmica interfacial y conductividad térmica, especificando espesor, presión de contacto y dirección de medida, para alinear equipos de investigación, proceso y ensayo.
- **Definición de campañas experimentales**: selección de escenario entre 159 aplicaciones, verificación de unidades y condiciones aplicables, y exportación del brief en JSON o PDF para el laboratorio.
- **Evaluación multitarget con restricciones**: elección de 1 a 3 propiedades con dirección de optimización y umbral, bloqueo de hasta 4 elementos, con opción de evaluación personalizada para 4 a 6 propiedades.
- **Descubrimiento de materiales inorgánicos en I+D industrial**: uso del "Lights-Out Laboratory" documentado en la model card para reducir el número de experimentos físicos previos a la fabricación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- La model card no publica requisitos de hardware, VRAM ni especificaciones de despliegue.
- El repo del modelo ocupa aproximadamente **0,8 GB**, lo que sugiere que la inferencia puede realizarse en GPU consumer, aunque no se documenta el formato de pesos ni los requisitos mínimos de VRAM.
- Recomendaciones de GPU (A100, H100, RTX 4090) y opciones de framework (vLLM, llama.cpp, Ollama, TGI): no disponibles.
- Latencia y throughput estimados: no disponibles.
- Los valores de VRAM estimados según cuantización no pueden calcularse sin conocer la arquitectura ni el formato de pesos.

## Comparativa con modelos similares

No disponible. La model card no incluye comparativas con modelos de referencia en ciencia de materiales (p. ej. MACE, M3GNet, CHGNet, MatterGen, GNoME) y no se dispone de resultados propios para comparar.

## Limitaciones y advertencias

- La model card advierte de que los ejemplos mostrados en el Space son **"practice targets"** y que la vista previa "runs no calculations and uses no trial credits"; no se garantiza que las salidas sean cálculos reales hasta que el servicio de cálculo esté conectado.
- Se indica que la funcionalidad de comparativa de tres candidatos (composición, estructura, procesamiento, coste estimado y rendimiento) "coming next" y no está disponible aún.
- Uso comercial sujeto al EULA `yuyaotechnology-matterseek-eula`; es necesario leer el fichero `LICENSE` del repositorio antes de cualquier despliegue.
- Licencia de tipo "other": no es una licencia abierta estándar (MIT, Apache, etc.) y puede contener restricciones de redistribución o uso industrial.
- Sin datos de sesgos, tasa de alucinación o calibración experimental publicados.
- Los tag de idioma declarados son solo zh y en; no se documenta soporte de castellano u otros idiomas.
- El modelo está restringido al dominio de materiales inorgánicos y a los escenarios y propiedades catalogados (13 industrias, 159 aplicaciones); fuera de ese catálogo su comportamiento no está documentado.
- No es un LLM: no debe esperarse generación de texto libre, razonamiento conversacional ni tool calling convencional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/YuyaoTechnology/MatterSeek
- Space de demostración: https://huggingface.co/spaces/YuyaoTechnology/MatterSeek
- Colección "MatterSeek · Your Next Experiment": https://huggingface.co/collections/YuyaoTechnology/matterseek-your-next-experiment
- Ejercicio de dos objetivos (imanes): https://huggingface.co/YuyaoTechnology/MatterSeek-New-Materials-Reverse-Design/blob/main/magnet-exercise.md
- Registro con 10 ejecuciones gratuitas: https://www.yuyaomatterseek.com/webModel/register?utm_source=huggingface&utm_medium=referral&utm_campaign=industry_10&utm_content=model_top
- Vídeo "Design to Lab": https://huggingface.co/YuyaoTechnology/MatterSeek-New-Materials-Reverse-Design/resolve/main/MatterSeek_Design_to_Lab_EN.mp4
