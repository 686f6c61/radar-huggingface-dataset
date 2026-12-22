# Xiaoyu19/spurdiag-openvla-unfrozen-head

## Resumen

SpurDiag-Bench: OpenVLA, unfrozen-head fine-tune es un checkpoint de robótica publicado por Xiaoyu19 como parte del artículo *SpurDiag-Bench* (ICLR 2027), orientado a diagnosticar correlaciones espurias en modelos de visión-lenguaje-acción (VLA). Se trata de un ajuste fino del checkpoint `openvla/openvla-7b-finetuned-libero-object` sobre 1.897 demostraciones guionizadas del banco SpurDiag-Bench (`spurdiag_basket_no_noops`), con objetivos muestreados en todo el espacio de trabajo y un círculo retenido fuera del entrenamiento.

El modelo parte de OpenVLA-7B, un VLM autorregresivo de 7.000 millones de parámetros que representa las acciones como tokens discretos en lugar de disponer de una cabeza de acción separable. Por ello, la única variante de ajuste fino posible es el ajuste de la totalidad de los pesos mediante LoRA (r=32), que posteriormente se fusiona en los pesos publicados. El checkpoint se distribuye en formato safetensors junto con los ficheros de configuración y modelado de Prismatic, el procesador, el tokenizador y las estadísticas de desnormalización.

Su relevancia radica en que proporciona un punto de referencia reproducible para evaluar hasta qué punto los modelos VLA explotan atajos o correlaciones espurias en tareas de manipulación, un problema crítico para el despliegue fiable de robots en entornos reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM autorregresivo (OpenVLA, familia Prismatic) con acciones como tokens discretos |
| Parametros totales | 7.000 millones (heredados de OpenVLA-7B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (`model-0000*-of-00004.safetensors`) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de OpenVLA-7B: un modelo de visión-lenguaje autorregresivo que procesa observaciones visuales e instrucciones en lenguaje natural y emite acciones discretizadas como tokens. Al no existir una cabeza de acción desacoplada, el ajuste fino se realiza sobre los pesos del VLM completo.

El entrenamiento utilizó la receta oficial de ajuste fino de OpenVLA para LIBERO: LoRA con rango 32, tasa de aprendizaje 5e-4, tamaño de lote 128, 20.000 pasos y aumento de datos de imagen. Los datos provienen de las 1.897 demostraciones guionizadas de SpurDiag-Bench en formato RLDS, con objetivos muestreados en todo el espacio de trabajo y un círculo retenido excluido del conjunto de entrenamiento. Los adaptadores LoRA se fusionaron en los pesos publicados. El checkpoint incluye `dataset_statistics.json` con las estadísticas de desnormalización bajo la clave `spurdiag_basket_no_noops`.

## Capacidades

- Manipulación robótica guiada por instrucciones en lenguaje natural en el entorno SpurDiag-Bench.
- Generación de acciones discretas autorregresivas a partir de observaciones visuales.
- Ejecución de tareas de tipo "basket" (cesta) con objetivos distribuidos en todo el espacio de trabajo.
- Evaluación de robustez frente a correlaciones espurias mediante el protocolo SpurDiag-Bench.
- Integración con el repositorio de evaluación de SpurDiag-Bench mediante el script `models/openvla/eval.sh`.
- No se documentan capacidades de tool calling, agentes multi-paso, visión general, audio ni modo de razonamiento explícito.

## Casos de uso

- Evaluación de robustez en robótica: usar el checkpoint como referencia para medir cuánto degrada el rendimiento cuando el objeto objetivo aparece en posiciones fuera de la distribución de entrenamiento, gracias al diseño del banco con círculo retenido.
- Investigación sobre correlaciones espurias en VLA: comparar este modelo con otros brazos del banco SpurDiag-Bench para aislar el efecto del ajuste fino completo frente a alternativas.
- Reproducción de resultados del artículo: ejecutar `models/openvla/eval.sh` con `CKPT=Xiaoyu19/spurdiag-openvla-unfrozen-head` y `UNNORM_KEY=spurdiag_basket_no_noops` para replicar la Tabla 2 del paper.
- Desarrollo de políticas de manipulación en entornos simulados: emplear el modelo como política base para tareas de recogida y colocación en cesta con instrucciones en lenguaje natural.
- Análisis de desnormalización de acciones: utilizar `dataset_statistics.json` para convertir las acciones discretas emitidas por el modelo en comandos continuos del robot.
- Punto de partida para nuevos ajustes finos: partir de este checkpoint (con LoRA ya fusionado) para adaptar la política a otros layouts o tareas del banco.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a la Tabla 2 del artículo *SpurDiag-Bench* (ICLR 2027) para los resultados, pero no incluye las cifras en el repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; por el tamaño del modelo base (7.000 millones de parámetros) se requiere hardware de GPU con memoria suficiente para un VLM de esa escala, pero no se especifican cifras.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el repositorio de evaluación de SpurDiag-Bench utiliza un entorno OpenVLA con el checkpoint cargado desde Hugging Face; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xiaoyu19/spurdiag-openvla-unfrozen-head | 7.000 millones | no disponible | no disponible (ver Tabla 2 del paper) | MIT | Hugging Face |
| openvla/openvla-7b-finetuned-libero-object | 7.000 millones | no disponible | no disponible | MIT (heredada) | Hugging Face |
| Otros brazos de SpurDiag-Bench | no disponible | no disponible | no disponible | no disponible | repositorio del proyecto |

La comparativa se limita al checkpoint base del que deriva y a los demás brazos del mismo banco; no se dispone de datos de rendimiento ni de especificaciones detalladas de alternativas en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: el modelo se ajusta sobre un único conjunto de 1.897 demostraciones guionizadas de un banco específico; su comportamiento fuera de ese dominio no está caracterizado.
- Riesgo de alucinación: al ser un VLM autorregresivo que emite acciones como tokens, puede generar secuencias de acción incoherentes ante observaciones fuera de distribución.
- Limitaciones de contexto e idioma: no se documentan la longitud de contexto ni los idiomas soportados; las instrucciones del banco están en inglés según la convención de LIBERO.
- Restricciones de licencia: licencia MIT, que permite uso comercial, pero el modelo base OpenVLA puede tener condiciones adicionales que conviene verificar antes de un despliegue productivo.
- Caveats para producción: el checkpoint está pensado para evaluación e investigación en el banco SpurDiag-Bench; no se ha validado en robots reales ni en entornos fuera del simulador. Además, el ajuste fino fusiona LoRA en los pesos, por lo que no es posible recuperar los adaptadores originales por separado.

## Enlaces

- Hugging Face: https://huggingface.co/Xiaoyu19/spurdiag-openvla-unfrozen-head
- Repositorio SpurDiag-Bench: https://github.com/XiaoyuYuan19/SpurDiag-Bench
- Modelo base: https://huggingface.co/openvla/openvla-7b-finetuned-libero-object
- Artículo: *SpurDiag-Bench: Diagnosing Spurious Correlations in Vision-Language-Action Models*, ICLR 2027 (sin enlace directo en la información disponible)
