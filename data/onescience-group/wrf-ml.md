# OneScience-Group/WRF-ML

## Resumen

WRF-ML es una reproducción de ingeniería del modelo presentado en el artículo "WRF–ML v1.0: a bridge between WRF v4.3 and machine learning parameterizations and its application to atmospheric radiative transfer" (GMD, 2023). El modelo original fue propuesto por investigadores del Damo Academy de Alibaba Group y consiste en una red LSTM bidireccional que emula las salidas del esquema de transferencia radiativa RRTMG (flujos de onda corta y larga, y tasas de calentamiento) dentro del modelo meteorológico WRF v4.3.

El problema que resuelve es el coste computacional de la parametrización radiativa en simulaciones numéricas de predicción del tiempo y clima: sustituir RRTMG por una red neuronal permite acelerar el cálculo manteniendo la fidelidad física. Cada muestra corresponde a una columna atmosférica con 57 niveles verticales, y el modelo procesa entradas de columna atmosférica para producir seis salidas radiativas.

Esta ficha documenta la reproducción alojada en Hugging Face por OneScience-Group, que implementa el flujo completo (datos sintéticos, entrenamiento, inferencia y evaluación) con licencia Apache 2.0. Es relevante para investigadores que quieran validar el protocolo de acoplamiento síncrono entre WRF y Python, y para quienes necesiten una base reproducible para experimentar con parametrizaciones híbridas físicas/ML. No se distribuye un checkpoint preentrenado oficial.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LSTM bidireccional (emulación de parametrización radiativa) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; entrada de columna atmosférica con 57 niveles verticales |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (documentación y entorno) |
| Licencia | Apache 2.0 (código de la reproducción); artículo original CC BY 4.0 |
| Formato de pesos | checkpoint PyTorch (`.pt`) generado por el entrenamiento; no se distribuye checkpoint preentrenado |

## Arquitectura y entrenamiento

La arquitectura es una LSTM bidireccional que opera sobre columnas atmosféricas de 57 niveles verticales. El modelo emula las salidas de RRTMG: flujos de onda corta y larga, tasas de calentamiento y flujos de frontera. La reproducción implementa el "Model D" recomendado en el artículo original, con adaptación de layout (conversión entre el formato de WRF y el tensorial esperado por la red) y un protocolo de acoplamiento síncrono de petición-respuesta que permite usar la red como parametrización física online dentro de WRF.

Los datos de entrenamiento del artículo original se generan con simulaciones WRF-RRTMG sobre un dominio horizontal de 190x170 con 57 niveles verticales, muestreando columnas cada 30 minutos. La reproducción incluye un generador de datos sintéticos que preserva los 57 niveles, la conversión de layout de WRF y la semántica de las seis salidas, pero reduce el número de columnas, el ancho oculto y las épocas; el autor advierte explícitamente que esos resultados solo verifican el flujo de trabajo y no representan el rendimiento del artículo. Las diez entradas se documentan como "ledger de ingeniería" porque el artículo no enumera todas las variables de entrada. El entrenamiento admite ejecución en un proceso o DDP con `torchrun` (dos procesos verificados) y guarda un checkpoint recuperable estilo Model D junto con el error cuadrático medio normalizado.

## Capacidades

- Emulación de radiación atmosférica: genera flujos de onda corta y larga, tasas de calentamiento y flujos de frontera a partir de columnas atmosféricas de 57 niveles.
- Acoplamiento como parametrización física online dentro de WRF v4.3 mediante protocolo síncrono de petición-respuesta.
- Adaptación de layout: convierte entre el formato de WRF y el formato tensorial de la red, y restaura la disposición de salida.
- Evaluación offline: cálculo de RMSE para las seis salidas radiativas y generación de gráficas de perfil vertical.
- Entrenamiento multi-GPU mediante `torchrun` con DDP.
- Ejecución en GPU, DCU (con DTK 25.04.2) o CPU para la configuración de conectividad con muestras pequeñas.
- No soporta tool calling, agentes, visión, audio ni generación de texto: no es un modelo de lenguaje.

## Casos de uso

