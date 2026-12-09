# ununununununununununununununununununun/breast-cancer-wisconsin-phi-lattice-v2

## Resumen

`breast-cancer-wisconsin-phi-lattice-v2` es un clasificador tabular de diagnostico clinico publicado por el usuario `ununununununununununununununununununun` en Hugging Face. Se entrena sobre el conjunto de datos Breast Cancer Wisconsin (Diagnostic), compuesto por 569 muestras de aspiracion con aguja fina y 30 caracteristicas citologicas, y se distribuye cuantizado con el esquema propietario `phi-lattice-v2`. No es un modelo de lenguaje: es un clasificador binario tabular orientado a distinguir tejido maligno de benigno.

La relevancia del artefacto no esta en el clasificador base, sino en el estudio de cuantizacion que lo acompania: la model card compara FP32, cuantizacion uniforme, `phi-lattice v1` y `phi-lattice v2` en precisiones de 4, 3 y 2 bits, midiendo SQNR, exactitud de test y esparsidad. El resultado principal es que `phi-lattice v2` mantiene el 93,86 % de exactitud del baseline en 4 y 3 bits, y mejora la robustez frente a ruido de entrada a 2 bits (93,01 % frente a 92,31 % del FP32).

El repositorio tiene un tamano practicamente nulo (0,0 GB reportados) y 38 descargas, lo que sugiere un peso muy reducido y un alcance experimental. La licencia es MIT y el pipeline declarado es `tabular-classification`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (clasificador tabular; no se especifica la familia de red) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (entrada tabular de 30 caracteristicas) |
| Tipos de cuantizacion | 4 bits, 3 bits y 2 bits con ruido de entrada; esquemas uniforme, `phi-lattice v1` y `phi-lattice v2` |
| Idiomas soportados | No disponible (no procesa texto) |
| Licencia | MIT |
| Formato de pesos | Safetensors como libreria declarada; la model card descarga un checkpoint `wbc_phi_lattice_v2.pt` |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del clasificador (numero de capas, tipo de red, funcion de activacion ni estrategia de regularizacion). Solo se declara que es un clasificador de diagnostico clinico de segunda generacion entrenado sobre el dataset Breast Cancer Wisconsin (Diagnostic), con 569 muestras y 30 caracteristicas citologicas, y posteriormente cuantizado con `phi-lattice-v2`.

La innovacion tecnica documentada es el esquema de cuantizacion `phi-lattice-v2`, que segun la tabla de la model card mejora el SQNR de pesos a 4 bits en +1,40 dB respecto a `phi-lattice v1` (19,88 dB frente a 18,48 dB) y en +0,82 dB a 3 bits (13,49 dB frente a 12,67 dB). Tambien incrementa la esparsidad al 9,51 % en 4 bits y alcanza un 46,9 % de esparsidad en la evaluacion a 2 bits con ruido de entrada. No se detalla el dataset de calibracion, el numero de epocas ni si hubo ajuste fino posterior a la cuantizacion.

## Capacidades

- Clasificacion binaria tabular de muestras citologicas (maligno frente a benigno) a partir de 30 caracteristicas.
- Inferencia en precisiones reducidas: 4 bits, 3 bits y 2 bits con ruido de entrada, segun la tabla de la model card.
- Robustez a ruido de entrada documentada a 2 bits: 93,01 % de exactitud con un 46,9 % de esparsidad.
- Carga del checkpoint mediante `torch.load` con `weights_only=True`, lo que permite inspeccionar las claves del estado sin ejecutar codigo arbitrario.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni generacion de texto.
- No tiene capacidades multilingues ni procesamiento de vision, audio o lenguaje natural.

## Casos de uso

