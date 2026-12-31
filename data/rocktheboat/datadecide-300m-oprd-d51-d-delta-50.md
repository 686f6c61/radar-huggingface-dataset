# RockTheBoat/DataDecide-300M-OPRD-D51-D-delta-50

## Resumen

DataDecide-300M-OPRD-D51-D-delta-50 es un punto de control experimental de destilacion de conocimiento publicado por el usuario RockTheBoat en Hugging Face. Se construye a partir de allenai/DataDecide-dolma1_7-300M, un modelo base de la familia DataDecide de AI2 (Allen Institute for AI), y corresponde a un paso concreto (step 50) de una ablacion de tipo "delta" dentro de un experimento de OPRD (destilacion mediante preferencias sobre respuestas).

El modelo tiene 371.491.840 parametros (aproximadamente 300M en la nomenclatura del proyecto), usa arquitectura Llama y distribuye sus pesos en safetensors con un repositorio de 0,7 GB. Su proposito no es el uso en produccion, sino servir como evidencia empírica controlada en estudios de escalado y seleccion de datos: el autor reporta una perdida NLL en Dolma holdout de 2.3582830 frente a 2.3606719 del modelo de partida, una mejora pequena pero medible tras 50 pasos de ajuste.

Es relevante ahora porque los workflows de destilacion y seleccion de datos sobre modelos pequenos se han convertido en una linea activa de investigacion, y este repositorio expone el artefacto concreto, el codigo de entrenamiento enlazado y las condiciones exactas (batch 64, LR pico 2e-05, profesor step45787-seed-default) necesarias para reproducir o auditar el resultado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Llama (transformer decoder-only), pesos convertidos desde el formato original |
| Parametros totales | 371.491.840 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Llama: transformer decoder-only con atencion rotatoria, aunque los metadatos del Hub no detallan numero de capas, dimension de ocultos ni cabezas de atencion. Los pesos han sido convertidos expresamente a dicha arquitectura para compatibilizarlos con el ecosistema estandar de inferencia y fine-tuning. Los detalles de configuracion disponibles se limitan al conteo de 371.491.840 parametros y al origen en allenai/DataDecide-dolma1_7-300M.

El entrenamiento corresponde a una ablacion denominada d51_ablation_delta, ejecutada desde el checkpoint step42500-seed-default con un modelo profesor en step45787-seed-default. Se usaron batch de 64 y LR pico de 2e-05 durante 50 pasos. El resultado en NLL sobre el conjunto Dolma holdout paso de 2.3606719 (modelo inicial) a 2.3582830 (modelo final). No se especifican en la model card la composicion del corpus de destilacion, la existencia de RLHF, DPO u otras etapas de alineamiento, ni el numero total de tokens vistos.

## Capacidades

- Generacion de texto autoregresiva como modelo base de 371M de parametros.
- Capacidad de modelado del lenguaje y evaluacion de perplejidad/NLL sobre Dolma.
- Fine-tuning y evaluacion como modelo experimental para estudios de seleccion de datos y destilacion.
- No dispone de datos publicados sobre function calling, tool calling ni uso de agentes.
- No dispone de datos publicados sobre capacidades multilingues ni sobre idiomas concretos.
- No dispone de datos publicados sobre modo de razonamiento, vision, audio ni otras modalidades.

## Casos de uso

