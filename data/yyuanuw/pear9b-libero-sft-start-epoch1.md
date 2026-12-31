# yyuanuw/PEAR9B-LIBERO-SFT-start-epoch1

## Resumen

PEAR9B-LIBERO-SFT-start-epoch1 es un checkpoint de investigacion publicado por el usuario yyuanuw en Hugging Face, correspondiente a la iteracion `epoch1` de la ejecucion `small9b/s9_sft`. Se trata de un modelo de politica PEAR (policy) ajustado con perdidas de prediccion de observaciones y rejection sampling sobre el benchmark de robotica LIBERO, orientado a tareas de manipulado en entornos simulados.

El checkpoint deriva de la familia de arquitecturas `qwen3_5` segun las etiquetas del Hub y cuenta con 9.409.813.744 parametros totales en pesos completos, con un repositorio de 18,8 GB en formato safetensors. Es un export de solo pesos (sin estado del optimizador), pensado para ser evaluado con el harness PEAR en configuracion de bajo esfuerzo de razonamiento sobre LIBERO-Plus/PRO (ext3500_p3k).

Su relevancia ahora es limitada y acotada al ambito de investigacion: se trata de un artefacto intermedio de entrenamiento (no un release estable), con 0 descargas y 0 likes en el momento de la consulta, sin model card detallada ni licencia declarada. Resulta util unicamente como referencia para reproducir o comparar experimentos de ajuste de politicas sobre LIBERO.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_5 (familia declarada en los tags del Hub); detalles internos no disponibles |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo pesos safetensors; no se publican variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Tamano del repositorio | 18,8 GB |
| Tipo de artefacto | checkpoint de investigacion (epoch 1), solo pesos sin estado del optimizador |
| Ejecucion de origen | `small9b/s9_sft` |

## Arquitectura y entrenamiento

La model card identifica el modelo como una politica PEAR (PEAR LIBERO policy) ajustada mediante fine-tuned con perdidas de prediccion de observaciones y rejection sampling. La arquitectura subyacente se etiqueta como `qwen3_5` en el Hub, con 9.409.813.744 parametros totales, pero no se detalla la configuracion interna (numero de capas, dimensiones, mecanismo de atencion, longitud de contexto) ni si emplea tecnicas especificas como decodificacion especulativa o atencion lineal.

En cuanto a los datos de entrenamiento, la informacion disponible se limita a la referencia al entrenamiento sobre LIBERO y a la evaluacion prevista con el harness PEAR en LIBERO-Plus/PRO (configuracion ext3500_p3k) con bajo esfuerzo de razonamiento. No se especifican el numero de tokens, la composicion del dataset, ni si se aplicaron fases de RLHF o DPO. El sufijo `start-epoch1` indica que se trata de un checkpoint temprano del proceso de ajuste.

## Capacidades

- Generacion de texto y razonamiento de bajo esfuerzo (la model card indica evaluar con low reasoning effort).
- Control de politica para tareas de robotica simulada en el entorno LIBERO (manipulacion).
- Aprendizaje por prediccion de observaciones y rejection sampling como mecanismos de ajuste.
- Integracion prevista con el harness PEAR para evaluacion en LIBERO-Plus/PRO (ext3500_p3k).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Capacidades especiales (vision, audio, modo thinking): no disponible en la informacion proporcionada; el ajuste sobre observaciones sugiere posible entrada visual, pero no se confirma.

## Casos de uso

- Evaluacion de investigacion en robotica simulada: usar el checkpoint con el harness PEAR sobre LIBERO-Plus/PRO (ext3500_p3k) para medir el efecto de la epoca 1 en el ajuste de la politica, comparandolo con checkpoints posteriores.
- Reproduccion de experimentos: dado que es un export de solo pesos etiquetado con la ejecucion `small9b/s9_sft`, sirve para reproducir o auditar la curva de entrenamiento del run.
- Comparacion de tecnicas de ajuste: permite contrastar perdidas de prediccion de observaciones frente a rejection sampling como metodos de ajuste de politicas en LIBERO.
- Analisis de checkpoints intermedios: al ser `start-epoch1`, es util para estudiar la evolucion del rendimiento en las primeras fases del SFT.
- Base para experimentos de bajo esfuerzo de razonamiento: la recomendacion explicita de evaluar con low reasoning effort permite medir el comportamiento del modelo en regimen de inferencia economica.
- Ajuste posterior (fine-tuning): al publicarse en safetensors y con 9,4B parametros, puede servir de punto de partida para continuar el entrenamiento o aplicar tecnicas adicionales en el mismo entorno LIBERO.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica unicamente que el modelo debe evaluarse con el harness PEAR en LIBERO-Plus/PRO (ext3500_p3k), pero no reporta metricas numericas de esa evaluacion.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como orientacion basada en los 9,4B parametros totales, en BF16 el peso del modelo ronda los 18,8 GB (coherente con el tamano del repo), por lo que se requeririan aproximadamente 20-24 GB de VRAM solo para pesos.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por tamano, encajaría en GPUs de 24 GB o superiores (por ejemplo RTX 4090, A6000), sin que el autor lo confirme.
- Cabe en GPU de consumo: no confirmado; con pesos en BF16 excederia GPUs de 16 GB, aunque queda sin especificar si existen variantes cuantizadas.
- Opciones de despliegue: no disponibles en la informacion proporcionada. No se mencionan vLLM, llama.cpp, Ollama ni TGI, ni formatos GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables de la misma categoria (politicas PEAR ajustadas sobre LIBERO) ni datos que permitan una comparacion fiable con alternativas.

## Limitaciones y advertencias

- Artefacto de investigacion: es un checkpoint intermedio (`start-epoch1`) de una ejecucion de investigacion, no un modelo destinado a produccion.
- Licencia no declarada: al no indicarse licencia, el uso comercial queda sin autorizacion explicita y debe tratarse como restringido hasta confirmacion.
- Sin model card tecnica detallada: faltan datos de contexto, idiomas, cuantizacion, composicion del dataset y procedimiento de evaluacion.
- Ausencia de benchmarks: no hay metricas publicadas que permitan valorar su rendimiento real.
- Riesgo de alucinacion: no evaluado en la informacion disponible; al tratarse de un modelo de politica orientado a LIBERO, su comportamiento fuera de ese dominio no esta validado.
- Sesgos: no disponibles.
- Restricciones de contexto o idioma: no disponibles.
- Advertencia de uso: la evaluacion recomendada es con el harness PEAR en configuracion de bajo esfuerzo de razonamiento; extrapolar su comportamiento a otros entornos o tareas no esta respaldado.
- Estado en el Hub: 0 descargas y 0 likes en el momento de la consulta, lo que indica un artefacto sin validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yyuanuw/PEAR9B-LIBERO-SFT-start-epoch1
- Perfil del autor: https://huggingface.co/yyuanuw
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion disponible.
