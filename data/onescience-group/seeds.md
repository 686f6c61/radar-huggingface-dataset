# OneScience-Group/SEEDS

## Resumen

SEEDS (Scalable Ensemble Envelope Diffusion Sampler) es un modelo generativo de predicción meteorológica por conjuntos desarrollado originalmente por Google y publicado en marzo de 2024 en *Science Advances*. El repositorio `OneScience-Group/SEEDS` es una adaptación independiente del paper original, no un producto oficial de Google, empaquetada para su uso dentro del ecosistema OneScience de computación científica. Resuelve un problema concreto: generar grandes conjuntos (ensembles) de predicciones meteorológicas a partir de un número reducido de miembros semilla de un modelo numérico de predicción (NWP), abaratando enormemente el coste computacional frente a ejecutar el ensemble completo.

Técnicamente es un modelo de difusión condicional que aprende la distribución de los miembros de un ensemble meteorológico condicionada a unas pocas trayectorias semilla. El entrenamiento se realiza con datos de reanálisis GEFS y la evaluación se realiza contra ERA5. El repositorio incluye scripts de entrenamiento (mono y multi-GPU con `torchrun` y DistributedDataParallel), inferencia, evaluación (RMSE de la media del ensemble, ACC y CRPS empírico) y visualización, además de un generador de datos sintéticos para validar el flujo de ejecución.

Es relevante para investigadores de ciencias de la Tierra y AI4S que quieran reproducir o adaptar el método SEEDS sin depender del código original de Google. Conviene señalar que los pesos entrenados sobre datos oficiales aún no están publicados en el momento de redactar esta ficha: el repositorio reserva un directorio `weight/` para ellos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Modelo de difusión condicional (generativo) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; entrada en rejilla cubo-esférica) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | en (documentación y metadatos) |
| Licencia | Apache 2.0 |
| Formato de pesos | checkpoints PyTorch (`.pth`); pesos oficiales pendientes de publicación |

## Arquitectura y entrenamiento

SEEDS es un modelo de difusión condicional (denoising diffusion) que aprende a muestrear miembros de un ensemble meteorológico. La condición de entrada son unos pocos miembros semilla de un modelo numérico de predicción; a partir de ellos genera un conjunto grande de trayectorias plausibles que aproxima la distribución del ensemble completo. La implementación del repositorio trabaja sobre rejillas cubo-esféricas en formato NPZ (`6x48x48` en el fixture sintético por defecto) y se ejecuta sobre PyTorch, con soporte de entrenamiento distribuido mediante DistributedDataParallel y backend NCCL.

En cuanto a datos, el paper original entrena con reforecasts de GEFS, usa miembros operativos de GEFS como entradas de condicionamiento y ERA5 como referencia de evaluación. El repositorio no incluye los datos ni el preprocesado oficial: hay que preparar los ficheros NPZ que indica `conf/config.yaml`. El entrenamiento se controla por épocas desde la configuración y guarda el checkpoint por defecto en `data/checkpoint/model_bak.pth`; existe un modo de fine-tuning explícito (`--finetune`). No se detallan en la información disponible el número de tokens, la composición exacta del dataset ni si hubo etapas de RLHF/DPO (no aplicables en este dominio).

## Capacidades

- Generación de ensembles meteorológicos: produce múltiples miembros de pronóstico a partir de un conjunto reducido de semillas NWP.
- Modelado probabilístico: captura la incertidumbre del pronóstico mediante muestreo por difusión, no solo una predicción determinista.
- Entrenamiento y fine-tuning: scripts para entrenar desde cero o continuar desde un checkpoint existente.
- Entrenamiento multi-GPU: lanzamiento con `torchrun --nproc_per_node=8` y DistributedDataParallel.
- Evaluación integrada: cálculo de RMSE de la media del ensemble, ACC y CRPS empírico, con exportación de métricas en NPY.
- Visualización: generación de `result/forecast.png` y, si hay logs de pérdida, `result/loss.png`.
- Generación de datos sintéticos: fixture cubo-esférico para validar el flujo sin datos reales.
- Soporte de GPU y DCU (aceleradores nacionales), con requisito de DTK 25.04.2 o superior para DCU.
- No soporta tool calling, agentes, visión, audio ni razonamiento multi-paso en el sentido de los LLM; su dominio es exclusivamente meteorológico.

## Casos de uso

