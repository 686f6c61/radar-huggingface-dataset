# Xylolabs/Hy-MT3-30B-A3B-Tenstorrent-Tensix

## Resumen

Hy-MT3-30B-A3B-Tenstorrent-Tensix es una cuantizacion de los pesos del modelo base tencent/Hy-MT3-30B-A3B, publicada por Xylolabs para su ejecucion sobre hardware Tenstorrent (arquitectura Tensix) mediante el stack TT-Metal/TT-NN. No se trata de un modelo nuevo entrenado desde cero, sino de una conversion de los pesos originales a formatos de coma flotante por bloques (block-floating-point) nativos del acelerador: `ttnn.bfloat4_b` y `ttnn.bfloat8_b`. El objetivo es que TT-NN empaquete las matrices cuantizadas de forma bit-exacta, sin perdida adicional de cuantizacion en tiempo de carga.

El modelo base es un transformer de tipo mezcla de expertos (MoE) con 30.000 millones de parametros totales y aproximadamente 3.000 millones de parametros activos por token, segun se deduce de la nomenclatura "30B-A3B". La cuantizacion resultante ocupa 24,366 GB empaquetados, frente a los 60,1 GB del repositorio completo, y mantiene un KL medio de 0,082042 respecto a los pesos BF16, con un Top-1 del 91,55 por ciento.

Su relevancia es acotada pero concreta: es una de las pocas publicaciones que adaptan un modelo MoE grande al formato de cuantizacion propio de Tenstorrent, lo que permite desplegar un modelo de 30B en aceleradores Tensix con menor huella de memoria y sin recompilar el grafo de cuantizacion. La licencia Apache 2.0 facilita su uso comercial, aunque la disponibilidad practica depende del hardware Tenstorrent.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), segun nomenclatura del modelo base |
| Parametros totales | 30.000 millones (30B, modelo base) |
| Parametros activos | aproximadamente 3.000 millones (A3B, modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bfloat4_b, bfloat8_b (block-floating-point), bf16 en normas y embeddings |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (BF16 con matrices lineales en rejilla bfloat4_b/bfloat8_b) |

## Arquitectura y entrenamiento

El modelo base Hy-MT3-30B-A3B es un transformer con arquitectura de mezcla de expertos, con 30B parametros totales y unos 3B activos por token. La model card de esta publicacion no detalla la composicion del dataset de entrenamiento, el numero de tokens ni si hubo etapas de RLHF o DPO; esa informacion corresponderia a la model card del modelo base de Tencent, no incluida aqui.

La innovacion de esta version es el proceso de cuantizacion: se aplica una calibracion con estimador OBS basado en Hessiano y descenso por coordenadas para asignar precision de forma selectiva. Las matrices gate/up de las capas MLP y de los expertos intermedios se guardan en `bfloat4_b`; las proyecciones `down_proj`, los expertos compartidos, la primera y las ultimas cuatro capas, y las matrices de atencion se mantienen en `bfloat8_b`; las normas y los embeddings quedan en bf16. El resultado son pesos BF16 en safetensors cuyas matrices cuantizadas caen exactamente sobre la rejilla de TT-NN, de modo que el empaquetado en el acelerador no introduce perdida adicional.

## Capacidades

- Generacion de texto autoregresiva (pipeline text-generation).
- Razonamiento y generacion de codigo heredados del modelo base, aunque no se documentan capacidades especificas en esta model card.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; el campo de idiomas no esta rellenado.
- Capacidades especiales (modo thinking, vision, audio): no disponible en la informacion proporcionada.
- Ejecucion nativa en hardware Tenstorrent Tensix mediante TT-NN y tensix-runner.

## Casos de uso

- Despliegue en aceleradores Tenstorrent: cargar la carpeta `bfp4m/` directamente en TT-NN para servir un modelo MoE de 30B en hardware Tensix con menos memoria que la version BF16 (24,4 GB frente a 60,1 GB empaquetados).
- Inferencia de texto en entornos con memoria limitada: la cuantizacion selectiva permite mantener el modelo completo en un unico dispositivo Tensix de capacidad suficiente, evitando particionar el modelo.
- Evaluacion de calidad de cuantizacion: usar el KL medio (0,082042) y el Top-1 (91,55 por ciento) como referencia para validar pipelines de cuantizacion BFP4/BFP8 en otros modelos.
- Generacion de codigo y texto tecnico: al heredar las capacidades del modelo base, puede emplearse en tareas de generacion de codigo, siempre que se valide el impacto de la cuantizacion en la calidad de salida.
- Investigacion en formatos block-floating-point: servir como caso de estudio reproducible del flujo tensix-bfp-gptq para experimentar con precisiones mixtas.
- Prototipado con `transformers`: cargar los safetensors con la libreria estandar para pruebas de inferencia en CPU/GPU antes de migrar a TT-NN.

## Benchmarks y rendimiento

La model card solo publica metricas de fidelidad de la cuantizacion respecto a BF16, no benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.).

| Metrica | Valor |
|---|---|
| KL medio a BF16 | 0,082042 |
| Top-1 respecto a BF16 | 91,55% |
| Tamano empaquetado | 24,366 GB |
| Precision | bfloat4_b / bfloat8_b / bf16 |

No se han publicado resultados de benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: 24,366 GB empaquetados para la carpeta `bfp4m/`; el repositorio completo ocupa 60,1 GB.
- GPU recomendadas: no aplica de forma nativa; el destino es hardware Tenstorrent Tensix. Para ejecucion con `transformers` se requeriria memoria equivalente al tamano de los pesos cargados.
- Cabe en GPU de consumo: no disponible; no se documenta soporte en GPU consumer.
- Opciones de despliegue: TT-NN / TT-Metal mediante tensix-runner; tambien carga con `transformers`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hy-MT3-30B-A3B-Tenstorrent-Tensix | 30B totales / ~3B activos | no disponible | safetensors BFP4/BFP8 | apache-2.0 | Hugging Face |
| tencent/Hy-MT3-30B-A3B (base) | 30B totales / ~3B activos | no disponible | BF16 | no disponible en esta ficha | Hugging Face |

No se dispone de datos de rendimiento de modelos alternativos en la informacion proporcionada para establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- La cuantizacion introduce una divergencia medible respecto a BF16: KL medio de 0,082042 y Top-1 del 91,55 por ciento, lo que implica que aproximadamente un 8,45 por ciento de las predicciones top-1 difieren del modelo original.
- El modelo esta disenado para hardware Tenstorrent; su uso en GPU o CPU no esta optimizado y puede no aprovechar el formato de cuantizacion.
- No se documentan sesgos, riesgos de alucinacion ni limitaciones de idioma en esta model card; deben consultarse en la del modelo base.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base de Tencent.
- El repositorio tiene 0 descargas y 0 likes, sin validacion externa de la comunidad; tratar como publicacion reciente y poco contrastada.
- Solo se publica una carpeta (`bfp4m/`); no hay variantes alternativas de cuantizacion en esta release.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Hy-MT3-30B-A3B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/tencent/Hy-MT3-30B-A3B
- Repositorio de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Runner de inferencia: https://github.com/XylolabsInc/tensix-runner
