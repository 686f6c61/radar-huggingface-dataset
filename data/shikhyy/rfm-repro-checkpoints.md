# shikhyy/rfm-repro-checkpoints

## Resumen

`shikhyy/rfm-repro-checkpoints` no es un modelo de lenguaje, sino un repositorio de checkpoints de reproducibilidad para el articulo *Robust Flow Matching under Target Corruption and Label Noise* (Kurucu, Englesson, Azizpour). Contiene los 9 modelos entrenados (3 metodos x 3 semillas) de una reproduccion independiente de la Tabla 1 del paper, generados con el codigo original de los autores sin modificaciones en el commit `cdb76f0`. El escenario experimental es un problema sintetico bidimensional de espirales con un 20 % de corrupcion del objetivo (50.000 muestras limpias mas 12.500 valores atipicos).

El interes del repositorio es metodologico: permite verificar las cifras del paper sin repetir el entrenamiento (unas 2 horas en CPU), comparar reejecuciones semilla a semilla y servir de punto de partida para la comparacion con FM-DeepGUM, que no se reprodujo porque el codigo liberado no incluye esa implementacion. El modelo subyacente es una red `VectorField(dim=2, hidden_dim=256)` entrenada con flow matching, no un transformer generativo de texto.

Por su naturaleza, no dispone de tokenizador, ventana de contexto ni capacidades linguisticas. Cualquier uso se limita a investigacion en generacion de modelos generativos, aprendizaje robusto y verificacion de resultados cientificos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red `VectorField(dim=2, hidden_dim=256)` entrenada con flow matching (OT-FM y FM-TRS) |
| Parametros totales | no disponible (red MLP de 2 dimensiones de entrada; el numero exacto no figura en la model card) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (checkpoints en precision nativa de PyTorch; no se publican variantes cuantizadas) |
| Idiomas soportados | no aplica (modelo numerico sobre datos 2D) |
| Licencia | MIT |
| Formato de pesos | `model.pt` (state_dict de PyTorch mas dict de configuracion), `figure_data.npz`, `result.json` |

## Arquitectura y entrenamiento

Cada checkpoint corresponde a un campo vectorial (`VectorField`) de dos dimensiones de entrada y `hidden_dim=256`, entrenado para aproximar un flujo de transporte optimo entre una distribucion base y una distribucion objetivo corrupta. Se comparan tres configuraciones: flow matching estandar (OT-FM) y FM-TRS con temperatura tau = 0.01 y tau = 0.001. El entrenamiento se realizo exclusivamente en CPU sobre un Apple M2 con 8 GB de RAM, Python 3.12.5 y torch 2.15.0, con el codigo de los autores sin modificar.

El conjunto de datos es sintetico: `training` contiene 62.500 puntos 2D (50.000 limpios de espirales mas 12.500 atipicos, es decir, un 20 % de corrupcion del objetivo). La generacion de muestras se hace con 20 pasos de Euler. Cada ejecucion guarda 50.000 muestras generadas en `figure_data.npz` y metricas completas (W2, MMD, cobertura, densidad y tiempo de entrenamiento) en `result.json`. No hay RLHF, DPO ni ajuste por preferencias; es un experimento controlado de aprendizaje robusto.

## Capacidades

- Generacion de muestras 2D a partir de un flujo aprendido mediante integracion de Euler (20 pasos).
- Aprendizaje robusto frente a corrupcion del objetivo: FM-TRS reduce la distancia Wasserstein-2 de 1,187 a 0,380-0,425 en el escenario evaluado.
- Reproducibilidad verificable: cada carpeta contiene semilla, configuracion completa y metricas para auditoria.
- Evaluacion comparativa de metodos (OT-FM frente a FM-TRS) con tres semillas por metodo.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni capacidades multilingues.

## Casos de uso

- Verificacion de resultados cientificos: cargar los checkpoints y recalcular W2, MMD o cobertura para contrastar la Tabla 1 del paper sin repetir el entrenamiento de 2 horas en CPU.
- Comparacion semilla a semilla: reejecutar el codigo en `cdb76f0` y contrastar la dispersion entre semillas con la reportada, especialmente en tau = 0.01, donde la desviacion observada es mayor que la del paper.
- Punto de partida para la linea base faltante: usar estos checkpoints como referencia al implementar FM-DeepGUM, ausente en el codigo liberado.
- Docencia y formacion: ejemplo minimo y ejecutable de flow matching robusto en 2D, apto para portatiles sin GPU.
- Desarrollo de metodos de aprendizaje robusto: banco de pruebas sintetico para evaluar variantes de perdida o de muestreo frente a corrupcion del 20 %.
- Auditoria de reproducibilidad: estudio de caso sobre desviaciones entre resultados publicados y reproducidos, con logs y configuraciones completas.
- Integracion en pipelines de investigacion: los ficheros `result.json` y `figure_data.npz` permiten automatizar comparaciones y generar figuras de forma programatica.