- Investigacion en destilacion de conocimiento: usar este checkpoint junto con alleni/DataDecide-dolma1_7-300M como par control para medir el efecto de 50 pasos de OPRD sobre la perdida NLL en Dolma holdout.
- Ablaciones de seleccion de datos: replicar el protocolo d51_ablation_delta cambiando la mezcla o el profesor y comparar NLL, aprovechando que el autor enlaza el codigo de entrenamiento exacto.
- Evaluacion de tecnicas de alineamiento sobre modelos de 300M: servir de baseline experimental para validar si una variante de destilacion sobre preferencias mejora el punto de partida.
- Benchmarking de pipelines de inferencia: cargar el safetensors en llama.cpp o vLLM para medir latencia y throughput de un transformer de 371M en GPU de consumo y así calibrar infraestructura antes de pasar a modelos grandes.
- Validacion de conversiones de formato: comparar la salida en formato Llama frente a la configuracion nativa de DataDecide para comprobar que la conversion de pesos no degrada la perplejidad.
- Estudios de escalado (scaling laws): usar este y otros checkpoints de la familia DataDecide como puntos de la curva de perdida frente a tokens y parametros, con este aportando la variante destilada a 300M.
- Docencia y reproduccion academica: ejercicio practico de fine-tuning experimental con batch 64 y LR 2e-05 que ilustra el ciclo completo desde el modelo base hasta el informe de NLL.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| NLL en Dolma holdout (modelo final, step 50) | 2.3582830 |
| NLL en Dolma holdout (modelo de partida, step42500-seed-default) | 2.3606719 |
| Diferencia | -0.0023889 |

No se han publicado resultados de benchmarks en la informacion disponible (MMLU, HumanEval, GSM8K ni otros). La unica metrica reportada es la NLL anteriormente indicada.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: alrededor de 0,74 GB solo por los pesos (2 bytes por parametro para 371M), mas memoria para activaciones y contexto.
- Cuantizado a 8 bits: aproximadamente 0,37 GB solo de pesos; a 4 bits, aproximadamente 0,19 GB, con el correspondiente margen adicional.
- GPU recomendadas: cualquiera con al menos 4-8 GB de VRAM, como RTX 3060, RTX 4070 o superiores; tambien A100/H100 si se usan lotes grandes o evaluaciones en paralelo.
- Cabe en GPU de consumo: si, en practicamente toda la gama actual de NVIDIA consumer con cuantizacion o precision media.
- Opciones de despliegue: al ser arquitectura Llama, es compatible con llama.cpp, vLLM, TGI y transformers; no hay repositorio GGUF ni cuantizaciones publicadas en este repo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RockTheBoat/DataDecide-300M-OPRD-D51-D-delta-50 | 371.491.840 | no disponible | NLL Dolma holdout 2.3582830 | no disponible | Hugging Face, 0 descargas, 0 likes |
| allenai/DataDecide-dolma1_7-300M (modelo base) | ~300M (no confirmado en la informacion) | no disponible | NLL Dolma holdout 2.3606719 en step42500-seed-default | no disponible | Hugging Face, repositorio de AI2 |
| Otros checkpoints OPRD de la familia DataDecide | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al par modelo base y modelo destilado, ya que la informacion proporcionada no describe otros modelos similares con datos verificables.

## Limitaciones y advertencias

- Modelo experimental marcado explicitamente como "experimental" en sus etiquetas; no esta pensado para uso en produccion.
- La mejora sobre el modelo de partida es de 0.0023889 puntos de NLL, una diferencia muy pequena que debe interpretarse con cautela y validarse con repeticiones.
- La licencia no esta declarada en el Hub: no hay garantia de uso comercial ni condiciones claras de redistribucion.
- No se documentan idiomas soportados; el modelo base proviene de Dolma y es probable que este principalmente entrenado en ingles, aunque no se confirma.
- No hay informacion sobre longitud de contexto, sesgos, tasas de alucinacion ni evaluaciones de seguridad.
- Los datos de parametros, mnemonicos y condiciones de entrenamiento corresponden a una unica model card autocontenida y no han sido verificados con benchmarks publicos.
- El repositorio presenta 0 descargas y 0 likes, lo que indica ausencia de validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/RockTheBoat/DataDecide-300M-OPRD-D51-D-delta-50
- Modelo base: https://huggingface.co/allenai/DataDecide-dolma1_7-300M
- Codigo de entrenamiento (OPRD-Link): https://github.com/adamo1139/OPRD-Link/tree/62fa848/olmicro