- Triaje asistido de biopsias: el clasificador puede preetiquetar muestras de aspiracion con aguja fina como sospechosas o no sospechosas antes de la revision del patologo, usando las 30 caracteristicas citologicas estandar del dataset Wisconsin.
- Despliegue en dispositivos con memoria limitada: la version a 4 o 3 bits mantiene el 93,86 % de exactitud del baseline FP32, lo que permite ejecutar el modelo en microcontroladores o entornos embebidos de clinica sin GPU dedicada.
- Evaluacion de tecnicas de cuantizacion: sirve como banco de pruebas reproducible para comparar esquemas uniformes frente a `phi-lattice` en una tarea medica con metricas de SQNR y exactitud publicadas.
- Filtrado previo en pipelines de investigacion: integrado como primer estadio de un pipeline que descarte muestras claramente benignas y reduzca el volumen de casos que llegan a modelos o revisiones mas costosas.
- Docencia y reproduccion de resultados: el checkpoint y la tabla comparativa permiten reproducir el experimento de cuantizacion en cursos de aprendizaje automatico aplicado a salud.
- Validacion de robustez frente a ruido: la evaluacion a 2 bits con ruido de entrada (93,01 % de exactitud) es util para estudiar la tolerancia de clasificadores medicos a perturbaciones en las medidas citologicas.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el conjunto de test del dataset Breast Cancer Wisconsin:

| Metodo | SQNR pesos 4 bits | Exactitud test 4 bits | Esparsidad 4 bits | SQNR pesos 3 bits | Exactitud test 3 bits | Exactitud 2 bits con ruido |
|---|---:|---:|---:|---:|---:|---:|
| Baseline FP32 | Referencia | 93,86 % | 0,00 % | Referencia | 93,86 % | 92,31 % |
| Uniforme estandar | 20,71 dB | 93,86 % | 0,00 % | 13,51 dB | 93,86 % | 91,61 % (SQNR 5,27 dB) |
| `phi-lattice v1` | 18,48 dB | 93,86 % | 5,94 % | 12,67 dB | 93,86 % | 93,01 % (SQNR 7,85 dB) |
| `phi-lattice v2` (este repo) | 19,88 dB | 93,86 % | 9,51 % | 13,49 dB | 93,86 % | 93,01 % (46,9 % esparsidad) |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que no aplican a un clasificador tabular.

## Requisitos de hardware

- VRAM estimada: no disponible; el repositorio reporta 0,0 GB de tamano, lo que indica un checkpoint de muy pocos parametros.
- GPU recomendadas: no disponibles; por el tamano del artefacto, la inferencia en CPU es viable.
- Cabe en GPU de consumo: si, con total probabilidad, dado el tamano del repositorio y la precision de 4, 3 o 2 bits; no se especifican modelos concretos.
- Opciones de despliegue: carga directa con PyTorch (`torch.load` con `weights_only=True`) segun el ejemplo de la model card; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye otros modelos comparables de clasificacion tabular sobre el dataset Breast Cancer Wisconsin ni referencias a clasificadores alternativos con los que contrastar parametros, contexto o licencia.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; el dataset Wisconsin es una muestra limitada y no necesariamente representativa de poblaciones clinicas diversas.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero si existe riesgo de falsos negativos y falsos positivos con implicaciones clinicas; la exactitud del 93,86 % implica aproximadamente un 6 % de errores en test.
- Limitaciones de contexto o idioma: no aplica; el modelo consume 30 caracteristicas tabulares y no procesa texto ni otros idiomas.
- Restricciones de licencia: MIT permite uso comercial, pero el modelo no esta validado como dispositivo medico; su uso en decision clinica requiere evaluacion regulatoria independiente.
- Caveats para produccion: la model card no documenta la arquitectura, el dataset de calibracion ni el proceso de entrenamiento, lo que dificulta la auditoria; el numero de descargas (38) y la ausencia de likes sugieren poca validacion externa.
- El checkpoint se distribuye como `.pt` y la libreria declarada es safetensors; conviene verificar el formato real antes de integrarlo en pipelines que exijan safetensors estricto.

## Enlaces

- Hugging Face: https://huggingface.co/ununununununununununununununununununun/breast-cancer-wisconsin-phi-lattice-v2
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion proporcionada.
