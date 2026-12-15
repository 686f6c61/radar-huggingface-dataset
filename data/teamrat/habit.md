# Teamrat/habit

## Resumen

HABIT (Hierarchical Attention-Based Inference with Transfer Learning) es un modelo de regresion tabular en ensamblado, desarrollado por Teamrat A. Ghezzehei (University of California, Merced), que predice curvas de retencion de agua del suelo a partir de propiedades basicas del suelo. A diferencia de los enfoques clasicos basados en parametros (como el ajuste de van Genuchten), HABIT predice la curva de retencion de forma directa, evitando el problema inverso mal condicionado. El modelo esta publicado en Hugging Face bajo el identificador Teamrat/habit con licencia MIT.

Tecnicamente es una red de atencion jerarquica con codificadores especificos por propiedad, capas de atencion cruzada y una capa de salida monotona que impone comportamiento fisicamente correcto (el contenido de agua decrece al aumentar la tension). El entrenamiento emplea transferencia jerarquica en cuatro etapas (textura, densidad aparente, carbono organico y conductividad hidraulica saturada), de modo que un unico conjunto de pesos se adapta automaticamente a cualquier combinacion de entradas disponibles mediante mascaras. El modelo se distribuye como un ensamblado de 20 miembros en formato HDF5 de TensorFlow, con una exportacion ONNX mencionada en las etiquetas del repositorio.

Su relevancia actual radica en que combina precision (R² de 0,923 en la configuracion completa) con cuantificacion de incertidumbre mediante el ensamblado, y ofrece una plataforma web publica para inferencia sin instalacion. El repositorio ocupa 0,9 GB y el modelo esta orientado a ciencia del suelo, hidrologia y modelizacion geoespacial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de atencion jerarquica con codificadores por propiedad, atencion cruzada y capa de salida monotona; ensamblado de 20 miembros |
| Parametros totales | No disponible (el peso de cada miembro ocupa 19 MB en HDF5; el numero de parametros no se indica) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de regresion tabular, no de lenguaje) |
| Tipos de cuantizacion | No disponible (se distribuyen pesos HDF5 en precision completa; existe exportacion ONNX segun las etiquetas) |
| Idiomas soportados | Ingles (etiqueta `en`; las entradas y salidas son numericas, no textuales) |
| Licencia | MIT (codigo y pesos); datos de entrenamiento CC BY 4.0 |
| Formato de pesos | HDF5 (`.h5`, 20 ficheros `member_01.h5` a `member_20.h5`); exportacion ONNX referenciada en las etiquetas |

Parametros de arquitectura declarados en la model card:

| Parametro | Valor |
|---|---|
| Dimension de embedding | 192 |
| Cabezas de atencion | 4 |
| Funciones base monotonicas | 40 |
| Tasa de dropout | 0,15 |
| Miembros del ensamblado | 20 |

## Arquitectura y entrenamiento

HABIT emplea codificadores especificos por propiedad del suelo, capas de atencion cruzada para modelar interacciones entre propiedades, atencion multi-cabeza sobre las propiedades del suelo y los potenciales hidricos, y una capa de salida monotona con 40 funciones base que fuerza la monotonicidad fisica de la curva de retencion (el contenido volumetrico de agua disminuye al aumentar la tension). La dimension de embedding es 192, con 4 cabezas de atencion y dropout de 0,15. El modelo final es un ensamblado de 20 miembros que proporciona media y desviacion tipica de la prediccion, es decir, cuantificacion de incertidumbre.

El entrenamiento sigue un esquema de transferencia jerarquica secuencial en cuatro etapas: primero solo textura (arena, limo, arcilla), despues se anade densidad aparente, luego carbono organico y finalmente conductividad hidraulica saturada (Ksat). Gracias al enmascaramiento de entradas, un unico conjunto de pesos atiende cualquier combinacion de propiedades disponibles, comportandose como la etapa correspondiente. Los datos de entrenamiento proceden de 2.577 muestras de suelo compiladas de dos bases de datos internacionales (Hohenbrink et al. 2023; Gupta et al. 2022), con 44.636 mediciones de retencion de agua tras un adelgazamiento adaptativo. No se indica en la informacion disponible si se emplearon tecnicas de RLHF, DPO u otras, algo por otra parte ajeno a un modelo de regresion tabular.