## Benchmarks y rendimiento

Resultados de la reproduccion (W2, menor es mejor) frente a los valores del paper:

| Metodo | Semillas | W2 reproducido (media ± std) | W2 del paper |
|---|---|---|---|
| OT-FM | 0, 1, 2 | 1,187 ± 0,017 | 1,199 ± 0,097 |
| FM-TRS, tau = 0,01 | 0, 1, 2 | 0,425 ± 0,079 | 0,434 ± 0,011 |
| FM-TRS, tau = 0,001 | 0, 1, 2 | 0,380 ± 0,032 | 0,532 ± 0,019 |

No se publican resultados de MMLU, HumanEval, GSM8K ni benchmarks de lenguaje, ya que el modelo no es linguistico. Las metricas MMD, cobertura y densidad estan en cada `result.json`, pero sus valores no se detallan en la model card.

## Requisitos de hardware

- Inferencia en CPU: los checkpoints se cargan y se muestrean en CPU; el entrenamiento completo tardo unas 2 horas en un Apple M2 de 8 GB.
- VRAM estimada: no aplica en la practica; el modelo cabe en memoria RAM convencional y puede ejecutarse en GPU mediante PyTorch si se traslada el tensor.
- GPU recomendadas: no se requieren; cualquier GPU con soporte CUDA sirve para acelerar el muestreo, pero no hay cifras publicadas.
- Cabe en GPU de consumo: si, en cualquier GPU consumer, dado el tamano reducido de la red y de los datos 2D.
- Opciones de despliegue: unicamente el codigo de los autores (`robust_fm.toy.train.sample`) instalado desde el repositorio en `cdb76f0`; no hay soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el muestreo de 5.000 puntos con 20 pasos de Euler es rapido en CPU, pero no se publican tiempos.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `shikhyy/rfm-repro-checkpoints` | Flow matching 2D (reproduccion) | no disponible (MLP dim=2, hidden=256) | no aplica | W2 0,380-1,187 segun metodo | MIT | Hugging Face |
| Codigo original `robust-flow-matching` (commit `cdb76f0`) | Implementacion de referencia | no disponible | no aplica | Resultados del paper | no disponible en la informacion | GitHub |
| FM-DeepGUM | Linea base del paper | no disponible | no aplica | No reproducida (sin implementacion en el codigo liberado) | no disponible | No disponible |

No se identifican en la informacion proporcionada otros modelos comparables de la misma categoria.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, codigo ni respuestas; cualquier uso conversacional es invalido.
- Dominio restringido a datos sinteticos 2D (espirales) con un 20 % de corrupcion; no hay evidencia de generalizacion a otras distribuciones o dimensiones.
- Desviaciones respecto al paper: las ejecuciones con tau = 0,001 obtienen mejor W2 que el articulo y la dispersion entre semillas con tau = 0,01 es mayor que la de la Tabla 1; los autores del repositorio documentan estas diferencias en su Space de reproduccion.
- La linea base FM-DeepGUM no se reproduce, por lo que la comparacion del paper queda incompleta.
- Entrenamiento realizado solo en CPU con torch 2.15.0; no se garantiza compatibilidad con otras versiones de PyTorch o del codigo.
- Riesgo de alucinacion: no aplica en el sentido linguistico, pero las muestras generadas pueden alejarse de la distribucion objetivo si el flujo no converge.
- Licencia MIT: permite uso comercial y modificacion, pero el modelo carece de utilidad comercial directa por su naturaleza experimental.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay validacion externa de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/shikhyy/rfm-repro-checkpoints
- Paper: https://arxiv.org/abs/2611.13324
- Codigo de los autores (commit `cdb76f0`): https://github.com/mertcankurucu/robust-flow-matching/tree/cdb76f09f4dc901e30e78bca8ab9449fec97c285
- Space de reproduccion: `rfm-repro`, enlazado desde la misma cuenta de Hugging Face (URL directa no disponible en la informacion)
