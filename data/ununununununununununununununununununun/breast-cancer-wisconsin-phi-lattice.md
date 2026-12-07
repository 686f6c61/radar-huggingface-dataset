# ununununununununununununununununununun/breast-cancer-wisconsin-phi-lattice

## Resumen

`breast-cancer-wisconsin-phi-lattice` es un clasificador tabular binario para diagnostico de cancer de mama, entrenado sobre el dataset Breast Cancer Wisconsin (Diagnostic) y publicado por el usuario de Hugging Face `ununununununununununununununununununun`. No es un modelo de lenguaje: es un modelo predictivo compacto que toma 30 caracteristicas de nucleos celulares obtenidas por biopsia y produce una clasificacion (maligno/benigno). Su interes no reside en la tarea en si, sino en la tecnica de cuantizacion: aplica una cuantizacion extrema a 2 bits mediante un esquema propietario denominado `phi-lattice`, disenado para preservar la relacion senal-ruido (SQNR) mejor que la cuantizacion uniforme estandar.

El modelo se publica como referencia experimental para estudiar robustez frente a ruido y compresion agresiva de pesos en dominios clinicos. La model card reporta que la variante `phi-lattice` a 2 bits alcanza 7,85 dB de SQNR frente a 5,27 dB de la cuantizacion uniforme a 2 bits, y una precision en test con ruido (sigma=0,6) del 93,01% frente al 91,61% de la uniforme y al 92,31% del baseline FP32.

Existe una version de segunda generacion (`v2`) que mejora las cifras de SQNR (19,88 dB a 4 bits y 13,49 dB a 3 bits), mientras que este repositorio se conserva como baseline historico de primera generacion a 2 bits. El tamano del repositorio es practicamente nulo (0,0 GB), coherente con un modelo de muy pocos parametros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (clasificador tabular; la model card solo indica "architecture metadata" en `config.json`) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (entrada tabular de 30 caracteristicas) |
| Tipos de cuantizacion | 2 bits (`phi-lattice`); se mencionan variantes de 3 y 4 bits en la version v2 |
| Idiomas soportados | No disponible (no es un modelo linguistico) |
| Licencia | MIT |
| Formato de pesos | `safetensors` (`model.safetensors`); `PyTorch` empaquetado a 2 bits en `uint8` (`model_phi_packed_2bit.pt`) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la topologia de la red (numero de capas, dimensiones ocultas ni funcion de activacion). La model card unicamente indica que `config.json` contiene metadatos de arquitectura y los parametros de normalizacion `StandardScaler` para las 30 caracteristicas de biopsia, lo que implica un preprocesado estandar de estandarizacion por columna antes de la inferencia.

El entrenamiento se realiza sobre el dataset Breast Cancer Wisconsin (Diagnostic), un conjunto publico de 30 variables derivadas de imagenes digitalizadas de aspirados con aguja fina (radio, textura, perimetro, area, suavidad, compacidad, concavidad, puntos concavos, simetria y dimension fractal, cada una con media, error estandar y peor valor). No se especifica el numero de muestras usado, la particion train/test ni si hubo aumentacion de datos. La innovacion tecnica destacable es el esquema de cuantizacion `phi-lattice`, que sustituye los niveles uniformes por una retícula disenada para minimizar el error de cuantizacion en la distribucion de pesos, logrando +2,58 dB de SQNR frente a la cuantizacion uniforme a 2 bits y reduciendo la tasa de pesos anulados (46,9% frente a 69,4%). El fichero empaquetado a 2 bits ocupa 10,7 veces menos que FP32.

## Capacidades

- Clasificacion binaria tabular de 30 caracteristicas clinicas de biopsia (maligno/benigno).
- Inferencia con pesos cuantizados a 2 bits en formato `safetensors` estandar.
- Carga de pesos empaquetados a 2 bits (`uint8`, 4 pesos por byte) para despliegue de bajo consumo.
- Robustez a ruido gaussiano en la entrada (evaluada con sigma=0,6).
- No soporta generacion de texto, razonamiento, codigo ni matematicas.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues ni de vision, audio o thinking mode.
- Compatible con `weights_only=True` en la version v2 (no confirmado para v1).

## Casos de uso