## Capacidades

- Prediccion directa de curvas de retencion de agua del suelo: contenido volumetrico de agua (θ, en cm³/cm³) para cualquier potencial hidrico (ψ, en kPa) a partir de propiedades del suelo.
- Adaptacion automatica de entradas: acepta solo textura, o textura mas densidad aparente, o textura mas densidad aparente y carbono organico, o el conjunto completo con Ksat, comportandose como la etapa 0, 1, 2 o 3 respectivamente.
- Cuantificacion de incertidumbre: devuelve media y desviacion tipica del ensamblado de 20 miembros.
- Restriccion fisica monotona: la capa de salida garantiza que el contenido de agua decrece con la tension.
- Inferencia desde Python (`HABITPredictor`, `load_ensemble`), desde CSV (`predict_from_csv`) y desde linea de comandos (`habit-predict --input --output`).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multimodales (vision, audio): es un modelo de regresion tabular, no un modelo de lenguaje.

## Casos de uso

- Modelizacion hidrologica de cuencas: HABIT permite estimar la curva de retencion de cada unidad de suelo de un modelo distribuido usando solo datos de textura disponibles en cartografias edafologicas, sin necesidad de campanas de laboratorio, gracias a que la etapa 0 ya alcanza R² de 0,779.
- Riego de precision: con textura, densidad aparente y carbono organico de una parcela, el modelo predice el contenido de agua para potenciales de -10 a -1500 kPa, lo que permite programar turnos de riego y umbrales de agotamiento.
- Evaluacion de suelos en estudios de campo: cuando solo se dispone de analisis granulometrico, el modo textura ofrece predicciones utilizables con incertidumbre cuantificada (RMSE de 0,067 cm³/cm³), adecuado para caracterizaciones preliminares.
- Simulacion de flujo no saturado: las curvas predichas pueden alimentar modelos como HYDRUS o SWAP; el ensamblado permite propagar la incertidumbre de la curva a traves de la simulacion.
- Cartografia digital de suelos a escala regional: el modelo puede aplicarse en lote sobre tablas de propiedades edafologicas (inferencia desde CSV o linea de comandos) para generar mapas de capacidad de retencion de agua.
- Investigacion en ciencias del suelo: la arquitectura de atencion jerarquica y la cuantificacion de incertidumbre permiten analizar que propiedades dominan la prediccion y comparar con funciones de pedotransferencia clasicas como Rosetta.
- Docencia y prototipado: la plataforma web publica (soil-habit.streamlit.app) permite probar el modelo sin instalacion, util para demostraciones y validacion rapida de hipotesis.

## Benchmarks y rendimiento

Evaluacion en conjunto de test reservado con bootstrap por clusters de 1000 iteraciones (intervalos de confianza entre corchetes):

| Configuracion | R² | RMSE (cm³/cm³) | MAE (cm³/cm³) |
|---|---|---|---|
| HABIT etapa 0 (textura) | 0,779 [0,737; 0,817] | 0,067 [0,060; 0,074] | 0,049 [0,044; 0,055] |
| HABIT etapa 1 (+ densidad aparente) | 0,846 [0,748; 0,906] | 0,056 [0,044; 0,070] | 0,039 [0,033; 0,049] |
| HABIT etapa 2 (+ carbono organico) | 0,862 [0,781; 0,920] | 0,052 [0,040; 0,066] | 0,038 [0,030; 0,047] |
| HABIT etapa 3 (+ Ksat) | 0,923 [0,899; 0,944] | 0,043 [0,036; 0,050] | 0,030 [0,026; 0,035] |
| Rosetta Model 2 (textura) | 0,009 | 0,141 | 0,113 |
| Rosetta Model 3 (+ densidad aparente) | 0,511 | 0,099 | 0,075 |