- Investigación en predicción por ensembles: entrenar el modelo de difusión condicional con datos que sigan el protocolo NPZ cubo-esférico del proyecto y generar ensembles de pronóstico para estudiar la distribución de incertidumbre.
- Validación local rápida del pipeline: usar `scripts/fake_data.py` para generar un fixture `6x48x48` y comprobar que entrenamiento, inferencia, evaluación y visualización funcionan antes de invertir en datos reales.
- Ejecución en entornos OneCode/ModelScope: descargar el paquete con `hf download`, instalar dependencias y lanzar los scripts directamente en el entorno online de AI4S.
- Entrenamiento distribuido en clúster: escalar el entrenamiento con `torchrun` sobre 8 GPUs o nodos DCU con NCCL, útil para reproducir experimentos a mayor escala.
- Evaluación comparativa de ensembles: calcular RMSE, ACC y CRPS empírico frente a ERA5 para comparar la calidad del ensemble generado con el de referencia.
- Adaptación a otras variables o regiones: reutilizar la arquitectura de difusión condicional y el pipeline de datos para experimentar con nuevas rejillas o variables atmosféricas.
- Docencia y prototipado en AI4S: el flujo sintético y los scripts de visualización permiten demostrar el método sin necesidad de acceso a datos GEFS/ERA5 completos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio describe las métricas que calcula (RMSE de la media del ensemble, ACC y CRPS empírico) pero no incluye cifras concretas, y los pesos entrenados sobre datos oficiales aún no están disponibles.

## Requisitos de hardware

- GPU o DCU reconocida por PyTorch para entrenamiento e inferencia; la CPU solo sirve para generar datos sintéticos e inspeccionar la configuración.
- VRAM estimada: no disponible en la información proporcionada.
- GPUs recomendadas: no especificadas; el flujo multi-GPU usa NCCL y se lanza con `torchrun --nproc_per_node=8`, lo que sugiere clústeres de 8 aceleradores.
- Aceleradores DCU: requieren DTK 25.04.2 o superior (o la versión recomendada por OneScience para el clúster).
- Entorno: Python 3.11 vía conda, con `pip install onescience[earth-gpu]` o `onescience[earth-dcu]` desde el mirror de OneScience.
- Opciones de despliegue: scripts propios de PyTorch (`scripts/train.py`, `scripts/inference.py`, `scripts/result.py`); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Enfoque | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|
| SEEDS (esta adaptación) | Difusión condicional para ensembles | Meteorología (GEFS/ERA5) | Apache 2.0 | Código disponible; pesos pendientes |
| SEEDS original (Google) | Difusión condicional para ensembles | Meteorología | No disponible en la información | Paper en Science Advances; código no detallado aquí |
| Modelos NWP deterministas (p. ej. GFS, IFS) | Asimilación y simulación física | Meteorología operativa | No disponible | Operativos, no open source en su totalidad |

No se dispone de datos suficientes en la información proporcionada para comparar parámetros, contexto o rendimiento con alternativas concretas; la comparativa se limita al enfoque y la licencia.

## Limitaciones y advertencias

- Los pesos entrenados sobre datos oficiales aún no están publicados; el repositorio indica que se subirán "en un futuro próximo".
- Los datos GEFS/ERA5 y su preprocesado no se incluyen; sin ellos solo se puede validar el flujo con datos sintéticos, que no representan la calidad de pronóstico del paper.
- Es una adaptación independiente del paper, no un producto oficial de Google; la fidelidad al método original no está garantizada.
- Requiere GPU o DCU; la CPU no puede ejecutar los scripts de entrenamiento e inferencia actuales.
- El modelo está orientado exclusivamente a meteorología; no es un LLM y no ofrece generación de texto, código, tool calling ni capacidades de agente.
- Riesgo de alucinación en el sentido de generar miembros plausibles pero no físicamente consistentes si el condicionamiento es pobre; no se documentan análisis de sesgo en la información disponible.
- Idioma: documentación y metadatos en inglés (con sección en chino); no hay soporte multilingüe relevante.
- Licencia Apache 2.0 permite uso comercial, pero al ser una adaptación conviene revisar los términos del paper y de los datos GEFS/ERA5, que pueden tener restricciones propias.

## Enlaces

- Hugging Face: https://huggingface.co/OneScience-Group/SEEDS
- Paper SEEDS (arXiv): https://arxiv.org/abs/2306.14066
- Repositorio OneScience en GitHub: https://github.com/onescience-ai/OneScience
- Repositorio OneScience en Gitee: https://gitee.com/onescience-ai/onescience
- Repositorio de skills en GitHub: https://github.com/onescience-ai/oneskills
- Repositorio de skills en Gitee: https://gitee.com/onescience-ai/oneskills
- Entorno OneCode: https://web-2069360198568017922-iaaj.ksai.scnet.cn:58043/home