- Investigacion en cuantizacion extrema: servir como baseline reproducible a 2 bits para comparar esquemas de cuantizacion no uniforme frente a uniforme en tareas de clasificacion medica, usando las metricas de SQNR y precision con ruido ya publicadas.
- Prototipado de triaje clinico asistido: integrar el clasificador en un pipeline de preanalisis que marque biopsias con alta probabilidad de malignidad para revision prioritaria, siempre como herramienta de apoyo y nunca como diagnostico autonomo.
- Despliegue en dispositivos de recursos muy limitados: el fichero empaquetado a 2 bits (10,7x menor que FP32) permite ejecutar el modelo en microcontroladores o entornos edge sin GPU, util para demostraciones de inferencia medica de bajo consumo.
- Docencia y divulgacion sobre compresion de modelos: el par de ficheros (`safetensors` y `uint8` empaquetado) ilustra de forma concreta la diferencia entre almacenamiento cuantizado y empaquetado a nivel de bit.
- Validacion de robustez frente a ruido en datos clinicos: el benchmark con sigma=0,6 permite estudiar como se degrada un clasificador medico cuando las mediciones de entrada tienen error, escenario realista en laboratorio.
- Comparacion de generaciones de un mismo esquema: usar v1 y v2 conjuntamente para analizar la evolucion del SQNR (7,85 dB a 2 bits en v1 frente a 13,49 dB a 3 bits y 19,88 dB a 4 bits en v2) en un articulo o informe tecnico.
- Prueba de concepto de integracion en APIs de decision clinica: el modelo es lo bastante pequeno para cargarse en memoria en cada peticion sin coste apreciable, lo que simplifica arquitecturas serverless.

## Benchmarks y rendimiento

Resultados publicados en la model card (dataset Breast Cancer Wisconsin Diagnostic):

| Variante | Bits | SQNR de pesos (dB) | Pesos anulados (sparsity) | Precision test limpio | Precision test con ruido (sigma=0,6) |
|---|---|---|---|---|---|
| Baseline FP32 | 32 | Referencia | 0,0% | 95,10% | 92,31% |
| Uniforme estandar | 2 | 5,27 | 69,4% | 95,80% | 91,61% |
| `phi-lattice` (este repo) | 2 | 7,85 (+2,58) | 46,9% | 95,80% | 93,01% |

La version v2 reporta 19,88 dB de SQNR a 4 bits y 13,49 dB a 3 bits, frente a 18,48 dB y 12,67 dB respectivamente en v1. No se han publicado resultados de benchmarks estandar de clasificacion (F1, AUC-ROC, sensibilidad/especificidad) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en cualquier configuracion; el repositorio completo ocupa 0,0 GB y el fichero empaquetado a 2 bits es 10,7 veces menor que FP32.
- GPU recomendadas: ninguna en particular; el modelo cabe en cualquier GPU consumer, incluida una GTX 1050 o integradas. La inferencia en CPU es perfectamente viable.
- Cabe en GPU consumer: si, en todas; tambien en Raspberry Pi y microcontroladores con suficiente RAM para el runtime de PyTorch o una implementacion ligera.
- Opciones de despliegue: carga directa con `safetensors` y PyTorch; el fichero `uint8` empaquetado requiere rutinas de desempaquetado propias (no se documenta una libreria especifica). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo tabular.
- Latencia y throughput: no disponibles. Por el tamano, se espera latencia de microsegundos a milisegundos en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `breast-cancer-wisconsin-phi-lattice` (v1) | No disponible | No aplica | Clasificacion tabular binaria | MIT | Hugging Face |
| `breast-cancer-wisconsin-phi-lattice-v2` | No disponible | No aplica | Clasificacion tabular binaria | MIT (segun repo v1; no confirmado) | Hugging Face |
| Baseline FP32 del mismo autor | No disponible | No aplica | Clasificacion tabular binaria | MIT | Referenciado en la model card |

No se dispone de informacion sobre otros modelos comparables de terceros (por ejemplo, clasificadores tabulares publicos sobre el mismo dataset) en la informacion proporcionada. No disponible.

## Limitaciones y advertencias

- Modelo de proposito experimental: la propia model card indica que se sube "para probar cuantizacion extrema a 2 bits y robustez al ruido", no para uso clinico.
- No es un dispositivo medico: no ha pasado validacion regulatoria (CE, FDA) y no debe usarse para diagnostico autonomo.
- Sesgos desconocidos: no se documenta la composicion demografica del dataset ni posibles sesgos de poblacion.
- Riesgo de alucinacion no aplica (no genera texto), pero si riesgo de falsos negativos y falsos positivos con consecuencias clinicas graves.
- Precision del 95,80% en test limpio sobre un dataset pequeno y posiblemente no representativo de la practica clinica real.
- Limitacion de idioma no aplica; la limitacion es de dominio: solo acepta las 30 caracteristicas del dataset Wisconsin con el `StandardScaler` incluido en `config.json`.
- Restricciones de licencia: MIT permite uso comercial, pero la licencia no cubre la responsabilidad clinica del uso.
- La version v1 esta congelada como baseline historico; para nuevos desarrollos se recomienda evaluar v2.
- El fichero empaquetado a 2 bits requiere desempaquetado manual; no se documenta la API de carga.
- No se especifican los hiperparametros de entrenamiento ni la particion train/test, lo que dificulta la reproducibilidad exacta.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ununununununununununununununununununun/breast-cancer-wisconsin-phi-lattice
- Version v2: https://huggingface.co/ununununununununununununununununununun/breast-cancer-wisconsin-phi-lattice-v2
- Dataset Breast Cancer Wisconsin (Diagnostic): no se proporciona enlace directo en la informacion disponible
- Paper o blog del esquema `phi-lattice`: no disponible
- Demo o Space: no disponible