La comparativa con Rosetta muestra una mejora sustancial en ambas configuraciones equivalentes, especialmente en el escenario de solo textura.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Cada miembro del ensamblado pesa 19 MB en HDF5, por lo que los 20 miembros ocupan aproximadamente 380 MB de pesos; en precision float32 la huella en memoria es inferior a 1 GB, mas el coste de las activaciones, que para un modelo tabular de dimension 192 es minimo.
- GPU recomendadas: no se especifican. Por tamano, cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superior) es sobrada; tambien es viable la ejecucion en CPU.
- Cabe en GPU consumer: si, con amplio margen, y tambien en CPU para inferencia por lotes.
- Opciones de despliegue: TensorFlow/Keras (formato nativo `.h5`), ONNX Runtime (segun las etiquetas del repositorio), y la plataforma web Streamlit referenciada en la model card. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Entradas | R² (textura) | R² (textura + BD) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| HABIT | Ensamblado de atencion jerarquica (20 miembros) | Textura, BD, OC, Ksat opcionales | 0,779 | 0,846 | MIT | Hugging Face, web publica |
| Rosetta Model 2 | Funcion de pedotransferencia clasica | Textura | 0,009 | No aplica | No disponible en la informacion | No disponible en la informacion |
| Rosetta Model 3 | Funcion de pedotransferencia clasica | Textura + BD | No aplica | 0,511 | No disponible en la informacion | No disponible en la informacion |

No se dispone de datos de otros modelos comparables (por ejemplo, funciones de pedotransferencia basadas en regresion o bosques aleatorios) en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado con 2.577 muestras de suelo de dos bases de datos internacionales; la generalizacion fuera de las regiones y tipos de suelo representados en esas bases no esta garantizada.
- La prediccion depende de que las unidades de entrada coincidan con las esperadas: textura y carbono organico como fraccion (0-1), densidad aparente en g/cm³, Ksat en cm/dia y potencial hidrico en kPa. Un error de unidades degrada la prediccion sin aviso.
- La incertidumbre del ensamblado refleja la variabilidad entre miembros, no necesariamente la incertidumbre epistemica total frente a suelos fuera de distribucion.
- El modelo esta etiquetado solo para ingles, aunque las entradas y salidas son numericas; no hay soporte multilingue relevante porque no procesa texto libre.
- Riesgo de alucinacion no aplica en el sentido de modelos generativos, pero si existe riesgo de extrapolacion no fisica fuera del rango de propiedades y potenciales visto en entrenamiento; la capa monotona solo garantiza monotonicidad, no validez fuera de rango.
- Licencia MIT para codigo y pesos, con datos de entrenamiento bajo CC BY 4.0; el uso comercial esta permitido, pero la atribucion de los datos de entrenamiento debe respetarse.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en produccion.
- La model card incluye un enlace de Dryad marcado como "LINK_NOT_FOR_PUBLICATION" y una nota de "DOI pending" en la cita, lo que sugiere que algunos recursos asociados pueden no estar finalizados.
- No se documentan sesgos especificos, pero al tratarse de un modelo entrenado con bases de datos internacionales de suelos, puede estar sesgado hacia los tipos de suelo y metodos de medida predominantes en esas fuentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Teamrat/habit
- Plataforma web: https://soil-habit.streamlit.app
- Paper (DOI): https://doi.org/10.1029/2025WR042833
- Repositorio Dryad (dataset y codigo de entrenamiento): https://datadryad.org/share/LINK_NOT_FOR_PUBLICATION/iXOXxn5h-Hdq9m7aA3cTLgGMAHiHMre2HxZItyI-Ykc
- Contacto del autor: taghezzehei@ucmerced.edu