- Emulación de transferencia radiativa en simulaciones WRF: sustituir las llamadas a RRTMG por inferencia de la LSTM bidireccional para reducir el coste computacional del paso radiativo, manteniendo los seis campos de salida (flujos y tasas de calentamiento).
- Validación de parametrizaciones híbridas físicas/ML: usar el protocolo de acoplamiento síncrono para comprobar que el batching de columnas atmosféricas y la restauración del layout de salida son correctos antes de integrar en un modelo acoplado.
- Evaluación offline de precisión: calcular el RMSE de las seis salidas radiativas frente a RRTMG para cuantificar el error de la emulación en un dominio y periodo dados.
- Docencia e investigación reproducible: el flujo con datos sintéticos (`fake_data.py`, `train.py`, `inference.py`, `result.py`) permite reproducir el pipeline completo en pocas horas y con recursos modestos.
- Desarrollo de infraestructura de acoplamiento: el protocolo de petición-respuesta bloqueante sirve como referencia para conectar otros esquemas físicos de WRF con módulos Python de ML.
- Pruebas de escalado en HPC: el entrenamiento DDP con `torchrun` permite medir el rendimiento de la LSTM en configuraciones multi-GPU o multi-DCU antes de desplegar en un cluster.
- Integración en plataformas OneScience/ModelScope/OneCode: validar datos estructurados, entrenamiento, inferencia, métricas probabilísticas de precipitación y visualización dentro del ecosistema OneScience.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La reproducción solo reporta métricas de verificación del flujo sintético (RMSE finito para las seis salidas y comprobaciones de formato de las gráficas), que el autor advierte que no representan el rendimiento del artículo original. El artículo original (GMD, 2023) contiene sus propios resultados, pero no se reproducen aquí.

## Requisitos de hardware

- VRAM estimada: no disponible; el tamaño del modelo no se especifica y depende del ancho oculto configurado en cada ejecución.
- GPU recomendada: GPU o DCU; los usuarios de DCU deben instalar DTK 25.04.2 o una versión compatible recomendada por OneScience.
- CPU: puede ejecutar la configuración de conectividad con muestras pequeñas por defecto.
- Cabe en GPU de consumo: probablemente sí para la configuración sintética reducida, pero no se confirma en la información disponible.
- Despliegue: scripts Python propios (`scripts/train.py`, `scripts/inference.py`, `scripts/result.py`); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Entradas/salidas | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WRF-ML (esta reproducción) | LSTM bidireccional | Columnas de 57 niveles; 6 salidas radiativas | No aplica | Apache 2.0 (código) | Hugging Face, sin checkpoint preentrenado |
| WRF-ML original (Damo Academy) | LSTM bidireccional (Model D) | Columnas de 57 niveles; 6 salidas radiativas | No aplica | CC BY 4.0 (artículo); código y datos en Zenodo | Código y datos archivados en Zenodo |
| Emulación RRTMG con redes densas (literatura) | MLP | Perfiles atmosféricos | No aplica | Variable según trabajo | No disponible en esta búsqueda |
| RRTMG (referencia física) | Parametrización radiativa correlacionada-k | Perfiles atmosféricos | No aplica | Dominio público / licencias del modelo anfitrión | Integrado en WRF |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- No se distribuye un checkpoint preentrenado: el autor indica que no se confirmó un artefacto de pesos oficial con licencia separada, por lo que hay que entrenar desde cero o aportar pesos propios.
- Los resultados del flujo sintético no representan el rendimiento del artículo: reducen columnas, ancho oculto y épocas, y solo verifican que el pipeline funciona.
- Las diez variables de entrada son un "ledger de ingeniería" porque el artículo no las enumera todas; puede haber divergencias con la implementación original.
- El modelo está especializado en radiación atmosférica: no genera texto, no razona, no soporta tool calling ni agentes, y no debe evaluarse con benchmarks de LLM.
- Dependencia de la física de WRF y RRTMG: los errores de emulación se propagan a la simulación acoplada y deben validarse por dominio y régimen meteorológico.
- Licencias: el código de la reproducción es Apache 2.0, pero el artículo es CC BY 4.0 y WRF, RRTMG, ONNX Runtime y los datos asociados mantienen sus propias licencias y términos; verificar antes de uso comercial.
- Idioma: documentación y entorno en inglés; no hay soporte multilingüe.
- Requiere GPU o DCU para un uso realista; la CPU solo cubre la configuración de conectividad con muestras pequeñas.

## Enlaces

- Hugging Face: https://huggingface.co/OneScience-Group/WRF-ML
- Artículo original (GMD, 2023): https://doi.org/10.5194/gmd-16-199-2023
- Código y datos del artículo (Zenodo): https://doi.org/10.5281/zenodo.7407487
- OneScience en GitHub: https://github.com/onescience-ai/OneScience
- OneScience en Gitee: https://gitee.com/onescience-ai/onescience
- OneSkills en GitHub: https://github.com/onescience-ai/oneskills
- OneSkills en Gitee: https://gitee.com/onescience-ai/oneskills
